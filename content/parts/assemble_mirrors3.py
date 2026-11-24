import json,sys
pid=sys.argv[1]
P='/home/user/work/content/parts/'
m=json.load(open(P+pid+'.meta.json'))
secs=[{"id":i,"t":t,"md":open(P+f'{pid}.{i}.md').read().strip()} for i,t in m.pop('secs_order')]
out={"id":m['id'],"tag":m['tag'],"alias":m['alias'],"info":m['info'],"secs":secs,"rel":m['rel']}
json.dump(out,open(f'/home/user/work/content/pages/{pid}.json','w'),ensure_ascii=False,indent=1)
