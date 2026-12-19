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
- **Erfolge:** Passende Momente des neuen Kapitels mit `<<erfolg "id">>` auslösen, die Erfolge in der Passage „Erfolgsliste“ ergänzen und in `spiel/ERFOLGE.md` eintragen. Namen und Beschreibungen, die der Nutzer vergeben hat, nie ändern.
- **Bilder:** Jede neue Szene (`<<kapitel>>`, `<<szene>>`, `<<bild>>`, `<<stadtbild>>`), jedes neue Porträt und jeden neuen Gegner in `spiel/BILDER.md` mit Dateinamen und fertigem Midjourney-Prompt eintragen (Stilblock und Figurenbögen dort beachten). Der Nutzer erzeugt alle Bilder erst, wenn das Spiel fertig ist; bis dahin bleiben die SVG-Grafiken.
- **Vorher lesen:** `spiel/STORY.md`, `spiel/NPCs.md`, `spiel/ORTE.md`.
- **Nachher:** im Browser durchspielen (Hauptweg und Nebenwege), Bot-Läufe über alle Kreise, `STORY.md` und `README.md` ergänzen.
