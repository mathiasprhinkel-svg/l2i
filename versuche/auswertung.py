"""Gepaarte Auswertung. Nur erste Antworten, keine Warmläufe oder Zeitwiederholungen."""
import csv
import random
import sys
from pathlib import Path
from statistics import mean
from matrix import MODELLE, matrix

def effekte(rows):
    erwartet={(m,k,s,v) for m,_,_,k,_,_,s,v in matrix()}
    d={}
    geraete=set()
    for r in rows:
        key=tuple(r[t] for t in ('modell','familie','aufgabe','namen'))
        if key in d or key not in erwartet or r['erfolg'] not in ('0','1') or r['lauf']!='erst':
            raise ValueError(key)
        geraete.add(r['uuid'])
        d[key]=int(r['erfolg'])
    if d.keys()!=erwartet or len(geraete)!=1 or '' in geraete:
        raise ValueError('Unvollständig oder Gerätewechsel')
    for m in MODELLE:
        de=[d[m,f'F{i:02}',s,'DE']-d[m,f'F{i:02}',s,'EN']
            for i in range(1,49) for s in ('DE','EN')]
        yield m,[(a+b)/2 for a,b in zip(de[::2],de[1::2])],[
            tuple(de[j::2].count(x) for x in (1,0,-1)) for j in (0,1)]

def intervall(diff):
    rng=random.Random(260912)
    if len(diff)!=48:
        raise ValueError(len(diff))
    groups=[diff[i:i+4] for i in range(0,48,4)]
    result=sorted(sum(sum(rng.choices(g,k=4)) for g in groups)/48 for _ in range(10000))
    return result[49],result[9949]

if __name__=='__main__':
    with Path(sys.argv[1]).open(encoding='utf-8',newline='') as stream:
        bounds=[]
        for m,d,counts in effekte(csv.DictReader(stream)):
            lo,hi=intervall(d)
            bounds.append((lo,hi))
            print(m,'DE minus EN in Prozentpunkten',100*mean(d),100*lo,100*hi,'S/G/N für DE, EN',counts)
        print('Gemeinsam:', 'DE' if min(a for a,b in bounds)>0 else
              'EN' if max(b for a,b in bounds)<0 else 'offen')
