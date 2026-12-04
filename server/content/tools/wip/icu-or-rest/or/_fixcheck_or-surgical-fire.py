# 고치기 전(pre-fix)과 후(or-surgical-fire.yaml)를 필드 단위로 비교해 바뀐 것을 전부 출력한다.
import yaml
a = yaml.safe_load(open('or-surgical-fire.pre-fix.yaml')); b = yaml.safe_load(open('or-surgical-fire.yaml'))
def diff(x, y, path, out):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in list(x) + [k for k in y if k not in x]:
            if k not in y: out.append((path + '.' + k, x[k], '<삭제>'))
            elif k not in x: out.append((path + '.' + k, '<없음>', y[k]))
            else: diff(x[k], y[k], path + '.' + k, out)
    elif isinstance(x, list) and isinstance(y, list) and len(x) == len(y) and any(isinstance(i, (dict, list)) for i in x):
        for i, (p, q) in enumerate(zip(x, y)): diff(p, q, f'{path}[{i}]', out)
    elif x != y: out.append((path, x, y))
out = []
wa = {w['id']: w for w in a['words']}; wb = {w['id']: w for w in b['words']}
for i in wa:
    if i not in wb: out.append((f'word {i}', '(있었음)', '<단어 삭제>'))
    else: diff(wa[i], wb[i], f'word {i}', out)
for i in wb:
    if i not in wa: out.append((f'word {i}', '<없음>', '<추가>'))
for si, (s, t) in enumerate(zip(a['situations'], b['situations'])):
    for j, (x, y) in enumerate(zip(s['sentences'], t['sentences'])): diff(x, y, f'S{si}.{j} sentence', out)
    diff(s['nuance'], t['nuance'], f'S{si} nuance', out)
    diff(s['order'], t['order'], f'S{si} order', out)
with open('_fixcheck_or-surgical-fire.txt', 'w', encoding='utf-8') as f:
    for p, x, y in out: f.write(f'{p}\n   전: {x}\n   후: {y}\n')
    f.write(f'\n== 총 {len(out)}건\n')
print(len(out))
