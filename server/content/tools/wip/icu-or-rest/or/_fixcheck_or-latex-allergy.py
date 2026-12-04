import yaml, os
D = os.path.dirname(os.path.abspath(__file__))
T = 'or-latex-allergy'
def L(p): return yaml.safe_load(open(os.path.join(D, p), encoding='utf-8'))
def diff(a, b, tag):
    out = []
    def walk(x, y, p, ctx):
        if isinstance(x, dict) and isinstance(y, dict):
            for k in list(x) + [k for k in y if k not in x]:
                if k not in x: out.append(f'{ctx}{p}/{k}: (없음) -> {y[k]!r}')
                elif k not in y: out.append(f'{ctx}{p}/{k}: {x[k]!r} -> (삭제)')
                else: walk(x[k], y[k], p + '/' + str(k), ctx)
        elif isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
            for i, (u, v) in enumerate(zip(x, y)): walk(u, v, p + f'[{i}]', ctx)
        elif x != y: out.append(f'{ctx}{p}: {x!r} -> {y!r}')
    wa = {w['id']: w for w in a['words']}; wb = {w['id']: w for w in b['words']}
    for i in wa:
        if i not in wb: out.append(f'단어 {i} (삭제)')
    for i in wb:
        if i not in wa: out.append(f'단어 {i} (추가)')
    for i in wa:
        if i in wb: walk(wa[i], wb[i], '', '단어 ' + i + ' ')
    for si, (sa, sb) in enumerate(zip(a['situations'], b['situations'])):
        for j, (x, y) in enumerate(zip(sa['sentences'], sb['sentences'])): walk(x, y, '', f'S{si}.{j} ')
        for k, (x, y) in enumerate(zip(sa['nuance'], sb['nuance'])): walk(x, y, '', f'S{si} nuance[{k}]({x["kind"]}) ')
        walk(sa['order'], sb['order'], '', f'S{si} order ')
        for f in sa:
            if f not in ('sentences', 'nuance', 'order') and sa[f] != sb[f]: out.append(f'S{si} {f}: 바뀜')
    return out
P = L(f'{T}.pre-fix.yaml'); B = L(f'_reviewB_{T}_after.yaml'); F = L(f'{T}.yaml')
o1 = diff(P, F, 'pre'); o2 = diff(B, F, 'B')
with open(os.path.join(D, f'_fixcheck_{T}.txt'), 'w', encoding='utf-8') as f:
    f.write(f'## 1. 고치기 전(pre-fix) -> 고친 뒤: {len(o1)}줄\n' + '\n'.join(o1) + '\n\n')
    f.write(f'## 2. B 검토 사본(_reviewB_..._after.yaml) -> 고친 뒤: {len(o2)}줄\n' + '\n'.join(o2) + '\n')
print(len(o1), len(o2))
