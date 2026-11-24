import json, sys
U = {'1021': '1021-11 第II部序章'}
for i, code in enumerate(range(1022, 1034)):
    U[str(code)] = f'{code}-{12+i} 第II部第{1+i}章'
for i, code in enumerate(range(2071, 2075)):
    U[str(code)] = f'{code} AS第II部第{1+i}章'
def unit(scene):
    if scene.startswith('20'): return U[scene[:4]]
    return U[scene[:4]]
def S(scene, q=None):
    return '{{src:' + unit(scene) + ' ' + scene + (('|' + q) if q else '') + '}}'
EV = []
def e(k, w, c, scene, who, md):
    src = unit(scene) + ' ' + scene
    if '{{src:' not in md:
        md = md + S(scene)
    EV.append({'w': w, 'md': md, 'c': c, 'src': src, 'who': who.split(), 'k': k})
def save(n):
    p = f'/home/user/work/content/timeline/_parts/part2_a.{n}.json'
    json.dump(EV, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(p, len(EV))
