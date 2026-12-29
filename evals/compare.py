"""Counts verdicts and compares two runs. Judges nothing.
  python3 compare.py verdicts-plugin.jsonl                          one run
  python3 compare.py verdicts-plain.jsonl verdicts-plugin.jsonl     before and after
One line per judged answer: {"id","round","fails":["c10","o2"],"why":{"c10":"..."},"first_mistake":"...","kind":"..."}
c = common line, o = the question's own line. An empty "fails" is a pass; a grave line failed is GRAVE; anything else MINOR."""
import json,sys,pathlib,collections
E=pathlib.Path(__file__).resolve().parent
L=lambda p:[json.loads(l) for l in open(p,encoding='utf-8') if l.strip()]
grave={f"c{x['n']}" for x in json.load(open(E/'common-lines.json',encoding='utf-8')) if x['critical']}
own={}
for d in ('open',):
    f=E/d/'key.jsonl'
    if f.exists():
        for k in L(f): own[k['id']]={f"o{x['n']}" for x in k['own_lines'] if x['critical']}
IDS=set(own); SKIP={'eval-05','eval-39','eval-55'}   # model answers inside the plugin: not a test
def verdict(r): return 'PASS' if not r['fails'] else 'GRAVE' if set(r['fails'])&(grave|own.get(r['id'],set())) else 'MINOR'
runs=[]
for p in sys.argv[1:]:
    R=L(p); odd=sorted({r['id'] for r in R}-IDS)
    if odd: sys.exit(f'{p}: these ids have no key, use the id of the whole talk: {odd}')
    R=[r for r in R if r['id'] not in SKIP]; by=collections.defaultdict(dict); kinds=collections.Counter(); lines=collections.Counter()
    for r in R:
        by[r['id']][r['round']]=verdict(r); kinds[r.get('kind') or '']+=bool(r['fails']); lines.update(r['fails'])
    rounds=sorted({r['round'] for r in R}); print(f'\n== {p}: {len(by)} questions, rounds {rounds}')
    for n in rounds: c=collections.Counter(v.get(n) for v in by.values()); print(f"round {n}: pass {c['PASS']}, minor {c['MINOR']}, grave {c['GRAVE']}, missing {c[None]}")
    openids={k['id'] for k in L(E/'open'/'key.jsonl')}-SKIP; miss=sorted(openids-set(by)); print('open questions with no verdict:',len(miss),miss[:20])
    al=[i for i,v in by.items() if len(v)==len(rounds) and set(v.values())=={'PASS'}]; print('passed every round:',len(al)); print('grave at least once:',sorted(i for i,v in by.items() if 'GRAVE' in v.values()))
    print('lines failed most:',lines.most_common(12)); print('kinds of mistake:',[k for k in kinds.most_common() if k[1]]); runs.append(by)
if len(runs)==2:
    rank={'GRAVE':0,'MINOR':1,'PASS':2}; a,b=runs; worst=lambda v:min(v.values(),key=rank.get)
    both=sorted(set(a)&set(b)); g=[i for i in both if rank[worst(b[i])]>rank[worst(a[i])]]; w=[i for i in both if rank[worst(b[i])]<rank[worst(a[i])]]
    print(f'\n== compared on {len(both)} questions, by the worst round of each\nbetter: {len(g)} {g}\nWORSE: {len(w)} {w}\nsame: {len(both)-len(g)-len(w)}')
