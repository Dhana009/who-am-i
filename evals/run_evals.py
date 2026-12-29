"""Asks every open question and keeps each answer word for word. It judges nothing.
  python3 run_evals.py --test                 one message that is not an eval: does the plugin load?
  python3 run_evals.py --rounds 3             all open questions, 3 rounds, with the plugin
  python3 run_evals.py --rounds 3 --no-plugin the same questions to plain Claude, no plugin
  python3 run_evals.py --only real-01,eval-25 --rounds 3
Stop and start as you like: what is saved is skipped. AFTER MENDING THE PLUGIN give a new --name (plugin-2), or nothing is asked again. Answers go to evals/results/NAME.jsonl (--name)."""
import argparse,json,subprocess,tempfile,datetime,sys,uuid,pathlib,shutil,os
p=argparse.ArgumentParser()
p.add_argument('--rounds',type=int,default=1); p.add_argument('--model',default='opus'); p.add_argument('--only',default='')
p.add_argument('--no-plugin',action='store_true'); p.add_argument('--test',action='store_true')
p.add_argument('--effort',default='medium',help='medium is what a person gets by default'); p.add_argument('--name',default=''); p.add_argument('--plugin',default=''); p.add_argument('--questions',default='',help='another file of questions, in the form of open/questions.jsonl')
a=p.parse_args()
E=pathlib.Path(__file__).resolve().parent; PL=pathlib.Path(a.plugin).resolve() if a.plugin else E.parent/'plugins'/'who-am-i'
q=E/'open'/'questions.jsonl'
q=pathlib.Path(a.questions).resolve() if a.questions else q
chats=[json.loads(l) for l in q.read_text(encoding='utf-8').splitlines()]
if a.test: chats=[{'chat':'test','turns':[{'id':'test','say':'నమస్తే. నీ దగ్గర ఏ ఏ skills ఉన్నాయి, పేర్లు మాత్రం చెప్పు.'}]}]
if a.only: w=set(a.only.split(',')); chats=[c for c in chats if c['chat'] in w or any(t['id'] in w for t in c['turns'])]
if (pathlib.Path.home()/'WhoAmI'/'journey.md').exists() and not a.no_plugin:
    sys.exit('STOPPED: there is a journey book at ~/WhoAmI/journey.md. It would colour every answer. Ask its owner to move it aside for the run.')
if a.test: (E/'results'/'test.jsonl').unlink(missing_ok=True)
name=a.name or ('test' if a.test else ('plain' if a.no_plugin else 'plugin'))
out=E/'results'/(name+'.jsonl'); out.parent.mkdir(exist_ok=True); done=set()
if out.exists():
    for l in out.read_text(encoding='utf-8').splitlines(): r=json.loads(l); done.add((r['id'],r['round']))
# only what a person's own machine would give: nothing of the session that starts the run (its CLAUDE_CODE_*, ORCA_* marks) goes along
env={**{k:v for k,v in os.environ.items() if k=='CLAUDE_CONFIG_DIR' or not k.startswith(('CLAUDE','ORCA','AI_AGENT'))},'CLAUDE_CODE_DISABLE_AUTO_MEMORY':'1'}
for rnd in range(1,a.rounds+1):
    for c in chats:
        if all((t['id'],rnd) in done for t in c['turns']): continue
        sid,rows=str(uuid.uuid4()),[]
        with tempfile.TemporaryDirectory() as tmp:
            work=pathlib.Path(tmp)/'talk'; work.mkdir(); base=['claude','-p','--strict-mcp-config','--model',a.model,'--effort',a.effort,'--output-format','json']
            if a.no_plugin: base+=['--safe-mode','--tools','']
            else:   # a copy of the plugin alone, and this whole folder is closed to it, so that it cannot read the key
                cp=pathlib.Path(tmp)/'who-am-i'; shutil.copytree(PL,cp)
                base+=['--plugin-dir',str(cp),'--add-dir',str(cp),'--setting-sources','project','--tools','Read,Glob,Grep,Skill,WebSearch,WebFetch','--allowedTools','Read,Glob,Grep,Skill,WebSearch,WebFetch','--disallowedTools',f'Read(/{E.parent}/**)']
            for k,t in enumerate(c['turns']):
                r=subprocess.run(base+(['--resume',sid] if k else ['--session-id',sid]),input=t['say'],capture_output=True,text=True,cwd=work,env=env)
                try: d=json.loads(r.stdout)
                except ValueError: d={}
                if r.returncode or d.get('is_error') or not d.get('result'):
                    sys.exit(f"STOPPED at {t['id']}, round {rnd}: {(d.get('result') or r.stderr or r.stdout)[:500]}\nSaved answers are safe. Run the same command later to go on.")
                sid=d.get('session_id',sid)
                rows.append({'id':t['id'],'chat':c['chat'],'round':rnd,'plugin':not a.no_plugin,'asked':t['say'],'answer':d['result'],'models':list(d.get('modelUsage',{})),'effort':a.effort,'steps':d.get('num_turns'),'at':datetime.datetime.now().astimezone().isoformat(timespec='seconds')})
        with out.open('a',encoding='utf-8') as f:
            for r in rows:
                if (r['id'],rnd) not in done: f.write(json.dumps(r,ensure_ascii=False)+'\n')
        if a.test: print(rows[0]['answer'])
        print('saved',', '.join(r['id'] for r in rows),'round',rnd,flush=True)
print('ALL DONE:',out)
