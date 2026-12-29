"""Do all the parts of the plugin fit?   python3 -I check.py [folder]     ends with 1 if there is a fault. Changes nothing."""
import os,sys,re,json,subprocess,hashlib,collections,glob
G=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else G+'/plugins/who-am-i'
rd=lambda p:open(p,encoding='utf8').read(); rel=lambda p:os.path.relpath(p,N)
bad=[]; note=[]
SK=['front-door','path','source','corrector']; R=N+'/skills/source/references/'
allf=[f'{r}/{f}' for r,_,fs in os.walk(N) for f in fs]; T={p:rd(p) for p in allf}
hand=[p for p in allf if re.search(r'/SKILL\.md$|/playbooks/|/steps/|/(layers|four-ways|ways|finding-guide|index|journey-book|taking-a-guru|samsara-chakram|knowledge-map|how-to-add-a-resource|writing-\w+|\w+-knowledge)\.md$|README\.md$',p)]
# 1 every path named exists, seen from the file that names it
used=collections.Counter(); across=collections.defaultdict(set); npath=0
OUTSIDE={'check_structure.py','put_added.py','rebuild_check.py','make_rishis.py','make_whole.py','DATE-name.md'}   # the author's own tools
for p in hand:
    t=re.sub(r'^\*\*Records:\*\*.*$',lambda m:re.sub(r'`([^`]+)`',lambda k:'`@/'+k[1]+'`',m[0]),T[p],flags=re.M)
    for x in set(re.findall(r'`([^`\n ]+\.(?:md|svg))`',t))|set(re.findall(r'\]\(([^)\s]+\.(?:md|svg))\)',t)):
        if re.search(r'NAME|FILE|DATE|<|\*|^~|^WhoAmI/|^sources/',x) or x in OUTSIDE: continue
        npath+=1; here=os.path.dirname(p)
        if x.startswith('@/'): c=[R+x[2:]]
        elif '/steps/' in p and p.endswith('steps/index.md'): c=[f'{here}/{x}',R+x]
        elif '/steps/' in p: c=[f'{here}/{x}',R+x]
        elif p.endswith('/SKILL.md'): c=[f'{here}/{x}',f'{here}/references/{x}']+([R+x] if '/source/' in p or '/path/' in p or '/playbooks/' in p else [])
        elif '/playbooks/' in p: c=[f'{here}/{x}',f'{here}/../{x}',R+x]
        else: c=[f'{here}/{x}',N+'/'+x]
        hit=next((q for q in c if os.path.exists(q)),None)
        if not hit: bad.append(f'no such file: {rel(p)} names {x}'); continue
        q=os.path.normpath(hit); used[q]+=1
        a=rel(p).split('/'); b=rel(q).split('/')
        if a[0]=='skills' and b[0]=='skills' and a[1]!=b[1]: across[f'{a[1]} -> {b[1]}'].add((rel(p).split('/',2)[2],x))
    for x in set(re.findall(r'`(\.\./[^`\n]*/)`',T[p])):   # a folder
        if not os.path.isdir(f'{os.path.dirname(p)}/{x}'): bad.append(f'no such folder: {rel(p)} names {x}')
        a=rel(p).split('/'); b=rel(os.path.normpath(f'{os.path.dirname(p)}/{x}')).split('/')
        if a[1]!=b[1]: across[f'{a[1]} -> {b[1]}'].add((rel(p).split('/',2)[2],x))
# 2 every record number and verse named exists
ids=set(); TEN='Isha|Kena|Katha|Prashna|Mundaka|Mandukya|Taittiriya|Aitareya|Chandogya|Brihadaranyaka'
for p in allf:
    if p.startswith(R) and '/steps/' not in p: ids|=set(re.findall(rf'^#{{2,3}} ([A-Z]\d+|\d+\.\d+|(?:{TEN}) [\d.]+[a-z]?)(?= |$)',T[p],re.M))
IDS={re.sub('[a-z]$','',i) for i in ids}|ids; nid=0
gone={'V00','U00'}
for p in hand:
    if re.search(r'how-to-add|knowledge\.md$|writing-',p): continue
    t=T[p]
    for i in set(re.findall(r'\b([VUSYEPDTLNRGKC]\d{3})\b',t)):
        nid+=1
        if i not in IDS: bad.append(f'no such record: {rel(p)} names {i}')
    if '/steps/' in p or p.endswith('SKILL.md') or '/playbooks/' in p or p.endswith('layers.md'):
        for ch,v in set(re.findall(r'\bGita (\d+)\.(\d+)',t)):
            nid+=1
            if f'{ch}.{v}' not in IDS and not re.search(rf'(Rama|Vyadha|Hamsa|Shiva|Ashtavakra|Avadhuta|Guru|Uddhava|Ribhu) Gita {ch}\.{v}',t): bad.append(f'no such verse: {rel(p)} names Gita {ch}.{v}')
        for u,v in set(re.findall(rf'\b({TEN}) (\d+(?:\.\d+)*)\b(?! *(?:chapter))',t)):
            nid+=1
            if f'{u} {v}' not in IDS and not any(i.startswith(f'{u} {v}.') for i in IDS) and not re.search(rf'(Talaba|Maha|Rama)\w* {u} {v}',t): bad.append(f'no such mantra: {rel(p)} names {u} {v}')
# 3 headings and parts pointed to
for p,w,q in [('skills/front-door/SKILL.md','## The ultimate point','CONSTITUTION.md'),('skills/path/references/layers.md','### 1. Where do they begin?','skills/path/SKILL.md'),
    ('skills/path/references/layers.md','## Layer 4','skills/path/references/tattvabodha.md'),('skills/source/references/index.md','a thing feared or trusted','skills/source/SKILL.md'),
    ('skills/source/SKILL.md','## Resources','CONSTITUTION.md'),('skills/path/references/layers.md','## 3.','skills/source/references/finding-guide.md'),
    ('README.md','skills','CONSTITUTION.md')]:
    if w not in T[f'{N}/{q}']: bad.append(f'heading gone: {p} points to "{w}" in {q}')
for s in SK:
    t=T[f'{N}/skills/{s}/SKILL.md']
    for k in set(re.findall(r'\bpart (\d)\b',t)):
        if not re.search(rf'^### {k}\. |^{k}\. ',t,re.M): bad.append(f'{s}: "part {k}" is not there')
# 4 name, description
def desc(t): return re.search(r'^description: (.*)$',t,re.M)[1].strip('"').replace('\\"','"')
for s in SK:
    t=T[f'{N}/skills/{s}/SKILL.md']; d=desc(t); note.append(f'{s}: description {len(d)} characters, SKILL.md {len(t)} characters, {t.count(chr(10))} lines')
    if len(d)>=1024: bad.append(f'{s}: description is {len(d)}')
    if re.search(r'^name: (.*)$',t,re.M)[1]!=s: bad.append(s+': name')
    if T[f'{N}/skills/{s}/references/constitution.md']!=T[N+'/CONSTITUTION.md']: bad.append(s+': its constitution differs')
# 4b the second reader: a reader of its own that can only read, waited for, and called by all four
t=T.get(N+'/skills/second-reader/SKILL.md',''); g=T.get(N+'/agents/second-reader.md','')
for w in ('context: fork','agent: who-am-i:second-reader','background: false','user-invocable: false','$ARGUMENTS'):
    if w not in t: bad.append('second-reader skill: no "'+w+'"')
if 'tools: Read, Grep, Glob\n' not in g: bad.append('second-reader agent: it must have Read, Grep, Glob and nothing else')
for s in SK:
    if '../second-reader/SKILL.md' not in T[f'{N}/skills/{s}/SKILL.md']: bad.append(s+' never calls the second reader')
# 4c its name
j=json.loads(T[N+'/.claude-plugin/plugin.json'])
if (j['name'],j['displayName'])!=('who-am-i','Who Am I · నేనెవరు') or not T[N+'/README.md'].startswith('# Who Am I · నేనెవరు\n'): bad.append('the name is not Who Am I · నేనెవరు')
for p in allf:
    for l in T[p].split('\n'):
        if re.search('sakshi',l,re.I) and 'Sakshi essays' not in l: bad.append(f'old name: {rel(p)}: {l[:80]}')
# 5 the same words sent to two places
norm=lambda x:re.sub(r'[^\w\u0c00-\u0c7f\u0900-\u097f ]','',x.lower()).strip()
fd=T[N+'/skills/front-door/SKILL.md']; to=collections.defaultdict(set); qs=lambda s:[norm(x) for x in re.findall(r'"([^"]{4,})"',s)]
for row in re.findall(r'^\| \d \|(.*)\|$',fd,re.M):
    c=row.split('|'); f=re.search(r'`([^`]+)`',c[3])[1]; [to[x].add(os.path.basename(f) if 'playbooks' in f else f.split('/')[1]) for x in qs(c[1])]
for row in re.findall(r'^\| (".*)\|$',fd,re.M):
    c=row.split('|'); f=re.search(r'`(playbooks/[^`]+)`',c[1]); [to[x].add(os.path.basename(f[1]) if f else 'front door itself') for x in qs(c[0])]
for s in SK[1:]:
    t=T[f'{N}/skills/{s}/SKILL.md']; own=re.sub(r'Not for.*','',desc(t))
    for x in qs(own)+qs((re.search(r'^## Open when\n(.*?)(?=^#)',t,re.S|re.M) or [0,''])[1].split('**Do they know')[0]): to[x].add(s)
for p in allf:
    if '/playbooks/' in p:
        for x in qs(re.search(r'^## Open when\n(.*?)(?=^#)',T[p],re.S|re.M)[1]): to[x].add(os.path.basename(p))
for x,v in to.items():
    if len(v)>1: bad.append(f'two places for "{x}": {sorted(v)}')
# 6 what the start hook prints
for h in json.loads(T[N+'/hooks/hooks.json'])['hooks']['SessionStart'][0]['hooks']:
    o=subprocess.run(['bash','-c',h['command']],capture_output=True,text=True,env={**os.environ,'CLAUDE_PLUGIN_ROOT':N}).stdout; note.append(f'start hook: {len(o)} characters, begins "{o.strip()[:50]}"')
    if not 200<len(o)<10000: bad.append(f'hook part of {len(o)} characters')
# 7 files that nothing opens; steps and their rows
ix=T[R+'steps/index.md']; rows=re.findall(r'`([\w/-]+/[\w-]+\.md)`',ix); files={os.path.relpath(p,R+'steps') for p in allf if '/steps/' in p}-{'index.md'}
for x in files-set(rows): bad.append('question file with no row: '+x)
for x,k in collections.Counter(rows).items():
    if k>1: bad.append('two rows: '+x)
words=' '.join(T[p] for p in hand+[N+'/CONSTITUTION.md'])
for p in allf:
    if '/references/' in p and '/steps/' not in p and os.path.basename(p) not in words: note.append('named by no file: '+rel(p))
for s in SK:
    if s!='source':
        t=T[f'{N}/skills/{s}/SKILL.md']+''.join(T[p] for p in allf if f'/{s}/playbooks/' in p)+T.get(f'{N}/skills/{s}/references/layers.md','')
        for p in allf:
            b=os.path.basename(p)
            if f'/skills/{s}/references/' in p and b not in t and not b.endswith('-knowledge.md') and b!='constitution.md': note.append(f'the {s} skill never opens its own {b}')
# 7b notes on the question pages: none twice, none that has lost the word it speaks of, no scrap of a reader's own diary
for p in allf:
    if '/steps/' not in p or p.endswith('index.md') or 'who-is-ayyappa' in p: continue
    n=T[p].split('## How to answer this one')[-1].split('**Links:**')[0].split('\n')[1:] if '## How to answer this one' in T[p] else []
    n=[x for x in n if x.strip()]
    for x,k in collections.Counter(n).items():
        if k>1: bad.append(f'note twice: {rel(p)}: {x[:70]}')
    for x in n:
        b=re.sub(r'^- (On [^:]+: )?','',x)
        if re.match(r'(Do not (hide|repeat|defend|follow|quote|call|use) (it|them|this|that(?! they))\b|Never (quote|use|say) (it|them)\b|Safety first\.?$|He |She )',b): bad.append(f'note without its subject: {rel(p)}: {x[:90]}')
        if 'చదివా' in x or x.count('**')%2: bad.append(f'broken note: {rel(p)}: {x[:90]}')
# 7c every question page names what may not be left out, at most four places; only the danger page has none
for p in allf:
    if '/steps/' not in p or p.endswith('index.md') or 'who-is-ayyappa' in p: continue
    q=re.search(r'^## Not to be left out of the answer[^\n]*\n((?:- .*\n)+)',T[p],re.M)
    if not q and not p.endswith('is-it-my-karma-to-bear-this.md'): bad.append('nothing marked as not to be left out: '+rel(p))
    if q and len([l for l in q[1].splitlines() if l.startswith('- `')])>4: bad.append('too much marked as not to be left out: '+rel(p))
if '## Not to be left out' and '**Not to be left out of the answer**' not in T[N+'/skills/second-reader/SKILL.md']: bad.append('the second reader does not look for what is missing')
if '-a' in sys.argv or '--across' in sys.argv or True:
    print('Paths from one skill into another (in ordinary chat these may not open):')
    for k,v in sorted(across.items()): print(f'  {k}: '+'; '.join(f'{a} names {b}' for a,b in sorted(v)))
print('\n'.join(note)); print(f'{len(hand)} files read, {npath} paths, {nid} places and record numbers, {len(to)} sayings looked at'); print(f'{len(bad)} faults'); print('\n'.join(sorted(bad))); sys.exit(1 if bad else 0)
