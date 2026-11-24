import json,sys,re
D='/home/user/work/content/parts'
for pid in sys.argv[1:]:
    head=json.load(open(f'{D}/{pid}.head.json',encoding='utf-8'))
    txt=open(f'{D}/{pid}.all.md',encoding='utf-8').read()
    secs=[]
    for blk in re.split(r'^@@',txt,flags=re.M)[1:]:
        first,_,body=blk.partition('\n')
        sid,t=first.strip().split('|',1)
        secs.append({'id':sid,'t':t,'md':body.strip()})
    out={'id':pid,'tag':head['tag'],'alias':head['alias'],'info':head['info'],'secs':secs,'rel':head['rel']}
    path=f'/home/user/work/content/pages/{pid}.json'
    json.dump(out,open(path,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(path,'chars',sum(len(s['md']) for s in secs),'secs',len(secs),'rel',len(head['rel']))
