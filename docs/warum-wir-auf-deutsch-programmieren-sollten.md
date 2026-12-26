# Warum wir auf Deutsch programmieren sollten

**Über sprachliche Präzision, Sonderzeichen und den Einfluss der Sprache auf menschliche und künstliche Intelligenz**

Mathias Hinkel · ThreadCore Research

*Forschungsartikel – Sprachwissenschaft, Softwareentwicklung und künstliche Intelligenz*

> „Die Sprache ist das bildende Organ des Gedanken.“
>
> — Wilhelm von Humboldt, 1836 [[1]](#quellen)

Dieser Satz des deutschen Sprachphilosophen Wilhelm von Humboldt erhält im Zeitalter künstlicher Intelligenz eine völlig neue Bedeutung.

Wenn unsere Sprache unser Denken mitgestaltet, welchen Einfluss hat dann die Sprache, in der wir programmieren, auf die Systeme, die wir erschaffen?

Und was geschieht, wenn wir künstliche Intelligenz überwiegend mit einer Sprache trainieren, deren strukturelle Eigenschaften sich erheblich von anderen Sprachen unterscheiden?

## 1. Englisch als historisch gewachsener Standard

Die moderne Softwareentwicklung ist englisch geprägt. Programmiersprachen, Dokumentationen, Bibliotheken, Entwicklungsumgebungen und internationale Forschungsarbeiten verwenden überwiegend englische Begriffe.

Diese Entwicklung ist historisch und wirtschaftlich nachvollziehbar. Eine wissenschaftlich nachgewiesene Überlegenheit des Englischen als universelles Werkzeug zur Beschreibung komplexer logischer Sachverhalte folgt daraus jedoch nicht.

Wir haben uns an eine Konvention gewöhnt, deren technische und kognitive Zweckmäßigkeit wir erneut untersuchen sollten.

Bereits heute existieren empirische Hinweise darauf, dass sprachliche Barrieren das Erlernen und Verstehen von Programmcode erschweren können. Eine 2018 veröffentlichte Untersuchung von Philip Guo dokumentiert entsprechende Schwierigkeiten bei Menschen, deren Muttersprache nicht Englisch ist. [[2]](#quellen)

## 2. Die strukturelle Stärke der deutschen Sprache

Eine besonders interessante Eigenschaft des Deutschen ist die Fähigkeit zur Komposition. Einzelne Wörter lassen sich zu neuen Begriffen verbinden, die komplexe Zusammenhänge innerhalb einer einzigen sprachlichen Einheit beschreiben.

| Englisch | Deutsch |
|---|---|
| Memory management | Speicherverwaltung |
| Data processing | Datenverarbeitung |
| Error detection | Fehlererkennung |
| Execution speed | Ausführungsgeschwindigkeit |
| Memory access violation | Speicherzugriffsverletzung |
| Lossless compression | Verlustfreie Kompression |
| Data recovery process | Datenwiederherstellungsverfahren |
| Model weight distribution | Modellgewichtsverteilung |
| Probability density function | Wahrscheinlichkeitsdichtefunktion |

Das Deutsche ermöglicht dabei eine hierarchische Begriffsbildung.

Betrachten wir beispielsweise das Wort **Speicherzugriffsberechtigung**.

Es enthält mehrere logisch miteinander verbundene Bestandteile.

- **Speicher** – die betroffene Ressource
- **Zugriff** – die auszuführende Handlung
- **Berechtigung** – die notwendige Voraussetzung

Ein einzelner Begriff bildet somit eine kleine semantische Struktur ab.

Natürlich lässt sich derselbe Sachverhalt auch auf Englisch präzise ausdrücken. Forschungswürdig ist jedoch, ob die deutsche Wortbildung bestimmte Zusammenhänge für Menschen und Maschinen leichter rekonstruierbar macht.

## 3. Sonderzeichen als Informationsträger

In der klassischen Softwareentwicklung werden deutsche Sonderzeichen häufig vermieden. Aus historischen Gründen werden Umlaute und das Eszett durch alternative Zeichenfolgen ersetzt.

| Original | Umschreibung | Zusätzliche Zeichen |
|---|---|---:|
| Größe | Groesse | 2 |
| Prüfung | Pruefung | 1 |
| Überprüfung | Ueberpruefung | 2 |
| Rückführung | Rueckfuehrung | 2 |
| Speichergröße | Speichergroesse | 2 |
| Maß | Mass | 1 |

Dabei erfüllen diese Zeichen eine wesentliche Funktion. Sie transportieren sprachliche Informationen und ermöglichen Bedeutungsunterscheidungen.

Ein besonders anschauliches Beispiel liefern die Wörter **Maße** und **Masse**.

```python
Maße = (60, 20)
Masse = 8
```

Im Kontext eines technischen Bauteils beschreiben diese Variablen zwei vollkommen unterschiedliche physikalische Eigenschaften.

Ersetzen wir das Eszett pauschal durch eine doppelte s-Schreibweise, entsteht folgendes Problem.

```python
Masse = (60, 20)
Masse = 8
```

Die zweite Zuweisung überschreibt die erste.

Durch eine vermeintliche Vereinfachung der Schreibweise wurde eine semantische Unterscheidung zerstört.

Moderne Programmiersprachen wie Python unterstützen bereits Unicode-Bezeichner. Die entsprechende Erweiterung wurde mit PEP 3131 spezifiziert. [[3]](#quellen)

### Erste technische Messung

Für diesen Artikel habe ich die folgenden Zeichenfolgen direkt in Python überprüft.

| Begriff | Unicode-Zeichen | UTF-8-Bytes | Gültiger Python-Bezeichner |
|---|---:|---:|---|
| Größe | 5 | 7 | Ja |
| Groesse | 7 | 7 | Ja |
| Maße | 4 | 5 | Ja |
| Masse | 5 | 5 | Ja |

Das bemerkenswerte Ergebnis ist, dass die kürzere deutsche Originalschreibweise in diesen Beispielen dieselbe Anzahl an UTF-8-Bytes benötigt wie ihre ASCII-Umschreibung.

Gleichzeitig bleibt die ursprüngliche sprachliche Differenzierung erhalten.

Auch die Umwandlung von `Maße` mittels Python `casefold()` ergibt `masse`. Dieses Verhalten zeigt, wie wichtig der bewusste Umgang mit sprachlichen Informationen bei der Datenverarbeitung ist.

## 4. Präzision durch aussagekräftige Programmierung

Betrachten wir zunächst eine typische Implementierung.

```python
def check(data, size, limit):
    if size > limit:
        return False

    return True
```

Der Programmcode ist funktional, lässt jedoch zahlreiche Fragen offen.

Was wird überprüft? Welche Größe ist gemeint? Welche Grenze darf nicht überschritten werden?

Eine fachsprachlich präzisere Variante könnte folgendermaßen aussehen.

```python
def prüfe_speicherbelegung(
    benötigter_speicher,
    verfügbarer_speicher
):
    return benötigter_speicher <= verfügbarer_speicher
```

Die fachliche Bedeutung ist unmittelbar erkennbar.

Ein wissenschaftlich fairer Vergleich muss allerdings auch eine entsprechend präzise englische Implementierung berücksichtigen.

```python
def check_memory_usage(
    required_memory,
    available_memory
):
    return required_memory <= available_memory
```

Damit ergibt sich eine interessante Forschungsfrage.

**Wie stark beeinflusst die Übereinstimmung zwischen Muttersprache, Fachsprache und Programmiersprache die menschliche Fehlerquote?**

Eine experimentelle Untersuchung von Hofmeister, Siegmund und Holt mit 72 professionellen C#-Entwicklern ergab, dass vollständige Wörter gegenüber einzelnen Buchstaben und Abkürzungen im Durchschnitt eine um 19 Prozent höhere Verständnisgeschwindigkeit ermöglichten. [[4]](#quellen)

Diese Untersuchung belegt die Bedeutung aussagekräftiger Bezeichner. Eine generelle Überlegenheit deutscher Bezeichner bleibt experimentell zu untersuchen.

## 5. Wenn Sprache das Denken beeinflusst

Humboldts philosophischer Ansatz geht davon aus, dass Sprache an der Entstehung und Formung unserer Gedanken beteiligt ist.

Übertragen auf die Softwareentwicklung ergibt sich daraus eine fundamentale Überlegung.

Ein deutschsprachiger Entwickler durchläuft bei der englischsprachigen Programmierung möglicherweise mehrere gedankliche Verarbeitungsschritte.

```mermaid
flowchart TD
    A["Technisches Problem"] --> B["Gedankliche Modellierung auf Deutsch"]
    B --> C["Übersetzung ins Englische"]
    C --> D["Formulierung des Programmcodes"]
    D --> E["Interpretation und Fehlersuche"]
    E --> F["Rückübersetzung ins eigene Begriffsverständnis"]
    B --> G["Direkte Formulierung mit deutschen Fachbegriffen"]
```

Jeder zusätzliche Übersetzungsschritt stellt eine potenzielle Quelle für Bedeutungsverschiebungen dar.

Gerade bei komplexen technischen, mathematischen oder wissenschaftlichen Zusammenhängen könnte die direkte Verwendung der eigenen Fachsprache die kognitive Belastung reduzieren.

Bei Entwicklern, die bereits überwiegend auf Englisch denken und arbeiten, könnte sich dieser Effekt wiederum umkehren.

## 6. Was bedeutet das für künstliche Intelligenz?

An dieser Stelle wird die Fragestellung für unsere Forschung an KAI ZENITH besonders interessant.

Sprachmodelle lernen statistische und strukturelle Beziehungen aus ihren Trainingsdaten. Die Sprache dieser Daten beeinflusst, welche Muster das Modell während des Trainings verarbeitet.

Die deutsche Sprache bietet hierfür mehrere interessante Eigenschaften.

- Produktive Zusammensetzung komplexer Begriffe
- Grammatische Kennzeichnung von Beziehungen durch vier Fälle
- Differenzierung durch Umlaute und Eszett
- Substantivierung von Handlungen und Eigenschaften
- Flexible Satzstellung
- Hierarchische Wortbildung
- Ausgeprägte Möglichkeiten zur fachlichen Begriffsbildung

Betrachten wir beispielsweise folgende Begriffe.

```text
Speicher
Speicherzugriff
Speicherzugriffszeit
Speicherzugriffsberechtigung
Speicherzugriffsberechtigungsprüfung
```

Jede Erweiterung ergänzt eine weitere Bedeutungsebene.

Für die Entwicklung künstlicher Intelligenz stellt sich damit die Frage, ob solche sprachlichen Strukturen gezielt zur Ausbildung hierarchischer Begriffsrepräsentationen genutzt werden können.

Ein entsprechend entwickelter Tokenizer könnte versuchen, wiederkehrende bedeutungstragende Bestandteile systematisch zu berücksichtigen.

```text
Speicher | zugriff | s | berechtigung | s | prüfung
```

Hieraus ergibt sich ein möglicher Forschungsansatz für die Verbindung von Morphologie, Tokenisierung, maschinellem Lernen und Informationskompression.

## 7. Sprache als Form der Informationskompression

Im Rahmen unserer Arbeiten an UDiSCo und UDS7 entsteht eine weitere interessante Perspektive.

Natürliche Sprache ermöglicht es uns, komplexe Sachverhalte durch vergleichsweise kurze Zeichenfolgen zu repräsentieren.

Das Wort **Speicherzugriffsverletzung** beschreibt einen technischen Sachverhalt, dessen vollständige Erklärung wesentlich mehr Zeichen benötigen würde.

Die darin enthaltene Information wird durch das bereits vorhandene Wissen des Empfängers rekonstruiert.

Für die Kompressionsforschung ergeben sich daraus mehrere Fragen.

- Wie komprimierbar sind deutsche und englische Fachtexte gleichen Inhalts?
- Welche Sprache benötigt weniger Tokens für identische technische Aussagen?
- Welche Auswirkungen haben Umlaute auf die Vorhersagbarkeit von Zeichenfolgen?
- Lassen sich zusammengesetzte Wörter effizienter durch morphologische Wörterbücher repräsentieren?
- Können Sprachmodelle von einer strukturellen Zerlegung deutscher Fachbegriffe profitieren?

Dabei müssen Zeichenanzahl, Byteanzahl, Tokenanzahl und semantischer Informationsgehalt getrennt betrachtet werden.

Ein kürzeres Wort kann abhängig vom eingesetzten Tokenizer durchaus mehr Tokens benötigen.

## 8. Geplanter Forschungsversuch für ThreadCore

### German vs. English Programming Experiment

Um diese Überlegungen wissenschaftlich zu überprüfen, schlage ich einen kontrollierten Vergleich mit fünf Varianten vor.

| Variante | Eigenschaften |
|---|---|
| EN | Englische Fachbegriffe |
| DE | Deutsche Fachbegriffe mit Umlauten und ß |
| DE-ASCII | Deutsche Fachbegriffe mit Umschreibungen |
| MIX | Gemischte deutsch-englische Bezeichner |
| ABBR | Stark abgekürzte Bezeichner |

Alle Varianten erhalten funktional identische Algorithmen und vergleichbare Aufgabenstellungen.

### Messgrößen

| Messgröße | Forschungsziel |
|---|---|
| UTF-8-Bytes | Tatsächlicher Speicherbedarf |
| Tokenanzahl | Effizienz der Modellverarbeitung |
| Nats pro Byte | Statistische Vorhersagbarkeit |
| Kompressionsrate | Strukturelle Redundanz |
| Fehlerquote | Zuverlässigkeit der Implementierung |
| Bearbeitungszeit | Entwicklungseffizienz |
| Pass@1 | Korrektheit der ersten KI-Lösung |
| Semantische Übereinstimmung | Erhaltung der beabsichtigten Bedeutung |
| Kontextverbrauch | Effizienz bei begrenztem Kontextfenster |
| Inferenzzeit | Verarbeitungsgeschwindigkeit |

Für die Untersuchung eignen sich sowohl bestehende Sprachmodelle als auch unser eigenes Modell KAI ZENITH.

Besonders aufschlussreich wäre ein zusätzliches Training identischer Modellarchitekturen mit jeweils vergleichbaren deutschen und englischen Trainingsdaten bei kontrolliertem Rechenbudget.

### Forschungshypothesen

**H1 – Semantische Präzision**

Die Verwendung muttersprachlicher Fachbegriffe reduziert bei komplexen Aufgaben semantische Implementierungsfehler.

**H2 – Sonderzeichen**

Die Erhaltung sprachspezifischer Zeichen reduziert Bedeutungsverluste und Namenskollisionen gegenüber vereinfachenden Umschreibungen.

**H3 – Strukturelles Lernen**

Die deutsche Kompositionsstruktur begünstigt unter geeigneter Tokenisierung das Erlernen hierarchischer Begriffsbeziehungen.

**H4 – Informationskompression**

Morphologisch strukturierte Fachbegriffe ermöglichen bei geeigneten Kompressionsverfahren eine effizientere Repräsentation wiederkehrender Bedeutungseinheiten.

**H5 – Inferenzbeeinflussung**

Die natürliche Sprache einer Aufgabenstellung und ihrer Bezeichner beeinflusst die Qualität der generierten Lösung auch bei unveränderten Modellgewichten.

Die letzte Hypothese verbindet diesen Forschungsbereich unmittelbar mit unserem Projekt [H2I – How to Influence Inference](https://github.com/mathiasprhinkel-svg/h2i).

## 9. Grenzen und Herausforderungen

Eine vollständige Umstellung auf deutschsprachige Softwareentwicklung bringt auch Herausforderungen mit sich.

- Internationale Zusammenarbeit
- Verfügbarkeit fremdsprachiger Bibliotheken
- Unterschiedliche Tastaturbelegungen
- Unicode-Normalisierung
- Verwechslungsgefahr optisch ähnlicher Zeichen
- Bestehende englischsprachige Trainingsdaten
- Kompatibilität mit älteren Entwicklungswerkzeugen

Insbesondere Unicode erfordert einen bewussten Umgang, da optisch ähnliche Zeichen unterschiedlicher Schriftsysteme verschiedene Bezeichner darstellen können. [[5]](#quellen)

Eine mögliche Lösung wäre eine mehrsprachige Entwicklungsumgebung, die intern eindeutige semantische Identitäten verwendet und deren sprachliche Darstellung für den jeweiligen Entwickler anpasst.

## 10. Fazit

Die Informatik beschäftigt sich seit Jahrzehnten mit der Optimierung von Algorithmen, Speicherverbrauch, Rechenleistung und Datenstrukturen.

Die natürliche Sprache, mit der wir diese Systeme beschreiben, verdient dieselbe wissenschaftliche Aufmerksamkeit.

Deutsch besitzt strukturelle Eigenschaften, die für Softwareentwicklung, Informationskompression und künstliche Intelligenz interessante Möglichkeiten eröffnen.

Ob daraus eine messbare Überlegenheit in bestimmten Anwendungsbereichen entsteht, ist eine offene Forschungsfrage.

Vielleicht liegt ein Teil der nächsten Effizienzsteigerung künstlicher Intelligenz bereits in einem Werkzeug, das die Menschheit seit Jahrtausenden entwickelt.

In unserer Sprache.

> „Wenn Sprache unser Denken formt und unser Denken künstliche Intelligenz erschafft, dann ist die Wahl der Sprache bereits eine Entscheidung über die Architektur der Intelligenz.“
>
> — Eigene Schlussthese für diesen Forschungsartikel

**ThreadCore Research**

Language · Intelligence · Information · Compression

## Zugehörige Forschungsprojekte

- [UDiSCo](https://github.com/mathiasprhinkel-svg/udisco) – Verlustfreie Datenkompression
- [UDS7](https://github.com/mathiasprhinkel-svg/uds7-model-loader) – Modell- und Archivinfrastruktur
- KAI ZENITH – Künstliche Intelligenz und Modellarchitektur
- [H2I](https://github.com/mathiasprhinkel-svg/h2i) – How to Influence Inference

## Quellen

1. Wilhelm von Humboldt: *Über die Verschiedenheit des menschlichen Sprachbaues und ihren Einfluß auf die geistige Entwickelung des Menschengeschlechts*. Berlin 1836.
2. Philip J. Guo: *Non-Native English Speakers Learning Computer Programming: Barriers, Desires, and Design Opportunities*. CHI 2018. [PDF](https://pg.ucsd.edu/publications/non-native-english-speakers-learning-programming_CHI-2018.pdf) · [DOI](https://doi.org/10.1145/3173574.3173970)
3. [PEP 3131 – Supporting Non-ASCII Identifiers](https://peps.python.org/pep-3131/)
4. Johannes Hofmeister, Janet Siegmund, Daniel V. Holt: *Shorter identifier names take longer to comprehend*. SANER 2017, S. 217–227. [PDF](https://www.se.cs.uni-saarland.de/publications/docs/HoSeHo17.pdf) · [DOI](https://doi.org/10.1109/SANER.2017.7884623)
5. [PEP 672 – Unicode-related Security Considerations for Python](https://peps.python.org/pep-0672/)
