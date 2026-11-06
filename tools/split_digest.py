#!/usr/bin/env python3
"""Split a large fact digest into part files for multi-writer pages.
Usage: split_digest.py <id> [--story-split]   -> /home/user/work/facts_split/<id>/{core,story,story_main,story_side,life}.md"""
import re, sys, os
F='/home/user/work/facts'; O='/home/user/work/facts_split'
CORE=('基本資料','願望','固有魔法','戰鬥','魔女化身','能力','結局','外貌','所屬','戰力表現','潛在可能','魔法','契約','靈魂寶石','武器','Magia','變身','身體')
STORY=('劇情動向','經歷','時間線事件')
def split(cid, story_split):
    txt=open(f'{F}/{cid}.md',encoding='utf-8').read()
    head,*secs=re.split(r'\n(?=## )',txt)
    parts={'core':[],'story':[],'life':[]}
    for s in secs:
        title=s.split('\n',1)[0][3:]
        if title.startswith('出現分塊'):
            for p in parts.values(): p.append(s)
            continue
        cat=re.sub(r'（\d+）$','',title)
        if any(cat.startswith(c) or c in cat for c in STORY): parts['story'].append(s)
        elif any(c in cat for c in CORE): parts['core'].append(s)
        else: parts['life'].append(s)
    os.makedirs(f'{O}/{cid}',exist_ok=True)
    out={}
    for k,v in parts.items():
        out[k]=head+'\n\n'+'\n\n'.join(v)
    if story_split:
        main=[];side=[]
        for s in parts['story']:
            lines=s.split('\n'); t=lines[0]
            mm=[l for l in lines[1:] if re.match(r'- \[c0([0-3]\d|4[0-5])\]',l)]
            ss=[l for l in lines[1:] if l.startswith('- [c') and l not in mm]
            other=[l for l in lines[1:] if not l.startswith('- [c')]
            if mm: main.append(t+'\n'+'\n'.join(mm))
            if ss: side.append(t+'\n'+'\n'.join(ss))
        out['story_main']=head+'\n\n（本檔只含主線 c000–c040 與 Scene0 c041–c045 的經歷類事實）\n\n'+'\n\n'.join(main)
        out['story_side']=head+'\n\n（本檔只含角色劇情、服裝、活動、鏡界、登入劇情 c046–c185 的經歷類事實）\n\n'+'\n\n'.join(side)
        del out['story']
    for k,v in out.items():
        open(f'{O}/{cid}/{k}.md','w',encoding='utf-8').write(v)
    return {k:len(v.encode()) for k,v in out.items()}
if __name__=='__main__':
    print(sys.argv[1], split(sys.argv[1], '--story-split' in sys.argv))
