import json,sys,os
D='/home/user/work/content/parts'
def build(pid, head, secs, rel):
    out=dict(id=pid, **head)
    out['secs']=[]
    for sid,t in secs:
        md=open(f'{D}/{pid}.{sid}.md',encoding='utf-8').read().strip()
        out['secs'].append({'id':sid,'t':t,'md':md})
    out['rel']=rel
    path=f'/home/user/work/content/pages/{pid}.json'
    json.dump(out,open(path,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    n=sum(len(s['md']) for s in out['secs'])
    print(path, 'chars', n, 'secs', len(out['secs']), 'rel', len(rel))
