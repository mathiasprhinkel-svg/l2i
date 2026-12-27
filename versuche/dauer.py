"""Szenarien aus genau sechs unabhängigen Kalibrierfamilien je Modell."""
import csv
import math
import sys
from pathlib import Path
from statistics import mean
from matrix import MODELLE, matrix
from kalibrierung import KAL

def dauer(zeilen):
    zeilen=list(zeilen)
    if (len(zeilen)!=len(MODELLE)*len(KAL) or
        {(r['modell'],r['id']) for r in zeilen}!={(m,k) for m in MODELLE for k in KAL}
        or len({r['uuid'] for r in zeilen})!=1 or not zeilen[0]['uuid']):
        raise ValueError('Unvollständige Reihe oder Gerätewechsel')
    gesamt=0
    for m in MODELLE:
        teil=[r for r in zeilen if r['modell']==m]
        s=[float(r['sekunden']) for r in teil]
        if not all(math.isfinite(x) and x>0 for x in s) or len({r['sha256'] for r in teil})!=1:
            raise ValueError(m)
        n=4*sum(row[0]==m for row in matrix())
        gesamt+=n*mean(s)
        print(m,n,round(mean(s),3),'s je Antwort,',round(n*mean(s)/60,1),'min,',
              sum(r['status']=='OK' for r in teil),'von 6 gelöst,',
              sum(r['status']=='Limit' for r in teil),'am Limit')
    return gesamt

if __name__=='__main__':
    with Path(sys.argv[1]).open(encoding='utf-8',newline='') as inp:
        seconds=dauer(csv.DictReader(inp))
    print('Hochrechnung reine Generierung in Stunden:',round(seconds/3600,2))
