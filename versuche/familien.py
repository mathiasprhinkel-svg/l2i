"""L2I-01: 48 Hauptfamilien F01 bis F48. Nur Daten, keine Messung.

Wert je Familie: (de, en, namen, expr, tests)
- de, en: gleichwertige Spezifikation, Parameter nach Position
- namen: je Parameter (englisch, deutsch, mix, kürzel)
- expr: Rückgabeausdruck mit a, b, c, ... nach Position
- tests: (Argumente, erwartetes Ergebnis)
"""

FAMILIEN = {
    # Versand und Maße, einfach
    "F01": (
        "Berechne das Volumen eines quaderförmigen Pakets. Die Parameter 1 bis 3 sind Länge, Breite und Höhe in ganzen Zentimetern. "
        "Ist mindestens ein Wert kleiner oder gleich 0, gib 0 zurück, sonst das Produkt der drei Werte.",
        "Compute the volume of a box-shaped parcel. Parameters 1 to 3 are length, width and height in whole centimetres. "
        "If at least one value is less than or equal to 0, return 0, otherwise the product of the three values.",
        [("parcel_length", "paket_länge", "paket_length", "p_l"),
         ("parcel_width", "paket_breite", "paket_width", "p_w"),
         ("parcel_height", "paket_höhe", "paket_height", "p_h")],
        "a * b * c if min(a, b, c) > 0 else 0",
        [((2, 3, 4), 24), ((1, 1, 1), 1), ((5, 0, 4), 0), ((-2, -3, 4), 0), ((10, 20, 30), 6000)],
    ),
    "F02": (
        "Bestimme die Versandkosten in Cent. Parameter 1 ist der Warenwert, Parameter 2 die Grenze für versandkostenfreie Lieferung, "
        "Parameter 3 die normale Gebühr, alle in Cent. Erreicht oder übersteigt der Warenwert die Grenze, gib 0 zurück, sonst die Gebühr.",
        "Determine the shipping cost in cents. Parameter 1 is the goods value, parameter 2 the threshold for free delivery, "
        "parameter 3 the regular fee, all in cents. If the goods value reaches or exceeds the threshold, return 0, otherwise the fee.",
        [("goods_value", "waren_wert", "waren_value", "g_v"),
         ("free_threshold", "freigrenze", "frei_threshold", "f_t"),
         ("shipping_fee", "versand_gebühr", "versand_fee", "s_f")],
        "0 if a >= b else c",
        [((5000, 5000, 499), 0), ((4999, 5000, 499), 499), ((9000, 5000, 499), 0), ((0, 1, 250), 250)],
    ),
    "F03": (
        "Prüfe, ob ein Paket Überlänge hat. Die Parameter 1 bis 3 sind die Seitenlängen in Zentimetern, Parameter 4 ist die größte "
        "zulässige Seitenlänge. Gib True zurück, wenn die längste Seite die Grenze überschreitet, sonst False. Genau die Grenze ist zulässig.",
        "Check whether a parcel is oversized. Parameters 1 to 3 are the side lengths in centimetres, parameter 4 is the largest "
        "permitted side length. Return True if the longest side exceeds the limit, otherwise False. Exactly the limit is permitted.",
        [("first_side", "erste_seite", "erste_side", "s_1"),
         ("second_side", "zweite_seite", "zweite_side", "s_2"),
         ("third_side", "dritte_seite", "dritte_side", "s_3"),
         ("length_limit", "längen_grenze", "längen_limit", "l_max")],
        "max(a, b, c) > d",
        [((30, 40, 120, 120), False), ((30, 40, 121, 120), True), ((121, 1, 1, 120), True),
         ((1, 121, 1, 120), True), ((10, 10, 10, 120), False)],
    ),
    "F04": (
        "Bestimme das abzurechnende Gewicht in Kilogramm. Parameter 1 ist das gewogene Gewicht in ganzen Kilogramm, Parameter 2 das Volumen "
        "in Kubikzentimetern, Parameter 3 der positive Teiler für das Volumengewicht. Das Volumengewicht ist Volumen geteilt durch Teiler, "
        "auf ganze Kilogramm abgerundet. Gib den größeren der beiden Gewichtswerte zurück. Alle Werte sind nicht negativ.",
        "Determine the chargeable weight in kilograms. Parameter 1 is the weighed weight in whole kilograms, parameter 2 the volume "
        "in cubic centimetres, parameter 3 the positive divisor for the volumetric weight. The volumetric weight is volume divided by "
        "divisor, rounded down to whole kilograms. Return the larger of the two weights. All values are non-negative.",
        [("weighed_weight", "wiege_gewicht", "wiege_weight", "w_w"),
         ("parcel_volume", "paket_volumen", "paket_volume", "p_v"),
         ("volume_divisor", "volumen_teiler", "volumen_divisor", "v_d")],
        "max(a, b // c)",
        [((3, 20000, 5000), 4), ((5, 20000, 5000), 5), ((4, 24999, 5000), 4), ((0, 4999, 5000), 0), ((4, 25000, 5000), 5)],
    ),
    # Versand und Maße, komplex
    "F05": (
        "Wähle die erste passende Verpackung. Parameter 1 ist ein Tupel (Länge, Breite, Höhe) des Inhalts in Zentimetern, Parameter 2 seine "
        "Masse in Gramm. Parameter 3 und 4 beschreiben die kleine und die große Verpackung jeweils als Tupel (größte Länge, größte Breite, "
        "größte Höhe, größte Masse). Der Inhalt wird nicht gedreht. Eine Verpackung passt, wenn alle drei Maße und die Masse höchstens so groß "
        "sind wie ihre Grenzen. Gib 1 zurück, wenn die kleine passt, sonst 2, wenn die große passt, sonst 0.",
        "Choose the first suitable packaging. Parameter 1 is a tuple (length, width, height) of the contents in centimetres, parameter 2 their "
        "mass in grams. Parameters 3 and 4 describe the small and the large packaging, each as a tuple (maximum length, maximum width, "
        "maximum height, maximum mass). The contents are not rotated. A packaging fits if all three dimensions and the mass are at most as large "
        "as its limits. Return 1 if the small one fits, otherwise 2 if the large one fits, otherwise 0.",
        [("parcel_dimensions", "paket_maße", "paket_dimensions", "p_dim"),
         ("parcel_mass", "paket_masse", "paket_mass", "p_m"),
         ("small_box", "kleine_verpackung", "kleine_box", "b_s"),
         ("large_box", "große_verpackung", "große_box", "b_l")],
        "1 if a[0] <= c[0] and a[1] <= c[1] and a[2] <= c[2] and b <= c[3] else "
        "(2 if a[0] <= d[0] and a[1] <= d[1] and a[2] <= d[2] and b <= d[3] else 0)",
        [(((20, 15, 10), 1000, (20, 15, 10, 1000), (40, 30, 20, 5000)), 1),
         (((20, 15, 10), 1001, (20, 15, 10, 1000), (40, 30, 20, 5000)), 2),
         (((21, 15, 10), 500, (20, 15, 10, 1000), (40, 30, 20, 5000)), 2),
         (((20, 15, 21), 500, (20, 15, 10, 1000), (40, 30, 20, 5000)), 0),
         (((10, 10, 10), 5001, (20, 15, 10, 1000), (40, 30, 20, 5000)), 0),
         (((15, 20, 10), 500, (20, 15, 10, 1000), (40, 19, 20, 5000)), 0),
         (((40, 30, 20), 5000, (20, 15, 10, 1000), (40, 30, 20, 5000)), 2),
         (((41, 30, 20), 100, (20, 15, 10, 1000), (40, 30, 20, 5000)), 0)],
    ),
    "F06": (
        "Prüfe, ob ein Paket angenommen wird. Parameter 1 ist ein Tupel mit drei Seitenlängen in Zentimetern in beliebiger Reihenfolge, "
        "Parameter 2 das Gewicht in Gramm, Parameter 3 das größte Gurtmaß in Zentimetern, Parameter 4 das größte Gewicht in Gramm. Das Gurtmaß ist die "
        "längste Seite plus das Doppelte der Summe der beiden anderen Seiten. Gib True zurück, wenn Gurtmaß und Gewicht ihre Grenzen nicht "
        "überschreiten, sonst False.",
        "Check whether a parcel is accepted. Parameter 1 is a tuple of three side lengths in centimetres in any order, "
        "parameter 2 the weight in grams, parameter 3 the maximum girth in centimetres, parameter 4 the maximum weight in grams. The girth is the "
        "longest side plus twice the sum of the other two sides. Return True if girth and weight do not exceed their limits, "
        "otherwise False.",
        [("side_lengths", "seiten_längen", "seiten_lengths", "s_l"),
         ("parcel_weight", "paket_gewicht", "paket_weight", "p_w"),
         ("girth_limit", "gurtmaß_grenze", "gurtmaß_limit", "g_max"),
         ("weight_limit", "gewichts_grenze", "gewichts_limit", "w_max")],
        "max(a) + 2 * (sum(a) - max(a)) <= c and b <= d",
        [(((100, 50, 50), 1000, 300, 1000), True), (((50, 100, 51), 1000, 300, 1000), False),
         (((50, 50, 100), 1001, 300, 1000), False), (((10, 10, 10), 1, 50, 5), True), (((10, 10, 10), 1, 49, 5), False)],
    ),
    "F07": (
        "Berechne das Porto in Cent nach Gewichtsstufen. Alle Werte sind ganzzahlig. Parameter 1 ist das Gewicht in Gramm, Parameter 2 die Obergrenze der ersten Stufe in Gramm, "
        "Parameter 3 ihr Preis, Parameter 4 die höhere Obergrenze der zweiten Stufe in Gramm, Parameter 5 ihr Preis, Parameter 6 der Zuschlag je "
        "angefangene 1000 Gramm über der zweiten Obergrenze. Preise und Zuschlag sind in Cent. Obergrenzen gehören zu ihrer Stufe. "
        "Über der zweiten Obergrenze gilt der Preis der zweiten Stufe plus Zuschläge.",
        "Compute the postage in cents by weight tier. All values are integers. Parameter 1 is the weight in grams, parameter 2 the upper limit of the first tier in grams, "
        "parameter 3 its price, parameter 4 the higher upper limit of the second tier in grams, parameter 5 its price, parameter 6 the surcharge per "
        "started 1000 grams above the second upper limit. Prices and surcharge are in cents. Upper limits belong to their tier. "
        "Above the second upper limit the price of the second tier plus surcharges applies.",
        [("letter_weight", "brief_gewicht", "brief_weight", "l_w"),
         ("first_limit", "erste_grenze", "erste_limit", "lim_1"),
         ("first_price", "erster_preis", "erster_price", "pr_1"),
         ("second_limit", "zweite_grenze", "zweite_limit", "lim_2"),
         ("second_price", "zweiter_preis", "zweiter_price", "pr_2"),
         ("excess_surcharge", "übergewicht_zuschlag", "übergewicht_surcharge", "e_s")],
        "c if a <= b else (e if a <= d else e + (a - d + 999) // 1000 * f)",
        [((500, 500, 300, 2000, 600, 150), 300), ((501, 500, 300, 2000, 600, 150), 600), ((2000, 500, 300, 2000, 600, 150), 600),
         ((2001, 500, 300, 2000, 600, 150), 750), ((3000, 500, 300, 2000, 600, 150), 750), ((3001, 500, 300, 2000, 600, 150), 900)],
    ),
    "F08": (
        "Berechne die Verpackungskosten einer Bestellung in Cent. Parameter 1 ist die Stückzahl, Parameter 2 die positive Stückzahl je Karton, "
        "Parameter 3 der Preis je Karton, Parameter 4 der Höchstbetrag für alle Kartons, Preise in Cent. Angebrochene Kartons zählen voll. "
        "Der Höchstbetrag wird nie überschritten. Bei einer Stückzahl kleiner oder gleich 0 gib 0 zurück.",
        "Compute the packaging cost of an order in cents. Parameter 1 is the number of items, parameter 2 the positive number of items per carton, "
        "parameter 3 the price per carton, parameter 4 the maximum amount for all cartons, prices in cents. Partly filled cartons count in full. "
        "The maximum amount is never exceeded. For a number of items less than or equal to 0, return 0.",
        [("item_count", "stück_zahl", "stück_count", "i_c"),
         ("carton_capacity", "karton_inhalt", "karton_capacity", "c_c"),
         ("carton_price", "karton_preis", "karton_price", "c_p"),
         ("cost_cap", "kosten_deckel", "kosten_cap", "c_max")],
        "min((a + b - 1) // b * c, d) if a > 0 else 0",
        [((12, 6, 100, 500), 200), ((13, 6, 100, 500), 300), ((31, 6, 100, 500), 500), ((0, 6, 100, 500), 0),
         ((-3, 6, 100, 500), 0), ((1, 6, 100, 50), 50)],
    ),
    # Zeit und Termine, einfach
    "F09": (
        "Berechne eine Dauer in Minuten. Parameter 1 ist der Beginn und Parameter 2 das Ende, jeweils in Minuten seit Mitternacht (0 bis 1439). "
        "Liegt das Ende vor dem Beginn, geht der Zeitraum über Mitternacht in den nächsten Tag. Sind beide gleich, ist die Dauer 0.",
        "Compute a duration in minutes. Parameter 1 is the start and parameter 2 the end, each in minutes since midnight (0 to 1439). "
        "If the end is before the start, the period crosses midnight into the next day. If both are equal, the duration is 0.",
        [("start_minute", "beginn_minute", "beginn_min", "t_0"),
         ("end_minute", "ende_minute", "ende_min", "t_1")],
        "b - a if b >= a else b - a + 1440",
        [((480, 540), 60), ((1380, 60), 120), ((600, 600), 0), ((1, 0), 1439), ((0, 1439), 1439)],
    ),
    "F10": (
        "Berechne die anrechenbare Verspätung in Minuten. Parameter 1 ist die Ankunft, Parameter 2 der vereinbarte Termin, beide in Minuten seit "
        "Mitternacht desselben Tages, Parameter 3 die Karenzzeit in Minuten. Ziehe die Karenzzeit von der Verspätung ab. "
        "Das Ergebnis ist nie kleiner als 0.",
        "Compute the countable delay in minutes. Parameter 1 is the arrival, parameter 2 the agreed appointment, both in minutes since "
        "midnight of the same day, parameter 3 the grace period in minutes. Subtract the grace period from the delay. "
        "The result is never less than 0.",
        [("arrival_time", "ankunfts_zeit", "ankunfts_time", "t_a"),
         ("appointment_time", "termin_zeit", "termin_time", "t_b"),
         ("grace_period", "karenz_dauer", "karenz_period", "g_p")],
        "max(0, a - b - c)",
        [((620, 600, 5), 15), ((605, 600, 5), 0), ((606, 600, 5), 1), ((580, 600, 5), 0), ((610, 600, 0), 10)],
    ),
    "F11": (
        "Prüfe, ob ein Geschäft geöffnet ist. Parameter 1 ist die aktuelle Zeit, Parameter 2 die Öffnung, Parameter 3 die spätere Schließung, alle in "
        "Minuten seit Mitternacht. Die Öffnungsminute zählt als geöffnet, die Schließungsminute als geschlossen. Gib True oder False zurück.",
        "Check whether a shop is open. Parameter 1 is the current time, parameter 2 the opening, parameter 3 the later closing, all in "
        "minutes since midnight. The opening minute counts as open, the closing minute as closed. Return True or False.",
        [("current_time", "aktuelle_zeit", "aktuelle_time", "t_c"),
         ("opening_time", "öffnungs_zeit", "öffnungs_time", "t_o"),
         ("closing_time", "schließ_zeit", "schließ_time", "t_e")],
        "b <= a < c",
        [((540, 540, 1080), True), ((1080, 540, 1080), False), ((539, 540, 1080), False), ((1079, 540, 1080), True)],
    ),
    "F12": (
        "Wandle eine Uhrzeit in Minuten seit Mitternacht um. Parameter 1 ist die Stunde, Parameter 2 die Minute, beide ganzzahlig. Liegt die Stunde nicht "
        "im Bereich 0 bis 23 oder die Minute nicht im Bereich 0 bis 59, gib -1 zurück.",
        "Convert a time of day to minutes since midnight. Parameter 1 is the hour, parameter 2 the minute, both integers. If the hour is not "
        "in the range 0 to 23 or the minute is not in the range 0 to 59, return -1.",
        [("clock_hour", "uhr_stunde", "uhr_hour", "c_h"),
         ("clock_minute", "uhr_minute", "uhr_min", "c_m")],
        "a * 60 + b if 0 <= a <= 23 and 0 <= b <= 59 else -1",
        [((0, 0), 0), ((23, 59), 1439), ((24, 0), -1), ((12, 60), -1), ((-1, 30), -1), ((8, -1), -1)],
    ),
    # Zeit und Termine, komplex
    "F13": (
        "Bestimme die Überlappung zweier Termine in Minuten. Die Parameter 1 und 2 sind Beginn und Ende des ersten Termins, die Parameter 3 und 4 Beginn "
        "und Ende des zweiten. Das Ende gehört jeweils nicht mehr zum Termin, und jeder Termin endet nach seinem Beginn. Parameter 5 ist die kleinste "
        "Überlappung, die zählt (mindestens 1). Ist die gemeinsame Dauer kleiner als dieser Wert, gib 0 zurück, sonst die gemeinsame Dauer.",
        "Determine the overlap of two appointments in minutes. Parameters 1 and 2 are start and end of the first appointment, parameters 3 and 4 start "
        "and end of the second. The end is not part of the appointment, and every appointment ends after its start. Parameter 5 is the smallest "
        "overlap that counts (at least 1). If the shared duration is less than this value, return 0, otherwise the shared duration.",
        [("first_start", "erster_beginn", "erster_start", "s_1"),
         ("first_end", "erstes_ende", "erstes_end", "e_1"),
         ("second_start", "zweiter_beginn", "zweiter_start", "s_2"),
         ("second_end", "zweites_ende", "zweites_end", "e_2"),
         ("minimum_overlap", "mindest_überlappung", "mindest_overlap", "o_min")],
        "min(b, d) - max(a, c) if min(b, d) - max(a, c) >= e else 0",
        [((0, 60, 30, 90, 1), 30), ((0, 60, 60, 90, 1), 0), ((0, 60, 30, 90, 30), 30), ((0, 60, 30, 90, 31), 0),
         ((0, 100, 20, 50, 5), 30), ((80, 90, 0, 10, 1), 0)],
    ),
    "F14": (
        "Berechne die bezahlte Arbeitszeit in Minuten. Parameter 1 ist der Beginn, Parameter 2 das spätere Ende, beide in Minuten seit Mitternacht. "
        "Dauert die Anwesenheit länger als Parameter 3, wird die Pause aus Parameter 4 abgezogen. Dauert sie länger als der größere Wert in "
        "Parameter 5, wird stattdessen nur die Pause aus Parameter 6 abgezogen. Genau an einer Grenze gilt die Regel für die kürzere Dauer. Alle Werte sind Minuten.",
        "Compute the paid working time in minutes. Parameter 1 is the start, parameter 2 the later end, both in minutes since midnight. "
        "If the presence lasts longer than parameter 3, the break from parameter 4 is deducted. If it lasts longer than the larger value in "
        "parameter 5, only the break from parameter 6 is deducted instead. Exactly at a limit the rule for the shorter duration applies. All values are minutes.",
        [("shift_start", "schicht_beginn", "schicht_start", "s_0"),
         ("shift_end", "schicht_ende", "schicht_end", "s_1"),
         ("short_limit", "kurze_grenze", "kurze_limit", "l_1"),
         ("short_break", "kurze_pause", "kurze_break", "b_1"),
         ("long_limit", "lange_grenze", "lange_limit", "l_2"),
         ("long_break", "lange_pause", "lange_break", "b_2")],
        "b - a - (f if b - a > e else (d if b - a > c else 0))",
        [((480, 840, 360, 30, 540, 45), 360), ((480, 841, 360, 30, 540, 45), 331), ((480, 1020, 360, 30, 540, 45), 510),
         ((480, 1021, 360, 30, 540, 45), 496), ((480, 600, 360, 30, 540, 45), 120)],
    ),
    "F15": (
        "Bestimme die nächste Mahnstufe. Parameter 1 ist der Fälligkeitstag, Parameter 2 der heutige Tag, beide als fortlaufende Tagesnummer. Parameter 3 ist "
        "die Kulanz in Tagen, Parameter 4 die Zahl bereits verschickter Erinnerungen, Parameter 5 die Höchstzahl der Erinnerungen. Sind höchstens so "
        "viele Tage seit der Fälligkeit vergangen wie die Kulanz erlaubt, gib 0 zurück. Sonst gib 1 zurück, wenn noch eine Erinnerung erlaubt ist, und 2, "
        "wenn die Höchstzahl erreicht oder überschritten ist.",
        "Determine the next dunning level. Parameter 1 is the due day, parameter 2 today, both as consecutive day numbers. Parameter 3 is "
        "the leniency in days, parameter 4 the number of reminders already sent, parameter 5 the maximum number of reminders. If at most as "
        "many days have passed since the due day as the leniency allows, return 0. Otherwise return 1 if another reminder is allowed, and 2 "
        "if the maximum number has been reached or exceeded.",
        [("due_day", "fälligkeits_tag", "fälligkeits_day", "d_d"),
         ("current_day", "heutiger_tag", "heutiger_day", "d_c"),
         ("leniency_days", "kulanz_tage", "kulanz_days", "l_d"),
         ("sent_reminders", "verschickte_erinnerungen", "verschickte_reminders", "r_s"),
         ("maximum_reminders", "höchstzahl_erinnerungen", "höchstzahl_reminders", "r_max")],
        "0 if b - a <= c else (1 if d < e else 2)",
        [((100, 107, 7, 0, 2), 0), ((100, 108, 7, 0, 2), 1), ((100, 108, 7, 1, 2), 1), ((100, 108, 7, 2, 2), 2),
         ((100, 90, 0, 5, 2), 0), ((100, 108, 7, 3, 2), 2)],
    ),
    "F16": (
        "Finde die nächste Abfahrt. Parameter 1 ist der früheste mögliche Zeitpunkt, Parameter 2 die erste Abfahrt, Parameter 3 der positive Takt, "
        "Parameter 4 die Grenze für die letzte Abfahrt, alle in Minuten seit Mitternacht beziehungsweise Minuten. Abfahrten liegen bei der ersten Abfahrt und danach in jedem "
        "Takt. Gib die früheste Abfahrt zurück, die nicht vor Parameter 1 liegt. Läge sie nach Parameter 4, gib None zurück.",
        "Find the next departure. Parameter 1 is the earliest possible time, parameter 2 the first departure, parameter 3 the positive interval, "
        "parameter 4 the limit for the last departure, all in minutes since midnight or minutes respectively. Departures are at the first departure and then at every "
        "interval. Return the earliest departure that is not before parameter 1. If it would be after parameter 4, return None.",
        [("earliest_time", "frühester_zeitpunkt", "frühester_time", "t_e"),
         ("first_departure", "erste_abfahrt", "erste_departure", "d_1"),
         ("departure_interval", "abfahrts_takt", "abfahrts_interval", "d_i"),
         ("last_departure", "letzte_abfahrt", "letzte_departure", "d_n")],
        "b + (max(a, b) - b + c - 1) // c * c if b + (max(a, b) - b + c - 1) // c * c <= d else None",
        [((300, 360, 20, 1200), 360), ((360, 360, 20, 1200), 360), ((361, 360, 20, 1200), 380), ((1200, 360, 20, 1200), 1200),
         ((1201, 360, 20, 1210), None), ((0, 360, 20, 359), None)],
    ),
    # Mengen und Einheiten, einfach
    "F17": (
        "Rechne eine Länge von Millimetern in ganze Zentimeter um und runde dabei auf. Parameter 1 ist die Länge in ganzen Millimetern. "
        "Ist sie kleiner oder gleich 0, gib 0 zurück.",
        "Convert a length from millimetres to whole centimetres, rounding up. Parameter 1 is the length in whole millimetres. "
        "If it is less than or equal to 0, return 0.",
        [("millimetre_length", "millimeter_länge", "millimeter_length", "mm_l")],
        "(a + 9) // 10 if a > 0 else 0",
        [((10,), 1), ((11,), 2), ((1,), 1), ((0,), 0), ((-25,), 0), ((250,), 25)],
    ),
    "F18": (
        "Gib eine Temperatur in der gewünschten Einheit aus. Parameter 1 ist die Temperatur in Grad Celsius, Parameter 2 ein Wahrheitswert. Ist er True, "
        "rechne in Grad Fahrenheit um (mal 9, geteilt durch 5, plus 32), sonst gib den Wert unverändert zurück.",
        "Output a temperature in the desired unit. Parameter 1 is the temperature in degrees Celsius, parameter 2 a Boolean. If it is True, "
        "convert to degrees Fahrenheit (times 9, divided by 5, plus 32), otherwise return the value unchanged.",
        [("celsius_temperature", "celsius_temperatur", "celsius_temp", "t_c"),
         ("use_fahrenheit", "nutze_fahrenheit", "nutze_f_unit", "u_f")],
        "a * 9 / 5 + 32 if b else a",
        [((100, True), 212), ((0, True), 32), ((-40, True), -40), ((100, False), 100), ((-5, False), -5)],
    ),
    "F19": (
        "Vergleiche zwei Längen in verschiedenen Einheiten. Parameter 1 ist eine Länge in Millimetern, Parameter 2 eine Länge in Zentimetern. "
        "Gib die größere Länge in Millimetern zurück.",
        "Compare two lengths in different units. Parameter 1 is a length in millimetres, parameter 2 a length in centimetres. "
        "Return the larger length in millimetres.",
        [("millimetre_value", "millimeter_wert", "millimeter_value", "v_mm"),
         ("centimetre_value", "zentimeter_wert", "zentimeter_value", "v_cm")],
        "max(a, b * 10)",
        [((95, 10), 100), ((101, 10), 101), ((100, 10), 100), ((0, 0), 0), ((50, 4), 50)],
    ),
    "F20": (
        "Rechne eine Menge in die Grundeinheit um. Parameter 1 ist die Menge, Parameter 2 ein Wörterbuch von Einheit zu Umrechnungsfaktor, Parameter 3 "
        "die Einheit der Menge. Gib Menge mal Faktor zurück. Fehlt die Einheit im Wörterbuch, gib None zurück.",
        "Convert a quantity to the base unit. Parameter 1 is the quantity, parameter 2 a dictionary from unit to conversion factor, parameter 3 "
        "the unit of the quantity. Return quantity times factor. If the unit is missing from the dictionary, return None.",
        [("source_quantity", "ausgangs_menge", "ausgangs_quantity", "s_q"),
         ("unit_factors", "einheiten_faktoren", "einheiten_factors", "u_f"),
         ("source_unit", "ausgangs_einheit", "ausgangs_unit", "s_u")],
        "a * b[c] if c in b else None",
        [((3, {"kg": 1000, "g": 1}, "kg"), 3000), ((7, {"kg": 1000, "g": 1}, "g"), 7), ((3, {"kg": 1000}, "t"), None),
         ((0, {"kg": 1000}, "kg"), 0), ((5, {}, "g"), None)],
    ),
    # Mengen und Einheiten, komplex
    "F21": (
        "Addiere zwei Messwerte mit eigenen Einheiten. Parameter 1 und 2 sind Wert und Einheit der ersten Messung, Parameter 3 und 4 Wert und Einheit der "
        "zweiten. Parameter 5 ist ein Wörterbuch von Einheit zu Faktor für die Grundeinheit. Gib die Summe in der Grundeinheit zurück. "
        "Fehlt mindestens eine der beiden Einheiten im Wörterbuch, gib None zurück.",
        "Add two measurements with their own units. Parameters 1 and 2 are value and unit of the first measurement, parameters 3 and 4 value and unit of "
        "the second. Parameter 5 is a dictionary from unit to factor for the base unit. Return the sum in the base unit. "
        "If at least one of the two units is missing from the dictionary, return None.",
        [("first_value", "erster_wert", "erster_value", "v_1"),
         ("first_unit", "erste_einheit", "erste_unit", "u_1"),
         ("second_value", "zweiter_wert", "zweiter_value", "v_2"),
         ("second_unit", "zweite_einheit", "zweite_unit", "u_2"),
         ("base_factors", "grund_faktoren", "grund_factors", "b_f")],
        "a * e[b] + c * e[d] if b in e and d in e else None",
        [((2, "m", 5, "cm", {"m": 1000, "cm": 10, "mm": 1}), 2050), ((3, "mm", 4, "mm", {"mm": 1}), 7),
         ((1, "m", 1, "km", {"m": 1000}), None), ((1, "km", 1, "m", {"m": 1000}), None), ((0, "m", -2, "cm", {"m": 1000, "cm": 10}), -20)],
    ),
    "F22": (
        "Berechne einen gestutzten Mittelwert. Parameter 1 ist eine Liste von Zahlen. Hat sie mindestens drei Werte, lass einmal den kleinsten und einmal "
        "den größten Wert weg und gib den Mittelwert der übrigen zurück. Hat sie einen oder zwei Werte, gib deren einfachen Mittelwert zurück. "
        "Ist sie leer, gib None zurück. Runde nicht.",
        "Compute a trimmed mean. Parameter 1 is a list of numbers. If it has at least three values, drop the smallest value once and the "
        "largest value once and return the mean of the rest. If it has one or two values, return their plain mean. "
        "If it is empty, return None. Do not round.",
        [("measured_values", "mess_werte", "mess_values", "m_v")],
        "(sum(a) - min(a) - max(a)) / (len(a) - 2) if len(a) >= 3 else (sum(a) / len(a) if len(a) > 0 else None)",
        [(([1, 100, 4, 6],), 5), (([9, 2, 4],), 4), (([2, 4],), 3), (([7],), 7), (([],), None), (([5, 5, 5, 8],), 5)],
    ),
    "F23": (
        "Bewerte ein Prüfmaß. Parameter 1 ist das Sollmaß in ganzen Millimetern, Parameter 2 das gemessene Maß in Mikrometern, Parameter 3 die erlaubte "
        "Abweichung nach unten, Parameter 4 die erlaubte Abweichung nach oben, beide als nicht negative Mikrometer. Ein Millimeter hat 1000 Mikrometer. "
        "Gib -1 zurück, wenn das Maß zu klein ist, 1, wenn es zu groß ist, und 0 innerhalb der Toleranz einschließlich beider Grenzen.",
        "Assess an inspection dimension. Parameter 1 is the nominal size in whole millimetres, parameter 2 the measured size in micrometres, parameter 3 the "
        "permitted deviation downwards, parameter 4 the permitted deviation upwards, both as non-negative micrometres. One millimetre has 1000 micrometres. "
        "Return -1 if the size is too small, 1 if it is too large, and 0 within the tolerance including both limits.",
        [("nominal_size", "soll_maß", "soll_size", "n_s"),
         ("measured_size", "gemessenes_maß", "gemessenes_size", "m_s"),
         ("lower_deviation", "untere_abweichung", "untere_deviation", "d_lo"),
         ("upper_deviation", "obere_abweichung", "obere_deviation", "d_hi")],
        "-1 if b < a * 1000 - c else (1 if b > a * 1000 + d else 0)",
        [((10, 9980, 20, 50), 0), ((10, 9979, 20, 50), -1), ((10, 10050, 20, 50), 0), ((10, 10051, 20, 50), 1), ((10, 10000, 0, 0), 0)],
    ),
    "F24": (
        "Berechne eine Stromrechnung in Cent. Alle Werte sind ganzzahlig. Parameter 1 ist der Verbrauch in Wattstunden, Parameter 2 die Freimenge in Kilowattstunden, Parameter 3 der Preis "
        "je Kilowattstunde in Cent, Parameter 4 der Mindestbetrag in Cent. Ziehe die Freimenge ab, aber nicht unter 0. Jede angefangene Kilowattstunde "
        "des Rests zählt voll. Eine Kilowattstunde hat 1000 Wattstunden. Gib mindestens den Mindestbetrag zurück.",
        "Compute an electricity bill in cents. All values are integers. Parameter 1 is the consumption in watt-hours, parameter 2 the free allowance in kilowatt-hours, parameter 3 the "
        "price per kilowatt-hour in cents, parameter 4 the minimum amount in cents. Subtract the free allowance, but not below 0. Every started "
        "kilowatt-hour of the rest counts in full. One kilowatt-hour has 1000 watt-hours. Return at least the minimum amount.",
        [("used_energy", "verbrauchte_energie", "verbrauchte_energy", "e_u"),
         ("free_allowance", "frei_menge", "frei_allowance", "f_a"),
         ("energy_price", "energie_preis", "energie_price", "e_p"),
         ("minimum_amount", "mindest_betrag", "mindest_amount", "a_min")],
        "max(d, (max(0, a - b * 1000) + 999) // 1000 * c)",
        [((12000, 10, 30, 50), 60), ((12001, 10, 30, 50), 90), ((10001, 10, 30, 50), 50), ((9000, 10, 30, 50), 50), ((11000, 10, 30, 0), 30),
         ((10000, 10, 30, 0), 0)],
    ),
    # Text und Unicode, einfach
    "F25": (
        "Zähle, wie oft ein Suchtext ohne Überlappung in einem Text vorkommt. Parameter 1 ist der Text, Parameter 2 der Suchtext. Vergleiche nach "
        "Unicode-Casefolding, also ohne Unterschied zwischen Groß- und Kleinschreibung. Ist der Suchtext leer, gib 0 zurück.",
        "Count how often a search text occurs in a text without overlap. Parameter 1 is the text, parameter 2 the search text. Compare after "
        "Unicode case folding, that is without distinguishing upper and lower case. If the search text is empty, return 0.",
        [("full_text", "gesamt_text", "gesamt_txt", "f_t"),
         ("search_text", "such_text", "such_txt", "s_t")],
        "a.casefold().count(b.casefold()) if len(b) > 0 else 0",
        [(("Straße und STRASSE", "strasse"), 2), (("aaaa", "AA"), 2), (("Hallo", ""), 0), (("Hallo", "x"), 0), (("", "a"), 0), (("Banane", "a"), 2)],
    ),
    "F26": (
        "Kürze einen Text auf eine Höchstlänge. Parameter 1 ist der Text, Parameter 2 die nicht negative Höchstzahl der Zeichen. Ist der Text länger, gib nur seine "
        "ersten Zeichen bis zur Höchstzahl und danach ein Sternchen (*) zurück, sonst den Text unverändert. Das Sternchen zählt nicht zur Höchstzahl.",
        "Shorten a text to a maximum length. Parameter 1 is the text, parameter 2 the non-negative maximum number of characters. If the text is longer, return only its "
        "first characters up to the maximum followed by an asterisk (*), otherwise the unchanged text. The asterisk does not count towards the maximum.",
        [("source_text", "ausgangs_text", "ausgangs_txt", "s_t"),
         ("character_limit", "zeichen_grenze", "zeichen_limit", "c_max")],
        "a[:b] + '*' if len(a) > b else a",
        [(("Größe", 5), "Größe"), (("Größen", 5), "Größe*"), (("abc", 0), "*"), (("", 0), ""), (("ab", 9), "ab")],
    ),
    "F27": (
        "Bereinige eine Eingabe. Parameter 1 ist der eingegebene Text, Parameter 2 ein Ersatztext. Entferne Leerraum am Anfang und Ende der Eingabe. "
        "Bleibt nichts übrig, gib den Ersatztext unverändert zurück, sonst den bereinigten Text.",
        "Clean up an input. Parameter 1 is the entered text, parameter 2 a fallback text. Remove whitespace at the start and end of the input. "
        "If nothing is left, return the fallback text unchanged, otherwise the cleaned text.",
        [("entered_text", "eingabe_text", "eingabe_txt", "e_t"),
         ("fallback_text", "ersatz_text", "ersatz_txt", "f_t")],
        "a.strip() if len(a.strip()) > 0 else b",
        [(("  Köln ", "?"), "Köln"), (("   ", "unbekannt"), "unbekannt"), (("", " x "), " x "), (("a b", "?"), "a b"), (("\t\n", "-"), "-"), ((" x ", "?"), "x")],
    ),
    "F28": (
        "Prüfe eine Dateiendung. Parameter 1 ist der Dateiname, Parameter 2 die nicht leere Endung einschließlich Punkt. Gib True zurück, wenn der Dateiname nach "
        "Unicode-Casefolding mit der ebenso umgewandelten Endung endet, sonst False.",
        "Check a file extension. Parameter 1 is the file name, parameter 2 the non-empty extension including the dot. Return True if the file name, after "
        "Unicode case folding, ends with the extension converted in the same way, otherwise False.",
        [("file_name", "datei_name", "datei_nm", "f_n"),
         ("file_extension", "datei_endung", "datei_extension", "f_e")],
        "a.casefold().endswith(b.casefold())",
        [(("Bericht.PDF", ".pdf"), True), (("bericht.pdf.txt", ".pdf"), False), (("bericht.pdf", ".PDF"), True), (("pdf", ".pdf"), False)],
    ),
    # Text und Unicode, komplex
    "F29": (
        "Suche einen Eintrag über einen normalisierten Schlüssel. Parameter 1 ist der Suchtext, Parameter 2 ein Wörterbuch von Schlüssel zu Liste von Kennnummern. Bilde den "
        "Schlüssel so: Leerraum an den Rändern entfernen, Unicode-Casefolding anwenden, danach jeden Bindestrich durch ein Leerzeichen ersetzen. Fehlt der Schlüssel "
        "oder ist seine Liste leer, gib None zurück. Bei genau einer Kennnummer gib diese zurück, bei mehreren -1.",
        "Look up an entry by a normalised key. Parameter 1 is the search text, parameter 2 a dictionary from key to list of identification numbers. Build the "
        "key as follows: remove whitespace at the edges, apply Unicode case folding, then replace every hyphen with a space. If the key is missing "
        "or its list is empty, return None. For exactly one identification number return it, for several return -1.",
        [("query_text", "anfrage_text", "anfrage_txt", "q_t"),
         ("key_index", "schlüssel_verzeichnis", "schlüssel_index", "k_i")],
        "None if len(b.get(a.strip().casefold().replace('-', ' '), [])) == 0 else "
        "(b[a.strip().casefold().replace('-', ' ')][0] if len(b[a.strip().casefold().replace('-', ' ')]) == 1 else -1)",
        [((" Bad-Straße ", {"bad strasse": [7]}), 7), (("Neu-Ulm", {"neu ulm": [3, 9]}), -1), (("Ulm", {"neu ulm": [3]}), None),
         (("ULM", {"ulm": []}), None), (("ulm", {"ulm": [0]}), 0)],
    ),
    "F30": (
        "Verdecke eine Kennung bis auf ihre letzten Zeichen. Parameter 1 ist die Kennung, Parameter 2 die nicht negative Zahl sichtbarer Zeichen am Ende, Parameter 3 "
        "genau ein Ersatzzeichen. Ist die Kennung höchstens so lang wie die Zahl sichtbarer Zeichen, verdecke sie vollständig. Sonst ersetze alle Zeichen "
        "vor dem sichtbaren Ende. Die Länge bleibt immer gleich.",
        "Mask an identifier except for its last characters. Parameter 1 is the identifier, parameter 2 the non-negative number of visible characters at the end, parameter 3 "
        "exactly one replacement character. If the identifier is at most as long as the number of visible characters, mask it completely. Otherwise replace all "
        "characters before the visible end. The length always stays the same.",
        [("account_identifier", "konto_kennung", "konto_identifier", "a_i"),
         ("visible_count", "sichtbare_anzahl", "sichtbare_count", "v_c"),
         ("mask_character", "masken_zeichen", "masken_character", "m_c")],
        "c * len(a) if len(a) <= b else c * (len(a) - b) + a[len(a) - b:]",
        [(("DE123456", 4, "*"), "****3456"), (("1234", 4, "*"), "****"), (("12345", 4, "#"), "#2345"), (("abc", 0, "*"), "***"), (("", 3, "*"), "")],
    ),
    "F31": (
        "Zerlege eine Einstellungszeile. Parameter 1 ist die Zeile, Parameter 2 das nicht leere Trennzeichen, Parameter 3 der nicht leere Anfang einer Kommentarzeile. Ist "
        "die Zeile nach Entfernen des Leerraums an den Rändern leer oder beginnt sie dann mit dem Kommentaranfang, gib None zurück. Gib ebenfalls None zurück, "
        "wenn das Trennzeichen nicht genau einmal vorkommt. Sonst gib ein Tupel aus Name und Wert zurück, beide ohne Leerraum an den Rändern.",
        "Parse a settings line. Parameter 1 is the line, parameter 2 the non-empty separator, parameter 3 the non-empty start of a comment line. If "
        "the line is empty after removing whitespace at the edges or then starts with the comment start, return None. Also return None "
        "if the separator does not occur exactly once. Otherwise return a tuple of name and value, both without whitespace at the edges.",
        [("settings_line", "einstellungs_zeile", "einstellungs_line", "s_l"),
         ("field_separator", "feld_trenner", "feld_separator", "f_s"),
         ("comment_start", "kommentar_anfang", "kommentar_start", "c_s")],
        "None if len(a.strip()) == 0 or a.strip().startswith(c) or a.count(b) != 1 else (a.split(b)[0].strip(), a.split(b)[1].strip())",
        [((" farbe = grün ", "=", "#"), ("farbe", "grün")), (("  # a=b", "=", "#"), None), (("a=b=c", "=", "#"), None), (("abc", "=", "#"), None),
         (("   ", "=", "#"), None), (("a=", "=", "#"), ("a", "")), (("=", "=", "#"), ("", ""))],
    ),
    "F32": (
        "Bewerte, wie gut zwei Namen übereinstimmen. Die Parameter 1 und 2 sind die Namen. Besteht mindestens einer nur aus Leerraum oder ist er leer, gib 0 zurück. "
        "Sind beide zeichengenau gleich, gib 2 zurück. Sind sie nach Entfernen des Leerraums an den Rändern und Unicode-Casefolding gleich, gib 1 zurück. Sonst gib 0 zurück.",
        "Rate how well two names match. Parameters 1 and 2 are the names. If at least one consists only of whitespace or is empty, return 0. "
        "If both are identical character by character, return 2. If they are equal after removing whitespace at the edges and Unicode case folding, return 1. Otherwise return 0.",
        [("left_name", "linker_name", "linker_nm", "n_l"),
         ("right_name", "rechter_name", "rechter_nm", "n_r")],
        "0 if len(a.strip()) == 0 or len(b.strip()) == 0 else (2 if a == b else (1 if a.strip().casefold() == b.strip().casefold() else 0))",
        [(("Groß", "Groß"), 2), (("Groß", " GROSS "), 1), (("Groß", "Grob"), 0), (("", ""), 0), ((" ", " "), 0), (("Öl", "öl"), 1), (("a", "A"), 1), (("Anna", " "), 0)],
    ),
    # Bestände, einfach
    "F33": (
        "Bestimme die Fehlmenge. Parameter 1 ist die benötigte Menge, Parameter 2 der vorhandene Bestand. Gib zurück, wie viele Stück fehlen. "
        "Reicht der Bestand, gib 0 zurück.",
        "Determine the shortage. Parameter 1 is the required quantity, parameter 2 the available stock. Return how many items are missing. "
        "If the stock is sufficient, return 0.",
        [("required_quantity", "benötigte_menge", "benötigte_quantity", "q_r"),
         ("available_stock", "vorhandener_bestand", "vorhandener_stock", "s_a")],
        "max(0, a - b)",
        [((10, 7), 3), ((7, 7), 0), ((5, 9), 0), ((4, 0), 4), ((0, 0), 0)],
    ),
    "F34": (
        "Bestimme eine Nachbestellung. Parameter 1 ist der Bestand, Parameter 2 der Meldebestand, Parameter 3 der höhere Zielbestand. Ist der Bestand "
        "kleiner oder gleich dem Meldebestand, gib die Menge bis zum Zielbestand zurück, sonst 0.",
        "Determine a reorder. Parameter 1 is the stock, parameter 2 the reorder level, parameter 3 the higher target stock. If the stock is "
        "less than or equal to the reorder level, return the quantity up to the target stock, otherwise 0.",
        [("current_stock", "lager_bestand", "lager_stock", "s_c"),
         ("reorder_level", "melde_bestand", "melde_level", "r_l"),
         ("target_stock", "ziel_bestand", "ziel_stock", "s_t")],
        "c - a if a <= b else 0",
        [((5, 5, 20), 15), ((6, 5, 20), 0), ((0, 5, 20), 20), ((4, 5, 20), 16)],
    ),
    "F35": (
        "Berechne den Einkaufspreis in Cent. Parameter 1 ist die Stückzahl, Parameter 2 der Stückpreis in Cent, Parameter 3 die Stückzahl, ab der Rabatt gilt, "
        "Parameter 4 der Rabatt je Stück in Cent. Ab der genannten Stückzahl gilt der Rabatt für alle Stücke, darunter für keines.",
        "Compute the purchase price in cents. Parameter 1 is the number of items, parameter 2 the unit price in cents, parameter 3 the number of items from which a discount applies, "
        "parameter 4 the discount per item in cents. From the stated number of items the discount applies to all items, below it to none.",
        [("purchase_count", "einkaufs_menge", "einkaufs_count", "p_c"),
         ("unit_price", "stück_preis", "stück_price", "u_p"),
         ("discount_threshold", "rabatt_schwelle", "rabatt_threshold", "d_t"),
         ("unit_discount", "stück_rabatt", "stück_discount", "u_d")],
        "a * (b - d) if a >= c else a * b",
        [((10, 50, 10, 5), 450), ((9, 50, 10, 5), 450), ((11, 50, 10, 5), 495), ((0, 50, 10, 5), 0), ((1, 50, 10, 5), 50)],
    ),
    "F36": (
        "Prüfe, ob eine Lieferung in ein Regal passt. Parameter 1 ist die Zahl belegter Plätze, Parameter 2 die Zahl neu ankommender Stücke, Parameter 3 die "
        "Gesamtzahl der Plätze. Jedes Stück braucht einen Platz. Gib True zurück, wenn alle ankommenden Stücke Platz finden, sonst False.",
        "Check whether a delivery fits into a rack. Parameter 1 is the number of occupied slots, parameter 2 the number of newly arriving items, parameter 3 the "
        "total number of slots. Each item needs one slot. Return True if all arriving items find a slot, otherwise False.",
        [("occupied_slots", "belegte_plätze", "belegte_slots", "o_s"),
         ("incoming_items", "ankommende_stücke", "ankommende_items", "i_i"),
         ("total_slots", "gesamte_plätze", "gesamte_slots", "t_s")],
        "a + b <= c",
        [((8, 2, 10), True), ((8, 3, 10), False), ((10, 0, 10), True), ((0, 11, 10), False)],
    ),
    # Bestände, komplex
    "F37": (
        "Teile einen Bestand nach Vorrang auf zwei Reservierungen auf. Parameter 1 ist der Bestand, Parameter 2 die Menge der vorrangigen, Parameter 3 die Menge der "
        "nachrangigen Reservierung. Bediene zuerst die vorrangige so weit wie möglich, dann die nachrangige aus dem Rest. Teilmengen sind erlaubt. Gib ein Tupel aus "
        "den beiden zugeteilten Mengen in dieser Reihenfolge zurück. Alle Werte sind nicht negativ.",
        "Allocate a stock to two reservations by priority. Parameter 1 is the stock, parameter 2 the quantity of the higher-priority, parameter 3 the quantity of the "
        "lower-priority reservation. Serve the higher-priority one first as far as possible, then the lower-priority one from the rest. Partial quantities are allowed. Return a "
        "tuple of the two allocated quantities in this order. All values are non-negative.",
        [("shared_stock", "gemeinsamer_bestand", "gemeinsamer_stock", "s_s"),
         ("urgent_request", "dringende_anforderung", "dringende_request", "r_u"),
         ("normal_request", "normale_anforderung", "normale_request", "r_n")],
        "(min(a, b), min(a - min(a, b), c))",
        [((10, 6, 6), (6, 4)), ((5, 6, 6), (5, 0)), ((20, 6, 6), (6, 6)), ((6, 6, 1), (6, 0)), ((0, 3, 3), (0, 0)), ((4, 0, 3), (0, 3))],
    ),
    "F38": (
        "Bestimme die lieferbare Menge. Parameter 1 ist der Bestand, Parameter 2 die bestellte Menge, Parameter 3 ein Wahrheitswert für erlaubte Teillieferung, "
        "Parameter 4 die positive Packungsgröße. Reicht der Bestand, liefere die bestellte Menge. Reicht er nicht, liefere bei erlaubter Teillieferung so viele "
        "volle Packungen wie im Bestand vorhanden sind und gib deren Stückzahl zurück, sonst 0. Die bestellte Menge ist ein Vielfaches der Packungsgröße.",
        "Determine the deliverable quantity. Parameter 1 is the stock, parameter 2 the ordered quantity, parameter 3 a Boolean for permitted partial delivery, "
        "parameter 4 the positive pack size. If the stock is sufficient, deliver the ordered quantity. If not, with permitted partial delivery deliver as many "
        "full packs as are available in stock and return their number of items, otherwise 0. The ordered quantity is a multiple of the pack size.",
        [("warehouse_stock", "lager_menge", "lager_stock", "w_s"),
         ("ordered_quantity", "bestellte_menge", "bestellte_quantity", "q_o"),
         ("partial_allowed", "teillieferung_erlaubt", "teillieferung_allowed", "p_a"),
         ("pack_size", "packungs_größe", "packungs_size", "p_s")],
        "b if a >= b else (a // d * d if c else 0)",
        [((20, 20, False, 5), 20), ((19, 20, True, 5), 15), ((19, 20, False, 5), 0), ((4, 20, True, 5), 0), ((30, 20, True, 5), 20), ((15, 20, True, 5), 15)],
    ),
    "F39": (
        "Berechne den Wert einer Entnahme in Cent. Es gibt eine ältere und eine neuere Charge. Parameter 1 und 2 sind Menge und Stückpreis der älteren, Parameter 3 "
        "und 4 Menge und Stückpreis der neueren Charge, Parameter 5 ist die entnommene Menge. Die ältere Charge wird zuerst verbraucht. Reichen beide "
        "Chargen zusammen nicht aus, gib None zurück. Alle Werte sind nicht negativ, Preise in Cent.",
        "Compute the value of a withdrawal in cents. There is an older and a newer batch. Parameters 1 and 2 are quantity and unit price of the older, parameters 3 "
        "and 4 quantity and unit price of the newer batch, parameter 5 is the withdrawn quantity. The older batch is used up first. If both "
        "batches together are not sufficient, return None. All values are non-negative, prices in cents.",
        [("older_quantity", "ältere_menge", "ältere_quantity", "q_1"),
         ("older_price", "älterer_preis", "älterer_price", "p_1"),
         ("newer_quantity", "neuere_menge", "neuere_quantity", "q_2"),
         ("newer_price", "neuerer_preis", "neuerer_price", "p_2"),
         ("withdrawn_quantity", "entnommene_menge", "entnommene_quantity", "q_w")],
        "None if e > a + c else min(e, a) * b + (e - min(e, a)) * d",
        [((5, 10, 5, 20, 5), 50), ((5, 10, 5, 20, 6), 70), ((5, 10, 5, 20, 10), 150), ((5, 10, 5, 20, 11), None), ((5, 10, 5, 20, 0), 0), ((0, 10, 5, 20, 2), 40)],
    ),
    "F40": (
        "Berechne eine Nachbestellung in vollen Packungen. Der verfügbare Bestand ist Lagerbestand (Parameter 1) plus unterwegs befindliche Ware (Parameter 2) minus "
        "reservierte Ware (Parameter 3). Erreicht er mindestens den Mindestbestand (Parameter 4), gib 0 zurück. Sonst bestimme die Menge bis zum Zielbestand "
        "(Parameter 5, nicht kleiner als der Mindestbestand) und runde sie auf ein Vielfaches der positiven Packungsgröße (Parameter 6) auf.",
        "Compute a reorder in full packs. The available stock is warehouse stock (parameter 1) plus goods in transit (parameter 2) minus "
        "reserved goods (parameter 3). If it is at least the minimum stock (parameter 4), return 0. Otherwise determine the quantity up to the target stock "
        "(parameter 5, not less than the minimum stock) and round it up to a multiple of the positive pack size (parameter 6).",
        [("stored_goods", "gelagerte_ware", "gelagerte_goods", "g_s"),
         ("transit_goods", "unterwegs_ware", "unterwegs_goods", "g_t"),
         ("reserved_goods", "reservierte_ware", "reservierte_goods", "g_r"),
         ("minimum_goods", "mindest_ware", "mindest_goods", "g_min"),
         ("target_goods", "ziel_ware", "ziel_goods", "g_z"),
         ("package_units", "packungs_stückzahl", "packungs_units", "p_u")],
        "0 if a + b - c >= d else (e - (a + b - c) + f - 1) // f * f",
        [((10, 5, 5, 10, 30, 6), 0), ((10, 5, 6, 10, 30, 6), 24), ((10, 0, 4, 10, 30, 6), 24), ((10, 0, 5, 10, 30, 6), 30), ((0, 0, 3, 1, 1, 5), 5)],
    ),
    # Datenstrukturen, einfach
    "F41": (
        "Prüfe, ob ein Wert in einer Liste mehrfach vorkommt. Parameter 1 ist die Liste, Parameter 2 der Wert. Gib True zurück, wenn er mindestens zweimal vorkommt, "
        "sonst False.",
        "Check whether a value occurs more than once in a list. Parameter 1 is the list, parameter 2 the value. Return True if it occurs at least twice, "
        "otherwise False.",
        [("entry_list", "eintrags_liste", "eintrags_list", "e_l"),
         ("checked_value", "geprüfter_wert", "geprüfter_value", "c_v")],
        "a.count(b) >= 2",
        [(([1, 2, 1], 1), True), (([1, 2, 1], 2), False), (([], 1), False), (([3, 3, 3], 3), True), (([1, 2], 3), False)],
    ),
    "F42": (
        "Lies einen Wert aus einem Wörterbuch. Parameter 1 ist das Wörterbuch, Parameter 2 der Schlüssel, Parameter 3 der Vorgabewert. Ist der Schlüssel "
        "vorhanden, gib seinen Wert zurück, auch wenn dieser None, 0 oder leer ist. Fehlt der Schlüssel, gib den Vorgabewert zurück.",
        "Read a value from a dictionary. Parameter 1 is the dictionary, parameter 2 the key, parameter 3 the default value. If the key is "
        "present, return its value, even if it is None, 0 or empty. If the key is missing, return the default value.",
        [("lookup_table", "nachschlage_tabelle", "nachschlage_table", "l_t"),
         ("lookup_key", "nachschlage_schlüssel", "nachschlage_key", "l_k"),
         ("default_value", "vorgabe_wert", "vorgabe_value", "d_v")],
        "a[b] if b in a else c",
        [(({"x": 1}, "x", 9), 1), (({"x": 0}, "x", 9), 0), (({"x": None}, "x", 9), None), (({"x": 1}, "y", 9), 9), (({}, "x", None), None)],
    ),
    "F43": (
        "Gib den letzten Eintrag einer Liste zurück. Parameter 1 ist die Liste. Ist sie leer, gib None zurück. Die Liste bleibt unverändert.",
        "Return the last entry of a list. Parameter 1 is the list. If it is empty, return None. The list stays unchanged.",
        [("event_list", "ereignis_liste", "ereignis_list", "e_l")],
        "a[len(a) - 1] if len(a) > 0 else None",
        [(([1, 2, 3],), 3), (([7],), 7), (([],), None), ((["a", ""],), "")],
    ),
    "F44": (
        "Gib eine Seite aus einer Liste zurück. Parameter 1 ist die Liste, Parameter 2 die Seitennummer ab 0, Parameter 3 die positive Zahl der Einträge je Seite. "
        "Die letzte Seite darf kürzer sein. Für eine negative Seitennummer oder eine Seite hinter dem Ende gib eine leere Liste zurück.",
        "Return one page of a list. Parameter 1 is the list, parameter 2 the page number starting at 0, parameter 3 the positive number of entries per page. "
        "The last page may be shorter. For a negative page number or a page beyond the end, return an empty list.",
        [("all_entries", "alle_einträge", "alle_entries", "a_e"),
         ("page_number", "seiten_nummer", "seiten_number", "p_n"),
         ("page_size", "seiten_größe", "seiten_size", "p_s")],
        "a[b * c:(b + 1) * c] if b >= 0 else []",
        [(([1, 2, 3, 4, 5], 0, 2), [1, 2]), (([1, 2, 3, 4, 5], 2, 2), [5]), (([1, 2, 3, 4, 5], 3, 2), []), (([1, 2, 3, 4, 5], -1, 2), []),
         (([1, 2, 3, 4], 1, 2), [3, 4])],
    ),
    # Datenstrukturen, komplex
    "F45": (
        "Prüfe den Platz eines Knotens in einer Hierarchie. Parameter 1 ist die Kennung des Knotens, Parameter 2 ein Wörterbuch von Knoten zu Elternknoten, in dem Wurzeln "
        "den Wert None haben. Der Knoten ist immer enthalten. Gib 0 zurück, wenn er eine Wurzel ist, und 2, wenn sein Elternknoten im Wörterbuch fehlt. Gib 3 zurück, wenn "
        "er sein eigener Elternknoten ist oder der Elternknoten seines Elternknotens. Sonst gib 1 zurück. Längere Kreise werden nicht geprüft.",
        "Check the place of a node in a hierarchy. Parameter 1 is the identifier of the node, parameter 2 a dictionary from node to parent node in which roots "
        "have the value None. The node is always contained. Return 0 if it is a root, and 2 if its parent node is missing from the dictionary. Return 3 if "
        "it is its own parent node or the parent node of its parent node. Otherwise return 1. Longer cycles are not checked.",
        [("node_name", "knoten_name", "knoten_nm", "n_n"),
         ("parent_table", "eltern_tabelle", "eltern_table", "p_t")],
        "0 if b[a] is None else (2 if b[a] not in b else (3 if b[a] == a or b[b[a]] == a else 1))",
        [(("a", {"a": None}), 0), (("b", {"a": None, "b": "a"}), 1), (("b", {"b": "x"}), 2), (("a", {"a": "a"}), 3), (("a", {"a": "b", "b": "a"}), 3),
         (("c", {"a": "b", "b": "a", "c": "a"}), 1)],
    ),
    "F46": (
        "Führe zwei Listen von Zahlen zusammen und behalte die größten Werte. Die Parameter 1 und 2 sind die Listen in beliebiger Reihenfolge, Parameter 3 ist die nicht negative "
        "Höchstzahl der Ergebnisse. Gib die größten Werte beider Listen aufsteigend sortiert zurück. Mehrfache Werte bleiben erhalten. Gibt es "
        "weniger Werte als die Höchstzahl, gib alle zurück.",
        "Merge two lists of numbers and keep the largest values. Parameters 1 and 2 are the lists in any order, parameter 3 is the non-negative "
        "maximum number of results. Return the largest values of both lists sorted in ascending order. Duplicate values are kept. If there are "
        "fewer values than the maximum number, return all of them.",
        [("left_numbers", "linke_zahlen", "linke_numbers", "n_l"),
         ("right_numbers", "rechte_zahlen", "rechte_numbers", "n_r"),
         ("result_limit", "ergebnis_grenze", "ergebnis_limit", "r_max")],
        "sorted(a + b)[max(0, len(a) + len(b) - c):]",
        [(([5, 1], [4, 9], 2), [5, 9]), (([5, 1], [4], 9), [1, 4, 5]), (([5, 5], [5], 2), [5, 5]), (([1, 2], [3], 0), []), (([], [], 3), []),
         (([3], [], 1), [3])],
    ),
    "F47": (
        "Füge einem begrenzten Verlauf einen Eintrag hinzu. Parameter 1 ist die Liste vom ältesten zum neuesten Eintrag, Parameter 2 die nicht negative Höchstlänge, "
        "Parameter 3 der neue Eintrag. Die Liste ist nie länger als die Höchstlänge. Ist noch Platz, hänge den Eintrag an. Ist der Verlauf voll, entferne zuerst "
        "den ältesten Eintrag. Bei Höchstlänge 0 gib eine leere Liste zurück. Gib eine neue Liste zurück und lass die ursprüngliche unverändert.",
        "Add an entry to a limited history. Parameter 1 is the list from oldest to newest entry, parameter 2 the non-negative maximum length, "
        "parameter 3 the new entry. The list is never longer than the maximum length. If there is still room, append the entry. If the history is full, first remove "
        "the oldest entry. For maximum length 0 return an empty list. Return a new list and leave the original one unchanged.",
        [("history_entries", "verlaufs_einträge", "verlaufs_entries", "h_e"),
         ("history_limit", "verlaufs_grenze", "verlaufs_limit", "h_max"),
         ("new_entry", "neuer_eintrag", "neuer_entry", "n_e")],
        "a + [c] if len(a) < b else (a[1:] + [c] if b > 0 else [])",
        [(([1, 2], 3, 9), [1, 2, 9]), (([1, 2, 3], 3, 9), [2, 3, 9]), (([], 1, 9), [9]), (([4], 1, 9), [9]), (([], 0, 9), [])],
    ),
    "F48": (
        "Lies einen Wert aus verschachtelten Einstellungen. Parameter 1 ist ein Wörterbuch von Bereich zu innerem Wörterbuch, Parameter 2 der Bereich, Parameter 3 der Name der "
        "Einstellung, Parameter 4 der Vorgabewert. Fehlt der Bereich, fehlt die Einstellung oder ist ihr Wert None, gib den Vorgabewert zurück. Andere Werte wie 0, False "
        "oder ein leerer Text gelten als vorhanden.",
        "Read a value from nested settings. Parameter 1 is a dictionary from section to inner dictionary, parameter 2 the section, parameter 3 the name of the "
        "setting, parameter 4 the default value. If the section is missing, the setting is missing or its value is None, return the default value. Other values such as 0, False "
        "or an empty text count as present.",
        [("nested_settings", "verschachtelte_einstellungen", "verschachtelte_settings", "n_s"),
         ("section_name", "bereichs_name", "bereichs_nm", "s_n"),
         ("setting_name", "einstellungs_name", "einstellungs_nm", "e_n"),
         ("preset_value", "vorbelegter_wert", "vorbelegter_value", "p_v")],
        "d if b not in a or a[b].get(c) is None else a[b][c]",
        [(({"bild": {"breite": 80}}, "bild", "breite", 10), 80), (({"bild": {"breite": 0}}, "bild", "breite", 10), 0),
         (({"bild": {"breite": None}}, "bild", "breite", 10), 10), (({"bild": {}}, "bild", "breite", 10), 10), (({}, "bild", "breite", 10), 10)],
    ),
}
