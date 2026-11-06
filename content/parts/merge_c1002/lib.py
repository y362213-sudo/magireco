import json,re
P='/home/user/work/content/parts/'
def load_story(n):
    md=json.load(open(P+f'c1002.story{n}.json'))['md']
    secs=[];cur=None
    for para in re.split(r'\n\s*\n',md.strip()):
        para=para.strip()
        if not para: continue
        if para.startswith('### '):
            lines=para.split('\n')
            cur={'h':lines[0][4:].strip(),'p':[]}
            secs.append(cur)
            rest='\n'.join(lines[1:]).strip()
            if rest: cur['p'].append(rest)
        else:
            cur['p'].append(para)
    return secs
S={n:load_story(n) for n in (1,2,3)}
