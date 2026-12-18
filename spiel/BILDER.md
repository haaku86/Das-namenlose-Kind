# Bilder für Midjourney

Diese Liste wächst mit jedem Kapitel. Die Bilder werden erst erzeugt, wenn das Spiel fertig ist, in einem einzigen „Bildermonat“. Bis dahin zeigt das Spiel die gezeichneten SVG-Grafiken.

**Für Spieler: enthält Spoiler.**

---

## So läuft der Bildermonat

1. **Stil festlegen (erste Tage):** Den Stilblock unten mit 3–5 Probebildern testen (Vorschlag: `kopf-erwachen`, `portrait-ibbo`, `portrait-spinni`). Gefällt ein Ergebnis, dessen Stil-Code bzw. Bild als `--sref` merken und in **allen** Prompts statt `STIL` einsetzen.
2. **Figuren festlegen:** Für jede wiederkehrende Figur zuerst das Porträt erzeugen. Dieses Bild dann als `--oref` (Figurenreferenz) in allen Szenen benutzen, in denen sie vorkommt (statt `REF-IBBO` usw.).
3. **Liste abarbeiten:** Von oben nach unten. Jedes fertige Bild unter dem angegebenen **Dateinamen** in `spiel/bilder/` ablegen (PNG oder JPG reicht, Claude verkleinert und wandelt in WebP um).
4. **Claude baut ein:** Liegt ein Bild im Ordner, zeigt das Spiel es an; fehlt eins, erscheint weiter die SVG-Grafik. Es geht also nichts kaputt, wenn ein Bild fehlt.

Abo-Hinweis: Im Basic-Abo sind nach Stand Ende 2026 rund 200 Generierungen im Monat drin. Für die ganze Liste mit Nachbesserungen ist das knapp; für diesen einen Monat ist das Standard-Abo (unbegrenzt im langsamen Modus) entspannter. Preise und Nutzungsrechte vorher selbst prüfen.

---

## Feste Regeln für alle Bilder

- **Der Held wird nie von vorn gezeigt.** Der Spieler wählt Namen, Geschlecht und Klasse selbst, und das Kind ist „namenlos“. Wenn der Held im Bild ist, dann von hinten, als Silhouette oder nur Hände und Füße.
- **Kein Text im Bild** (Midjourney malt sonst Fantasie-Buchstaben).
- **Formate:** Szenen und Kapitelköpfe `--ar 3:1` (breites Band), Titelbild `--ar 5:2`, Porträts und Gegner `--ar 1:1`.
- **Porträts:** Brustbild, Blick zum Betrachter, schlichter, dunkler, leicht verschwommener Hintergrund, damit alle Porträts zusammenpassen.

### Stilblock (in jeden Prompt, steht unten schon drin)

```
painted storybook illustration for a dark fairy-tale gamebook, muted earthy palette, soft directional light, visible brushwork, gentle film grain, melancholic but warm --no text, letters, watermark, signature, frame, border --sref STIL --v 7
```

---

## Figurenbögen (immer gleich beschreiben)

| Figur | Feste Beschreibung (englisch, für die Prompts) |
|---|---|
| Ibbo | small old cartographer, wild snow-white hair sticking out in all directions, fluffy white beard, round spectacles with very thick lenses, ink-stained fingers, patched brown coat full of rolled maps |
| Spinni Immerfroh | young woman in her mid-twenties, honey-blond long hair with one fresh green leaf tangled in it, bright green eyes, freckles, a warm smile that is just a little too wide, simple linen dress and apron, basket of glossy red apples |
| Gerlind | weathered caravan master, woman in her fifties, dark braided hair, scar across one cheek, leather coat, whip at her belt, hard but fair eyes |
| Mutter Unke | ancient swamp witch, wrinkled skin with a greenish tint, wart on the nose, crooked pointed hat, a fat toad on her shoulder |
| Fährmann Jost | grumpy ferryman, sunburnt, broad, grey stubble beard, wool cap, fishing line wrapped around his hand |
| Der alte Pip | toothless old prison thief, scrawny, mischievous grin, ragged blanket around his shoulders |
| Fiete | street girl of about twelve, leader of the sewer kids, wild copper-red hair, soot on her face, oversized coat, fierce eyes |
| Tilde | small girl of about seven, bright red hair in messy braids, suspicious serious stare, holding a doll made of reeds |
| Mara | tiny hunched old village elder, one eye milky white, the other sharp, dark hooded shawl, walking stick |
| Bruder Malwin | round-faced friendly monk, rosy cheeks, brown hood, honey-coloured candle in his hands, smile that does not reach his eyes |
| Wilma | tall thin old herb woman, like a heron, waist-long white hair, green eyes, bundles of herbs, three cats |
| Hennek | peat cutter with shoulders like an ox, mud up to his hips, dark beard, spits into the water |
| Jorin | grieving fisherman, weathered face, brown hair and beard, red eyes from not sleeping |
| Morrow, der Schattenmagier | grey sunken face under a dark hood, eyes glowing in the same green as his candles, thin polite smile |
| Die Elster | lean female bodyguard, black and white clothes like a magpie, two daggers, cold amused look |
| Kapitän Lahngbard | gruff old river captain, completely bald head, weathered face, grey stubble, heavy dark coat, pipe in the corner of his mouth, eyes squinting at the river |
| Marcel | young first mate in his twenties, lanky and strong, rolled-up sleeves, tousled brown hair, cheeky grin; in the 1st circle wearing a captain's cap that is far too big for him |
| Nini Lahngbard | sharp-faced old lock keeper, an enormous mountain of grey-white curls sticking out in all directions, bright angry eyes, apron with keys |
| Pegel | big brute with a bull neck, fists like hams, false friendly grin, wool vest |
| Bolle | fat ship's cook with a white cap, rosy cheeks, apron full of stains, shifty eyes, dice in his hand |
| Madame Rosalind | elegant older lady in a violet dress, dark red hair, feathered hat, rings on every finger, amused knowing smile |
| Hechtmaul | river pirate chief, wide hat, bushy beard, scar across his face, iron hook instead of a hand, toothy grin like a pike |
| Hauptmann Wendel Brack | tired fortress captain in his fifties, grey stubble beard, one bloodshot eye, dented steel cap, scar on the cheek, heavy cloak over chain mail |
| Sigwin, der Graue | tall gaunt counsellor in a plain grey robe and hood, face pale grey like cold ash with fine cracks, soft friendly smile, faint green glow in the eyes, a lantern with a green candle |
| Vogt Ottmar | frail old lord asleep in a big bed with faded curtains, white hair and beard, thin hands on the blanket |
| Till | lanky stable boy of sixteen, limping, proud wisp of a beard, pitchfork, honest eyes |
| Lina und Mats | a girl of seven with crooked self-made braids and a red ribbon, a serious fisher boy of nine; both pale and drowsy |
| Bruder Anselm | ancient blind librarian of 108, skin like parchment, milky white eyes, long thin white beard, brown monk's habit with a hood, fingers resting on a book with raised letters |
| Benno | lanky librarian's apprentice of sixteen, messy copper-brown hair, ink on his fingers, oversized grey scholar's smock, a huge dictionary in his arms |
| Hedwig Kranich | lean innkeeper in her fifties, round spectacles, a pencil behind each ear, grey-brown hair in a bun, apron over a dark dress, sharp but kind eyes |
| Bertolt | fat carter with a red nose and a battered felt hat, brown beard, sheepskin coat, a notched tally stick hanging from his belt |
| Veit, der Aschenhüter | tall gaunt scholar in a grey cowl with a silver border, a mask of ash and wax covering his face, only the eyes free, red-rimmed from reading |
| Graue Leser | scholars in grey cowls with masks of ash and wax, long knives, ink-stained fingers |
| Wim und Hanne | a shepherd boy of eight with a woollen cap, a miller's daughter of ten with flour on her apron; both scared and tired |
| Der blasse Junge | a pale, quiet boy of about seven with dark hair falling into his forehead, arms around his knees, calm eyes that seem to have waited for a long time; always half in shadow |
| Ottokar Pfand, der Pfandmeister | thin dry pawnbroker in his sixties, jeweller's loupe in one eye, thin smile, thinning dark hair combed flat, a heavy gold ring on his thumb, black waistcoat with a watch chain |
| Wanda Kiel | broad smuggler innkeeper in her forties, black eye patch, forearms like a blacksmith, blue headscarf, dirty rag over her shoulder |
| Rubina | courtesan in a cherry-red dress, black curls, practised charming smile, a small red lantern beside her |
| Krals Leute | broad thugs with clubs, red headscarves, a small red anchor tattooed on the back of the hand |
| Der alte Matthes | very old beggar wrapped in a blanket on the bottom step of a white staircase, grey hood, white beard, gentle cloudy eyes, a hat in front of him |
| Motte | street girl of about eleven, oversized purple cap falling over her eyes, patched coat, arms crossed like an adult |
| Rudger Eisenhand | old guard captain with a big white moustache, faded blue-and-gold uniform coat with polished buttons, blue helmet, hands that could bend horseshoes |
| Meister Quirin | old royal clockmaker frozen halfway inside a shimmering wall, only one arm with brass buttons sticking out, holding chalk; the face behind blurred, a loupe in front of one eye, mouth open as if calling |
| Ilse | quick scribe in her forties, hair in a tight bun, spectacles, dark dress with a large round brass brooch over the heart |
| Der Kämmerer | ancient courtier in a dusty velvet coat a hundred years out of fashion, silver chain with a key, white hair and beard, moving very slowly, dust trickling from his shoulders |
| Ebba, Lorenz und Fritzi | a girl with braids, a boy with a cap, a tiny child sucking its thumb; tied up, frightened |
| Dein Spiegelbild | the hero's own reflection stepping out of a tall mirror in a black wooden frame, seen only as a silvery figure with cracks of light, face hidden in the glare, eyes much older than the body |
| Fenn (Kapitel 12, der Junge im Spiegel) | same pale boy as above, now standing upright in an oversized white shirt, the player's face but younger, large calm grey-blue eyes, faintly translucent like a reflection; after he gets his name back: rosy cheeks and a tear at the elbow of his shirt |
| Morrow (Kapitel 11, sein eigener Leib) | impossibly ancient man, skin thin as paper held against a lamp, beard down to his knees, grey hood, glowing green eyes, a small hourglass on a chain around his neck with sand running upwards, a loving smile |
| Kalle | boy of about ten from the slums, red hair, freckles, gap-toothed grin, white linen shirt much too clean for him |
| Der Eiserne Seneschall | huge empty suit of black plate armour, bucket-shaped helmet with faint green light behind the visor, a two-handed sword as long as a child |
| Die Hofdame Mathilde | pretty court lady in pink silk, curls like wood shavings, cherry-red lips, a love letter pressed to her chest, frozen mid-sigh |
| Meister Oswald Fink | old royal cartographer frozen at his desk, quill on the paper, an empty stool beside him |

---

## Titelbild

| Datei | Format | Wo |
|---|---|---|
| `titel.webp` | 5:2 | Titelbildschirm |

```
a lone small figure seen from behind standing at the edge of a dark forest at night, huge old trees, moonlight through mist, a faint trail leading into the woods, sense of a forgotten name, painted storybook illustration for a dark fairy-tale gamebook, muted earthy palette, soft directional light, visible brushwork, gentle film grain, melancholic but warm --ar 5:2 --no text, letters, watermark, signature, frame, border --sref STIL --v 7
```

---

## Kapitel 1: Erwachen (Kreis 1)

| Datei | Wo (Passage) | Prompt (Stilblock wird angehängt) |
|---|---|---|
| `kopf-erwachen.webp` | Kapitel 1 | view from the forest floor looking straight up into dense swaying tree crowns, early morning light, an ancient tree beside with something carved into its bark |
| `szene-morgen-23.webp` | „Ich gehe einfach weiter geradeaus“, „Ich mache mich wieder auf den Weg zum Meer“ | the dense forest breaking open onto a sunny dirt road through fields, morning, hopeful mood |
| `szene-nacht-31.webp` | „Ich folge weiter dem Trampelpfad“, „Ich mache für einen Moment die Augen zu“ | a tiny dark hunter's hut on the horizon at dusk, no light in the windows, owl on a branch, moonrise |
| `szene-nacht-37.webp` | „Ich folge dem Trampelpfad weiter nach rechts“ | narrow forest trail at night, bush full of dark berries by the path, cold blue moonlight |
| `szene-morgen-41.webp` | „Ich gehe durch den Bergpass“ | stepping out of a narrow rocky mountain pass into bright daylight, a small lively village with market stalls below |
| `szene-duester-53.webp` | „Ich gehe weiter zur Goblin-Höhle“ | small gloomy wood at the foot of a cliff, a cave entrance hidden behind bushes, overcast |
| `szene-duester-59.webp` | „Ich gehe in die Höhle“ | inside a filthy goblin cave, torchlight, bones and junk, smoky air, menacing shadows |
| `szene-nacht-67.webp` | „Eine Gestalt am Fußende“ | a dark figure in a long leather coat and scarf standing silently at the foot of a bed in a small inn room at night, only moonlight, unsettling |
| `szene-morgen-71.webp` | „Zum nächsten Morgen“ | simple inn room in the morning, unmade bed, sunlight through a small window, dust in the air |

Gegner (Kampfbilder, `--ar 1:1`):

| Datei | Prompt |
|---|---|
| `gegner-wolf.webp` | gaunt grey wolf snarling, low stance, glowing eyes, dark forest background |
| `gegner-goblin.webp` | scrawny green goblin with a rusty knife, ugly grin, dirty rags, cave background |
| `gegner-goblin-wuetend.webp` | the same goblin furious, screaming, veins bulging, red-tinted light |

---

## Kapitel 2: Der Weg zum Meer (Kreis 1)

| Datei | Wo | Prompt |
|---|---|---|
| `kopf-der-weg-zum-meer.webp` | Kapitel 2 | gravel road winding over green hills towards a distant sea on the horizon, morning, wide and open |
| `szene-duester-37.webp` | „Ich folge dem Leuchten in den Wald“ | pitch-dark misty forest, a warm honey-coloured glow between the trunks, bitterly cold, enchanting and dangerous |

Porträts: `portrait-oger`, `portrait-troll` (tree troll: troll made of bark and roots, mossy), `portrait-pirat`, `portrait-kapitaen` (pirate captain, eye patch, black beard, tricorn hat). Prompt-Muster für Porträts siehe unten.

---

## Kapitel 3: Die Großstadt (Kreis 1, Anschluss für alle Kreise)

| Datei | Wo | Prompt |
|---|---|---|
| `kopf-die-grossstadt.webp` | Kapitel 3 | huge crowded medieval market square, big banners, fire breathers and sword jugglers, wooden market carts, overwhelming |
| `stadt-33.webp` | Stadtmitte | the same market square calmer, a lute player, a fire breather making children shriek |
| `stadt-71-nacht.webp` | „Zum Lagerhaus am Hafen“ | harbour at night, water slapping the quay wall, a warehouse marked with a red anchor, a drunk sailor staggering out of a tavern |

Porträts: `portrait-ogerAnfuehrer`, `portrait-schattenmagier` (Morrow, siehe Figurenbogen), `portrait-elster`.

---

## Startgebiet Kreis 2: Moor und Fluss (Magier)

| Datei | Wo | Prompt |
|---|---|---|
| `kopf-das-moor.webp` | Kreis 2 | lying half in a muddy puddle in a grey swamp, low heavy sky, reeds, fog |
| `bild-moor-33.webp` | „Ich gehe auf den Turm zu“ | ancient crooked tower overgrown with moss in the fog, green light from a tiny top window |
| `kopf-der-fluss.webp` | „Zur Krötenfurt“ | a wide river coming out of the forest, ferry landing with a small wooden barge |
| `bild-morgen-61.webp` | „Auf dem Fluss“ | barge gliding down a calm river past meadows, forests and small villages, peaceful |
| `stadt-37.webp` | „Ankunft am Flusstor“ | a giant walled city, the river running through a great gate into the city, boats crowding on both sides, late afternoon |

Porträts: `portrait-hexe` (Mutter Unke), `portrait-jost`, `portrait-wegelagerer`, Gegner `gegner-irrlicht` (will-o'-the-wisp, cold blue flame with a sly face), `gegner-moorschlurfer` (lumbering swamp creature of mud and reeds, snoring).

---

## Startgebiet Kreis 3: Zelle und Kanäle (Dieb)

| Datei | Wo | Prompt |
|---|---|---|
| `kopf-die-zelle.webp` | Kreis 3 | damp prison cell, wet straw, a rat scurrying away, iron-bound oak door, faint light from a grate |
| `bild-zelle-13.webp` | „In der Zelle“ | the same cell, an old man snoring under a blanket in the corner, rusty lock |
| `kopf-die-kanaele.webp` | „In die Kanäle“ | maze of vaulted brick sewer tunnels, rushing water, dripping, torch light |
| `stadt-41.webp` | „Unter dem Fischmarkt“ | narrow alley behind a fish stall in bright daylight, a fishmonger staring, an open sewer grate |

Porträts: `portrait-waerter`, `portrait-pip`, `portrait-fiete`, Gegner `gegner-ratte`, `gegner-rattenkoenig` (rat king: three rat heads grown together, six red eyes, yellow teeth).

---

## Kapitel 4: Die Handelsstraße

| Datei | Wo | Prompt |
|---|---|---|
| `kopf-die-handelsstrasse.webp` | Kapitel 4 | crowded north gate of a city, six heavy covered wagons with wheels as tall as a man, oxen, shouting drivers |
| `szene-morgen-47.webp` | „Die Karawane bricht auf“ | caravan on a wide dusty road north past wheat fields and windmills, children running beside the wagons |
| `szene-nacht-52.webp` | „Das erste Lager“ | wagons in a circle at sunset, oxen in the middle, three campfires, stew pots |
| `szene-nacht-53.webp` | „Die erste Nacht“ | view from under a wagon at night, dying campfires, sleeping oxen, stars |
| `szene-duester-54.webp` | „Der Hohlweg“ | narrow sunken road between steep thorny banks, wagons in single file, ambush feeling |
| `szene-morgen-55.webp` | „Am Hügelgrab“ | big grassy burial mound beside the road, entrance of carved stones half overgrown, a royal crest above it (tower with a crown) |
| `szene-duester-56.webp` | „Die Königsbrücke“ | gigantic gorge with fog like milk below, a white stone arch bridge with a gatehouse whose face is carved in stone |
| `szene-duester-57.webp` | „Über die Königsbrücke“ | the last wagon crossing the bridge, the drawbridge behind rising, fog below |

Porträts: `portrait-ibbo`, `portrait-gerlind`, `portrait-pilger` (grey hooded pilgrim with staff and empty bowl, something false about him), `portrait-raeuber`, `portrait-raeuberHauptmann` (Rabenbart: bull of a man, pitch-black beard, war hammer shaped like a raven's beak), `portrait-grabwaechter` (skeleton guard in a rusty helmet, pale blue glowing eyes), `portrait-zoellner` (stone toll-keeper face in the bridge, golden glowing eyes, crown of stone, cracks).

---

## Kapitel 5: Senkwasser

| Datei | Wo | Prompt |
|---|---|---|
| `kopf-senkwasser.webp` | Kapitel 5 | swamp village on stilts, black wooden huts with reed roofs, walkways over the water like a spider web, thick fog between the poles |
| `szene-duester-63.webp` | „Der Dorfplatz von Senkwasser“ (Abend) | red sunset behind the reeds, villagers with torches coming over the walkways to the square, storm bell |
| `bild-moor-62.webp` | „Der Dorfplatz von Senkwasser“ | wooden plank square in the swamp village, storm bell hanging from an oak gallows, a pillory, a fish cage with someone crouching inside |
| `bild-moor-64.webp` | „Zur Krötensenke“ | hollow full of water and thousands of toads on every stone, a white lily glowing in the middle |
| `szene-duester-65.webp` | „Die Dorfversammlung“ | whole village gathered on the square at night, hissing torches in the fog, angry faces, an old woman with her head held high between two guards |
| `szene-nacht-66.webp` | „Der Moorpfad“ | open moor at night, no path, tussocks and half-sunk planks, black water, fog so thick you can barely see your hand, faint will-o'-the-wisps |
| `bild-moor-67.webp` | „Der Senkturm“ | wide black water, in the middle a crooked tower so slanted it seems to lie down, lower floors sunk into the moor, a light in a window |
| `szene-morgen-68.webp` | „Morgen in Senkwasser“ | dawn at the jetty, the whole village waiting, a fisherman jumping into the water to lift his little daughter from a boat |

Porträts: `portrait-mara`, `portrait-malwin`, `portrait-wilma`, `portrait-hennek`, `portrait-jorin`, `portrait-tilde`, `portrait-bootsmann` (man in grey wool with a red anchor stitched on, crossbow), `portrait-dorfbuettel` (village constable with a club). Gegner nutzen dieselben Porträts.

---

## Kapitel 6: Der Fluss und die MS Nini

| Datei | Wo | Prompt |
|---|---|---|
| `kopf-der-fluss-und-die-ms-nini.webp` | Kapitel 6 | a wide brown river with reed islands and herons, a black wooden jetty, a two-masted ship far too big for the river scraping around the bend |
| `szene-morgen-72.webp` | „An Bord der MS Nini“ (1. Abend) | evening on the deck of a two-masted river ship, sailors playing dice on a barrel, a lantern, reeds gliding past, warm golden light |
| `szene-nacht-73.webp` | „An Bord der MS Nini“ (2. Abend) | the same ship deck at night, the river between dark rocks, lanterns swinging, a quiet crew |
| `szene-nacht-74.webp` | „Die erste Nacht an Bord“ | hammocks below deck, snoring sailors, a herring barrel, moonlight through a hatch |
| `bild-moor-75.webp` | „Moorbruch“ | an old stone weir across a river, a long lock chamber of grey stones with two huge wooden gates, a lock keeper's house with green shutters, a round tower on the weir |
| `szene-duester-76.webp` | „Der Hechtschlund“ | narrow river gorge between black cliffs, a heavy iron chain stretched across the water, pirate boats with torches, a winch on a rock |
| `szene-duester-77.webp` | „Graufels in Sicht“ | a grey fortress on a rock above the river at dusk, hundreds of camp fires and tents of a besieging army around it, smoke |

Porträts: `portrait-lahngbard`, `portrait-marcel`, `portrait-nini`, `portrait-pegel`, `portrait-bolle`, `portrait-rosalind`, `portrait-hechtmaul` (alle siehe Figurenbögen), `portrait-flusspirat` (river pirate with a knife between his teeth, wet clothes, pike tattoo). Gegner `pegel`, `flusspirat` und `hechtmaul` nutzen dieselben Porträts.

---

## Kapitel 7: Die Grenzfeste Graufels

| Datei | Wo | Prompt |
|---|---|---|
| `kopf-die-grenzfeste-graufels.webp` | Kapitel 7 | a border fortress of grey stone on a cliff, walls as high as the rock face, a keep like a raised finger, a banner with a tower and a key, a besieging army in the valley below, grey sky |
| `szene-duester-82.webp` | „Das Lager der Dornauer“ | mercenary siege camp at dusk, hundreds of tents, yellow banners with a black boar, camp fires, a catapult; in the middle a lone ancient apple tree with a rusty helmet grown into its bark |
| `szene-nacht-83.webp` | „Das Tor in der Nacht“ (böser Zweig) | a low water gate with an iron portcullis right above a dark river at night, black boats full of soldiers waiting, a green light in a tower window above |
| `szene-duester-84.webp` | „Graufels fällt“ | a fortress at sunrise with a yellow boar banner on the keep, smoke over the walls, footprints in fresh snow leading north into the mountains |
| `szene-nacht-85.webp` | „Am Wassertor“ | the water gate of a fortress at night, soldiers carrying sacks from small boats, a sergeant with a torch |
| `szene-nacht-86.webp` | „Auf der Mauer“ | defenders on a battlement at midnight, spears and torches, siege ladders hitting the wall, a faint green light in the keep window |
| `szene-nacht-87.webp` | „Der Schmugglerstollen“ | a low flooded smugglers' tunnel behind a curtain of ivy, knee-deep black water, a woman in a dark cloak with a violet hem holding onto someone's belt |
| `szene-duester-88.webp` | „Im Burghof von Graufels“ | crowded castle courtyard with refugees, goats and sleeping soldiers, an old well with a stone roof, a huge foundation stone with three dates at the foot of the keep |
| `szene-nacht-89.webp` | „Der Brunnenkeller“ | damp vault around a well shaft, straw on the floor, two wooden bowls, a red hair ribbon, a hidden stone door ajar |
| `szene-morgen-90.webp` | „An der Nordpforte“ | a small iron door in a mountain at dawn, a snowy path north into the fog, a grey-robed man kneeling in the snow, two children on ropes, a lantern with a green flame |
| `szene-morgen-91.webp` | „Sonnenaufgang über Graufels“ | sunrise over a grey fortress, the besieging army striking its tents, a woman in violet holding a sleeping girl on a river jetty |

Porträts: `portrait-brack`, `portrait-grauer`, `portrait-vogt` (alle siehe Figurenbögen), `portrait-dornauer` (mercenary with a brass helmet and yellow tabard with a black boar), `portrait-burgwache` (servant of the counsellor in a grey hooded cloak with a halberd), `portrait-schattenwesen` (a shape of grey smoke with shoulders and a face without eyes, green glow). Gegner `dornauer`, `burgwache`, `schattenwesen` und `grauer` nutzen dieselben Porträts. Rabenbart, Rosalind, Malwin und Spinni haben schon Porträts.

---

## Kapitel 8: Die Bibliothek der Asche

| Datei | Wo | Prompt |
|---|---|---|
| `kopf-die-bibliothek-der-asche.webp` | Kapitel 8 | a burnt tower of scholars in the snowy mountains, black window holes, pages drifting in the wind like ash |
| `szene-nacht-93.webp` | „Zur letzten Seite“ | a cosy mountain inn at night that looks like a library, charred books on every wall, an open atlas on the counter used as a beer mat, woodcutters at tables, a fire |
| `szene-duester-94.webp` | „Vor der Bibliothek der Asche“ | a black burnt tower of seven storeys on a cliff above a snowy village, snow falling into empty windows, graves with crooked stones in the courtyard, a basket on a rope over the abyss, a green light in the top window |
| `szene-nacht-95.webp` | „Die Aschenbrücke“ | a narrow stone bridge over a deep foggy gorge at night, the floor made of carved stone plates three abreast, many plates missing, at the far end something like a heap of ash breathing with glowing embers |
| `szene-duester-96.webp` | „Die Siegeltür“ | a spiral staircase ending at a door of black iron with a large grey wax seal, ash on the iron forming old curly letters, a magician's hand glowing faintly |
| `szene-nacht-97.webp` | „Der Lastenaufzug“ | a wooden beam over an abyss at night, a big bread basket hanging on a rope that reaches up to a hatch in a burnt tower, a bell rope with a wooden handle, a lone cap lying in the snow |
| `szene-nacht-98.webp` | „Im Siegelarchiv“ | a round archive at the top of a burnt tower, no roof, stars and falling snow, full shelves of grey leather books, a lantern with a green flame on a lectern, an iron book cage with children under a blanket, one pale boy apart in the shadow |
| `szene-nacht-99.webp` | „Mit der Auswahl nach Norden“ (böser Zweig) | a sled on a snowy mountain pass at dawn, a grey-robed man on the driver's seat next to a hooded figure seen from behind, children under furs in the back, a little girl with crooked braids looking back |
| `szene-nacht-100.webp` | „Die Bibliothek brennt“ | a burning library at night, green and orange flames eating the shelves, smoke rising through an open roof, sparks flying into the dark sky |
| `szene-morgen-101.webp` | „Asche im Schnee“ | dawn in the snow before a tower burning like a torch, villagers with useless buckets, an old blind monk wrapped in a blanket sitting on a gravestone, two children and a carter's sled |
| `kopf-die-unterstadt-von-vantheim.webp` | Kapitel 9 (Kopf steht schon) | the lower town of a great old city at night, canals and arches below towering palace walls, lanterns reflected in black water |

Porträts: `portrait-hedwig`, `portrait-bertolt`, `portrait-anselm`, `portrait-benno`, `portrait-veit`, `portrait-aschenleser` (alle siehe Figurenbögen), `portrait-aschenhund` (a huge hound made of moving grey ash like fur, glowing ember eyes, sparks when it breathes, cracks with orange light). Gegner `aschenleser`, `aschenhund` und `veit` nutzen dieselben Porträts. Sigwin und Spinni haben schon Porträts.


---

## Kapitel 9: Die Unterstadt von Vantheim

| Datei | Wo | Prompt |
|---|---|---|
| `kopf-die-unterstadt-von-vantheim.webp` | Kapitel 9 | siehe Tabelle Kapitel 8. Dazu im Text: a white city on a hill in a lake, frozen in time, pigeons hanging motionless mid-flight, flags blowing without wind, the air shimmering around the hill like over hot stone |
| `szene-nacht-103.webp` | „Die Unterstadt von Vantheim“ | a town on stilts and boats at the foot of a frozen white city at night, plank bridges criss-crossing canals, countless lanterns, smugglers unloading crates, children fishing for coins, nobody looking up |
| `szene-nacht-104.webp` | „Zur Alten Garde“ | a tavern built against a shimmering invisible wall, the back wall fading into the shimmer, old men in faded blue-and-gold uniforms with polished buttons at a long table, one big man with a white moustache offering his thumb for thumb wrestling |
| `szene-duester-105.webp` | „Das Gardetor“ | a narrow iron postern with moss on its rivets in an old city wall next to a huge canal gate, a small hatch with a bronze speaking trumpet, three arrow slits above |
| `szene-nacht-106.webp` | „Der stehende Uhrturm“ | a clock tower standing half inside a shimmering wall, the lower half mossy and dirty, the upper half gleaming as if polished yesterday, the bell hammer frozen mid-strike; inside an old arm sticking out of the shimmer, writing with chalk on a wall full of writing |
| `szene-nacht-107.webp` | „Die drei Schreiber“ | view from a rooftop through a large window into a stone pawnshop at night, three scribes at three desks, a thin man with a loupe in the background before an iron door |
| `szene-duester-108.webp` | „Das Gewölbe des Pfandmeisters“ | a vault full of shelves with unclaimed pawned things, a wooden horse, spectacles, children's shoes, a black iron safe with four picture dials, an ancient ledger thick as a loaf of bread on a lectern |
| `szene-nacht-109.webp` | „Der Kämmerer verneigt sich“ | a white stone quay in a dark canal basin at midnight, a flat barge with a red anchor, an ancient courtier in dusty velvet bowing deeply on the lowest step of a staircase leading up into a shimmering wall, a hooded figure seen from behind |
| `kopf-die-stehende-stadt.webp` | Kapitel 10 | siehe Tabelle Kapitel 10 |

Porträts: `portrait-pfandmeister`, `portrait-wanda`, `portrait-rubina`, `portrait-kralsmann`, `portrait-matthes`, `portrait-motte`, `portrait-rudger`, `portrait-quirin`, `portrait-ilse`, `portrait-kaemmerer` (alle siehe Figurenbögen). Gegner `kralsmann` und `pfandmeister` nutzen dieselben Porträts. Im Uhrturm kämpft ein Grauer Leser (`portrait-aschenleser`), im Verrat-Zweig Sigwin (`portrait-grauer`).

---

## Kapitel 10: Die stehende Stadt

| Datei | Wo | Prompt |
|---|---|---|
| `kopf-die-stehende-stadt.webp` | Kapitel 10 | a white palace city frozen at midnight, snowflakes hanging motionless in the air, a swarm of pigeons frozen mid-flight, a thousand torches with flames like yellow glass |
| `szene-nacht-111.webp` | „Der Platz der Tausend Fackeln“ | a huge square full of frozen people holding torches with glass-like flames, all looking up at a palace balcony where an old man in grey reads from a scroll beside guards, an empty gap in the middle of the balcony, snow hanging in the air |
| `szene-duester-112.webp` | „Das Torhaus“ | a palace gate with a portcullis frozen half down, four guards frozen around a barrel playing dice, the dice hanging in the air, four round stone posts with iron rings before the gate |
| `szene-nacht-113.webp` | „Der Turm des Hofmagiers“ | a labyrinth of hundreds of mirrors in silver, wood and gold frames, ghostly figures of the past moving inside the mirrors, a brass plaque with mirrored writing |
| `szene-duester-114.webp` | „Die Dienerstube“ | a long warm servants' hall, servants in blue livery frozen at supper with spoons halfway to their mouths, a sour old head servant pointing at a boy, a key board with five keys beside a dark door |
| `szene-nacht-115.webp` | „Im Palast“ | a vast palace hall with chandeliers whose candle flames hang like yellow drops, frozen courtiers, a page running up a staircase, a tall white double door at the end with a faint green light beneath it |
| `szene-duester-116.webp` | „Die Galerie der jungen Könige“ | a long narrow gallery, life-size portraits of kings in heavy gold frames: one old bearded king, then boys and young men with the same cool knowing eyes, at the end a frame covered with a black cloth |
| `kopf-morrow.webp` | Kapitel 11 (Kopf steht schon) | a throne room bathed in green candlelight, a dusty throne, a grey-hooded figure kneeling before it |

Porträts: `portrait-spiegelbild` (siehe Figurenbogen). Gegner `spiegelbild` nutzt dasselbe Porträt, die Schatten sind `schattenwesen`. Spinnis Garten siehe Nebenquest.

---

## Kapitel 11: Morrow

| Datei | Wo | Prompt |
|---|---|---|
| `kopf-morrow.webp` | Kapitel 11 | a long gleaming throne room lit by green candles, an empty white-and-gold throne on seven steps, an impossibly old man in a grey hood kneeling before it, snow frozen in the air outside the tall windows |
| `szene-nacht-121.webp` | „Der leere Thronsaal“ | the same throne room without the kneeling man, the throne knocked over or empty, shadows made of smoke with green eyes gliding along the walls between the pillars |
| `szene-duester-122.webp` | „Morrows Labor“ | a vaulted cellar filled floor to ceiling with thousands of small hourglasses on shelves like wine bottles, sand running upwards in each, little paper labels hanging from them, a lectern with an open book in the middle |
| `szene-nacht-123.webp` | „Der Balkon“ | view from a palace balcony over a square full of frozen people holding torches with flames like yellow glass, an old judge in grey with a scroll at the balustrade, guards, an empty gap between them the size of a person |
| `szene-duester-124.webp` | „Der Bankettsaal“ | a royal banquet frozen in time, a table as long as a barge with sugar swans and a roast peacock, guests in velvet, a thin food taster with a fork in his mouth and bulging eyes, humorous |
| `szene-duester-125.webp` | „Die Halle der Eide“ | a hall of red and gold banners all bearing the same coat of arms, kneeling circles in the floor, a giant empty black suit of armour with green light behind the visor before a wide door, a lectern with a fencing book |
| `szene-nacht-126.webp` | „Morrows Schreibstube“ | a round tower room under the roof, papers everywhere, formulas, drawings of children's faces, a shadow figure with a tall hat writing at a desk, a narrow black door with glowing green letters |
| `szene-duester-127.webp` | „Das Kinderzimmer der Könige“ | a blue nursery with painted stars on the ceiling, six small beds in a row with carved names, the last headboard scratched out, an old nurse frozen in a rocking chair with knitting, a wooden toy theatre with a knight, a dragon and a princess on the wall |
| `szene-nacht-128.webp` | „Der Saal der weißen Hemden“ | a long white hall, hundreds of small white linen shirts hanging on hooks along the walls like ghosts, a stone table in a ring of green candles with a sleeping red-haired boy on it, a wall-sized mirror covered with black cloth at the end |
| `ende-koenig.webp` (5:2) | Ende „Der König“ | a ten-year-old freckled boy king on a palace balcony at night, a heavy royal mantle far too big for his shoulders, the square below suddenly alive with fire and falling snow and cheering crowds, a grey-hooded man kneeling behind him, triumphant and terrible |
| `kopf-der-spiegel.webp` | Kapitel 12 (Kopf steht schon) | a wall-sized mirror in a white hall, a pale boy in a white shirt standing inside the glass with his palm pressed against it from within |

Porträts: `portrait-morrow`, `portrait-seneschall`, `portrait-kalle`, `portrait-mathilde` (siehe Figurenbögen). Gegner `morrow` und `morrowalt` nutzen `portrait-morrow`, die Schatten sind `schattenwesen`.

---

## Kapitel 12: Der Spiegel

| Datei | Wo | Prompt |
|---|---|---|
| `szene-nacht-131.webp` | „Der Palast hinter dem Glas“ | the same royal palace but mirrored and silent, endless corridors whose walls are mirrors showing rooms that do not exist, candles burning downwards, writing on the walls running backwards, cold blue light |
| `szene-duester-132.webp` | Klassenwege („Die gläserne Wache“, „Das Wort im Glas“, „Die drei Spiegel“) | a mirrored hall with three tall mirrors in gold, silver and black frames, a green glass door with an armoured guard behind it, a glass wall with backwards writing scratched into it, mist swirling behind the glass |
| `szene-duester-133.webp` | „Das Dorf hinter dem Glas“ | a small village at dusk, thatched roofs, a brook and hazel bushes, smoke from chimneys, a well with the sign "Haselbruch", everything faded like an old painting left in the sun, a woman in an apron calling across the fields with her hands around her mouth |
| `szene-nacht-134.webp` | „Das Herz des Palasts“ | a round chamber made entirely of mirrors, walls, floor and dome, the same pale boy in a white shirt reflected a thousand times, only one of him real in the centre, a lone figure facing him |
| `ende-name.webp` (5:2) | Ende „Der Name“ | the pale boy suddenly full of colour, laughing in surprise, rosy cheeks, a torn elbow on his shirt, mirrors around him showing only his own face, outside the windows the frozen city waking up under the first falling snow |
| `ende-krone.webp` (5:2) | Ende „Die Krone“ | a lone young king descending a palace staircase, the crowd kneeling, children shrinking back, an old cartographer at a white door closing his book, cold and triumphant, every mirror showing only one face |
| `epilog.webp` (5:2) | „Epilog“ | a quiet village graveyard behind a brook in spring, a boy kneeling at a weathered gravestone carving letters with a knife, in the distance a river boat, a goblin's little shop with a sign, an old man drawing in a big atlas |
| `ende-kreis.webp` (5:2) | Ende „Der Kreis“ (alle Kreise) | a figure lying on a floor of glass, a pale boy standing over them looking down without triumph, only tiredness, a thousand mirrors around, darkness creeping in from the edges, faint leaves in the wind |

Porträt: `portrait-fenn` (Figurenbogen Fenn). Der Gegner `fenn` nutzt es auch. Grabbel im Glas nutzt `goblinbild` (wie in den anderen Kapiteln, mit einem umgedrehten Eimer und Steinen).

---

## Nebenquest Spinni Immerfroh (alle Kreise)

| Datei | Wo | Prompt |
|---|---|---|
| `portrait-spinni.webp` | alle Begegnungen (bisher: Kap. 6 „Ein Karren ohne Pferd“, „Eine Frau an der Reling“; Kap. 7 „Der Apfelbaum im Lager“; Kap. 8 „Ein Apfelbaum im Schnee“; Kap. 9 „Äpfel unter der Brücke“; Kap. 10 „Der Garten, in dem es blüht“) | siehe Figurenbogen; Hintergrund: blurred apple blossoms in golden light. Lovely at first glance, slightly uncanny at the second |
| `gegenstand-spinniapfel.webp` (optional, 1:1) | Apfel-Ereignis | a single perfect glossy red apple on dark cloth, warm light, a tiny green leaf on the stem, almost too perfect |

| `szene-garten.webp` (optional) | „Der Garten, in dem es blüht“ | the only living place in a frozen city: a palace garden in full bloom and fruit at the same time, bees, bright green grass, apple trees with smiling faces grown into the smooth bark, one tree wearing a weathered hat, a green cart with red wheels |
| `ende-apfelbaum.webp` (5:2) | Ende „Der Apfelbaum“ | a young apple tree in warm sunlight in a garden, its branches raised like arms, a peaceful face grown into the bark with closed eyes, a small gnarled tree beside it with white moss like a beard and spectacles in its twigs |

Weitere Bilder (Altes Land) kommen mit den Kapiteln dazu.

---

## Prompt-Muster für Porträts

```
portrait of [Figurenbogen oder Beschreibung], bust shot, looking at the viewer, dark softly blurred background, painted storybook illustration for a dark fairy-tale gamebook, muted earthy palette, soft directional light, visible brushwork, gentle film grain, melancholic but warm --ar 1:1 --no text, letters, watermark, signature, frame, border --sref STIL --v 7
```

Für Szenen gilt dasselbe mit `--ar 3:1` und der Szenenbeschreibung vorn. Kommt eine wiederkehrende Figur vor, ihr Porträt mit `--oref` anhängen.
