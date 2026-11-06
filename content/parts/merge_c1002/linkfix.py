import json,re,sys
short={'c1001':'彩羽','c1003':'鶴乃','c1004':'莎奈','c1005':'菲莉希亞','c1006':'美冬','c1010':'桃子','c1009':'玲奈','c1011':'楓',
'c1016':'十七夜','c1017':'御魂','c1015':'憂','c1007':'燈花','c1014':'音夢','c3049':'加奈惠','c3037':'梅露','c1008':'阿莉娜',
'c2005':'麻美','c2006':'杏子','c2004':'沙耶香','c1021':'結菜','c3010':'莉愛','c3026':'木葉','c3018':'帆奈',
'c3005':'七香','c3003':'雛乃','c1012':'花凜','c1020':'籠目','c1028':'姬奈','c1025':'靜香','c1033':'拉比','c1042':'小丘比','c1044':'瀨奈命','c3007':'雫','c3043':'櫻子','c1037':'那由他','c1024':'樹里'}
EXTRA={'c1015':r'(?<![擔隱煩])憂(?![鬱慮心愁])'}
def mask(t):
    m=list(t)
    for rx in [r'\{\{src:[^}]*\}\}', r'\[\[[^\]]*\]\]', r'〈[^〉]*〉', r'《[^》]*》', r'(?m)^>.*$', r'「[^」]*[぀-ヿ][^」]*」', r'\*\*[^*\n]*\*\*', r'(?m)^###.*$', r'阿見莉愛']:
        for mm in re.finditer(rx,t):
            for i in range(mm.start(),mm.end()): m[i]='\0'
    return ''.join(m)
def fix(t, report=False):
    out=[]
    for cid,n in short.items():
        mt=mask(t)
        lm=re.search(r'\[\['+cid+r'(\||\]\])',t)
        rx=EXTRA.get(cid, re.escape(n))
        pm=re.search(rx,mt)
        if pm and (lm is None or pm.start()<lm.start()):
            s=pm.start()
            out.append((cid,n,t[max(0,s-15):s+len(n)+10].replace('\n',' ')))
            t=t[:s]+f'[[{cid}|{n}]]'+t[s+len(n):]
    return t,out
if __name__=='__main__':
    page=json.load(open('/home/user/work/content/pages/c1002.json'))
    for s in page['secs']:
        if s['id']=='overview': continue
        t,out=fix(s['md'])
        for o in out: print(s['id'],o)
