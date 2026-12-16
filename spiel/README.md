# Das Spiel

Ein spielbarer Prototyp der Neufassung von „Das namenlose Kind“. Er läuft weiter mit Twine und SugarCube, braucht aber keine echten Würfel, Charakterbögen oder Karten mehr.

**Spielen:** `Das namenlose Kind.html` im Browser öffnen. Einmal irgendwohin klicken, dann startet der Ton.

## Was neu ist

- **Charaktererstellung im Spiel:** Name, Abenteurer/in, Klasse (Krieger, Dieb, Magier mit Feuer/Frost/Gift/Arkan), 2 Bonuspunkte, eine Stärke, eine Schwäche und optional der **Erzählmodus**, in dem Kämpfe und Proben übersprungen werden können.
- **Würfeln im Spiel:** Proben und Kämpfe würfelt das Spiel mit animiertem W20. Lebenspunkte, Taler und Gesinnung stehen links in der Leiste.
- **Rundenkampf:** Angriff, Spezialfähigkeit je Klasse (mit Abklingzeit), Kampfprotokoll, Lebensbalken.
- **Eigene Grafiken:** Wald-Szenen (Nacht, Morgen, düster), der Wolf, Klassen- und Element-Symbole, Würfel. Alles ist als SVG-Code erzeugt, es gibt keine Bilddateien.
- **Eigener Ton:** Drei Musikstücke (Titel, Wald, Kampf) und rund 20 Effekte (Würfel, Treffer, Knurren, Spatz, Münzen …), die live im Browser synthetisiert werden. Es gibt keine Audiodateien. Musik, Effekte und Lautstärke lassen sich unter „Einstellungen“ regeln.
- **Neue Regeln:** schlank, siehe [REGELN.md](REGELN.md).

Damit enthält der Prototyp **keine fremden Bilder, Klänge oder Musik**.

## In Twine bearbeiten

Wie wir die Datei zwischen Twine und GitHub austauschen, steht in [ZUSAMMENARBEIT.md](../ZUSAMMENARBEIT.md).

### Makros für neue Passagen

| Makro | Wirkung |
|---|---|
| `<<kampf "wolf" "Sieg" "Niederlage">>` | Kampf gegen einen Gegner. Optional als 4. Argument eine Flucht-Passage. |
| `<<probe "ge" 12 "Erfolg" "Fehlschlag" "Patzer">>` | Probe: W20 + Wert gegen 12. Werte: `st`, `ge`, `in`, `ch`. |
| `<<wunde 1 6>>` | 1W6 Schaden (man bleibt bei mindestens 1 LP) |
| `<<heilen 10>>` | heilt 10 LP |
| `<<gesinnung 3>>` / `<<gesinnung -3>>` | gute bzw. böse Tat |
| `<<taler 5>>` | Taler geben (negativ: nehmen) |
| `<<sfx "vogel">>` | Soundeffekt abspielen |
| `<<kapitel 2 "Titel" "duester">>` | Kapitelkopf mit Waldbild (`nacht`, `morgen`, `duester`) |
| `<<szene "nacht" 4>>` | Waldbild, die Zahl wählt die Variante |

**Musik** wird über Passage-Tags gesteuert: `bgm-titel`, `bgm-wald`, `bgm-kampf` oder `bgm-stille`. Eine Passage ohne Tag behält die laufende Musik.

**Neue Gegner** kommen im Story-JavaScript unter `GEGNER` dazu (Name, LP, Abwehr, Angriff, Schadenswürfel). Das übernimmt am besten Claude.

## Bekannte Grenzen

- Die Musik ist synthetisch (Retro/Ambient). Für die fertige Version kann man sie behalten oder durch eingespielte Stücke ersetzen.
- Gespeichert wird beim Betreten einer Passage. Wer mitten im Kampf lädt, beginnt den Kampf von vorn.
- Hunger, Inventar und Rüstung sind im Regelwerk vorbereitet, kommen in Kapitel 1 aber noch nicht vor.
