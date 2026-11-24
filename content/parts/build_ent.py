import json,sys,re,os
# usage: build_ent.py <id>   reads parts/<id>.src.md, writes parts/<id>.<sec>.md and pages/<id>.json
pid=sys.argv[1]
base='/home/user/work/content/parts/'
txt=open(base+pid+'.src.md',encoding='utf-8').read()
chunks=re.split(r'^@@',txt,flags=re.M)
meta=None; secs=[]
for c in chunks:
    if not c.strip(): continue
    head,_,body=c.partition('\n')
    if head.strip()=='meta':
        meta=json.loads(body)
    elif head.startswith('sec '):
        sid,t=head[4:].strip().split('|',1)
        md=body.strip()
        open(base+f'{pid}.{sid}.md','w',encoding='utf-8').write(md+'\n')
        secs.append({'id':sid,'t':t,'md':md})
page={'id':pid,'tag':meta['tag'],'alias':meta.get('alias',''),'info':meta['info'],'secs':secs,'rel':meta.get('rel',[])}
json.dump(page,open(f'/home/user/work/content/pages/{pid}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('built',pid,len(secs))
