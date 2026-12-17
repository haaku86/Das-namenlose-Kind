"""Ordnet die Story-Karte in Twine nach Kapiteln.

Jedes Kapitel ist ein eigener Block (nebeneinander von links nach rechts):
Start | Kapitel 1 | Kapitel 2 | ... Innerhalb eines Blocks läuft der Ablauf
von oben nach unten. Jede Passage bekommt ein Tag (start, kapitel-1, ...),
das Twine farbig anzeigt. Technische Passagen (StoryInit usw.) stehen
oben links mit dem Tag "technik".

Ein Kapitel beginnt mit der Passage "Kapitel N". Dazu gehört alles, was von
dort aus erreichbar ist, ohne in ein anderes Kapitel zu wechseln.
Die Startgebiete späterer Durchgänge beginnen mit "Kreis N" und stehen als
eigene Blöcke rechts neben den Kapiteln (Tag kreis-N).
"""
import re, sys, json, collections

p = sys.argv[1]
s = open(p, encoding='utf-8').read()
teile = re.split(r'(?m)^(:: .*)$', s)
kopf = teile[0]
ps = []
for i in range(1, len(teile), 2):
    m = re.match(r':: (.*?)(?: \[(.*?)\])?(?: (\{.*\}))?$', teile[i])
    tags = [t for t in (m.group(2) or '').split() if t]
    ps.append([m.group(1), tags, m.group(3), teile[i + 1]])
namen = [x[0] for x in ps]
namenset = set(namen)

GRUPPEN_TAGS = re.compile(r'^(start|technik|kapitel-\d+|kreis-\d+)$')
FARBEN = ['green', 'blue', 'orange', 'red', 'purple', 'yellow']


def ziele(t):
    z = []
    for l in re.findall(r'\[\[(.*?)\]\]', t):
        z.append(re.split(r'\||->', l)[-1].strip())
    for args in re.findall(r'<<(?:button|kampf|probe|include|goto|link|charaktererstellung|raetsel|schloss|duell|countdown)\s+(.*?)>>', t, re.S):
        for a in re.findall(r'"([^"]*)"', args):
            z.append(a.split(':', 1)[1] if re.match(r'^(anfuehrertot|aufgabe):', a) else a)
    return [x for x in z if x in namenset]


kanten = {n: ziele(t) for n, _, _, t in ps}
technisch = [n for n, tags, _, _ in ps
             if n.startswith('Story') or 'script' in tags or 'stylesheet' in tags or 'widget' in tags]
unsichtbar = {'StoryTitle', 'StoryData', 'Story Stylesheet', 'Story JavaScript'}

kapitel = sorted((int(m.group(1)), n) for n in namen for m in [re.fullmatch(r'Kapitel (\d+)', n)] if m)
kreise = sorted((int(m.group(1)), n) for n in namen for m in [re.fullmatch(r'Kreis (\d+)', n)] if m)
starts = [('start', 'Titel')] + [('kapitel-%d' % k, n) for k, n in kapitel] + [('kreis-%d' % k, n) for k, n in kreise]
startnamen = {n for _, n in starts}

gruppe, tiefe = {}, {}
for g, st in starts:
    if st not in namenset:
        continue
    gruppe[st], tiefe[st] = g, 0
    q = collections.deque([st])
    while q:
        n = q.popleft()
        for z in kanten[n]:
            if z in gruppe or z in startnamen or z in technisch:
                continue
            gruppe[z], tiefe[z] = g, tiefe[n] + 1
            q.append(z)

# Technische Passagen und Hilfsseiten aus dem Menü (z. B. Kurzregeln)
for n in technisch:
    gruppe[n] = 'technik'
for n in technisch:
    for z in kanten[n]:
        if z not in gruppe:
            gruppe[z] = 'technik'
# Was dann noch übrig ist, gehört zum Kapitel der Passage davor in der Datei
letzte = 'start'
for n in namen:
    if n in gruppe:
        letzte = gruppe[n]
    else:
        gruppe[n] = letzte
        tiefe[n] = max([tiefe.get(x, 0) for x in namen if gruppe.get(x) == letzte] + [0]) + 1

# Anordnen
BREITE, HOEHE, PRO_ZEILE, LUECKE = 150, 150, 6, 350
pos = {}
x0 = 100
reihenfolge = ['start'] + ['kapitel-%d' % k for k, _ in kapitel] + ['kreis-%d' % k for k, _ in kreise]
basis = 1 + len(kapitel)  # Start und Kapitel: Farben wie bisher
# technik oben links über dem Start-Block
tech = [n for n in namen if gruppe[n] == 'technik' and n not in unsichtbar]
for j, n in enumerate(tech):
    pos[n] = (100 + j * BREITE, 100)
y0 = 100 + HOEHE + 100
for g in reihenfolge:
    ebenen = collections.defaultdict(list)
    for n in namen:
        if gruppe[n] == g and n not in unsichtbar:
            ebenen[tiefe.get(n, 0)].append(n)
    if not ebenen:
        continue
    zeilen = []
    for d in sorted(ebenen):
        ns = ebenen[d]
        for k in range(0, len(ns), PRO_ZEILE):
            zeilen.append(ns[k:k + PRO_ZEILE])
    spalten = max(len(z) for z in zeilen)
    for r, z in enumerate(zeilen):
        versatz = (spalten - len(z)) * BREITE / 2
        for j, n in enumerate(z):
            pos[n] = (x0 + versatz + j * BREITE, y0 + r * HOEHE)
    x0 += spalten * BREITE + LUECKE

out = kopf
# Tag-Farben im StoryData-Block setzen
def storydata(t):
    m = re.search(r'\{.*\}', t, re.S)
    d = json.loads(m.group(0))
    d['tag-colors'] = {g: FARBEN[i % len(FARBEN)] for i, g in enumerate(reihenfolge)}
    d['tag-colors']['technik'] = 'yellow' if basis < 6 else 'purple'
    return t[:m.start()] + json.dumps(d, ensure_ascii=False, indent='\t') + t[m.end():]

for n, tags, meta, t in ps:
    tags = [x for x in tags if not GRUPPEN_TAGS.match(x)]
    if n not in unsichtbar:
        tags.append(gruppe[n])
    if n == 'StoryData':
        t = storydata(t)
    zeile = ':: ' + n + (' [' + ' '.join(tags) + ']' if tags else '')
    if n in pos:
        zeile += ' ' + json.dumps({"position": "%d,%d" % pos[n], "size": "100,100"})
    elif meta:
        zeile += ' ' + meta
    out += zeile + t
open(p, 'w', encoding='utf-8').write(out)
zaehl = collections.Counter(gruppe[n] for n in namen if n not in unsichtbar)
print('Gruppen:', dict(zaehl))
