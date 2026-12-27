"""Prüft Zuordnungen und aggregiert die öffentliche L2I-Reihe ohne Modellstart."""
import csv
import hashlib
import sys
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / 'versuche'))
from matrix import MODELLE, matrix
from darstellung import quellen
from familien import FAMILIEN


def lies(name):
    with (ROOT / (name + '.csv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def fordere(ok, grund):
    if not ok:
        raise ValueError(grund)


def pruefen():
    for line in (ROOT / 'SHA256SUMS').read_text('ascii').splitlines():
        digest, name = line.split('  ')
        fordere(Path(name).name == name and hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name)
    plan = {(m, str(i)): (k, s, v) for m, i, _, k, _, _, s, v in matrix()}
    fordere(len(plan) == 2400, 'Matrix')
    a, b = lies('erst'), lies('zeit')
    for rows, runs in [(a, ['erst']), (b, ['zeit1', 'zeit2', 'zeit3'])]:
        offen = {(m, i, r) for m, i in plan for r in runs}
        for z in rows:
            key = z['modell'], z['folge']
            offen.remove((*key, z['lauf']))
            fordere(plan[key] == (z['familie'], z['aufgabe'], z['namen']), key)
            fordere(z['uuid'] == 'Karte-A' and z['erfolg'] == str(int(z['status'] == 'OK')), key)
            fordere((z['status'] == 'Limit') == (int(z['ausgabe']) >= 1024 or z['ende'] == 'limit'), key)
        fordere(not offen, 'Fehlende Zeilen')
    modelle = lies('modelle')
    fordere([z['modell'] for z in modelle] == list(MODELLE), 'Modellfolge')
    print('Erst / Zeit / korrekt', len(a), len(b), sum(int(z['erfolg']) for z in a))
    for j, m in enumerate(MODELLE):
        tokens = lies(f'{j}-tokens')
        fordere(len({(z['familie'], z['namen']) for z in tokens}) == len(tokens) == 240, m)
        werte = [z for z in a if z['modell'] == m]
        def treffer(k, v):
            return sum(int(z['erfolg']) for z in werte if z[k] == v)
        print(m, 'Text, Namen, Codetoken (je DE / EN), Median Sekunden')
        print(*(treffer(k, v) for k in ('aufgabe', 'namen') for v in ('DE', 'EN')),
              *(sum(int(z['code']) for z in tokens if z['namen'] == v) for v in ('DE', 'EN')),
              round(median(float(z['sekunden']) for z in b if z['modell'] == m), 4))
    hashes = {(k, v): hashlib.sha256(s.encode()).hexdigest() for k, v, s in quellen(FAMILIEN)}
    offen = {(k, v, p) for k, v in hashes for p in ('uds7-mod', 'zstd-3', 'xz-6')}
    for z in lies('kompression'):
        key = z['familie'], z['namen']
        offen.remove((*key, z['verfahren']))
        fordere(hashes[key] == z['original_sha'] == z['rueckweg_sha'], key)
    fordere(not offen, 'Kompression')
    print('Alle Zuordnungen und hinterlegten Rückwegprüfsummen stimmen.')


if __name__ == '__main__':
    pruefen()
