# L2I-01 · Aufgabensprache und Variablennamen getrennt betrachtet

**Explorative Reihe 1.4 · 27. Dezember 2026 · ThreadCore Research**

Bei allen fünf Modellen gelangen mehr Lösungen, wenn der Aufgabentext auf Englisch vorlag. Beim Wechsel der Variablennamen fiel das Ergebnis je nach Modell unterschiedlich aus. **Für die Bezeichner lässt sich kein gemeinsamer Sprachvorteil nachweisen.** Die englische Systemanweisung blieb in allen Durchgängen gleich.

![Korrekte Erstantworten pro Modell nach Aufgabentext und Bezeichnern](../assets/l2i-01.svg)

## Was wurde gemessen?

Die Modelle ergänzten den fehlenden Rückgabeausdruck einer Python-Funktion. Der [Prüfer](../versuche/pruefung.py) liest die Syntax und wertet nur zugelassene Ausdrücke an den vorgegebenen Testfällen aus. Ein Treffer bedeutet, dass der Vorschlag dieses Verfahren bestanden hat. Die Aufgabe erfasst einen engen Ausschnitt der Programmierfähigkeit.

Jedes Modell erhielt 48 Aufgabenfamilien in zwei Sprachen mit je fünf Namensvarianten. Daraus ergeben sich 480 Erstantworten je Modell. Dieselbe Familie tritt mehrfach auf. Die 2.400 Antworten sind daher keine 2.400 unabhängigen Aufgaben. Drei weitere Durchgänge pro Modell dienten der Zeitmessung.

| Modell | Richtig / 480 | Text DE / EN je 240 | Namen DE / EN je 96 | Namen DE minus EN in Prozentpunkten [99-%-Intervall] |
|---|---:|---:|---:|---:|
| Qwen2.5-Coder 0,5B | 88 | 39 / 49 | 17 / 19 | −2,08 [−9,38 bis 4,17] |
| Qwen3.5 0,8B | 50 | 15 / 35 | 8 / 16 | −8,33 [−17,71 bis 0,00] |
| Qwen2.5-Coder 1,5B | 150 | 65 / 85 | 29 / 29 | 0,00 [−8,33 bis 8,33] |
| Qwen3.5 2B | 116 | 54 / 62 | 25 / 25 | 0,00 [−11,46 bis 11,46] |
| Qwen3.5 4B | 244 | 116 / 128 | 50 / 49 | +1,04 [−8,33 bis 10,42] |

**Aufgabentext.** Über alle Namensvarianten gelangen 289 von 1.200 Lösungen auf Deutsch (24,08 %) und 359 von 1.200 auf Englisch (29,92 %). Die Differenz von 5,83 Prozentpunkten ist deskriptiv. Ob sie bei einer deutschen Systemanweisung bestehen bleibt, ist offen.

**Bezeichner.** Über beide Aufgabensprachen gelangen 129 von 480 Lösungen mit deutschen Namen (26,88 %) und 138 von 480 mit englischen (28,75 %). Die übrigen Varianten erreichten 123 Treffer mit deutschen ASCII-Namen, 127 mit gemischten Namen und 131 mit Kürzeln, jeweils von 480. In elf Familien enthält die Mischform auch deutsche Wörter mit Kürzeln.

Die [Auswertung](../versuche/auswertung.py) paart DE und EN innerhalb jeder Familie und mittelt die Differenzen über beide Aufgabensprachen. Sie zieht 10.000 Bootstrap-Stichproben innerhalb der zwölf Schichten aus Fachgebiet und Schwierigkeit. Alle fünf Intervalle enthalten null. Das im [Messplan](messplan.md) festgelegte Kriterium ist in keiner Richtung erfüllt. Damit ist auch keine Gleichwertigkeit bewiesen.

## Fehler und Platzbedarf

648 von 2.400 Erstantworten bestanden (27 %). Bei 1.232 Vorschlägen scheiterte ein Test, 128 verfehlten das Format und 40 erreichten das Ausgabelimit. Die übrigen 352 verteilen sich auf ValueError (141), KeyError (135), TypeError (68), SyntaxError (6) und IndexError (2). Die 7.200 Zeitwiederholungen enthalten 120 weitere Limitfälle.

Die Summe der Codetoken für die 48 Referenzfunktionen betrug bei Qwen3.5 mit deutschen Namen 3.071 gegenüber 2.210 mit englischen (+39,0 %). Bei Qwen2.5-Coder waren es 3.233 gegenüber 2.153 (+50,2 %). Das bezieht sich auf die konkrete Namenswahl und die verwendeten Tokenizer. Die generierten Antworten sind darin nicht enthalten.

| Referenzcode in Byte | Roh | UDS7 mod | zstd 3 | xz 6 |
|---|---:|---:|---:|---:|
| Englisch, 48 Einzeldateien summiert | 9.051 | 23.627 | 5.149 | 7.796 |
| Englisch, gebündelt | 9.098 | 2.500 | 2.446 | 2.364 |
| Deutsch, 48 Einzeldateien summiert | 9.707 | 25.302 | 5.424 | 7.964 |
| Deutsch, gebündelt | 9.754 | 2.621 | 2.583 | 2.480 |

Beim Bündeln kommen 47 Zeilenumbrüche hinzu. Die einzelnen UDS7-Archive sind hier größer als die Rohdaten. Auch gebündelt liefern beide Vergleichsverfahren kleinere Dateien. Für die 735 Messzeilen stimmen die protokollierten Rückwegprüfsummen mit dem Referenzcode überein.

## Ablauf und Grenzen

- Ein lokaler llama-server b13146 auf derselben RTX 5060 Ti. Temperaturparameter 0, Seed 260912, höchstens 1.024 Ausgabetoken. Die getrennte Kalibrierung verwendete Stand 1.3. Die [Aufgaben](../versuche/familien.py) für die Hauptreihe entsprechen Stand 1.4.
- Eine unabhängige menschliche Prüfung der Sprachpaare fehlt. Die vor dem Lauf erfolgte maschinelle Durchsicht und die Anpassungen im Messplan ersetzen diese Prüfung nicht.
- Start um 11:12 MEZ. Um 11:22 meldete die Umgebungskontrolle vor Modell 2 eine Änderung. Die Ursache blieb offen. Nach Prüfung der 480 Erstantworten und 1.440 Zeitwiederholungen von Modell 1 wurde um 11:23 bei Modell 2 fortgesetzt. Keine Antwort von Modell 1 wurde ersetzt. Bei Auslastung über 20 % oder unter 8.192 MiB freiem Grafikspeicher erlaubte die Fortsetzung bis zu 31 Startprüfungen im Abstand von zwei Sekunden. Ende um 12:03 MEZ.
- Die Messzeiten beschreiben diesen lokalen Lauf. Die Unterbrechung, die Startbedingungen und unterschiedlich lange Antworten begrenzen ihre Vergleichbarkeit. Der höchste aufgezeichnete Temperaturwert betrug 68 °C.
- Der nächste sinnvolle Vergleich kreuzt deutsche und englische Systemanweisungen mit den beiden Aufgabensprachen. Vorher sollten unabhängige Personen die Sprachpaare prüfen.

## Nachrechnen

[Messdaten und Prüfsummen](../daten/1.4/) · [Modellprüfsummen](../daten/1.4/modelle.csv) · [Versuchsmatrix](../versuche/matrix.csv)

Aus dem Stammverzeichnis mit Python ausführen. Für diese Prüfungen sind keine Modellgewichte erforderlich.

```sh
python versuche/test_plan.py
python daten/1.4/pruefen.py
python versuche/auswertung.py daten/1.4/erst.csv
```

Die erste Tabelle der Messdaten heißt `erst.csv`, die Zeitwiederholungen stehen in `zeit.csv`. Die Token-Tabellen folgen dem Index in `modelle.csv`. Die Gerätekennung in `uuid` ist durchgehend durch `Karte-A` ersetzt. Uhrzeiten, Buskennung, Speicherbelegung und weitere lokale Systemdaten wurden entfernt. Die CSV-Dateien enthalten je Antwort den Prüfstatus und Messwerte. Die 9.600 Antworttexte blieben lokal. Bei der erneuten lokalen Bewertung stimmten alle Statuswerte überein. Mit den öffentlichen Daten lassen sich Zuordnung und Statistik prüfen. Eine unabhängige Neubewertung der Antworttexte ist damit nicht möglich.
