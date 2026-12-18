# Das Spiel

Die Neufassung von „Das namenlose Kind“. Er läuft weiter mit Twine und SugarCube, braucht aber keine echten Würfel, Charakterbögen oder Karten mehr.

**Spielen:** `Das namenlose Kind.html` im Browser öffnen. Einmal irgendwohin klicken, dann startet der Ton.

## Was neu ist

- **Charaktererstellung im Spiel:** Name, Abenteurer/in, Klasse (Krieger, Dieb, Magier mit Feuer/Frost/Gift/Arkan), 2 Bonuspunkte, eine Stärke, eine Schwäche und optional der **Erzählmodus**, in dem Kämpfe und Proben übersprungen werden können.
- **Würfeln im Spiel:** Proben und Kämpfe würfelt das Spiel mit animiertem W20. Lebenspunkte, Taler und Gesinnung stehen links in der Leiste.
- **Rundenkampf:** Angriff, Spezialfähigkeit je Klasse (mit Abklingzeit), Lebenstrank, Kampfprotokoll, Lebensbalken. Auch gegen mehrere Gegner (Ziel anklicken), mit Überraschungsangriff oder Gegner-Erstschlag.
- **Ausrüstung und Beutel:** Waffe, Rüstung und Schild werden getragen, im Beutel sind 8 Plätze (gleiche Dinge stapeln sich). Alles links in der Leiste, per Klick benutzen, anlegen oder wegwerfen.
- **Rasten und Hunger:** Beim Schlafen isst der Held von selbst eine Mahlzeit, ohne Essen erholt er sich nicht.
- **Aufstieg:** +1 Attributpunkt am Ende jedes Kapitels und nach besonderen Taten.
- **Glücksspiel** in der Taverne: W6 gegen W6 um einen Taler.
- **Minispiele:** Angeln, Daumenringen und Rätsel mit Eingabefeld. Bei einer Entscheidung läuft ein Countdown.
- **Verbündete und Leihwaffen:** Im Kampf können Verbündete einmal einspringen, wenn es eng wird. Geliehene Waffen ersetzen kurzzeitig die eigene.
- **Eigene Grafiken:** Wald-Szenen (Nacht, Morgen, düster), Stadtansichten, Wolf, Goblins, Oger, Ogeranführer, Schattenmagier, die Elster, Baumtroll, Pirat und Piratenkapitän, Gegenstände, Klassen- und Element-Symbole, Würfel. Alles ist als SVG-Code erzeugt, es gibt keine Bilddateien.
- **Eigener Ton:** Sechs Musikstücke (Titel, Wald, Nacht, Meer, Stadt, Kampf) und rund 25 Effekte (Würfel, Treffer, Knurren, Spatz, Münzen, Wellen, Glocke, Säbel, Donner …), die live im Browser synthetisiert werden. Es gibt keine Audiodateien. Musik, Effekte und Lautstärke lassen sich unter „Einstellungen“ regeln.
- **Neue Regeln:** schlank, siehe [REGELN.md](REGELN.md).

Damit enthält das Spiel **keine fremden Bilder, Klänge oder Musik**.

## In Twine bearbeiten

Wie wir die Datei zwischen Twine und GitHub austauschen, steht in [ZUSAMMENARBEIT.md](../ZUSAMMENARBEIT.md).

### Makros für neue Passagen

| Makro | Wirkung |
|---|---|
| `<<kampf "wolf" "Sieg" "Niederlage">>` | Kampf gegen einen Gegner. Optional danach: eine Flucht-Passage, `"gegnerzuerst"`, `"ueberraschung"`. |
| `<<kampf "goblin+goblin" "Sieg" "Niederlage">>` | Kampf gegen mehrere Gegner. Gegner: `wolf`, `goblin`, `goblinWuetend`, `oger`, `troll`, `pirat`, `kapitaen`, `minenOger`, `ogerAnfuehrer`, `schattenmagier`, `elster`, `irrlicht`, `moorschlurfer`, `wegelagerer`, `waerter`, `ratte`, `rattenkoenig`, `raeuber`, `raeuberHauptmann` (Rabenbart), `grabwaechter`, `dorfbuettel`, `bootsmann`, `malwin`, `pegel`, `flusspirat`, `hechtmaul`, `dornauer`, `burgwache` (Diener des Rats), `schattenwesen`, `grauer` (Sigwin), `aschenleser` (Grauer Leser), `aschenhund`, `veit` (der Aschenhüter) |
| `<<kampf "kapitaen" "Sieg" "Niederlage" "helfer:marcel+seebaer">>` | Verbündete springen einmal ein, wenn die LP unter ihre Schwelle fallen (auch statt des Todes). Helfer: `marcel`, `seebaer`, `jost`, `fiete`, `gerlind`, `lahngbard`, `grabbel`, `brack`, `till`, `rosalind`, `benno`, `ibbo` (heilt statt zu kämpfen). Helfer dürfen auch in einer temporären Variable stehen (`<<set _h to "helfer:marcel+ibbo">>` und dann `<<kampf "pegel" "Sieg" "Niederlage" _h>>`). Genutzte Helfer stehen in `$helferGenutzt`. |
| `<<kampf "minenOger+minenOger" "Sieg" "Niederlage" "verstaerkung:6:ogerAnfuehrer+minenOger">>` | Verstärkung: In Runde 6 kommen weitere Gegner dazu und schlagen sofort zu. |
| `… "anfuehrer:ogerAnfuehrer" "anfuehrertot:Passage" "aufgabe:Passage">>` | Anführer-Regel: Fällt der Anführer, fliehen die anderen (Passage `anfuehrertot`, sonst Sieg). Steht nur noch er und keine Verstärkung mehr aus, ergibt er sich (Passage `aufgabe`). |
| `<<leihen "saebel">>` / `<<zurueckgeben "saebel">>` | Leihwaffe anlegen bzw. zurückgeben (`saebel`, `knorrenstab`). Die eigene Waffe kommt danach wieder in die Hand. |
| `<<wertplus "st">>` | +1 auf einen Wert (bei 6 gibt es stattdessen einen freien Punkt) |
| `<<angeln>>` | Angel-Minispiel, Fang steht in `$fische` |
| `<<duell "Sieg" "Niederlage">>` | Daumenringen gegen Marcel, wer zuerst 3 Runden gewinnt |
| `<<laden "ration:3 lebenstrank:15">>` | Ladentheke: Gegenstand:Preis, Kaufen-Knopf je Ware (ausgegraut, wenn die Taler nicht reichen) |
| `<<raetsel "echo" "Richtig" "Falsch">>` | Eingabefeld für ein Rätsel. Mehrere Lösungen mit `|` trennen, Artikel und Großschreibung sind egal. Mit `"*"` gilt jede Antwort (z. B. wenn der Spieler seinen Namen nennen soll). |
| `<<schloss "Krone,Rabe,Ähre" "Ähre,Krone" "Richtig" "Falsch">>` | Drehscheiben-Schloss: Jede Scheibe zeigt die Symbole der ersten Liste und dreht sich per Klick weiter. Die zweite Liste ist die richtige Stellung (so viele Scheiben, wie sie Einträge hat). Knopf „Am Hebel ziehen“. |
| `<<ibbo 1>>` / `<<ibbo -2>>` | Ibbos Vertrauen ändern (0 bis 10, steht in `$ibbo`), mit kurzer Einblendung |
| `<<nimmmahlzeit>>` | Nimmt ein Essen aus dem Beutel (z. B. für einen Dieb). Der Name steht danach in `_mahlzeit`, leer, wenn nichts da war. |
| `<<countdown 10 "Passage">>` | Nach 10 Sekunden geht es von selbst zur Passage (nicht im Erzählmodus) |
| `<<portrait "oger">>` | Porträt: `oger`, `troll`, `pirat`, `kapitaen`, `ogerAnfuehrer`, `schattenmagier`, `elster`, `hexe`, `wegelagerer`, `waerter`, `pip`, `fiete`, `jost`, `irrlicht`, `moorschlurfer`, `ratte`, `rattenkoenig`, `ibbo`, `gerlind`, `pilger`, `raeuber`, `raeuberHauptmann`, `grabwaechter`, `zoellner`, `mara`, `malwin`, `wilma`, `hennek`, `jorin`, `tilde`, `bootsmann`, `dorfbuettel`, `spinni`, `lahngbard`, `marcel`, `nini`, `pegel`, `bolle`, `rosalind`, `hechtmaul`, `flusspirat`, `brack`, `vogt`, `grauer`, `dornauer`, `burgwache`, `schattenwesen`, `hedwig`, `bertolt`, `anselm`, `benno`, `veit`, `aschenleser`, `aschenhund` (Wolf und Goblin: `<<wolfbild>>`, `<<goblinbild>>`) |
| `<<gegenstand "messer">>` | Gegenstand geben und als Karte zeigen (`messer`, `ring`, `lederwams`, `lederschild`, `lebenstrank`, `butterbrot`, `zwieback`, `beeren`, `fleisch`, `teddy`, `saebel`, `knorrenstab`, `einhandaxt`, `erz`, `mondsteinring`, `elsterdolch`, `weidenstab`, `dolchpaar`, `moorbrot`, `ration`, `gardeschwert`, `runenstein`, `kieselstein`, `raeucheraal`, `schilfpuppe`, `spinniapfel`, `lahngbardbrief`, `kompass`, `bleiwuerfel`, `verraeterbrief`, `ratsbrief`, `morrowbrief`, `brackschwert`, `bitterwurz`, `rosenfeder`, `pelzmantel`, `kerbholz`, `brueckenschild`, `aschenstab`, `rabendolche`, `morrowbriefe`) |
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
| `<<kapitel 2 "Titel" "duester">>` | Kapitelkopf mit Waldbild (`nacht`, `morgen`, `duester`) oder Stadtbild (`stadt`) |
| `<<stadtbild 33>>` / `<<stadtbild 33 "nacht">>` | Stadtansicht, die Zahl wählt die Variante |
| `<<szene "nacht" 4>>` | Waldbild, die Zahl wählt die Variante |
| `<<bild "moor" 5>>` | Szenenbild: `moor`, `zelle`, `kanal`, `stadt` oder eine Waldstimmung. Geht auch im Kapitelkopf: `<<kapitel 1 "Das Moor" "moor">>` |
| `<<splitter "balkon">>Text<</splitter>>` | Erinnerungssplitter: kursiver Kasten, wird über alle Kreise gespeichert. Jede ID zählt nur einmal. |
| `<<kreisende>>` | Schließt den aktuellen Kreis ab (Gesinnung wird gemerkt) und zeigt den Knopf „Erwachen“, der zum Titelbild führt. Beispiel: Passage „Der Kreis schließt sich“. |
| `<<if $held.kreis gt 1>>` | Text nur ab dem 2. Kreis. `$held.freiesSpiel` ist im freien Spiel wahr. |
| `<<if setup.kreis.hatSplitter("balkon")>>` | Hat der Spieler diesen Splitter in irgendeinem Kreis gefunden? Außerdem: `setup.kreis.nr()`, `setup.kreis.anzahlSplitter()`, `setup.kreis.gesinnungSchnitt()`, `setup.kreis.freischalten()` (freies Spiel). |
| `<<if setup.kreis.aepfel() gte 4>>` | Spinnis Äpfel über alle Kreise: `setup.kreis.aepfel()` (gegessen), `setup.kreis.ibboAepfel()` (an Ibbo gegeben), `setup.kreis.spinniTreffen($held, "ort")` (Begegnung merken, gibt zurück, ob sie neu war), `setup.kreis.spinniTreffenGesamt()`. Plan: STORY.md, Abschnitt 16. |

**Story-Karte:** Die Passagen sind nach Kapiteln gruppiert, ein Block pro Kapitel nebeneinander. Rechts daneben stehen die Startgebiete des 2. und 3. Kreises (Passagen „Kreis 2“ und „Kreis 3“, Tags `kreis-2`, `kreis-3`). Die farbigen Tags `start`, `kapitel-1`, `kapitel-2` … zeigen, wozu eine Passage gehört. Neue Passagen bekommen ihr Tag beim nächsten Einpacken durch Claude automatisch, du kannst es aber auch selbst setzen.

**Abstände:** Leerzeilen musst du nicht zählen. Das Story-JavaScript glättet beim Anzeigen jede Passage: höchstens eine Leerzeile am Stück, keine Leerzeilen am Anfang oder Ende. Zeilen mit `<<set>>`, `<<taler>>` oder leeren `<<if>>`-Zweigen hinterlassen dadurch keine Löcher mehr.

**Bilder:** Später sollen gemalte Bilder (Midjourney) die SVG-Grafiken ersetzen. Die Liste mit Dateinamen und Prompts steht in [BILDER.md](BILDER.md).

**Musik** wird über Passage-Tags gesteuert: `bgm-titel`, `bgm-wald`, `bgm-nacht`, `bgm-meer`, `bgm-stadt`, `bgm-kampf` oder `bgm-stille`. Eine Passage ohne Tag behält die laufende Musik.

**Neue Gegner und Gegenstände** kommen im Story-JavaScript unter `GEGNER` und `GEGENSTAENDE` dazu. Das übernimmt am besten Claude.

**Variablen der Geschichte** (in `StoryInit` vorbelegt): `$aufgabe` (Goblin-Auftrag: 0 nein, 1 angenommen, 2 erledigt, 3 gemeldet), `$met`, `$loran`, `$vogelGeschlagen`, `$dameBeleidigt`, `$skelettBeraubt`, `$tuerEingetreten`; Kapitel 2: `$oger`, `$trollKampf`, `$fische`, `$hilfe` (Deck), `$seil`, `$frage` (Rätsel gelöst), `$daumen`, `$piraten` (`"marine"` oder `"tot"`), `$junge` (Kind auf der Insel gerettet), `$stadt` (Name der Großstadt, Vorgabe „Lanzier“); Kapitel 3: `$gilde` (Spruch fürs Gildenhaus, vom Bettler, von Jost oder von Pip), `$bettlerTipp` (den Bettler wirklich getroffen), `$gildeAngebot` (Auftrag gehört, aber noch nicht angenommen), `$quest` (`"oger"`, `"mord"` oder `"haendler"`; jede Klasse bekommt nur ihre eigene Aufgabe), `$ogertot` / `$ogerlaufen` (Anführer hingerichtet bzw. laufen gelassen), `$ogerfertig`, `$mineBonus` (Optimismus in der Mine), `$schmiedDank`, `$schmiedGemustert` (Schmied hat Magier oder Dieb abgewimmelt), `$ladenBesucht` (Heddas Gemischtwarenladen), `$licht`, `$wz`, `$sz`, `$kz` (Räume der Hütte durchsucht), `$clue` (Hinweise im Mordfall), `$mordSpur`, `$kindweg`, `$mordfertig`, `$vantheimHinweis` (der Gildenmann hat nach Vantheim im Norden geschickt), `$kindgerettet`, `$schattenGefangen`; Sklavenhändler: `$lagerSpaeht` (`false`, `true` oder `"nichts"`), `$gefangeneFrei`, `$elsterBesiegt`, `$haendlerLebend`, `$haendlertot`, `$haendlerErledigt`, `$haendlerfertig`. Startgebiet Magier: `$irrlichter`, `$unke`, `$unkeBuch`, `$unkeBestohlen`, `$unkeGeholfen`, `$jost` (`"freund"`, `"neutral"`, `"feind"`); Startgebiet Dieb: `$pip` (`"freund"`, `"neutral"`, `"kalt"`), `$vorwurf`, `$nagel`, `$charmeVersucht`, `$kanalkinder` (Fiete und die Kanalratten sind Freunde); Kapitel 4: `$ibbo` (Vertrauen 0–10), `$ibboDabei` (Ibbo reist ab Kapitel 5 mit), `$ibboVerletzt`, `$ibboGespraech`, `$ibboImGrab`, `$radGeholfen`, `$pilger` (`"durchschaut"`, `"gefuettert"`, `"abgewiesen"`), `$lagerRaetsel` (Lenes Rätsel, 0–4), `$grabbel` (wie Gundula zurückkam), `$grabbelGetroffen`, `$grabbelTipp`, `$kisteGesehen`, `$kisteGestohlen`, `$raeuberTill` (`"frei"`, `"gerlind"`, `"tot"`), `$huegelgrab`, `$zoellnerFrage`, `$zoellnerFehler`, `$zollhausGesehen`, `$wachstube`; Kapitel 5: `$stunde` (0 bis 8, Sonnenuntergang bei 8), `$senkEmpfang` (`"gut"`, `"boese"`, `"pranger"`), besuchte Orte `$jorinBesucht`, `$stegBesucht`, `$schreinBesucht`, `$brunnenBesucht`, `$wilmaBesucht`, `$grabbelBesucht`, `$sockeBesucht`, Spuren `$spurSandale`, `$spurWachs`, `$wachsGesehen`, `$spurMohn`, `$spurTilde`, `$spurWolle`, `$spurLichter`, `$reim` (Abzählreim gehört), `$losung`, Nebenaufgaben `$hennek`, `$wilma` (`"auftrag"`, `"fertig"`, `"zu"`), `$moorlilie`, `$grabbelFrei`, Versammlung `$anklage` (`"malwin"`, `"wilma"`, `"hennek"`, `"grabbel"`), `$indizien` (ab 3 ist Malwin überführt), `$ueberfuehrt`, Nacht und Turm `$nachtWache`, `$spaet`, `$moorFehler`, `$leise`, `$lieferzettel`, `$kaefigFehler`, `$malwin` (`"gefangen"`, `"geflohen"`), `$kinderFrei`; Kapitel 6: `$lahngbardTot` (im 1. Kreis führt Marcel die Nini), `$abend` (1 oder 2), `$ueberfahrt`, `$spinniK6`, Falschspiel `$wuerfelGesehen`, `$wuerfelSpur`, `$wuerfelFehler`, `$bolle`, `$kombuese`, `$freibier`, `$rosalind` (`"kollegin"`, `"nacht"`), `$rosalindWeg`, `$ibboFluss`, `$kapitaenGespraech`, `$brief`, `$daumen6`, `$grabbelAnBord`, `$grabbelBezahlt`, Moorbruch `$moorbruchBeschrieben`, `$naivPegel`, `$hausBesucht`, `$schleuseBesucht`, Beweise `$spurBett`, `$spurSchleuse`, `$spurKlopfen`, `$spurAnker`, `$niniBestohlen`, `$tafel`, `$niniFrei`, `$pegelErledigt`, `$pegelGestaendnis`, `$kurbel`, Schleuse `$sUT`, `$sOT` (Tore offen), `$sWasser` (`"unten"`/`"oben"`), `$schleuseFehler`, `$hebel`, Hechtschlund `$lied`, `$hechtschlundBeschrieben`, `$kettenfelsBeschrieben`, `$kettenFehler`, `$hechtWeg` (`"kette"`, `"zoll"`, `"pirat"`), `$logbuch`; Kapitel 7: `$k7Klasse`, Lager `$lagerK7Beschrieben`, `$torGeruecht`, `$tillK7`, `$tillHilft`, `$rabenbartK7` (`"besiegt"`, `"verloren"`, `"geflohen"`, `"abgelehnt"`, `"verbuendet"`), `$spinniK7`, `$grabbelK7`, `$grabbelK7Mit`, `$verrat` (böser Zweig), `$k7Eingang`, `$moral` (Optimistisch), Krieger `$kuno`, `$welle`, `$wahl`, `$hornFehler`, `$sturmRichtig`, `$sturHeld`, `$mauerGehalten`, Magier `$runenkammerBeschrieben`, `$tagebuch`, `$kerzeAus`, `$runenFehler`, `$runenAn`, `$kammerWeg`, Dieb `$rosalindDabei`, `$kellerBeschrieben`, `$frachtbrief`, `$grauerMantel`, `$losungFehler`, `$brunnenschluessel`, für alle `$k7Haupt` (Hauptaufgabe der Klasse erledigt), `$nordstollen`, `$burghofBeschrieben`, `$bitterwurz`, `$vogtWach`, `$malwinK7`, `$malwinTipp`, `$kartenkammer`, Finale `$brackHilft`, `$vorsprung` (`"ja"`, `"probe"`, `"spaet"`), `$graueBesiegt`; Kapitel 8: `$k8Klasse`, Kaltbrunn `$gasthausK8Beschrieben`, `$wetteStand` (gelöste Rätsel der Wette, 0–3), `$wetteFehler`, `$hedwigHinweis`, `$bertolt` (`""`, `"getroffen"`, `"fertig"`), `$bertoltBeutel`, `$kerbholz` (Läutzeichen bekannt, unabhängig vom Gegenstand), `$k8Geschlafen`, Bibliothek `$bibliothekBeschrieben`, `$anselmGetroffen` (öffnet die Klassenwege), `$bennoFrei`, `$bennoHilft` (Hilfsbereit: Benno löst das Klassenrätsel), `$kartensaalK8`, `$aschenstiege` (Fluchtweg bekannt), `$kettenbuch`, `$eidGelesen`, `$spinniK8`, `$k8Verrat` (`""`, `"umkehr"`, `"mit"`), `$k8Haupt` (`"krieger"`, `"magier"`, `"dieb"`, sobald man oben ist), Krieger `$brueckeBeschrieben`, `$brueckeReihe` (0–4), `$brueckeFehler`, `$hundTot`, Magier `$siegeltuerBeschrieben`, `$seiteKamin`, `$seiteRegal`, `$seitePult`, `$siegelFehler`, Dieb `$aufzugBeschrieben`, `$aufzugFehler`, `$korbOben`, Finale `$archivBeschrieben`, `$briefeGelesen`, `$veitBesiegt`, `$flucht` (`"stiege"`, `"korb"`, `"bruecke"`, `"treppe"`); Spinni: `$ibboApfel` (Äpfel, die Ibbo in diesem Durchgang bekommen hat); `$erwachen` (wo man erwacht ist: „im Wald“, „im Moor“, „in einer Gefängniszelle“). Werte des Helden stehen in `$held` (z. B. `$held.name`, `$held.gesinnung`, `$held.taler`).

**Der Kreis:** Das Spiel merkt sich im Browser, wie oft man es schon durchgespielt hat (unabhängig von Spielständen). Kreis 1: Krieger, Kreis 2: Magier, Kreis 3: Dieb, danach bleibt es beim Dieb. Die anderen Klassen sind in der Charaktererstellung verschlossen. Ab Kreis 2 gibt es einen Nachhall (+1 auf den Hauptwert der vorigen Klasse), Gegner haben +15 % bzw. +30 % LP und +1 bzw. +2 Angriff, Proben sind 1 bzw. 2 schwerer. Im freien Spiel ist alles frei wählbar und normal schwer. Auf dem Titelbild setzt „Alle Kreise vergessen“ alles zurück.

## Bekannte Grenzen

- Die Musik ist synthetisch (Retro/Ambient). Für die fertige Version kann man sie behalten oder durch eingespielte Stücke ersetzen.
- Gespeichert wird beim Betreten einer Passage. Wer mitten im Kampf lädt, beginnt den Kampf von vorn.
- Nach einer Niederlage springt „Noch einmal versuchen“ an den Anfang des Kampfes zurück, mit den Lebenspunkten von damals.
- Wo das Original Lücken hatte, steht „Hier geht es bald weiter“: Kapitel 4 und die Nebenschächte der Mine.
