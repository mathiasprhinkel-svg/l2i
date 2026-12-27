"""Lokaler L2I-Vorlauf. Keine Hauptaufgaben und keine Downloads."""
import argparse
import csv
import hashlib
import http.client
import json
import os
from pathlib import Path
import socket
import subprocess as sp
import threading
import tempfile
import time
from contextlib import contextmanager
from datetime import datetime
from kalibrierung import KAL
from matrix import MODELLE, BEDINGUNGEN
from pruefung import SYSTEM, prompt, pruefe, referenz, FASSUNGEN, praefix, vervollstaendige

def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()

def bestand(root,modell):
    m,t=modell.split(':')
    manifest=root/'manifests'/'registry.ollama.ai'/'library'/m/t
    layers=json.loads(manifest.read_bytes())['layers']
    layer,=[x for x in layers if x['mediaType']=='application/vnd.ollama.image.model']
    digest=layer['digest'].split(':')[1]
    path=root/'blobs'/('sha256-'+digest)
    if path.stat().st_size!=layer['size'] or len(digest)!=64:
        raise ValueError(modell)
    return path,digest

def hardware():
    import psutil
    line=sp.check_output(['nvidia-smi','-i','0','--query-gpu=uuid,pci.bus_id,temperature.gpu,memory.free,utilization.gpu,power.draw',
                          '--format=csv,noheader,nounits'],text=True,timeout=5).strip()
    uid,bus,temp,free,util,power=line.split(', ')
    ram=psutil.virtual_memory().available//2**20
    if int(temp)>=85 or ram<16384 or int(free)<1024:
        raise RuntimeError('Schutzgrenze '+line+' RAM '+str(ram))
    return uid,bus,int(temp),int(free),int(util),power,ram,psutil.cpu_percent()

def post(port,route,data):
    conn=http.client.HTTPConnection('127.0.0.1',port,timeout=90)
    try:
        conn.request('POST','/'+route,json.dumps(data).encode(),{'Content-Type':'application/json'})
        r=conn.getresponse()
        raw=r.read(2000000)
        if r.status!=200:
            raise RuntimeError((r.status,raw[:200]))
        return json.loads(raw)
    finally:
        conn.close()

@contextmanager
def modellpfad(path,modell,log):
    if not modell.startswith('qwen3.5:'):
        yield path
        return
    from uds7modell import auszug
    with tempfile.TemporaryDirectory(dir=log.parent,prefix='l2i-') as tmp:
        target=Path(tmp)/'text.gguf'
        info=auszug.nur_text(path,target,pruefen=True)
        if info['ziel']['sha256']!=sha(target) or info['quelle']['sha256']!=path.name[7:]:
            raise RuntimeError('Textauszug')
        log.with_suffix('.sha256').write_text(info['ziel']['sha256']+'  text.gguf\n'+sha(Path(auszug.__file__))+'  auszug.py\n',encoding='ascii')
        yield target

@contextmanager
def server(exe,path,uid,log):
    with socket.socket() as sock:
        sock.bind(('127.0.0.1',0))
        port=sock.getsockname()[1]
    args=[str(exe),'-m',str(path),'--host','127.0.0.1','--port',str(port),
          '-ngl','all','-sm','none','-np','1','-c','4096','-t','4','--cache-ram','0',
          '--alias','L2I-01','--reasoning','off','-lv','4']
    stop=threading.Event()
    error=[]
    with log.open('xb') as out:
        p=sp.Popen(args,env=dict(os.environ,CUDA_VISIBLE_DEVICES=uid),stdout=out,stderr=out,
                   creationflags=getattr(sp,'CREATE_NO_WINDOW',0))
        def watchdog():
            try:
                while not stop.wait(1):
                    if hardware()[0]!=uid:
                        raise RuntimeError('GPU gewechselt')
            except Exception as exc:
                error.append(exc)
                if p.poll() is None:
                    p.terminate()
        thread=threading.Thread(target=watchdog,daemon=True)
        thread.start()
        try:
            end=time.monotonic()+120
            while time.monotonic()<end:
                if p.poll() is not None:
                    raise RuntimeError(('Server beendet',log,error))
                conn=http.client.HTTPConnection('127.0.0.1',port,timeout=2)
                try:
                    conn.request('GET','/health')
                    if conn.getresponse().status==200:
                        break
                except OSError:
                    pass
                finally:
                    conn.close()
                time.sleep(.25)
            else:
                raise TimeoutError('Ladezeit')
            if hardware()[0]!=uid:
                raise RuntimeError('GPU-Zuordnung')
            yield port
            if error:
                raise error[0]
        finally:
            stop.set()
            thread.join(6)
            if p.poll() is None:
                p.terminate()
                try:
                    p.wait(timeout=8)
                except sp.TimeoutExpired:
                    p.kill()
                    p.wait()

def eingabe(port,frage):
    msgs=[{'role':'system','content':SYSTEM},{'role':'user','content':frage}]
    body=post(port,'apply-template',dict(messages=msgs,chat_template_kwargs={'enable_thinking':False}))['prompt']
    tokens=post(port,'tokenize',dict(content=body+praefix(frage),add_special=True,parse_special=True))['tokens']
    if not 0<len(tokens)<=3072:
        raise ValueError('Kontext')
    return tokens

def generiere(port,frage):
    tokens=eingabe(port,frage)
    conn=http.client.HTTPConnection('127.0.0.1',port,timeout=90)
    payload=json.dumps(dict(prompt=tokens,n_predict=1024,temperature=0,seed=260912,
                            cache_prompt=False,stream=True)).encode()
    parts=[]
    first=None
    result=None
    before=time.perf_counter()
    try:
        conn.request('POST','/completion',payload,{'Content-Type':'application/json'})
        response=conn.getresponse()
        if response.status!=200:
            raise RuntimeError(response.status)
        for line in response:
            elapsed=time.perf_counter()-before
            if elapsed>90:
                raise TimeoutError('Antwort')
            if not line.startswith(b'data:') or line[5:].strip()==b'[DONE]':
                continue
            chunk=json.loads(line[5:])
            if chunk.get('content'):
                if first is None:
                    first=elapsed
                parts.append(chunk['content'])
            if chunk.get('stop'):
                result=chunk
                break
    finally:
        conn.close()
    if result is None:
        raise RuntimeError('Unvollständiger Stream')
    if result.get('truncated') or result['tokens_evaluated']!=len(tokens) or result['timings'].get('cache_n',0):
        raise ValueError('Kürzung oder Cache')
    return ''.join(parts),len(tokens),result['tokens_predicted'],elapsed,result['timings']['prompt_ms'],result['timings']['predicted_ms'],result.get('stop_type',''),first

def eintraege():
    for i,(k,f) in enumerate(KAL.items()):
        lang,var=BEDINGUNGEN[(0,6,2,8,4,5)[i]]
        yield k,f,lang,var,prompt(f,lang,var)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--modelle',type=Path,default=os.getenv('OLLAMA_MODELS'))
    parser.add_argument('--server',type=Path)
    parser.add_argument('--ausgabe',type=Path)
    parser.add_argument('--fenster-frei',action='store_true')
    parser.add_argument('--ab-modell',type=int,choices=range(1,6),default=1)
    a=parser.parse_args()
    for f in KAL.values():
        for v in FASSUNGEN:
            if pruefe(referenz(f,v),f,v)!='OK':
                raise ValueError(v)
    for m in MODELLE:
        print(m,bestand(a.modelle,m)[0].stat().st_size,flush=True)
    if not a.fenster_frei:
        print('Nur Vorbereitung. Keine Karte angefordert.')
        return
    if not (a.server and a.server.is_file() and a.ausgabe):
        parser.error('Server und neuer Ausgabeordner erforderlich')
    uid,bus,*_=hardware()
    a.ausgabe.mkdir(parents=True,exist_ok=False)
    print('L2I GPU 0',uid,bus,sha(a.server),flush=True)
    with (a.ausgabe/'vorlauf.csv').open('x',encoding='utf-8',newline='') as stream:
        w=csv.writer(stream)
        w.writerow('zeit modell sha256 id sprache namen status eingabe ausgabe sekunden prompt_ms decode_ms ende erstes_zeichen_s uuid bus temp frei last watt ram cpu plan'.split())
        for i,m in enumerate(MODELLE):
            if i+1<a.ab_modell:
                continue
            path,digest=bestand(a.modelle,m)
            if sha(path)!=digest:
                raise ValueError(m)
            h=hardware()
            if h[0]!=uid or h[3]<8192 or h[4]>20:
                raise RuntimeError(('Karte belegt',h))
            print('Lade',m,flush=True)
            log=a.ausgabe/f'{i}.log'
            with modellpfad(path,m,log) as gguf, server(a.server,gguf,uid,log) as port:
                generiere(port,'Return zero.\ndef solve():\n    return ...')
                for k,f,lang,v,frage in eintraege():
                    text,n,t,sec,pre,dec,end,first=generiere(port,frage)
                    (a.ausgabe/f'{i}-{k}.txt').write_bytes(text.encode())
                    status='Limit' if t>=1024 or end=='limit' else pruefe(vervollstaendige(frage,text),f,v)
                    h=hardware()
                    w.writerow([datetime.now().astimezone().isoformat(),m,digest,k,lang,v,status,n,t,sec,pre,dec,end,first,*h,'1.3'])
                    stream.flush()
                    print(m,k,status,t,round(sec,3),flush=True)

if __name__=='__main__':
    main()
