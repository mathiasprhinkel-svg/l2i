"""L2I-01: nur den Versuchsplan erzeugen und prüfen, keine Messungen starten."""
import csv
import io
import itertools
import random
import sys
from pathlib import Path

MODELLE = (
    "qwen2.5-coder:0.5b",
    "qwen3.5:0.8b",
    "qwen2.5-coder:1.5b",
    "qwen3.5:2b",
    "qwen3.5:4b",
)
ZIEL = Path(__file__).with_suffix(".csv")
GEBIETE = ("Versand", "Zeit", "Einheiten", "Text", "Bestand", "Datenstrukturen")
BEDINGUNGEN = tuple(itertools.product(("DE", "EN"), ("EN", "DE", "DE-ASCII", "MIX", "ABBR")))


def matrix():
    rng = random.Random(260912)
    familien = [(f"F{8 * g + i + 1:02d}", gebiet, "einfach" if i < 4 else "komplex")
                for g, gebiet in enumerate(GEBIETE) for i in range(8)]
    rng.shuffle(familien)
    bedingungen = list(BEDINGUNGEN)
    rng.shuffle(bedingungen)
    for nr, modell in enumerate(MODELLE):
        nummer = 0
        for runde in range(10):
            gruppe = list(enumerate(familien))
            rng.shuffle(gruppe)
            for index, (familie, gebiet, grad) in gruppe:
                position = (index + (runde if nr % 2 == 0 else 9 - runde)) % 10
                sprache, namen = bedingungen[position]
                nummer += 1
                yield modell, nummer, runde + 1, familie, gebiet, grad, sprache, namen


def plan():
    datei = io.StringIO()
    writer = csv.writer(datei, lineterminator="\n")
    writer.writerow(("modell", "folge", "runde", "familie", "gebiet", "grad", "aufgabe", "namen"))
    writer.writerows(matrix())
    return datei.getvalue().encode("utf-8")


if __name__ == "__main__":
    if sys.argv[1:] == ["--erzeugen"]:
        with ZIEL.open("xb") as ausgabe:
            ausgabe.write(plan())
    elif sys.argv[1:]:
        sys.exit("Aufruf ohne Argument zum Prüfen, mit --erzeugen für eine neue Datei.")
    if ZIEL.read_bytes().replace(b"\r\n", b"\n") != plan():
        sys.exit("Die gespeicherte Reihenfolge weicht vom Plan ab.")
    print("L2I-01: Reihenfolge reproduziert.")
