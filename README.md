# L2I – Language to Intelligence

Forschungszweig von ThreadCore Research zu Sprache, Softwareentwicklung und künstlicher Intelligenz.

**Autor:** Mathias Hinkel · ThreadCore Research

## Forschungsfrage

Welchen Einfluss hat die sprachliche Struktur selbst auf die Entstehung, Repräsentation und Verarbeitung von Intelligenz?

[H2I – How to Influence Inference](https://github.com/mathiasprhinkel-svg/h2i) untersucht, wie Eingaben eine Inferenz beeinflussen.
L2I ergänzt dazu die Frage, welche Rolle die Sprache spielt, in der wir denken, programmieren und Modelle trainieren.

## Fachartikel

**[Warum wir auf Deutsch programmieren sollten](docs/warum-wir-auf-deutsch-programmieren-sollten.md)**

Über sprachliche Präzision, Sonderzeichen und den Einfluss der Sprache auf menschliche und künstliche Intelligenz

## L2I-01 · Erste Ergebnisse vom 27. Dezember 2026

Wie oft lösen Modelle dieselbe Aufgabe beim ersten Versuch korrekt, wenn nur die Namen im Code
oder die Sprache der Aufgabenstellung wechseln? Der [Messplan](docs/messplan.md) vergleicht
Englisch, Deutsch, deutsche ASCII-Umschreibungen, gemischte Namen und Abkürzungen.

**648 von 2.400 Erstantworten bestanden die Tests.** Bei englischem Aufgabentext gelangen 359 von 1.200 Lösungen,
bei deutschem 289 von 1.200. Für die Sprache der Variablennamen blieb ein gemeinsamer Vorteil über alle fünf Modelle offen.
Die Systemanweisung war englisch. Eine unabhängige menschliche Prüfung der Sprachpaare steht aus.

![L2I-01 · Treffer je Modell und Sprache](assets/l2i-01.svg)

[Ergebnisbericht 1.4](docs/ergebnisse-1.4.md) · [Bereinigte Messdaten](daten/1.4/) · [Versuchsmatrix](versuche/matrix.csv)

## Forschungsnotiz aus H2I

**[Batching changes logits without changing token choices in a small transformer](docs/H2I-Research-Note.pdf)** (PDF, Englisch, 4 Seiten)

Versuch C-01 mit einem kleinen Transformer: Laufen mehrere Anfragen gemeinsam, ändern sich die internen Bewertungen
geringfügig. Das ausgewählte Token blieb in allen verglichenen Fällen gleich. Einen Hinweis auf Informationsübertragung
zwischen Anfragen liefert der Versuch nicht.

**[Daten und Skripte zu Versuch C-01](docs/H2I-Versuch-C-01.zip)** (ZIP, 17,7 MB): Messskript, Prüfskript, Messprotokoll und
die vollständigen Bewertungen aller 216 Läufe.

<p align="center">
  <a href="assets/H2I-ShapeAI.png"><img src="assets/H2I-ShapeAI.png" width="48%" alt="H2I Research: How do your words shape AI?"></a>
  <a href="assets/H2I-Research.png"><img src="assets/H2I-Research.png" width="48%" alt="H2I Research: Wenn Sprache unser Denken formt und unser Denken künstliche Intelligenz erschafft, dann ist die Wahl der Sprache bereits eine Entscheidung über die Architektur der Intelligenz."></a>
</p>

## Stand

Die explorative Reihe untersucht kurze Python-Ausdrücke bei fünf Qwen-Modellen von 0,5 bis 4 Milliarden Parametern.
Wie sich die Sprache auf menschliche Programmierleistung oder das Training von Modellen auswirkt, bleibt offen.
