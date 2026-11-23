import json,sys
def build(pid, meta, secs, rel):
    P='/home/user/work/content/parts/'
    out={'id':pid,'tag':meta['tag'],'alias':meta['alias'],'info':meta['info'],'secs':[],'rel':rel}
    for sid,t in secs:
        out['secs'].append({'id':sid,'t':t,'md':open(P+f'{pid}.{sid}.md',encoding='utf-8').read().strip()})
    json.dump(out,open(f'/home/user/work/content/pages/{pid}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
