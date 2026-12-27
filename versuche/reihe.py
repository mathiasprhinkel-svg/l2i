"""Ein-Karten-Messreihe. Nur mit eingefrorenem Stand und geprüftem Vorlauf."""
import argparse
import csv
import hashlib
import os
from pathlib import Path
from datetime import datetime
from familien import FAMILIEN
from korpus import bindung,validiere
from matrix import MODELLE,matrix
from pruefung import prompt,pruefe,vervollstaendige
from vorlauf import hardware,bestand,server,sha,generiere,eingabe,modellpfad
from dauer import dauer
from darstellung import tokenzeilen,quellen,packen

def folgen(m):
    jobs=[(i,k,s,v) for model,i,_,k,_,_,s,v in matrix() if model==m]
    if len(jobs)!=480:
        raise ValueError(m)
    for name,liste in [('erst',jobs),('zeit1',jobs[::-1]),('zeit2',jobs[160:]+jobs[:160]),
                       ('zeit3',jobs[:320][::-1]+jobs[320:][::-1])]:
        for i,k,s,v in liste:
            yield name,i,k,s,v

def stand(exe,root):
    data=bindung(Path(__file__).resolve().parent)+[('server',sha(exe))]
    for m in MODELLE:
        data.append((m,bestand(root,m)[1]))
    return hashlib.sha256(repr(data).encode()).hexdigest()

def aufgabe(port,k,s,v):
    f=FAMILIEN[k]
    q=prompt(f,s,v)
    text,n,t,sec,pre,dec,end,first=generiere(port,q)
    status='Limit' if t>=1024 or end=='limit' else pruefe(vervollstaendige(q,text),f,v)
    return text,[int(status=='OK'),status,n,t,sec,pre,dec,end,first]

def vorlauf_pruefen(rows):
    if any(r.get('plan')!='1.3' for r in rows):
        raise ValueError('Andere Planfassung')
    for m in MODELLE:
        if sum(r['modell']==m and r['status'] in ('OK','Test') for r in rows)<5:
            raise ValueError('Weniger als fünf auswertbare Antworten: '+m)

def start(args):
    with args.vorlauf.open(encoding='utf-8',newline='') as inp:
        rows=list(csv.DictReader(inp))
    dauer(rows)
    vorlauf_pruefen(rows)
    uid=rows[0]['uuid']
    if uid!=hardware()[0] or args.freigabe!=stand(args.server,args.modelle):
        raise ValueError('Gerät oder Bindung geändert')
    pairs={(r['modell'],r['sha256']) for r in rows}
    for model in MODELLE:
        path,digest=bestand(args.modelle,model)
        if (model,digest) not in pairs or sha(path)!=digest:
            raise ValueError(model)
    root=args.ausgabe
    root.mkdir(exist_ok=False,parents=True)
    (root/'bindung.txt').write_text(args.freigabe,encoding='ascii')
    with (root/'kompression.csv').open('x',encoding='utf-8',newline='') as stream:
        w=csv.writer(stream)
        w.writerow('familie namen verfahren zeichen bytes gepackt anteil original_sha paket_sha rueckweg_sha'.split())
        for k,v,code in quellen(FAMILIEN):
            for packed in packen(code):
                w.writerow([k,v,*packed])
    with (root/'erst.csv').open('x',encoding='utf-8',newline='') as first, \
         (root/'zeit.csv').open('x',encoding='utf-8',newline='') as timing:
        writers=[csv.writer(x) for x in (first,timing)]
        for w in writers:
            w.writerow('zeit modell lauf folge familie aufgabe namen erfolg status eingabe ausgabe sekunden prompt_ms decode_ms ende erstes_zeichen_s uuid bus temp frei last watt ram cpu'.split())
        for j,m in enumerate(MODELLE):
            path,digest=bestand(args.modelle,m)
            h=hardware()
            if h[0]!=uid or h[3]<8192 or h[4]>20 or args.freigabe!=stand(args.server,args.modelle):
                raise RuntimeError('Umgebung verändert')
            log=root/f'{j}.log'
            with modellpfad(path,m,log) as gguf, server(args.server,gguf,uid,log) as port:
                with (root/f'{j}-tokens.csv').open('x',encoding='utf-8',newline='') as stream:
                    writer=csv.writer(stream)
                    writer.writerow(['familie','namen','code','bezeichner'])
                    writer.writerows(tokenzeilen(port,FAMILIEN))
                for lauf,i,k,s,v in folgen(m):
                    if lauf=='erst':
                        eingabe(port,prompt(FAMILIEN[k],s,v))
                for lauf,i,k,s,v in folgen(m):
                    if (root/'STOP').exists():
                        raise RuntimeError('Manueller Halt')
                    if (lauf,i) in [('erst',1),('zeit1',480)]:
                        generiere(port,'Return zero.\ndef solve():\n    return ...')
                    text,result=aufgabe(port,k,s,v)
                    (root/f'{j}-{lauf}-{i}.txt').write_bytes(text.encode())
                    idx=int(lauf!='erst')
                    writers[idx].writerow([datetime.now().astimezone().isoformat(),m,lauf,i,k,s,v,*result,*hardware()])
                    (first,timing)[idx].flush()
                    if i%20==0:
                        print(m,lauf,i,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--server',type=Path,required=True)
    p.add_argument('--modelle',type=Path,default=os.getenv('OLLAMA_MODELS'))
    p.add_argument('--vorlauf',type=Path)
    p.add_argument('--ausgabe',type=Path)
    p.add_argument('--freigabe')
    p.add_argument('--sprachpruefung',action='store_true')
    p.add_argument('--fenster-frei',action='store_true')
    a=p.parse_args()
    print(len(list(validiere(FAMILIEN))),'Referenzen')
    print('Stand',stand(a.server,a.modelle))
    if a.freigabe:
        if not (a.sprachpruefung and a.fenster_frei and a.vorlauf and a.ausgabe):
            p.error('Freies Fenster, Sprachprüfung, Vorlauf und Ziel erforderlich')
        start(a)
