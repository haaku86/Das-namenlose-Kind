# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# Hinweise für Claude

Projekt: „Das namenlose Kind“, ein Spielbuch in Twine 2 / SugarCube 2.37. Mit dem Nutzer auf Deutsch sprechen.

## Maßgebliche Datei

`spiel/Das namenlose Kind.html` ist die einzige Quelle der Wahrheit. Der Nutzer bearbeitet sie in Twine und veröffentlicht sie per „Publish to File“ zurück ins Repo. Ablauf für den Nutzer: `ZUSAMMENARBEIT.md`.

Es gibt nur den Branch `master`; direkt dort arbeiten und pushen. Die Datei wird abwechselnd bearbeitet („Staffelstab“). Vor jeder Arbeit den neuesten Stand pullen. Nie Änderungen des Nutzers überschreiben.

## Bearbeiten

```bash
werkzeuge/auspacken.sh   # HTML -> .werkzeuge/story.twee (lädt Tweego + SugarCube 2.37.3 bei Bedarf)
# .werkzeuge/story.twee bearbeiten (Passagen, [script] = Story JavaScript, [stylesheet] = Stylesheet)
werkzeuge/einpacken.sh   # Twee -> HTML, ordnet die Story-Karte als Ablaufplan an
```

- IFID und Story-Format im StoryData-Block nie ändern, sonst erkennt Twine die Story beim Import nicht als dieselbe.
- Beim Einpacken ordnet `anordnen.py` die Story-Karte nach Kapiteln: ein Block pro Kapitel nebeneinander (Start, Kapitel 1, 2, …), darin der Ablauf von oben nach unten. Jede Passage bekommt das Tag `start`, `kapitel-N` oder `technik` (farbig in Twine, Farben im StoryData-Block). Ein Kapitel beginnt mit der Passage „Kapitel N“. **Der Nutzer will genau diese Ansicht dauerhaft behalten:** Aufbau, Abstände und Farben von `anordnen.py` nicht ändern, ohne vorher zu fragen. Neue Kapitel fügen sich als weiterer Block rechts an. Die Startgebiete späterer Durchgänge beginnen mit der Passage „Kreis N“ und stehen als eigene Blöcke (Tag `kreis-N`) rechts neben den Kapiteln. Hat der Nutzer seine Karte selbst angeordnet, vorher fragen.
- Nach Änderungen im Browser testen (Playwright): Titel → Charaktererstellung → Kampf, auf Konsolenfehler achten.
- Vor jedem Commit prüfen, dass IFID `4C6B017A-699A-4F88-87B0-20A948A39307` und `"format-version": "2.37.3"` unverändert im StoryData-Block stehen (`grep -n 'ifid\|format-version' .werkzeuge/story.twee`).
- Es gibt keinen Build und keine Testsuite im Repo. Getestet wird die fertige HTML per Playwright über `file://…/spiel/Das%20namenlose%20Kind.html`. Eine einzelne Passage lässt sich in der Browserkonsole mit `Engine.play("Passagenname")` aufrufen, Zustand über `State.variables`. Test- und Bot-Skripte gehören in den Scratchpad, nicht ins Repo.
- `.werkzeuge/` (Tweego, SugarCube, `story.twee`) ist nicht in git. Nach einem Pull immer neu auspacken, nie eine alte `story.twee` einpacken.

## Aufbau des Codes

Alles steckt in `.werkzeuge/story.twee` (rund 960 Passagen). Die Passage `Story JavaScript` ist in Abschnitte mit `/* ====` -Kopfzeilen geteilt, in dieser Reihenfolge:

1. **Grafik** (`setup.grafik`): alle SVGs, Szenen, Porträts, Gegner, Icons.
2. **Audio** (`setup.audio`): Musik und Effekte per Web Audio.
3. **Der Kreis** (`setup.kreis`): Fortschritt über die Durchgänge (Kreis 1 Krieger, 2 Magier, 3 Dieb, dann frei). Liegt in den SugarCube-Metadaten (Schlüssel `kreis`), überdauert also Spielstände.
4. **Regeln** (`setup.regeln`): Werte, Gegenstände, Gegnervorlagen, Kampf-Klasse, Proben. Gegner ab Kapitel 5 werden über `KAPITEL_STUFE` fest pro Kapitel stärker (aus dem Tag `kapitel-N` der aktuellen Passage), dazu die Kreisstufe `STUFEN`. Formeln und Tabellen: `spiel/REGELN.md`.
5. **Makros** (`<<kampf>>`, `<<probe>>`, `<<raetsel>>`, `<<schloss>>`, `<<laden>>`, `<<splitter>>`, `<<kreisende>>` …): Bedeutung und Argumente in `spiel/README.md`.
6. **Erfolge** (`setup.erfolg`, `<<erfolg "id">>`): Die Liste liest das Spiel aus der Passage `Erfolgsliste` (`ID | Name | Beschreibung | geheim`). Gespeichert in den Metadaten (Schlüssel `erfolge`), bleibt auch nach „Alle Kreise vergessen“. `window.steamErfolg(id)` ist der Haken für eine spätere Steam-Fassung.

7. **Chronik** (`setup.chronik`, `setup.zeigeChronik()`, Menüpunkt „Chronik“): liest die Passage `Chronikliste` (`Bereich | Bedingung | Text`, Bereiche `kapitel`, `geschehen`, `aufgabe`, `figur`). Bedingungen sind TwineScript mit `_kap`, `_kreis`, `_frei`.
8. **Ibbos Karte** (`setup.karte`, `setup.zeigeKarte()`, Menüpunkt „Karte“): SVG-Gelände im Code, Orte aus der Passage `Kartenorte` (`Art | Name | x | y | Bedingung | Notiz`); Nebel lichtet sich um besuchte Orte.

Technische Passagen (`StoryInit`, `StoryCaption`, `StoryMenu`, `Erfolgsliste`, `Chronikliste`, `Kartenorte`, `StoryAuthor`) tragen das Tag `technik`. Der Held liegt in `$held`.

## Inhalt

- Alle Grafiken (SVG) und Töne (Web Audio) werden im Story-JavaScript per Code erzeugt. Keine fremden Assets einbauen, das Spiel soll veröffentlicht werden.
- Das Original von 2018–2020 (`DasNamenloseKind.html` mit Bildern, Musik und Karten) wurde aus dem Repository entfernt, liegt aber noch in der Git-Historie (vor dem Aufräum-Commit). Nur als inhaltliche Vorlage nutzen, nie Dateien daraus übernehmen.
- Anrede: NPCs sprechen den Spieler immer mit „Ihr/Euch/Euer“ an (mittelalterlich). Spielleiter und Erzählstimme duzen den Spieler. Was der Spieler selbst sagt und was NPCs untereinander reden, darf beim Du bleiben. Ausnahme: Kapitän Lahngbard duzt den Spieler mit Absicht (ein rauer Seebär ohne Höflichkeiten, Wunsch des Nutzers). Nicht ändern.
- Ideen des Nutzers: `spiel/NPCs.md` (Figuren mit Quests) und `spiel/ORTE.md` (Orte mit Geschichte und Quests). Vor jedem neuen Kapitel lesen und passende Einträge mit eigenen Ideen mischen, ohne die Hauptgeschichte aus `STORY.md` zu brechen. Eingebaute Einträge bekommen eine Zeile **Im Spiel:** (Kapitel, Passage). Nichts aus den Einträgen des Nutzers löschen oder umschreiben.
- Regeln: `spiel/REGELN.md`. Makros: `spiel/README.md`. Gesamte Geschichte, Kreise, Kapitelplan: `spiel/STORY.md` (vor dem Schreiben neuer Kapitel lesen).

## Checkliste für jedes neue Kapitel (Wunsch des Nutzers, immer einhalten)

Der Nutzer will das nicht bei jedem Kapitel neu sagen müssen. Jedes Kapitel muss „fleischig“ sein und durch spannende Geschichte und spaßige Rätsel überzeugen, sonst fehlt der Anreiz zum Spielen.

- **Hauptaufgabe mit Rätseln:** Der Weg ins nächste Kapitel führt über ein oder mehrere Rätsel, die den Spieler fordern (Pen-and-Paper-Gefühl). Abwechseln: Worträtsel, Inschriften, Mechanismen (`<<schloss>>`), Wege nach einem Spruch, Hinweise aus Text und Zetteln, Ermittlung mit Beweisen.
- **Ab Kapitel 7: eine Hauptaufgabe pro Klasse** (Wunsch des Nutzers, für den Wiederspielwert): gemeinsamer Rahmen (Ankunft, Nebenaufgaben, Finale), dazwischen je ein eigener, gleichwertiger Weg mit eigenem Rätsel für Krieger, Magier und Dieb. Vorbild: Kapitel 7.
- **Nebenaufgaben:** mindestens eine, besser zwei bis drei, mit Belohnung (Gegenstand, Taler, Hinweis für die Hauptaufgabe).
- **Fair bleiben:** Hinweise stehen im Kapitel, nach mehreren Fehlversuchen gibt der Spielleiter einen Tipp, Fehler kosten LP oder Zeit statt in eine Sackgasse zu führen.
- **Geschichte:** Spannung, Wendungen, Humor als Atempause, Hinweise auf den Twist (`spiel/STORY.md`), mindestens ein Erinnerungssplitter.
- **Wirkung:** Klasse, Kreis, Eigenschaften und Gesinnung verändern Szenen (siehe STORY.md, Abschnitte 6 und 7). Ibbo reagiert, wenn er dabei ist.
- **Spinni Immerfroh** (Nebenquest über alle Kreise, Plan vom Nutzer abgesegnet): prüfen, ob sie im Kapitel auftritt (Tabelle in `spiel/STORY.md`, Abschnitt 16). Begegnungen immer schön und seltsam zugleich, Twist nie vorher verraten.
- **Kurzfassungen:** Lange Ortsbeschreibungen, die man in jedem Kreis liest (gemeinsamer Rahmen), mit `<<bekannt "Kurzfassung">>…<</bekannt>>` umschließen. Nie um Links, Rätselhinweise, Kreis-Varianten oder Hinweise auf den Twist.
- **Chronik und Karte:** Für das neue Kapitel Zeilen in den Passagen „Chronikliste“ (Überschrift, wichtige Ereignisse, offene Aufgaben, neue Figuren) und „Kartenorte“ (neue Orte) ergänzen.
- **Erfolge:** Passende Momente des neuen Kapitels mit `<<erfolg "id">>` auslösen, die Erfolge in der Passage „Erfolgsliste“ ergänzen und in `spiel/ERFOLGE.md` eintragen. Namen und Beschreibungen, die der Nutzer vergeben hat, nie ändern.
- **Bilder:** Jede neue Szene (`<<kapitel>>`, `<<szene>>`, `<<bild>>`, `<<stadtbild>>`), jedes neue Porträt und jeden neuen Gegner in `spiel/BILDER.md` mit Dateinamen und fertigem Midjourney-Prompt eintragen (Stilblock und Figurenbögen dort beachten). Der Nutzer erzeugt alle Bilder erst, wenn das Spiel fertig ist; bis dahin bleiben die SVG-Grafiken.
- **Vorher lesen:** `spiel/STORY.md`, `spiel/NPCs.md`, `spiel/ORTE.md`.
- **Nachher:** im Browser durchspielen (Hauptweg und Nebenwege), Bot-Läufe über alle Kreise, `STORY.md` und `README.md` ergänzen.

## Arbeitsplan bis zur Veröffentlichung (vom Nutzer beschlossen, Dez. 2026)

Ziel: „Zahl, was du willst“ auf itch.io, bei Erfolg Steam. Das Spiel soll aus einem Guss sein, rund laufen und die Geschichte voll erlebbar machen. Der Reihe nach abarbeiten und hier abhaken:

1. [x] **Lektorat am Stück:** alle Kapitel in Reihenfolge lesen; Ton, Wiederholungen, Figurenstimmen, Widersprüche (Namen, Wissen, Tote). Der Nutzer will dafür keine Liste vorab, Claude ändert direkt (er prüft am Ende). Inhalt und Handlung bleiben, nur glätten.
2. [x] **Offene Fäden abhaken:** jeden Punkt unter „Offene Fäden“ in `spiel/STORY.md` prüfen, ob er später aufgegriffen wird; sonst einbauen.
3. [x] **Finale (Kap. 12) und Kap. 10 ausbauen:** beide deutlich dünner als die übrigen Kapitel. Mehr Raum für Ibbo, Fenn und die Folgen früherer Entscheidungen.
4. [x] **Chronik im Menü:** füllt sich selbst (was bisher geschah, offene Aufgaben, getroffene Figuren).
5. [x] **Ibbos Karte:** im Code gezeichnete Karte, Orte erscheinen beim Reisen.
6. [x] **Kreis 2 und 3 ohne Leerlauf:** bekannte Szenen gekürzt durchlaufen, Zeit für das Neue.
7. [x] **Musik fürs Finale:** eigenes Thema für den Spiegelpalast und das Ende.
8. [x] **Handy und kleine Bildschirme** testen und anpassen.
9. [x] **Abdeckungslauf:** Bots über alle Kreise, Bericht über nie besuchte Passagen und Variablen, die gesetzt, aber nie abgefragt werden. Bericht: `spiel/ABDECKUNG.md`.
10. [x] **Fragebogen für Testspieler** schreiben. `spiel/FRAGEBOGEN.md`, dazu der Testmodus in den Einstellungen (Passagennamen anzeigen).
