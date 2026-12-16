import re,sys,json,collections
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
teile=re.split(r'(?m)^(:: .*)$',s)
kopf=teile[0]; ps=[]
for i in range(1,len(teile),2):
    m=re.match(r':: (.*?)(?: \[(.*?)\])?(?: (\{.*\}))?$',teile[i]); ps.append([m.group(1),m.group(2),m.group(3),teile[i+1]])
namen={x[0] for x in ps}
def ziele(t):
    z=[]
    for l in re.findall(r'\[\[(.*?)\]\]',t): z.append(re.split(r'\||->',l)[-1].strip())
    for args in re.findall(r'<<(?:button|kampf|probe|include|goto|link|charaktererstellung|raetsel|duell|countdown)\s+(.*?)>>',t):
        z+= [a for a in re.findall(r'"([^"]*)"',args) if a in namen]
    return [x for x in z if x in namen]
kanten={n:ziele(t) for n,_,_,t in ps}
spezial=[n for n,tag,_,_ in ps if n.startswith('Story') or (tag and ('script' in tag or 'stylesheet' in tag))]
start=json.loads(re.search(r':: StoryData\s*(\{.*?\})',s,re.S).group(1))['start'] if False else 'Titel'
tiefe={start:0}; q=collections.deque([start])
while q:
    n=q.popleft()
    for z in kanten[n]:
        if z not in tiefe: tiefe[z]=tiefe[n]+1; q.append(z)
spalten=collections.defaultdict(list)
for n,_,_,_ in ps:
    if n in spezial: continue
    spalten[tiefe.get(n,max(tiefe.values())+1)].append(n)
pos={}
for x,(i,ns) in enumerate(spezial and [(-1,[n for n in spezial if n not in('StoryTitle','StoryData','Story Stylesheet','Story JavaScript')])] or []):
    for j,n in enumerate(ns): pos[n]=(100+j*150,100)
for d in sorted(spalten):
    for j,n in enumerate(spalten[d]): pos[n]=(100+j*175,300+d*175)
out=kopf
for n,tag,meta,t in ps:
    zeile=':: '+n+(' ['+tag+']' if tag else '')
    if n in pos: zeile+=' '+json.dumps({"position":"%d,%d"%pos[n],"size":"100,100"})
    elif meta: zeile+=' '+meta
    out+=zeile+t
open(p,'w',encoding='utf-8').write(out)
print('Ebenen:',{d:len(v) for d,v in sorted(spalten.items())})
