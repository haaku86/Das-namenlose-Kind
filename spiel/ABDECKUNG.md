# Abdeckungsbericht

Stand: Dezember 2026 (Punkt 9 des Arbeitsplans). **Enthält Spoiler.**

## Wie geprüft wurde

1. **Statisch:** Jede Passage, jeder Link, jedes Makro-Ziel (`<<kampf>>`, `<<probe>>`, `<<raetsel>>`, `<<schloss>>`, `<<goto>>`, `<<include>>` …) und jede Variable in `story.twee`.
2. **Bots:** 78 Bot-Läufe aus der ganzen Entwicklung über alle Kreise (1, 2, 3, frei). Der Bot bevorzugt Links, die noch kein Bot genommen hat, löst Rätsel meist richtig und manchmal falsch.
3. **Direkt aufgerufen:** Jede Passage, die kein Bot erreicht hat, einzeln auf Desktop, Handy (320, 360, 740 quer) und Tablet: Fehler, verdächtiger Text, Überstand.

## Ergebnis

- **911 spielbare Passagen**, davon **856 von Bots besucht**, 55 nie. Die 55 haben alle einen klaren Zugang (siehe unten) und laufen beim direkten Aufruf fehlerfrei auf allen Bildschirmgrößen.
- **Keine toten Links**, keine Passage, auf die nichts verweist.
- **Keine Variable wird gelesen, ohne je gesetzt zu werden** (also keine Tippfehler in Bedingungen).
- **Gefunden und behoben:**
  - Drei Entscheidungen hatten keine Folgen und wirken jetzt: `$nachtWache` und `$reim` geben im Moor einen Hinweis auf Malwins Weg, `$torGeruecht` verändert das Gespräch vor dem Sturm auf Graufels.
  - Lahngbard duzt jetzt überall (vorher an einigen Stellen „Ihr“).
  - Ladentheken ragten auf sehr schmalen Handys (320 px) über den Rand.

## Merker ohne Folgen (harmlos)

Diese Variablen werden gesetzt, aber nirgends abgefragt. Sie schaden nicht; manche merken nur, welcher Klassenweg gespielt wurde, oder sind für spätere Ideen da. Wer eine Folge einbauen will, findet hier Anknüpfungspunkte:

- $ammeHinweis (in Der Schatten im Kinderzimmer zerfällt, Die Kurbel der Amme, StoryInit)
- $broscheK9 (in Der Schlüssel in der Brosche, StoryInit)
- $flucht (in Die Haupttreppe in Flammen, Durch die Aschenstiege, Mit dem Korb hinunter)
- $hundTot (in Der Aschenhund zerfällt, StoryInit)
- $k10Klasse (in Kapitel 10, StoryInit)
- $k12Haupt (in Das Wort im Glas, Die drei Spiegel, Die gläserne Wache)
- $k7Eingang (in Brack braucht Schwerter, Die Keller von Graufels, Funken am Wassertor)
- $k8Klasse (in Kapitel 8, StoryInit)
- $k9Klasse (in Kapitel 9, StoryInit)
- $kapitaenLob (in Ich gehe in die Kajüte des Kapitäns, StoryInit)
- $korbOben (in Der Korb fährt hinauf, StoryInit)
- $kz (in Ich betrete den zweiten Raum links, StoryInit)
- $losung (in Grabbel ist frei, StoryInit)
- $mengeGesehen (in Die Menge auf dem Platz, StoryInit)
- $quirinTipp (in Der Zauber im Uhrturm, StoryInit)
- $schatz (in Ich grabe ein paar Schätze aus und gehe wieder an Bord, StoryInit)
- $stadtBesucht (in Kapitel 3, StoryInit)

## Nie von Bots besuchte Passagen

Fast alles davon gehört zu einer dieser Gruppen:
- **Niederlagen**, die der Bot kaum erreicht, weil er vor schweren Kämpfen heilt (z. B. „Der Troll hat mich besiegt“, „Im Glas verloren“).
- **Seltene Würfe:** Patzer bei Proben (z. B. „Der Wagen kracht auf meinen Fuß“) oder ein gelungener Glückswurf.
- **Gegenstände oder Entscheidungen aus früheren Kapiteln** (z. B. „Würfeln hinter Gesas Karren“ braucht Bolles Bleiwürfel aus Kapitel 6, „Das Holzpferd“ Fenns Pferd aus Kapitel 10).
- **Weiterleitungen:** „Die Porträtgalerie“ springt mit dem Schlüssel des Kämmerers sofort weiter in die Galerie, deshalb zählt der Bot sie nicht. Ohne Schlüssel kommt die Kraftprobe an der Tür.
- **Spätere Kreise und Enden:** „Ein Verdacht, den du schon kennst“ (ab Kreis 2), „Der Apfelbaum“ (Spinnis Ende nach drei Kreisen), „Epilog“ (wahres Ende mit genug Splittern), „Der König“ und „Morrows Angebot angenommen“ (dunkle Enden).
- **Titel und Charaktererstellung** zählt der Bot nicht mit, weil er dort startet.

### start (2)
- Charaktererstellung
- Titel

### kapitel-1 (3)
- Der Goblin hat mich besiegt
- Ich drehe sofort um und gehe zurück zur Taverne
- Ich habe gegen den Wolf verloren

### kapitel-2 (5)
- Der Oger hat mich besiegt
- Der Piratenkapitän hat mich besiegt
- Der Troll hat mich besiegt
- Die Piraten haben mich besiegt
- Marcel hat mich besiegt

### kapitel-3 (11)
- Den Anführer hinrichten
- Den Anführer laufen lassen
- Der Anführer der Oger hat mich besiegt
- Der Oger im Nebenschacht ist besiegt
- Der Oger wacht auf
- Der rechte Nebenschacht
- Ich greife ihn an, solange er schläft
- Ich habe die Taler
- Ich stemme die Lore hoch
- Ich ziehe ihm vorsichtig ein paar Taler unter dem Hintern weg
- Nur der Anführer lebt noch!

### kapitel-4 (3)
- Der Wagen kracht auf meinen Fuß
- Ibbo hilft bei der dritten Frage
- Ibbo hilft bei der ersten Frage

### kapitel-5 (2)
- Beweis: ein Wachstropfen
- Ein Verdacht, den du schon kennst

### kapitel-6 (3)
- Die Hechte entern die Nini
- Die Hechte fischen mich aus dem Wasser
- Pegel entkommt

### kapitel-7 (3)
- Die Wache wirft mich die Treppe hinunter
- Die Wachen schlagen Alarm
- Würfeln hinter Gesas Karren

### kapitel-8 (2)
- Der Leser hinter dem Pult siegt
- Hinab in die Schlucht

### kapitel-9 (2)
- Eine Runde für die Alte Garde
- Zu Stein geworden

### kapitel-10 (4)
- Der Apfelbaum
- Die Galerietür hält
- Die Porträtgalerie
- Die Wurzeln weichen zurück

### kapitel-11 (9)
- Der König
- Der Schatten im Kinderzimmer zerfällt
- Die Amme erwacht
- Die Kurbel der Amme
- Die Schürze der Amme
- Im letzten Augenblick
- In der Halle der Eide gefallen
- Morrows Angebot angenommen
- Morrows Weg in den Saal

### kapitel-12 (3)
- Das Holzpferd
- Epilog
- Im Glas verloren

### kreis-2 (2)
- Die Wegelagerer haben mich besiegt
- Ich bezahle eben die zehn Taler

### kreis-3 (1)
- Die Wache hat mich niedergeschlagen

## Selbst prüfen

Die Werkzeuge stehen in der PnP-Engine-Vorlage (`werkzeuge/bots/`): `bot.js` (Durchläufe), `abdeckung.py` (dieser Bericht), `pruefen.js` (alle Passagen auf allen Bildschirmgrößen).
