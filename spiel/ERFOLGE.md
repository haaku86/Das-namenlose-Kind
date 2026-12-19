# Erfolge

Alle Erfolge des Spiels mit **Platzhalter-Namen und -Beschreibungen**. Du kannst sie frei umbenennen:

- **Hier in dieser Datei:** Ändere Name und Beschreibung in der Tabelle und sag mir Bescheid, dann übertrage ich sie ins Spiel.
- **Oder direkt in Twine:** Die Passage „Erfolgsliste“ (Tag `technik`) enthält eine Zeile pro Erfolg: `ID | Name | Beschreibung | geheim`. Was dort steht, zeigt das Spiel an. Dann bitte auch hier nachtragen, damit beides gleich bleibt.

Regeln:
- **Die ID nie ändern.** Sie verbindet den Erfolg mit der Stelle im Spiel und wird später auch der API-Name bei Steam.
- **„geheim“:** Solange ein geheimer Erfolg nicht freigeschaltet ist, zeigt die Übersicht nur „Geheimer Erfolg“. So verraten Enden und Spinni nichts vorab.
- Freigeschaltete Erfolge bleiben über alle Kreise erhalten, auch wenn man „Alle Kreise vergessen“ wählt.
- Die Übersicht öffnet sich auf dem Titelbildschirm und in der Leiste über „Erfolge“.

Insgesamt: **66 Erfolge**.

## Fortschritt

| ID | Name (Platzhalter) | Beschreibung (Platzhalter) | geheim | Wird ausgelöst |
|---|---|---|---|---|
| `kapitel-1` | Aus dem Wald | Schließe Kapitel 1 ab. |  | zu Beginn von Kapitel 2 |
| `kapitel-2` | Seebeine | Schließe Kapitel 2 ab. |  | zu Beginn von Kapitel 3 |
| `kapitel-3` | Stadtluft | Schließe Kapitel 3 ab. |  | zu Beginn von Kapitel 4 |
| `kapitel-4` | Über die Grenze | Schließe Kapitel 4 ab. |  | zu Beginn von Kapitel 5 |
| `kapitel-5` | Moorgänger | Schließe Kapitel 5 ab. |  | zu Beginn von Kapitel 6 |
| `kapitel-6` | Flussabwärts | Schließe Kapitel 6 ab. |  | zu Beginn von Kapitel 7 |
| `kapitel-7` | Belagert | Schließe Kapitel 7 ab. |  | zu Beginn von Kapitel 8 |
| `kapitel-8` | Asche und Tinte | Schließe Kapitel 8 ab. |  | zu Beginn von Kapitel 9 |
| `kapitel-9` | Unterstadt | Schließe Kapitel 9 ab. |  | zu Beginn von Kapitel 10 |
| `kapitel-10` | Vor den Toren | Schließe Kapitel 10 ab. |  | zu Beginn von Kapitel 11 |
| `kapitel-11` | Die dreizehnte Stunde | Schließe Kapitel 11 ab. |  | zu Beginn von Kapitel 12 |

## Enden

| ID | Name (Platzhalter) | Beschreibung (Platzhalter) | geheim | Wird ausgelöst |
|---|---|---|---|---|
| `ende-kreis` | Der Kreis | Erreiche das Ende „Der Kreis“. |  | Ende eines Kreises mit „Der Kreis“ |
| `ende-name` | Der Name | Erreiche das Ende „Der Name“. | ja | Ende „Der Name“ |
| `ende-krone` | Die Krone | Erreiche das Ende „Die Krone“. | ja | Ende „Die Krone“ |
| `ende-koenig` | Der König | Erreiche das Ende „Der König“. | ja | Ende „Der König“ |
| `ende-apfelbaum` | Der Apfelbaum | Erreiche das Ende „Der Apfelbaum“. | ja | Ende „Der Apfelbaum“ |
| `epilog` | Was aus ihnen wurde | Lies den Epilog. | ja | Kap. 12, „Epilog“ |

## Kreise und Gesinnung

| ID | Name (Platzhalter) | Beschreibung (Platzhalter) | geheim | Wird ausgelöst |
|---|---|---|---|---|
| `klasse-krieger` | Klinge | Schließe einen Kreis als Krieger ab. |  | Kreis als Krieger beendet |
| `klasse-magier` | Zauber | Schließe einen Kreis als Magier ab. |  | Kreis als Magier beendet |
| `klasse-dieb` | Schatten | Schließe einen Kreis als Dieb ab. |  | Kreis als Dieb beendet |
| `freies-spiel` | Frei | Schalte das freie Spiel frei. | ja | Freies Spiel freigeschaltet (nach „Der Name“) |
| `gesinnung-hell` | Ein Licht im Dunkel | Schließe einen Kreis mit einer Gesinnung von mindestens +50 ab. |  | Kreis beendet mit Gesinnung ≥ +50 |
| `gesinnung-dunkel` | Ein Schatten im Licht | Schließe einen Kreis mit einer Gesinnung von höchstens −50 ab. |  | Kreis beendet mit Gesinnung ≤ −50 |

## Erinnerungssplitter

| ID | Name (Platzhalter) | Beschreibung (Platzhalter) | geheim | Wird ausgelöst |
|---|---|---|---|---|
| `splitter-1` | Erinnerung | Finde deinen ersten Erinnerungssplitter. |  | erster Splitter (über alle Kreise) |
| `splitter-18` | Bruchstücke | Finde 18 Erinnerungssplitter. |  | 18 Splitter (über alle Kreise) |
| `splitter-alle` | Alles, was war | Finde alle Erinnerungssplitter. |  | alle Splitter (über alle Kreise) |

## Spinni Immerfroh (geheim)

| ID | Name (Platzhalter) | Beschreibung (Platzhalter) | geheim | Wird ausgelöst |
|---|---|---|---|---|
| `spinni-1` | Ein Lächeln am Wegrand | Begegne Spinni Immerfroh. | ja | erste Begegnung mit Spinni |
| `spinni-6` | Immer wieder froh | Begegne Spinni Immerfroh sechsmal. | ja | sechs Begegnungen mit Spinni (über alle Kreise) |
| `apfel-gegessen` | Ein Apfel am Tag | Iss einen von Spinnis Äpfeln. | ja | einen Apfel von Spinni gegessen |
| `apfel-ibbo` | Geteilt | Gib Ibbo einen von Spinnis Äpfeln. | ja | Ibbo einen Apfel von Spinni gegeben |

## Geschichte und Nebenaufgaben

| ID | Name (Platzhalter) | Beschreibung (Platzhalter) | geheim | Wird ausgelöst |
|---|---|---|---|---|
| `goblinhoehle` | Höhlenputz | Säubere die Goblinhöhle. |  | Kap. 1, „Ich habe die Höhle gesäubert“ |
| `daumen` | Daumen hoch | Besiege Marcel im Daumenringen. |  | Kap. 2, „Ich habe Marcel besiegt“; Kap. 6, „Ich gewinne das Daumenringen“ |
| `junge` | Gestrandet | Rette den Jungen auf der Insel. |  | Kap. 2, „Ich sehe mich noch etwas auf der Insel um“ |
| `gnade-oger` | Gnade | Lass den Anführer der Oger laufen. |  | Kap. 3, „Den Anführer laufen lassen“ |
| `elster` | Federlesen | Besiege die Elster. |  | Kap. 3, „Ich habe die Elster besiegt“ |
| `gefangene` | Ketten auf | Befreie die Gefangenen der Sklavenhändler. |  | Kap. 3, „Das Schloss quietscht“; Kap. 3, „Ich habe die Gefangenen befreit“ |
| `kind-gerettet` | Heimgebracht | Bring das Mädchen zurück in die Stadt. |  | Kap. 3, „Mit dem Mädchen zurück in die Stadt“ |
| `lene` | Lautenschlag | Löse alle Rätsel von Lene. |  | Kap. 4, „Lenes Rätsel sind gelöst“ |
| `pilger` | Falscher Heiliger | Durchschaue den Pilger. |  | Kap. 4, „Den Pilger durchschaut“ |
| `malwin` | Überführt | Überführe Bruder Malwin mit Beweisen. |  | Kap. 5, „Malwin ist überführt“ |
| `moorlilie` | Moorlilie | Hol die Moorlilie für Pim. |  | Kap. 5, „Ich habe die Moorlilie“ |
| `grabbel-frei` | Grabbels Freiheit | Befreie Grabbel. |  | Kap. 5, „Grabbel ist frei“ |
| `kinder-senkturm` | Offene Käfige | Befreie die Kinder im Senkturm. |  | Kap. 5, „Der Käfig springt auf“ |
| `pegel` | Pegelstand | Bring Pegel zu einem Geständnis. |  | Kap. 6, „Pegel liegt am Boden“ |
| `nini-frei` | Die Nini ist frei | Befreie die MS Nini. |  | Kap. 6, „Die Tür des Turms springt auf“ |
| `mauer` | Die Mauer hält | Halte die Mauer gegen den Sturm. |  | Kap. 7, „Die Mauer hält“ |
| `wette` | Rätselkönig | Gewinne Hedwigs Rätselwette. |  | Kap. 8, „Richtig geraten“ |
| `bertolt` | Ein Lied für Bertolt | Hilf Bertolt, dem Fuhrmann. |  | Kap. 8, „Das Kerbholz in der Hand“; Kap. 8, „Ein Lied mit Bertolt“ |
| `veit` | Aschenhüter | Besiege Veit. |  | Kap. 8, „Veit fällt“ |
| `rubina` | Rote Laterne | Entkomme Rubinas Falle. | ja | Kap. 9, „Rubinas Männer liegen am Boden“ |
| `pfandmeister` | Ausgelöst | Zwinge den Pfandmeister zur Aufgabe. |  | Kap. 9, „Der Pfandmeister ergibt sich“ |
| `gold` | Ein Griff ins Gold | Greif in der Schatzkammer zu. | ja | Kap. 10, „Ein Griff ins Gold“ |
| `glaeser` | Scherben | Zerschlage die Gläser in Morrows Labor. |  | Kap. 11, „Die Gläser zerspringen“ |
| `urteil` | Das Urteil | Lies das alte Urteil. |  | Kap. 11, „Das Urteil“ |
| `morrow` | Schattenmagier | Besiege Morrow. |  | Kap. 11, „Morrow fällt“ |
| `morrow-ohne-trank` | Ohne Netz | Besiege Morrow, ohne einen Trank zu trinken. |  | Kap. 11, „Morrow fällt“ |
| `fenn` | Beim Namen genannt | Nenne den Namen beim ersten Versuch. | ja | Kap. 12, „Du kennst seinen Namen“ |
| `mutter` | Abgewiesen | Finde in der stehenden Stadt die Frau vom Zettel. | ja | Kap. 10, „Die Frau mit dem geflickten Kopftuch“ |
| `holzpferd` | Er kann ohne nicht schlafen | Gib dem Jungen im Spiegel das Holzpferd. | ja | Kap. 12, „Das Holzpferd“ |

## Spielmechanik

| ID | Name (Platzhalter) | Beschreibung (Platzhalter) | geheim | Wird ausgelöst |
|---|---|---|---|---|
| `erste-niederlage` | Aller Anfang | Verliere zum ersten Mal einen Kampf. |  | jede Niederlage mit „Noch einmal versuchen“ |
| `kritisch` | Glänzend | Würfle bei einer Probe eine 20. |  | natürliche 20 bei einer Probe |
| `patzer` | Hoppla | Würfle bei einer Probe eine 1. |  | natürliche 1 bei einer Probe |
| `raetsel-10` | Kluger Kopf | Löse 10 verschiedene Rätsel beim ersten Versuch. |  | 10 verschiedene Rätsel ohne Fehlversuch (über alle Kreise) |
| `ausruestung` | Kundschaft | Kauf bei einem Händler eine Waffe oder Rüstung. |  | Waffe oder Rüstung bei Ruth, Gesa oder Wanda gekauft |
| `beste-ausruestung` | Bis an die Zähne | Trage gleichzeitig eine Waffe mit +7 und eine Rüstung mit +6. |  | Waffe +7 und Rüstung +6 gleichzeitig getragen |
| `reich` | Prall gefüllt | Besitze 300 Taler auf einmal. |  | 300 Taler auf einmal |

## Steam (für später)

In der Desktop-Fassung meldet das Spiel jeden Erfolg zusätzlich an `window.steamErfolg(id)`, wenn diese Funktion vorhanden ist. Die Electron-Hülle stellt sie dann über steamworks.js bereit. Beim Start kann `setup.erfolge.nachmelden()` alle schon freigeschalteten Erfolge an Steam übertragen. In Steamworks werden die Erfolge mit genau diesen IDs als API-Namen angelegt.
