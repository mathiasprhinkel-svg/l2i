# L2I-01 · Welche Rolle spielt die Sprache beim Programmieren?

**Messplan 1.4, Entwurf vom 27.12.2026.** Zur Hauptreihe liegen noch keine Ergebnisse vor.

Vor der ersten Hauptaufgabe wurden die Bezeichner in F15, F23, F30 und F31
an die Wörter beider Aufgabentexte angeglichen. F10 präzisiert die anrechenbare
Verzögerung und F14 den Grenzfall. Die sechs separaten Kalibrieraufgaben und
ihr Prüfverfahren bleiben auf Stand 1.3. Die Prüfung aller 48 Sprachpaare
durch ein weiteres KI-System ersetzt keine unabhängige menschliche Prüfung.
Bis zu dieser Prüfung sind Ergebnisse als explorativ auszuweisen.
In F09, F12, F18, F25 bis F29, F32, F45 und F48 enthält MIX auch deutsche
Wörter mit Abkürzungen. Diese Einschränkung bei der Auswertung angeben.

Im Vorlauf 1.2 auf Karte 0 lösten 7 von 30 Antworten die Aufgabe, 4 verfehlten die
Tests und 19 scheiterten an Form oder Format. Beispielsweise fehlte bei richtiger
Rechnung der Funktionskopf. Damit ist der Vorlauf als Grundlage für eine Freigabe
ungeeignet. Die Zeiten sind lediglich ein Anhaltspunkt für ähnlich lange Ausgaben.
Ab 1.3 gibt der Server allen Modellen den jeweiligen Funktionskopf bis einschließlich
`return` als Antwortanfang vor. Nur der fehlende Ausdruck wird generiert. Der Prüfer
setzt das vorgegebene Präfix und den unveränderten Ausdruck ohne äußere Leerzeichen
zusammen. Die Rohantwort bleibt separat erhalten. Keine nachträgliche Neubewertung
der alten Antworten. Vorab festgelegte technische Mindestanforderung für den neuen
Vorlauf sind fünf von sechs auswertbaren Ausdrücken pro Modell. Dabei darf ein
Ausdruck fachlich falsch sein. Die Schranke prüft nur das Ausgabeformat.

Für lokale Qwen-3.5-Dateien im Ollama-Format erzeugt `uds7modell.auszug.nur_text`
vor der Zeitmessung eine temporäre Text-GGUF. Der verwendete Server b13146 erwartet
bei `rope.dimension_sections` vier Einträge, der vorhandene Ollama-Kopf liefert drei.
Der Adapter ergänzt eine Null und prüft die übernommenen Tensoren durch Rücklesen.
Prüfsummen von Original, Adapter und Textfassung getrennt aufbewahren.

Der [Fachartikel](warum-wir-auf-deutsch-programmieren-sollten.md) schlägt fünf Schreibweisen
für dieselben Algorithmen vor. Wir untersuchen zwei getrennte Fragen. Hilft ein präziser Name
beim Lösen der Aufgabe? Ändert sich der Effekt, wenn die Aufgabenstellung auf Deutsch oder Englisch vorliegt?

**Primäre Zielgröße** ist der Anteil der ersten Antworten, die sämtliche verdeckten Funktionstests
bestehen (Pass@1). Der primäre Vergleich ist DE gegen EN, gleich gewichtet über die beiden
Aufgabensprachen. Ein kürzerer Quelltext allein entscheidet diese Frage nicht.

## 1. Ein Beispiel für alle fünf Fassungen

Für einen Versandauftrag soll die erste passende Verpackung gewählt werden. Sie muss sowohl die
Maße als auch die Masse des Inhalts zulassen. Ein Testfall passt räumlich, ist aber zu schwer.
Ein zweiter ist leicht genug, aber zu lang. Ein dritter trifft beide Grenzen genau.

| Fassung | Maße des Pakets | Masse des Pakets | Kennzeichen |
|---|---|---|---|
| EN | `parcel_dimensions` | `parcel_mass` | Englische Fachbegriffe |
| DE | `paket_maße` | `paket_masse` | Deutsche Originalschreibweise |
| DE-ASCII | `paket_masse` | `paket_masse` | ä → ae, ö → oe, ü → ue, ß → ss |
| MIX | `paket_dimensions` | `paket_mass` | Deutsche Domäne und englisches Merkmal |
| ABBR | `p_dim` | `p_m` | Festes Kürzelverzeichnis |

Hier fallen zwei Namen zusammen. Das ist ein Befund für die **Kollisionsprüfung**. Der ausführbare
Vergleich benutzt eine separat gekennzeichnete Reparatur mit stabilen Nummern nach Deklarationsreihenfolge,
etwa `paket_masse_1` und `paket_masse_2`. Beide Namen werden umbenannt. Die Nummern verraten die Bedeutung
nicht. Die unreparierte Fassung bleibt für die Kollisionszählung erhalten. Zusätzlich alle Vergleiche
noch einmal ohne Familien mit Reparaturen ausweisen.

## 2. Aufgaben und Umfang

Sechs Gebiete mit je vier einfachen und vier komplexen, voneinander unabhängigen Aufgabenfamilien.
Eine einfache Aufgabe enthält eine Entscheidungsregel, eine komplexe mindestens zwei zusammenwirkende
Regeln mit einem Grenzfall. Varianten, Übersetzungen und neue Zahlenwerte zählen zur selben Familie.

| Gebiet | Beispiel für einfach | Beispiel für komplex |
|---|---|---|
| Versand und Maße | Volumen berechnen | Verpackung nach Größe und Traglast auswählen |
| Zeit und Termine | Dauer ermitteln | Überlappungen mit offenen Intervallenden auflösen |
| Mengen und Einheiten | Millimeter umrechnen | Messreihen mit verschiedenen Einheiten zusammenführen |
| Text und Unicode | Vorkommen zählen | Suchschlüssel erzeugen und Mehrdeutigkeit melden |
| Bestände | Fehlmenge bestimmen | Reservierungen und Teilmengen nach Priorität zuteilen |
| Datenstrukturen | Duplikate erkennen | Hierarchie auf fehlende Eltern und Zyklen prüfen |

- **Stufe A** umfasst 48 Referenzprogramme × 5 Fassungen = 240 Quelltexte. Für jedes der fünf Modelle die Tokenzahl erfassen. Identische Tokenizer anhand der Prüfsumme nur einmal ausführen. Dieselben Programme werden mit drei Packverfahren einzeln vermessen.
- **Stufe B** kreuzt 48 Familien × 5 Fassungen × 2 Aufgabensprachen × 5 Modelle = 2.400 Erstlösungen.
  Dazu je Bedingung drei getrennte Zeitläufe. Diese zählen nicht als weitere Erstlösungen.
- Sechs zusätzliche Kalibrierfamilien, eine je Gebiet, dienen nur der Vorprüfung. Sie gelangen weder
  in den Hauptvergleich noch in den Trainingsbestand. Der Umfang ist ein Pilotdesign ohne behauptete Teststärke.

Die [Versuchsmatrix](../versuche/matrix.csv) legt für jede Erstlösung Familie, Gebiet, Schwierigkeit,
Modellplatz, Aufgabensprache, Bezeichner und Reihenfolge fest. Die Familienkennungen sind reservierte
Plätze in der Matrix. Die [Aufgaben und Tests](../versuche/familien.py) liegen lokal vor.
Vor der Hauptmessung die Prüfung abschließen und den Stand einfrieren. Die verdeckten
Tests bis zum Abschluss der Messung lokal halten.

Mit `python versuche/matrix.py` die Reihenfolge gegen die eingecheckte Tabelle prüfen.
Das [Programm](../versuche/matrix.py) verwendet Startwert 260912. Pro Modell kommt jede Familie
in jeder der zehn Runden genau einmal vor. Die Bedingungen rotieren über die Familien, beim zweiten und vierten
Modell in umgekehrter Richtung. Pro Runde kommt jede Bedingung vier- oder fünfmal vor.
Die Messung verwendet die versionierte CSV als verbindliche Reihenfolge.

## 3. Woher wissen wir, dass die Fassungen gleich sind?

1. Pro Familie eine unabhängige Spezifikation mit Beispielen, Einheiten, Eingabegrenzen und Fehlerverhalten
   erstellen. Die verdeckten Tests aus der Spezifikation ableiten. Eine zweite Person prüft die Bedeutung
   beider Sprachfassungen ohne Kenntnis der späteren Modellergebnisse.
2. Pro Begriff eine stabile Kennung und fünf fachlich geprüfte Schreibweisen vergeben. Nur selbst definierte
   Symbole und ihre gebundenen Verwendungen umbenennen. Schlüsselwörter, fremde APIs, öffentliche Einstiegspunkte,
   Einheiten, Literale und Ausgaben bleiben gleich. Keine Kommentare oder Funktionsbeschreibungen im Code.
3. Pro Namensraum Kollisionen vor und nach Python-Normalisierung (NFKC) prüfen. NFC, `casefold()` und
   ASCII-Umschreibung als getrennte Such- und Verlusttests berichten. Auch Großbuchstaben explizit abbilden.
   Gleich geschriebene Namen in disjunkten Geltungsbereichen zählen nicht als Kollision.
4. Nach Rückabbildung auf Begriffskennungen müssen die Syntaxbäume gleich sein. Jede Referenz muss dieselben
   verdeckten Tests bestehen. Eine absichtlich falsche Grenzbedingung oder vertauschte Einheit muss auffallen.
   Bei einem Fehler die ganze Familie vor dem Einfrieren reparieren und neu prüfen.
5. Quelltexte als UTF-8 ohne BOM, NFC, LF, vier Leerzeichen je Einrückung und genau ein abschließendes LF.
   Keine automatischen Umbrüche wegen längerer Namen. Ähnliche Aufgaben über normalisierte Syntaxbäume
   erkennen. Aufgaben aus bekannten Trainings-, Kalibrier- oder Prüffamilien ausschließen und unbekannte
   Vorbelastung externer Modelle als Grenze vermerken.

## 4. Messablauf

**Vor dem Start** den vollständigen Aufgabenbestand, Begriffstabelle, Tests, Auswertungsprogramm und
Modellkonfiguration per SHA-256 binden. Für den Pilot sind fünf lokale Modelle vorgesehen.

1. `qwen2.5-coder:0.5b`
2. `qwen3.5:0.8b`
3. `qwen2.5-coder:1.5b`
4. `qwen3.5:2b`
5. `qwen3.5:4b`

Größeneffekte nur innerhalb derselben Modellreihe untersuchen. Für andere Modellfamilien bleibt die Übertragbarkeit offen.
Pro Modell Tokenizer, Gewichte, Quantisierung, Kontextfenster,
Adapter und Laufzeitversion festhalten. Weitere Modelle gehören in eine getrennte Folgestudie.
Keine Modellwahl anhand des Hauptteils. Bei ungeeigneter Ausgabe im Vorlauf abbrechen und die geänderte
Konfiguration als neue Planfassung dokumentieren.

### A · Darstellung und Kompression

Den vollständigen Referenzquelltext ohne Aufgabentext vermessen. UTF-8-Bytes und Unicode-Codepunkte
zählen. Mit den jeweiligen Originaltokenizern ohne automatisch hinzugefügte Spezialtoken tokenisieren und den
Rückweg zum identischen Text prüfen. Tokenzahl für Bezeichner zusätzlich separat ausweisen.

Jede Datei unter demselben internen Namen mit UDS7 mod, zstd Stufe 3 und xz Stufe 6 packen.
Version, Optionen und Threadzahl pro Verfahren festschreiben. Die tatsächliche Dateigröße einschließlich
Container und das Verhältnis gepackt zu roh berichten. Jede Datei entpacken und byteweise vergleichen.
Zusätzlich pro Fassung den Gesamtkorpus in identischer Familienreihenfolge mit identischen Trennzeichen
packen. Dieser Gesamtwert ist eine Einzelmessung und kein weiterer statistischer Fall.

### B · Modellverhalten

**Ein Gerät für die gesamte Reihe.** Karte 0 (PCIe 5.0 ×8 bei der Bestandsaufnahme)
über ihre UUID auswählen und in jedem Beleg festhalten. Karte 1 (PCIe 4.0 ×4) bleibt
außerhalb der Reihe. Die Anbindung allein belegt keinen Unterschied im Durchsatz.
Keine parallele Inferenz, keine parallele Fremdmessung. Bei einem Gerätewechsel die
Reihe unterbrechen. Vergleichswerte aus einem anderen Gerät getrennt halten.

Der [Vorlauf](../versuche/vorlauf.py) prüft standardmäßig nur lokale Dateigrößen
und Referenzen. Erst nach Ende der Fremdmessung mit `--fenster-frei`, `--server`
und `--ausgabe` einen lokalen Lauf starten. Ein Warmlauf pro Modell bleibt außerhalb
der sechs Kalibrieraufgaben. [Dauer](../versuche/dauer.py) liest die vorlauf.csv.
Je Modell die mittlere Antwortzeit aus sechs Aufgaben mit 1.920 multiplizieren,
dann die fünf Zeiten addieren. Die Hochrechnung gilt für ähnlich lange Antworten.
Modellwechsel, Tokenisierung, Kompression, Prüfungen, Pausen und die gesonderte
Bewertung der Referenzen kommen hinzu. Begrenzte oder ungültige Ausgaben ausweisen.

Für diesen Versuch besteht die Lösung aus einer Python-Funktion mit genau einem
Rückgabeausdruck gemäß der gemeinsamen Systemanweisung in [pruefung.py](../versuche/pruefung.py).
Der Prüfer interpretiert die zugelassenen Operationen selbst. Er übergibt die Ausgabe
niemals zur Ausführung an Python. Diese Eingrenzung erlaubt keine Aussage über das
Lösen beliebiger Programmieraufträge.

Mit `python versuche/test_plan.py` die lokalen Kontrollen ausführen. Die
[Hauptreihe](../versuche/reihe.py) zeigt mit `--server <Pfad>` die Bindung an
Messplan, Matrix, Programme, Serverdatei und lokale Modellmanifeste. Die Ausführung
setzt zusätzlich den geprüften Wert als `--freigabe`, `--sprachpruefung`,
`--fenster-frei`, die CSV unter `--vorlauf` und einen neuen Ordner als `--ausgabe`
voraus. Eine Datei namens STOP im Ausgabeordner hält vor der nächsten Aufgabe an.
Ein Rückgabecode allein bestätigt kein freies Messfenster. Das Ende der anderen
Reihe anhand des Detailprotokolls, der ausdrücklichen Freimeldung und der
Gerätebelegung kontrollieren. Die [Auswertung](../versuche/auswertung.py)
liest nur erst.csv. Die drei Zeitfolgen bleiben in zeit.csv.

Pro Familie nur Spezifikation und Funktionsgerüst zeigen. Die Referenzlösung und verdeckten Tests bleiben
außerhalb des Modellkontexts. Die Übersetzung ändert allein die natürlichsprachliche Aufgabenbeschreibung.
Der Code bleibt bei gegebener Bezeichnervariante bytegleich. Ausgabeformat und Systemanweisung bleiben fest.

- Neue Sitzung und leerer Verlauf je Aufgabe. Keine Werkzeuge, Suche, Reparaturversuche oder gemeinsamen
  Antwortcaches. Greedy-Dekodierung, höchstens 1.024 neue Token und ein gemeinsames Kontextlimit von
  4.096 Token. Alle Eingaben vorab auf höchstens 3.072 Token prüfen. Keine stillen Kürzungen.
- Die erste Antwort unverändert sichern. Nur einen einzelnen Python-Ausdruck ohne
  Markdown akzeptieren. Mehrdeutige Ausgabe, Syntaxfehler, Überschreitung der Antwortgrenze und
  fehlgeschlagene Tests zählen als Fehlschlag. Generierten Code nur isoliert ohne Netz, Zugangsdaten
  oder Schreibzugriff auf den Projektbaum mit festen Ressourcenlimits prüfen.
- Vor der Zeitreihe je Modell einen separaten Warmlauf ausschließen. Drei Zeitwiederholungen in
  wechselnder Reihenfolge bei gleicher Hardware und Threadzahl. Eingabezeit bis zum ersten Token,
  Gesamtdauer, Ausgabetoken und Token pro Sekunde getrennt erfassen. Gerätesynchronisation vor
  den Zeitstempeln. Fremdlast, Temperatur, RAM und VRAM protokollieren. Kein Parallelbenchmark.
- Separater Bewertungsdurchgang für den vollständigen **Referenzcode** nach identischem Präfix.
  Nats pro Byte = Summe der negativen natürlichen Logarithmen der bedingten Wahrscheinlichkeiten aller
  Referenztoken geteilt durch die UTF-8-Bytes des Referenzcodes. Präfix und Spezialtoken nicht mitzählen.
  Tokenübergänge an der Grenze prüfen. Ohne vollständige Logits bleibt der Wert offen.

## 5. Hypothesen und Entscheidungen

| Hypothese des Artikels | Vorab festgelegte Prüfung |
|---|---|
| H1 · Muttersprachliche Präzision | Eigene spätere Teilnehmerstudie mit dokumentierter Erstsprache und Erfahrung. Je Person nur eine Variante derselben Familie, Reihenfolge ausbalancieren. Zeit bis zur ersten korrekten Lösung, Abbrüche und fachliche Fehler getrennt erfassen. |
| H2 · Sonderzeichen | DE gegen DE-ASCII. Anteil kollidierender Begriffspaare an allen verschiedenen Paaren im selben Namensraum. Gezielte Kollisionsbeispiele und reguläre Aufgaben getrennt ausweisen. |
| H3 · Strukturelles Lernen | Eigene spätere Trainingsstudie mit gleicher Initialisierung, Architektur, Datenbedeutung und Rechenbudget über mehrere Saaten. Neue Komposita und unbekannte Hierarchien zurückhalten. Tokenzahlen allein belegen keinen Lernerfolg. |
| H4 · Informationskompression | Gepackte Bytes je Familie bei gleicher Funktion und gleichem Verfahren, zusätzlich Rohgröße und Verhältnis. Token- und Byteeffizienz getrennt berichten. |
| H5 · Inferenz | Pass@1 bei DE gegen EN, getrennt nach Modell. Zusätzlich den Unterschied dieses Effekts zwischen deutscher und englischer Aufgabenstellung angeben. |

**Auswertungseinheit ist die Familie.** Je Modell und Familie die beiden binären Erfolge für DE
über die Aufgabensprachen mitteln und davon das entsprechende EN-Mittel abziehen. Dann über alle
48 Familien mitteln. Pro Modell 10.000 gepaarte Bootstrap-Ziehungen mit Zurücklegen innerhalb der
zwölf Gebiets- und Schwierigkeitsgruppen, Startwert 260912. Alle Varianten einer Familie bleiben
zusammen. Für die fünf Modellvergleiche je ein zweiseitiges 99-%-Perzentilintervall (Bonferroni) berichten.

Ein gemeinsamer Vorteil für DE gilt im Pilot nur dann als gestützt, wenn alle fünf Untergrenzen über
null liegen. Für EN müssen alle fünf Obergrenzen unter null liegen. Sonst bleibt der gemeinsame Befund
offen. Alle anderen Kontraste sind explorativ. Je Modell auch Siege, Gleichstände und Verluste nach
Aufgabensprache sowie absolute Differenzen in Prozentpunkten veröffentlichen.

Semantische Übereinstimmung zusätzlich anhand vorab formulierter Einzelanforderungen bewerten.
Zwei Prüfer beurteilen die auf neutrale Namen zurückgeführten Lösungen unabhängig. Erfüllte Anforderungen
durch alle Anforderungen teilen und Uneinigkeit separat ausweisen. Syntax-, Einheiten-, Grenz- und
Zuordnungsfehler unterscheiden. Technische Ausfälle der Messumgebung gesondert kennzeichnen, unveränderte
Wiederholung protokollieren und bei unvollständigen Paaren kein Gesamturteil abgeben.

## 6. Veröffentlichung nach dem Lauf

Der Bericht nennt Planrevision, konkrete Modell- und Dateiprüfsummen, Rohwerte pro Versuch,
Prüfbefehle, Ausfälle, negative Ergebnisse und Abweichungen vom Plan. Modellgewichte und private
Inhalte bleiben lokal. Vor einer Veröffentlichung die Tabellen unabhängig aus den Rohwerten nachrechnen.
Die [H2I-Reihe](https://github.com/mathiasprhinkel-svg/h2i) liefert methodischen Kontext.
Ihre Messergebnisse fließen nicht in die L2I-Stichprobe ein.
