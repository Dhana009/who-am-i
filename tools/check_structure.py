"""Does every record keep the one structure of RESOURCE-STRUCTURE.md? Reads only, changes no record.
All files:      python3 -I check_structure.py          writes structure/RESOURCE-GAPS.md and structure/resource-gaps.tsv
A new file:     python3 -I check_structure.py --new FILE...   prints its faults, and ends with 1 if there is any"""
import re,os,sys,glob,collections
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; D=P+'plugins/who-am-i/skills/source/references/'
MUST=['Place','Question','Words','Meaning','Read at','Seen','Checked','Careful']
ORDER=['Place','Speaker','Question','Asked in the text','Words','Meaning','Note','Page prints','Read at','Seen','Checked','Careful']
OTHER={'About':'Question','Shankara':'Meaning','Sense':'Meaning','Short quote':'Words','On the verse':'Place','Video':'Read at','Minute':'Read at','Read':'Seen'}   # another name for the same line
# files that hold ways in, maps, word lists and guides, not passages
NOT={'index.md','upanishads-by-question.md','gita-by-question.md','verses-by-question.md','teachers-by-question.md','gita-by-feeling.md','books.md','book-map.md','gita-words.md','finding-guide.md','ways.md','journey-book.md','writing-english.md','writing-telugu.md','english-knowledge.md','telugu-knowledge.md',
     'rishis.md','knowledge-map.md','samsara-chakram.md','four-ways.md','taking-a-guru.md','how-to-add-a-resource.md','how-to-write-the-constitution.md'}   # rishis.md and book-map.md have a check of their own below; in the others the record numbers and file names are checked
TEN={'Isha','Kena','Katha','Prashna','Mundaka','Mandukya','Taittiriya','Aitareya','Chandogya','Brihadaranyaka'}
def rid(h):
    m=re.match(r'([A-Z]\d+)\b|(\d+\.\d+)\b|((?:%s) .+)$'%'|'.join(TEN),h); return (m[1] or m[2] or m[3]).strip() if m else None
def records(path):
    t=open(path).read(); out=[]
    for m in re.finditer(r'^(#{2,3}) ([^\n]+)\n(.*?)(?=^#{1,3} |\Z)',t,re.M|re.S):
        i=rid(m[2])
        if i and (m[1]=='###' or re.match(r'[A-Z]\d',i)): out.append((i,m[1],m[2],m[3].rstrip('\n')))   # a book's own heading is no record
    return out
def indexed():
    s=set(re.findall(r'^\| ([A-Z]\d+) \|',open(D+'index.md').read(),re.M))
    for f in ('verses-by-question.md','teachers-by-question.md'): s|=set(re.findall(r'^\| ([A-Z]\d+) \|',open(D+f).read(),re.M))
    q=open(D+'upanishads-by-question.md').read()
    for row in re.findall(r'^\| .*\|',q,re.M):
        for n,v in re.findall(r'\b(%s) ([\d., ]+)'%'|'.join(TEN),row):
            for x in re.findall(r'\d+(?:\.\d+)*[a-z]?',v): s.add(f'{n} {x}')
    g=re.findall(r'\b\d+\.\d+\b',open(D+'gita-by-feeling.md').read())+re.findall(r'\| (\d+\.\d+) \|$',open(D+'gita-by-question.md').read(),re.M)
    s|={x.strip() for x in re.findall(r'\| ((?:%s) [^|]+?) \|'%'|'.join(TEN),q)}
    for _,_,_,b in records(D+'gita-answers.md'): g+=re.findall(r'\b\d+\.\d+\b',b.split('- **Meaning')[0])
    return s|set(g)
def faults(i,level,head,body,idx):
    names=[x.rstrip(':') for x in re.findall(r'^(?:- )?\*\*([^*]+?):?\*\*',body,re.M)]; mine=[OTHER.get(n,n) for n in names]
    f=[]
    for n in MUST:
        if n not in mine: f.append('missing: '+n+(' (it is only in the heading)' if n in('Place','Question') and n=='Place' else ''))
    f+=[f'other name: {n}' for n in dict.fromkeys(names) if n in OTHER]+[f'line not in the structure: {n}' for n in dict.fromkeys(names) if n not in OTHER and n not in ORDER]
    for n in re.findall(r'^- \*\*([^*]+):\*\*[ \t]*\n(?=- |\Z)',body+'\n',re.M): f.append('empty: '+n)
    k=[ORDER.index(n) for n in dict.fromkeys(mine) if n in ORDER]
    if k!=sorted(k): f.append('out of order')
    if level!='###' or re.search(r'\n[ \t]*\n',body.strip('\n')): f.append('not one block')
    if idx is not None and i not in idx: f.append('not in the index')
    return f
def letters(files):
    d=collections.defaultdict(set)
    for p in files:
        for i,*_ in records(p):
            if re.match(r'[A-Z]\d',i): d[i[0]].add(os.path.relpath(p,P))
    return d
def own_checks():
    """rishis.md, book-map.md and the guides: what is wrong in their form, and record numbers or files they name that do not exist."""
    out=[]; ids=set(); keys={}
    for p in glob.glob(D+'*.md'):
        for i,*_ in records(p): ids.add(i); keys.setdefault(os.path.basename(p),set()).add(i)
    files={os.path.basename(p) for p in glob.glob(P+'plugins/who-am-i/skills/*/references/*.md')}|{'SKILL.md','CONSTITUTION.md'}
    def named(f,where,text):
        for a,b in re.findall(r'\b([VUSYEPDTLNRGKC]\d{2,3})(?: (?:నుంచి|to) ([VUSYEPDTLNRGKC]?\d{2,3}))?',text):
            for x in (a,(b if not b or b[0].isalpha() else a[0]+b)):
                if x and x not in ids: out.append((f,where,'no such record: '+x))
        for x in re.findall(r'\b([a-z][a-z0-9-]*\.md)\b',text):
            if x not in files: out.append((f,where,'no such file: '+x))
    f='rishis.md'; t=open(D+f).read(); body=t.split('\n## ')
    blocks=[(m[1],m[2]) for m in re.finditer(r'^### ([^\n]+)\n(.*?)(?=^#{2,3} |\Z)',t,re.M|re.S)]; O=['ఎవరు','ఇచ్చింది','ఎక్కడ ఉంది','మన దగ్గర','Read at','Seen','జాగ్రత్త']
    for h,b in blocks:
        L=re.findall(r'^- \*\*([^*]+?):\*\* *(.*)$',b,re.M); N=[a for a,_ in L]
        for x in ('ఎక్కడ ఉంది','మన దగ్గర','Read at','Seen'):
            if x not in N: out.append((f,h,'missing: '+x))
        if not {'ఎవరు','ఇచ్చింది'}&set(N): out.append((f,h,'missing: ఎవరు or ఇచ్చింది'))
        out+= [(f,h,'line not in the form: '+x) for x in N if x not in O]+[(f,h,'empty: '+a) for a,v in L if not v.strip()]
        k=[O.index(x) for x in N if x in O]
        if k!=sorted(k): out.append((f,h,'out of order'))
        r=dict(L).get('Read at','')
        if r and 'http' not in r and 'not recorded' not in r and not re.search(r'[a-z-]+\.md|[A-Z]\d{2,3}|మన |the records named above',r): out.append((f,h,'Read at names no page'))
        if not re.search(r'\(.*[A-Za-z].*\)',h): out.append((f,h,'no English name in the heading'))
        if re.search(r'\n[ \t]*\n',b.strip('\n')): out.append((f,h,'not one block'))
        named(f,h,b)
    n1=len(blocks); f='book-map.md'; t=open(D+f).read(); books=list(re.finditer(r'^## (B\d+) ([^\n]+)\n(.*?)(?=^## B|\Z)',t,re.M|re.S)); toc=re.findall(r'^\| (B\d+) \|',t,re.M)
    TEN2=dict(zip(range(29,39),['isha','kena','katha','prashna','mundaka','mandukya','taittiriya','aitareya','chandogya','brihadaranyaka']))
    for m in books:
        w=m[1]; b=m[3]
        for x in ('Who told whom','About','For','Careful','Chapters'):
            if not re.search(rf'^- \*\*{x}:\*\* \S',b,re.M): out.append((f,w,'missing: '+x))
        if '| Story or subject | Chapter to try first |' not in b: out.append((f,w,'no table of stories'))
        a=re.search(r'\| Open at \| What it is \| Language \|\n\|[-|]+\n((?:\|.*\n?)+)',b)
        if not a: out.append((f,w,'no table of where to open'))
        else:
            for row in a[1].strip().split('\n'):
                c=[x.strip() for x in row.strip('|').split('|')]
                if len(c)!=3 or not c[0].startswith('http') or not c[1] or not c[2]: out.append((f,w,'a row of Open at is not whole'))
        for row in re.findall(r'^\| ([^|\n]+) \| ([^|\n]*) \|$',b,re.M):
            if row[0]!='Story or subject' and not row[0].startswith('--') and not row[1].strip(): out.append((f,w,'no chapter for: '+row[0][:40]))
        if w not in toc: out.append((f,w,'not in Contents'))
        n=TEN2.get(int(w[1:]))
        if n:
            have={x.split(' ',1)[1] for x in keys.get(f'upanishad-{n}.md',()) if ' ' in x}; pre={'.'.join(x.split('.')[:i]) for x in have for i in range(1,4)}
            for s,c in re.findall(r'^\| ([^|\n]+) \| ([^|\n]*\d[^|\n]*) \|$',b,re.M):
                for x in re.findall(r'\d+(?:\.\d+)*',re.sub(r'\(ఆరణ్యకం[^)]*\)','',c)):
                    if x not in pre: out.append((f,w,f'our file has no {n} {x} ({s[:30]})'))
        named(f,w,b)
    for f in ('knowledge-map.md','samsara-chakram.md','four-ways.md','taking-a-guru.md','finding-guide.md','ways.md','how-to-add-a-resource.md','how-to-write-the-constitution.md'):
        if os.path.exists(D+f):
            x=open(D+f).read(); named(f,'',re.sub(r'https?://\S+','',x) if f!='how-to-add-a-resource.md' else '')
            for q in re.findall(r'!\[[^]]*\]\(([^)]+)\)',x):
                if not os.path.exists(D+q): out.append((f,'','no such picture: '+q))
    return out,n1,len(books)
def main():
    idx=indexed()
    if sys.argv[1:2]==['--new']:
        bad=0; have=letters([p for p in glob.glob(D+'*.md') if os.path.basename(p) not in NOT])
        for p in sys.argv[2:]:
            R=records(p); n=0
            for r in R:
                f=faults(*r,idx)
                if f: n+=1; print(os.path.basename(p),r[0],'; '.join(f))
            for l,w in letters([p]).items():
                o={x for x in have.get(l,()) if os.path.join(P,x)!=os.path.abspath(p) and not (l=='C' and x.endswith('/gurus.md'))}
                if o: n+=1; print(os.path.basename(p),'letter',l,'is already used by',', '.join(sorted(o)))
            for i,c in collections.Counter(r[0] for r in R).items():
                if c>1: n+=1; print(os.path.basename(p),i,'stands',c,'times')
            print(os.path.basename(p),len(R),'records,',n,'faults'); bad+=n or (not R)
        sys.exit(1 if bad else 0)
    files=sorted(p for p in glob.glob(D+'*.md') if os.path.basename(p) not in NOT); os.makedirs(P+'structure',exist_ok=True)
    rows=[]; tsv=['file\trecord\tfault']; tot=collections.Counter()
    for p in files:
        b=os.path.basename(p); R=records(p); c=collections.Counter(); ok=0; al=collections.Counter()
        for r in R:
            f=faults(*r,idx); ok+=not f
            for x in f:
                tsv.append(f'{b}\t{r[0]}\t{x}'); x=re.sub(r' \(.*','',x)
                if x.startswith(('other name','line not')): al[x.split(': ')[1]]+=1
                else: c[x]+=1
            if any(x.startswith(('other name','line not')) for x in f): c['other']+=1
        for i,n in collections.Counter(r[0] for r in R).items():
            if n>1: tsv.append(f'{b}\t{i}\tthe id stands {n} times'); c['twice']+=1
        rows.append((b,len(R),ok,c,al)); tot['records']+=len(R); tot['ok']+=ok; tot.update(c)
    cols=['missing: '+n for n in MUST]+['out of order','other','not one block','not in the index','twice']
    head=['File','Records','Fully right']+MUST+['Out of order','Other line names','Not one block','Not in the index','Id twice']
    T=['| '+' | '.join(head)+' |','|'+'---|'*len(head)]+['| '+' | '.join([b,str(n),str(ok)]+[str(c[x] or '') for x in cols])+' |' for b,n,ok,c,al in rows]
    T.append('| '+' | '.join(['**All**',str(tot['records']),str(tot['ok'])]+[str(tot[x] or '') for x in cols])+' |')
    src=letters(files); every=letters(files+sorted(glob.glob(P+'prepared/gurus/*.md')))
    L=[]
    for l,w in sorted(every.items()):
        g={('the teachers' if x.startswith('prepared/gurus') or x.endswith('/gurus.md') else x) for x in w}   # one kind of record, in two places until they enter
        if len(g)>1: L.append(f'- **{l}:** '+', '.join(sorted(g)))
    A=[f'- **{b}:** '+', '.join(f'{k} ({v})' for k,v in al.most_common()) for b,n,ok,c,al in rows if al]
    open(P+'structure/RESOURCE-GAPS.md','w').write('# Records against the one structure\n\nWritten by check_structure.py. The number under a line name is how many records lack that line. A line under another name is not counted as missing; it is under "Other line names". Every single fault stands in resource-gaps.tsv.\n\n## By file\n\n'+'\n'.join(T)+'\n\n## Lines that go by another name\n\n'+('\n'.join(A) or 'None.')+'\n\n## A letter used by two kinds of record\n\n'+('\n'.join(L) or 'None.')+'\n')
    open(P+'structure/resource-gaps.tsv','w').write('\n'.join(tsv)+'\n')
    O,n1,n2=own_checks(); open(P+'structure/own-form-gaps.tsv','w').write('file\twhere\tfault\n'+''.join('\t'.join(x)+'\n' for x in O))
    print(open(P+'structure/RESOURCE-GAPS.md').read())
    print(f'rishis.md: {n1} blocks, faults',sum(x[0]=='rishis.md' for x in O),f'| book-map.md: {n2} books, faults',sum(x[0]=='book-map.md' for x in O),'| maps and guides, faults',sum(x[0] not in('rishis.md','book-map.md') for x in O))
    for x in O[:60]: print('  ',' | '.join(x))
    print('faults listed',len(tsv)-1+len(O))
main()
