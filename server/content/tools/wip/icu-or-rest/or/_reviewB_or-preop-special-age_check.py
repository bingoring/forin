# 목록(md)·제안(json)·사본(yaml) 대조 — 사본의 B 필드 차이가 모두 목록에 있고, 목록의 새 값이 모두 사본에 있는가
import yaml, json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
a = yaml.safe_load(open(os.path.join(HERE, 'or-preop-special-age.yaml')))
b = yaml.safe_load(open(os.path.join(HERE, '_reviewB_or-preop-special-age_after.yaml')))
P = json.load(open(os.path.join(HERE, '_reviewB_or-preop-special-age_proposal.json')))
md = open(os.path.join(HERE, 'fix-or-preop-special-age-B.md')).read()
errs = []
# 1) 사본의 차이 → 목록에 있는가
have = {(p['k'], p['f']) for p in P}
FM = {'tag': 'tag', 'icon': 'icon', 'why': 'why', 'decoy': 'decoy', 'blank': 'blank'}
ndiff = 0
for si, (s0, s1) in enumerate(zip(a['situations'], b['situations'])):
    for j, (x, y) in enumerate(zip(s0['sentences'], s1['sentences'])):
        k = f'{si}.{j}'
        for i, f in enumerate(('d1', 'd2')):
            if x['distractorsKo'][i] != y['distractorsKo'][i]:
                ndiff += 1
                if (k, f) not in have: errs.append(f'사본에만 있는 차이 {k} {f}')
        for f in FM:
            if x[f] != y[f]:
                ndiff += 1
                if (k, f) not in have: errs.append(f'사본에만 있는 차이 {k} {f}')
    if s0['order'] != s1['order']:
        ndiff += 1
        if (f'S{si}', 'order') not in have: errs.append(f'사본에만 있는 차이 S{si} order')
# 2) 목록의 새 값 → 사본과 같은가, md에 그대로 적혔는가
for p in P:
    if p['f'] == 'order':
        si = int(p['k'][1:]); o = b['situations'][si]['order']
        for idx, ch in p['lines'].items():
            for fk, fv in ch.items():
                if o['lines'][int(idx) - 1].get(fk) != fv: errs.append(f'{p["k"]} {idx}줄 {fk} 사본과 다름')
                if fk == 'en' and f'**"{fv}"**' not in md: errs.append(f'{p["k"]} {idx}줄 en이 md에 없음')
        if p.get('why_new') and o['why'] != p['why_new']: errs.append(f'{p["k"]} why 사본과 다름')
        continue
    si, j = map(int, p['k'].split('.')); y = b['situations'][si]['sentences'][j]
    if p['f'] in ('d1', 'd2'):
        v = y['distractorsKo'][0 if p['f'] == 'd1' else 1]
        if v != p['new']: errs.append(f'{p["k"]} {p["f"]} 사본과 다름')
        if f'**"{p["new"]}"**' not in md: errs.append(f'{p["k"]} {p["f"]} md에 없음')
    elif p['f'] == 'blank':
        opts = [o['en'] for o in y['blank']['options']]
        if y['blank']['answer'] != p['new']['answer'] or opts != p['new']['options']: errs.append(f'{p["k"]} blank 사본과 다름')
        if f"answer `{p['new']['answer']}` · {' / '.join(p['new']['options'])}" not in md: errs.append(f'{p["k"]} blank md에 없음')
    else:
        if y[p['f']] != p['new']: errs.append(f'{p["k"]} {p["f"]} 사본과 다름')
        if f"`{p['new']}`" not in md: errs.append(f'{p["k"]} {p["f"]} md에 없음')
n_md = md.count('    - 새 값:') + sum(len(p['lines']) for p in P if p['f'] == 'order')
print(f'제안 {len(P)}건 · 사본 차이 {ndiff}곳 · md 새 값 줄 {md.count("    - 새 값:")} + order 줄 {n_md - md.count("    - 새 값:")}')
print('대조 오류', len(errs)); print('\n'.join(errs))
