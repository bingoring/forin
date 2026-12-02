# 고치기 전(pre-fix)과 후를 필드 단위로 비교해 바뀐 것 전부를 _fixcheck_or-preop-special-age.txt 에 출력
import yaml, os
H = os.path.dirname(os.path.abspath(__file__)); T = 'or-preop-special-age'
a = yaml.safe_load(open(os.path.join(H, f'{T}.pre-fix.yaml'))); b = yaml.safe_load(open(os.path.join(H, f'{T}.yaml')))
out = []
def walk(x, y, path):
    if isinstance(x, dict) and isinstance(y, dict):
        for k in list(x) + [k for k in y if k not in x]:
            if k not in y: out.append(f'{path}.{k}: 삭제 {x[k]!r}')
            elif k not in x: out.append(f'{path}.{k}: 추가 {y[k]!r}')
            else: walk(x[k], y[k], f'{path}.{k}')
    elif isinstance(x, list) and isinstance(y, list) and len(x) == len(y) and any(isinstance(i, (dict, list)) for i in x):
        for i, (p, q) in enumerate(zip(x, y)): walk(p, q, f'{path}[{i}]')
    elif x != y: out.append(f'{path}: {x!r} -> {y!r}')
wa = {w['id']: w for w in a['words']}; wb = {w['id']: w for w in b['words']}
for i in wa:
    if i not in wb: out.append(f'word {i}: 삭제')
    else: walk(wa[i], wb[i], f'word {i}')
for i in wb:
    if i not in wa: out.append(f'word {i}: 추가')
for si, (s, t) in enumerate(zip(a['situations'], b['situations'])):
    for j, (x, y) in enumerate(zip(s['sentences'], t['sentences'])): walk(x, y, f'S{si}.{j}')
    for j, (x, y) in enumerate(zip(s['nuance'], t['nuance'])): walk(x, y, f'S{si}.nuance[{j}:{x["kind"]}]')
    walk(s['order'], t['order'], f'S{si}.order')
open(os.path.join(H, f'_fixcheck_{T}.txt'), 'w').write('\n'.join(out) + '\n')
print(len(out), 'lines')
