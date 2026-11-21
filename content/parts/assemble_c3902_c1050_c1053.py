import json,sys,glob,os,re
cid=sys.argv[1]
d='/home/user/work/content/parts'
T={'overview':'概要','wish':'願望與契約','magic':'固有魔法','battle':'戰鬥與魔女化身','story':'經歷','person':'性格與喜好','details':'設定細節','power':'戰力評估','potential':'未現的可能','notes':'考據筆記'}
meta=json.load(open(f'{d}/{cid}.meta.json'))
files=[]
for f in glob.glob(f'{d}/{cid}.*.md'):
    m=re.match(rf'{cid}\.(\d+)\.(\w+)\.md$',os.path.basename(f))
    if m: files.append((int(m.group(1)),m.group(2),f))
files.sort()
secs=[{'id':s,'t':T.get(s,s),'md':open(f).read().strip()} for _,s,f in files]
page={'id':cid,'tag':meta['tag'],'alias':meta.get('alias',''),'info':meta['info'],'secs':secs,'rel':meta['rel'],'relAfter':'person'}
json.dump(page,open(f'/home/user/work/content/pages/{cid}.json','w'),ensure_ascii=False,indent=1)
print('written',len(secs))
