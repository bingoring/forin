# B 검토 새 값 적용 — or-preop-special-age
# prop1~4(.py)의 P 목록을 읽어 원본에 얹고, 기계 확인(V20·한쪽은 정답 길이 이하·빈칸 경계·decoy·order 15단어·B 필드만 바뀜)을 한 뒤
# _reviewB_or-preop-special-age_after.yaml 과 _proposal.json 을 쓴다.
# 사용: python3 _reviewB_or-preop-special-age_patch.py
import yaml, json, re, copy, sys, importlib.util, os
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'or-preop-special-age.yaml')
OUT = os.path.join(HERE, '_reviewB_or-preop-special-age_after.yaml')
PJ = os.path.join(HERE, '_reviewB_or-preop-special-age_proposal.json')

def load_props():
    P = []
    for i in range(1, 6):
        f = os.path.join(HERE, f'_reviewB_or-preop-special-age_prop{i}.py')
        if not os.path.exists(f):
            continue
        spec = importlib.util.spec_from_file_location(f'prop{i}', f)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        P += m.P
    return P

def ln(s): return len(re.sub(r'\s', '', s))
def tell(a, b):
    x, y = ln(a), ln(b)
    return max(x, y) / min(x, y) > 1.25 and abs(x - y) > 3
def bl(b): return f"{' / '.join(o['en'] for o in b['options'])} (정답 {b['answer']})"

orig = yaml.safe_load(open(SRC))
doc = copy.deepcopy(orig)
P = load_props()
errs = []
seen = set()
for p in P:
    key = (p['k'], p['f'])
    if key in seen: errs.append(f'중복 항목 {key}')
    seen.add(key)
    if p['f'] == 'order':
        si = int(p['k'][1:])
        o = doc['situations'][si]['order']
        for idx, ch in p['lines'].items():
            for fk, fv in ch.items():
                o['lines'][idx - 1][fk] = fv
        if p.get('why_new'): o['why'] = p['why_new']
        if p.get('ko_new'): o['ko'] = p['ko_new']
        continue
    si, j = map(int, p['k'].split('.'))
    x = doc['situations'][si]['sentences'][j]
    f = p['f']
    if f in ('d1', 'd2'):
        i = 0 if f == 'd1' else 1
        if x['distractorsKo'][i] != p['old']: errs.append(f"{p['k']} {f} old 불일치: {x['distractorsKo'][i]!r} != {p['old']!r}")
        x['distractorsKo'][i] = p['new']
    elif f == 'blank':
        if bl(x['blank']) != p['old']: errs.append(f"{p['k']} blank old 불일치: {bl(x['blank'])!r}")
        oldpos = [o['en'] for o in x['blank']['options']].index(x['blank']['answer'])
        x['blank'] = {'answer': p['new']['answer'], 'options': [{'en': e} for e in p['new']['options']]}
        newpos = p['new']['options'].index(p['new']['answer'])
        if oldpos != newpos and not p.get('movepos'): errs.append(f"{p['k']} 빈칸 정답 칸이 {oldpos+1}→{newpos+1}로 바뀜")
    elif f in ('decoy', 'why', 'tag', 'icon'):
        if x[f] != p['old']: errs.append(f"{p['k']} {f} old 불일치: {x[f]!r}")
        x[f] = p['new']
    else:
        errs.append(f'모르는 필드 {f}')

# 기계 확인
B_SENT = {'tag', 'icon', 'why', 'decoy', 'distractorsKo', 'blank'}
for si, (s0, s1) in enumerate(zip(orig['situations'], doc['situations'])):
    for k in s0:
        if k not in ('sentences', 'order') and s0[k] != s1[k]: errs.append(f'S{si} {k} 바뀜')
    for j, (a, b) in enumerate(zip(s0['sentences'], s1['sentences'])):
        for k in a:
            if k not in B_SENT and a[k] != b[k]: errs.append(f'{si}.{j} {k} 바뀜(B 필드 아님)')
        ko = b['ko']; ds = b['distractorsKo']
        if len(set(ds + [ko])) != 3: errs.append(f'{si}.{j} 오답이 겹치거나 정답과 같음')
        for d in ds:
            if tell(ko, d): errs.append(f'{si}.{j} V20 길이: {d} ({ln(d)} vs {ln(ko)})')
        if min(ln(d) for d in ds) > ln(ko): errs.append(f'{si}.{j} 두 오답 모두 정답보다 김')
        bk = b['blank']; opts = [o['en'] for o in bk['options']]
        if len(opts) != 4 or len(set(opts)) != 4 or bk['answer'] not in opts: errs.append(f'{si}.{j} 빈칸 선택지 모양')
        if len(re.findall(r'(?<![A-Za-z])' + re.escape(bk['answer']) + r'(?![A-Za-z])', b['en'])) != 1: errs.append(f'{si}.{j} 빈칸 정답 경계')
        dc = b['decoy']
        if dc in b['chunks'] or dc.lower() in b['en'].lower(): errs.append(f'{si}.{j} decoy가 청크·en 안에 있음')
    o = s1['order']
    if len(o['lines']) != 4: errs.append(f'S{si} order 줄 수')
    for i, l in enumerate(o['lines']):
        if len(l['en'].split()) > 15: errs.append(f'S{si} order {i+1}줄 15단어 넘음: {len(l["en"].split())}')
    if len(set(l['en'] for l in o['lines'])) != 4: errs.append(f'S{si} order 줄 겹침')
if doc['words'] != orig['words']: errs.append('words 바뀜')

if errs:
    print('\n'.join(errs)); print(f'== 오류 {len(errs)}'); sys.exit(1)
yaml.safe_dump(doc, open(OUT, 'w'), allow_unicode=True, sort_keys=False, width=4096)
json.dump(P, open(PJ, 'w'), ensure_ascii=False, indent=1)
print(f'적용 {len(P)}건 → {OUT}')
