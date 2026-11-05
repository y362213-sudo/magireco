import json,glob
run=[];canc=0
for j in glob.glob('/root/.claude/projects/-home-user-magireco/988561c9-0c2e-5265-af1d-146677cdeade/subagents/workflows/wf_*/journal.jsonl'):
    st={};done=set()
    for line in open(j):
        d=json.loads(line)
        if d.get('type')=='started': st[d['key']]=d.get('label')
        elif d.get('key') and d.get('type')!='started': done.add(d['key'])
    run+=[v for k,v in st.items() if k not in done]
print(len(run), ' '.join(sorted(run)))
