#!/usr/bin/env python3
"""Baut _data/test.json fuer wortgut.app/test/ aus den Inhalten der iOS-App.

Aufruf im Repo:  python3 werkzeug/test_bauen.py [--blind DATEI]

Es kommen nur Aufgaben hinein, die in der App geprueft sind: Satz "eindeutig"
(Blindprobe), Regeln "trennt" (Regelprobe), mindestens drei Woerter, Grundform.
Die Auswahl unten ist von Hand getroffen. Die Reihenfolge der Kennungen bestimmt,
welche Fragen zu einer Testnummer gehoeren: neue nur HINTEN anhaengen, sonst
zeigen verschickte Links (/test/?n=4711) andere Fragen. Streichen aendert sie auch:
nur bei echten Fehlern.
"""
import json, random, sys
from pathlib import Path

HIER = Path(__file__).resolve().parent.parent
QUELLE = HIER.parent / "Wortschatz" / "Wortschatz"

AUSWAHL = {
    1: """1344 307 1650 1278 1282 1279 506 1133 1276 1441 818 779 1324 1321 287 1657 289 877 171
          174 615 561 571 572 878 552 424 404 403 402 413 458 459 520 519 56 1404 1398 1396 554
          876 1384 1383 927 346 235 1304 1306 1318 727 994 995 1606 1548 1350 206 714""",
    2: """1079 940 1077 1076 1345 758 1360 1362 351 473 1357 1358 493 489 1211 470 453 1439 1437
          456 1317 117 86 219 1395 899 1256 1257 1403 1258 1259 214 1322 1713 179 1712 261 256
          114 1224 942 1144 1143 1386 1206 1095 1662 1655 937 946 1310 1313 1284 1353 1346 742
          1238 1408 1215 1236 1399 150 993 861 1348""",
    3: """1212 1393 1392 1047 47 1190 1164 538 1170 1162 301 327 1227 617 996 320 516 500 743 263
          747 191 573 1208 1240 1293 1290 1414 1019 1066 153 172 271 272 270 1717 7 1151 782 189
          186 566 901 880 735 717 737 624 490 181 29 161 262""",
}
# Nach der unabhaengigen Pruefung gestrichen (nicht eindeutig oder unpassend).
GESTRICHEN = set("""172 214 256 320 402 459 490 493 506 538 617 717 727 737 743 758 818 861 876 901 1019 1047 1077
    1079 1190 1211 1212 1215 1227 1257 1259 1278 1279 1290 1293 1304 1306 1313 1324 1344 1346 1358
    1360 1362 1399 1439 1606""".split())


# Die App siezt in einigen Regeln, die Webseite duzt. Schluessel: (Feld, Wort), bei Leitfragen nur das Feld.
DU = {
    (592, "nichtssagend"): "Es klingt nach Aussage und ist keine – nach dem Satz weißt du exakt so viel wie davor.",
    (318, "Absichtserklärung"): "Auf Papier ohne Bindung: Du erklärst, was du vorhast — und darfst es trotzdem lassen.",
    (320, "Apologie"): "Du bestreitest nichts, du rechtfertigst: Die angegriffene Person oder Lehre wird ausführlich verteidigt.",
    (320, "Polemik"): "Du verteidigst nicht, du schlägst zurück — der Hieb geht auf den Gegner, oft auf die Person.",
    (356, "analysieren"): "Der neutrale Standard: Du zerlegst mit Methode, um selbst zu erkennen. Ergebnis ist Wissen — der Gegenstand bleibt unversehrt, kein Urteil, kein Publikum.",
    (356, "aufschlüsseln"): "Du zerlegst für andere: Nicht du sollst verstehen, dein Publikum soll es nachvollziehen können. Falsch, wo niemand adressiert ist.",
    (601, "Argwohn"): "Aus dem Verdacht: Er hat dir nichts getan – du traust ihm nur nicht und vermutest hinter allem eine Absicht.",
    (601, "Animosität"): "Aus nichts: keine Tat, kein Verdacht, keine Geschichte – du kannst diese Person schlicht nicht ausstehen.",
    (601, "Missgunst"): "Aus seinem Haben: Er hat etwas erreicht, und du gönnst es ihm nicht – haben willst du es selbst gar nicht.",
    (601, "Groll"): "Aus einer erlittenen Kränkung: Er hat dir etwas angetan, du trägst es nach – aber du planst nichts.",
    (636, "Farbe bekennen"): "Setzt voraus, dass du dich bisher bedeckt hieltest — und dass man es jetzt von dir verlangt: Ausweichen gilt nicht mehr. Ohne vorheriges Offenlassen ist nichts zu bekennen.",
    (636, "Flagge zeigen"): "Deine Haltung ist längst bekannt — es geht um Sichtbarkeit dort, wo Schweigen bequemer wäre: Präsenz, nicht Enthüllung. Freiwillig, ungefragt, demonstrativ.",
    (636, "gegen den Strom schwimmen"): "Es braucht eine Mehrheit, gegen die du stehst, und Dauer: eine Haltung, keine Wortmeldung. Wer einmal widerspricht, schwimmt noch nicht gegen den Strom.",
    (636, "sich aus dem Fenster lehnen"): "Nicht deine Haltung steht auf dem Spiel, sondern dein Ruf: Du sagst etwas Riskantes voraus oder zu — und kannst damit auf die Nase fallen.",
    (338, "zweifelsohne"): "Du behauptest Gewissheit und schneidest den Einwand ab — der Satz wird gesetzt, nicht belegt. Nur setzen, wo du den Widerspruch wirklich für ausgeschlossen hältst.",
    (338, "augenscheinlich"): "Die Quelle ist der Anschein: Es sieht sichtbar so aus, und mehr hast du nicht. Du behauptest damit nicht, geprüft zu haben — du widersprichst aber auch nicht.",
    (338, "mutmaßlich"): "Indizien, kein Beweis: Du hältst es für wahrscheinlich wahr und lässt offen, dass es anders war. Der mutmaßliche Täter war es vermutlich wirklich.",
    (338, "vermeintlich"): "Kein Grad von Sicherheit, sondern ein Widerruf: Du weißt bereits, dass es nicht stimmt — der vermeintliche Täter war es gerade nicht. Als bloßes „wahrscheinlich“ falsch.",
    (598, "Zerreißprobe"): "Nicht du musst wählen – es hält oder es reißt: Bedroht ist der Zusammenhalt von Koalition, Ehe, Team.",
    (598, "Gratwanderung"): "Es droht von beiden Seiten zugleich: Zu viel und zu wenig sind gleichermaßen fatal. Solange du balancierst, geht es gut.",
    (598, "Dilemma"): "Zwei benennbare Wege, beide kosten. Du musst wählen – die Frage ist nur noch, was du opferst.",
    (580, "herablassend"): "Kein Übergriff, ein Gefälle: Der Ton bleibt freundlich, kommt aber von oben — er lobt dich, wie man einen Schüler lobt. Falsch, wo offen der Respekt fehlt.",
    338: "Wie sicher ist die Aussage — und glaubst du selbst daran oder distanzierst du dich?",
    344: "Sprachlicher Stil — auf welcher Ebene beschreibst du ihn?",
    356: "Du zerlegst etwas — um selbst zu verstehen, für andere, zur Klärung oder um es zu erledigen?",
    601: "Was du gegen diese Person hegst — woraus speist es sich?",
    755: "Woran misst sich, ob eine Formulierung „stimmt“?",
}


def lade(name):
    return json.loads((QUELLE / name).read_text(encoding="utf-8"))


def main():
    felder = lade("wortfelder_v1.json")
    luecken = lade("luecken_v1.json")["luecken"]
    blind = lade("blindprobe_v1.json")["urteile"]
    regel = lade("regelprobe_v1.json")["urteile"]
    # Jedes Wort in dem Feld mit den meisten Rivalen.
    ort = {}
    for f in felder:
        if regel.get(str(f["id"]), {}).get("urteil") != "trennt" or len(f["mitglieder"]) < 3:
            continue
        for m in f["mitglieder"]:
            k = str(m["wort_id"])
            if k not in ort or len(f["mitglieder"]) > len(ort[k][0]["mitglieder"]):
                ort[k] = (f, m)
    raus, fehler = [], []
    for stufe, liste in AUSWAHL.items():
        for k in liste.split():
            if k in GESTRICHEN:
                continue
            if k not in ort or blind.get(k, {}).get("urteil") != "eindeutig" or luecken[k]["zielform"] != ort[k][1]["wort"]:
                fehler.append(k)
                continue
            f, m = ort[k]
            raus.append({"id": int(k), "feld": f["id"], "stufe": stufe, "satz": luecken[k]["luecke"], "antwort": m["wort"],
                         "frage": DU.get(f["id"], f["achse"]),
                         "woerter": [{"wort": x["wort"], "regel": DU.get((f["id"], x["wort"]), x["regel"])} for x in f["mitglieder"]]})
    kennt = {f["id"] for f in felder} | {(f["id"], x["wort"]) for f in felder for x in f["mitglieder"]}
    fehler += [f"DU: {s}" for s in DU if s not in kennt]
    if fehler:
        sys.exit(f"nicht zulaessig: {fehler}")
    doppelt = [a["id"] for a in raus if sum(b["id"] == a["id"] for b in raus) > 1]
    if doppelt:
        sys.exit(f"doppelt: {doppelt}")
    if "--blind" in sys.argv:
        z = random.Random(7)
        mischung = raus[:]
        z.shuffle(mischung)
        zeilen = []
        for a in mischung:
            w = [x["wort"] for x in a["woerter"]]
            z.shuffle(w)
            zeilen.append(f'{a["id"]}\t{a["satz"]}\t{" / ".join(w)}')
        Path(sys.argv[sys.argv.index("--blind") + 1]).write_text("\n".join(zeilen) + "\n", encoding="utf-8")
    (HIER / "_data").mkdir(exist_ok=True)
    (HIER / "_data" / "test.json").write_text(json.dumps(raus, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(raus), "Aufgaben,", {s: sum(a["stufe"] == s for a in raus) for s in AUSWAHL}, "aus", len({a["feld"] for a in raus}), "Feldern")


if __name__ == "__main__":
    main()
