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
- Anrede: NPCs sprechen den Spieler immer mit „Ihr/Euch/Euer“ an (mittelalterlich). Spielleiter und Erzählstimme duzen den Spieler. Was der Spieler selbst sagt und was NPCs untereinander reden, darf beim Du bleiben.
- Jedes Kapitel braucht neben der Hauptaufgabe mindestens eine Nebenaufgabe und ein oder mehrere Rätsel, die den Spieler fordern (Pen-and-Paper-Gefühl: Worträtsel, Inschriften, Mechanismen, Hinweise im Text). Spannende Geschichte und spaßige Rätsel sind der Anreiz zum Spielen. Rätsel sollen fair sein: Hinweise im Kapitel, nach mehreren Fehlversuchen ein Tipp vom Spielleiter, und eine Strafe statt einer Sackgasse.
- Ideen des Nutzers: `spiel/NPCs.md` (Figuren mit Quests) und `spiel/ORTE.md` (Orte mit Geschichte und Quests). Vor jedem neuen Kapitel lesen und passende Einträge mit eigenen Ideen mischen, ohne die Hauptgeschichte aus `STORY.md` zu brechen. Eingebaute Einträge bekommen eine Zeile **Im Spiel:** (Kapitel, Passage). Nichts aus den Einträgen des Nutzers löschen oder umschreiben.
- Regeln: `spiel/REGELN.md`. Makros: `spiel/README.md`. Gesamte Geschichte, Kreise, Kapitelplan: `spiel/STORY.md` (vor dem Schreiben neuer Kapitel lesen).
