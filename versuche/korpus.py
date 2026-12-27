"""Prüft Entwicklungsdaten und erzeugt eine Bindung ohne Modellzugriff."""
import ast
import csv
import hashlib
from pathlib import Path
from kalibrierung import KAL
from matrix import ZIEL, plan
from pruefung import FASSUNGEN, namen, pruefe, referenz, ersetze, prompt

def validiere(familien):
    if set(familien)!={f'F{i:02}' for i in range(1,49)}:
        raise ValueError('Familienzahl')
    if ZIEL.read_bytes().replace(b'\r\n',b'\n')!=plan():
        raise ValueError('Matrix')
    seen={}
    for k,f in sorted({**KAL,**familien}.items()):
        if not (f[0].strip() and f[1].strip() and f[0]!=f[1] and len(set(map(repr,f[4])))>=4):
            raise ValueError(k)
        key=ersetze(f[3],{})
        if key in seen:
            raise ValueError((k,seen[key],key))
        seen[key]=k
        for v in FASSUNGEN:
            code=referenz(f,v)
            ns,counts=namen(f,v)
            if '\r' in code or not code.endswith('\n') or code.endswith('\n\n'):
                raise ValueError(k)
            result=pruefe(code,f,v)
            if result!='OK':
                raise ValueError((k,v,result))
            for lang in ('DE','EN'):
                if 'return ...' not in prompt(f,lang,v):
                    raise ValueError(k)
            yield k,v,code,counts

def bindung(root):
    paths=sorted(root.glob('*.py'))+[root/'matrix.csv',root.parent/'docs'/'messplan.md']
    return [(p.name,hashlib.sha256(p.read_bytes()).hexdigest()) for p in paths]

if __name__=='__main__':
    from familien import FAMILIEN
    rows=list(validiere(FAMILIEN))
    print(len(rows),'Referenzprogramme einschließlich Kalibrierung')
    for name,digest in bindung(Path(__file__).resolve().parent):
        print(digest,name)
