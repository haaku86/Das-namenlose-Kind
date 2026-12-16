# Das Spiel

Die Neufassung von „Das namenlose Kind“. Er läuft weiter mit Twine und SugarCube, braucht aber keine echten Würfel, Charakterbögen oder Karten mehr.

**Spielen:** `Das namenlose Kind.html` im Browser öffnen. Einmal irgendwohin klicken, dann startet der Ton.

## Was neu ist

- **Charaktererstellung im Spiel:** Name, Abenteurer/in, Klasse (Krieger, Dieb, Magier mit Feuer/Frost/Gift/Arkan), 2 Bonuspunkte, eine Stärke, eine Schwäche und optional der **Erzählmodus**, in dem Kämpfe und Proben übersprungen werden können.
- **Würfeln im Spiel:** Proben und Kämpfe würfelt das Spiel mit animiertem W20. Lebenspunkte, Taler und Gesinnung stehen links in der Leiste.
- **Rundenkampf:** Angriff, Spezialfähigkeit je Klasse (mit Abklingzeit), Lebenstrank, Kampfprotokoll, Lebensbalken. Auch gegen mehrere Gegner (Ziel anklicken), mit Überraschungsangriff oder Gegner-Erstschlag.
- **Ausrüstung und Beutel:** Waffe, Rüstung und Schild werden getragen, im Beutel sind 8 Plätze (gleiche Dinge stapeln sich). Alles links in der Leiste, per Klick benutzen, anlegen oder wegwerfen.
- **Rasten und Hunger:** Beim Schlafen isst der Held von selbst eine Mahlzeit, ohne Essen kostet der Hunger Lebenspunkte.
- **Aufstieg:** +1 Attributpunkt am Ende jedes Kapitels und nach besonderen Taten.
- **Glücksspiel** in der Taverne: W6 gegen W6 um einen Taler.
- **Eigene Grafiken:** Wald-Szenen (Nacht, Morgen, düster), Wolf und Goblins, Gegenstände, Klassen- und Element-Symbole, Würfel. Alles ist als SVG-Code erzeugt, es gibt keine Bilddateien.
- **Eigener Ton:** Drei Musikstücke (Titel, Wald, Kampf) und rund 20 Effekte (Würfel, Treffer, Knurren, Spatz, Münzen …), die live im Browser synthetisiert werden. Es gibt keine Audiodateien. Musik, Effekte und Lautstärke lassen sich unter „Einstellungen“ regeln.
- **Neue Regeln:** schlank, siehe [REGELN.md](REGELN.md).

Damit enthält das Spiel **keine fremden Bilder, Klänge oder Musik**.

## In Twine bearbeiten

Wie wir die Datei zwischen Twine und GitHub austauschen, steht in [ZUSAMMENARBEIT.md](../ZUSAMMENARBEIT.md).

### Makros für neue Passagen

| Makro | Wirkung |
|---|---|
| `<<kampf "wolf" "Sieg" "Niederlage">>` | Kampf gegen einen Gegner. Optional danach: eine Flucht-Passage, `"gegnerzuerst"`, `"ueberraschung"`. |
| `<<kampf "goblin+goblin" "Sieg" "Niederlage">>` | Kampf gegen mehrere Gegner |
| `<<gegenstand "messer">>` | Gegenstand geben und als Karte zeigen (`messer`, `ring`, `lederwams`, `lederschild`, `lebenstrank`, `butterbrot`, `fleisch`, `teddy`) |
| `<<if setup.hat("messer")>>` | Hat der Held den Gegenstand? |
| `<<rast 50>>` | Rasten: heilt 50 % der LP, Hunger wird verrechnet |
| `<<satt>>` | Der Held hat gegessen |
| `<<aufstieg>>` | +1 Attributpunkt mit Auswahl |
| `<<gluecksspiel>>` | Würfelspiel um Taler |
| `<<niederlage>>` | Spielende mit „Noch einmal versuchen“ |
| `<<probe "ge" 12 "Erfolg" "Fehlschlag" "Patzer">>` | Probe: W20 + Wert gegen 12. Werte: `st`, `ge`, `in`, `ch`, oder `""` für einen reinen Glückswurf. |
| `<<wunde 1 6>>` | 1W6 Schaden (man bleibt bei mindestens 1 LP) |
| `<<heilen 10>>` | heilt 10 LP |
| `<<gesinnung 3>>` / `<<gesinnung -3>>` | gute bzw. böse Tat |
| `<<taler 5>>` | Taler geben (negativ: nehmen) |
| `<<sfx "vogel">>` | Soundeffekt abspielen |
| `<<kapitel 2 "Titel" "duester">>` | Kapitelkopf mit Waldbild (`nacht`, `morgen`, `duester`) |
| `<<szene "nacht" 4>>` | Waldbild, die Zahl wählt die Variante |

**Musik** wird über Passage-Tags gesteuert: `bgm-titel`, `bgm-wald`, `bgm-kampf` oder `bgm-stille`. Eine Passage ohne Tag behält die laufende Musik.

**Neue Gegner und Gegenstände** kommen im Story-JavaScript unter `GEGNER` und `GEGENSTAENDE` dazu. Das übernimmt am besten Claude.

**Variablen der Geschichte** (in `StoryInit` vorbelegt): `$aufgabe` (Goblin-Auftrag: 0 nein, 1 angenommen, 2 erledigt, 3 gemeldet), `$met`, `$loran`, `$vogelGeschlagen`, `$dameBeleidigt`, `$skelettBeraubt`, `$tuerEingetreten`. Werte des Helden stehen in `$held` (z. B. `$held.name`, `$held.gesinnung`, `$held.taler`).

## Bekannte Grenzen

- Die Musik ist synthetisch (Retro/Ambient). Für die fertige Version kann man sie behalten oder durch eingespielte Stücke ersetzen.
- Gespeichert wird beim Betreten einer Passage. Wer mitten im Kampf lädt, beginnt den Kampf von vorn.
- Nach einer Niederlage springt „Noch einmal versuchen“ an den Anfang des Kampfes zurück, mit den Lebenspunkten von damals.
- Kapitel 2 und 3 werden gerade übertragen.
