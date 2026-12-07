# or-position-injury 수정 — pre-fix 파일을 읽어 결과를 쓴다(다시 돌려도 같은 결과).
#  1) 검토 B: B 사본(_reviewB_..._after.yaml)에서 문장 distractorsKo·blank·decoy·why와 order 8장을 가져온다
#  2) 검토 A: data_1(단어)·data_2(문장·뉘앙스·order)·data_3(distractorsEn) 값을 얹는다
#  넘긴 것(건드리지 않음): W7 W15 N2 N3 KO3, keyPhrase en·chunks, 0.0·15.1·18.2·19.1의 v46 필드
import yaml, json, copy, os, sys
D = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(D, n)
T = 'or-position-injury'
pre = yaml.safe_load(open(P(f'{T}.pre-fix.yaml'), encoding='utf-8'))
aft = yaml.safe_load(open(P(f'_reviewB_{T}_after.yaml'), encoding='utf-8'))
chg = yaml.safe_load(open(P(f'changes-{T}.pre-fix.yaml'), encoding='utf-8'))
d1 = yaml.safe_load(open(P(f'fix_{T}_data_1.yaml'), encoding='utf-8'))
d2 = yaml.safe_load(open(P(f'fix_{T}_data_2.yaml'), encoding='utf-8'))
d3 = yaml.safe_load(open(P(f'fix_{T}_data_3.yaml'), encoding='utf-8'))
inj = json.load(open(P(f'in-{T}.json'), encoding='utf-8'))
KP = {k if isinstance(k, str) else k['en'] for s in inj['situations'] for k in s['keyPhrases']}
doc = copy.deepcopy(pre)
sits = doc['situations']
W = {w['id']: w for w in doc['words']}
new_changes = []     # (key, entry) — 아래에서 기존 항목과 합친다

def sent(key):
    si, i = map(int, key.split('.'))
    return sits[si]['sentences'][i], si, i

# ---------- 1) 검토 B ----------
for si, (sa, sb) in enumerate(zip(sits, aft['situations'])):
    for x, y in zip(sa['sentences'], sb['sentences']):
        for k in ('distractorsKo', 'blank', 'decoy', 'why'):
            if x.get(k) != y.get(k):
                x[k] = copy.deepcopy(y[k])
    if sa['order'] != sb['order']:
        sa['order'] = copy.deepcopy(sb['order'])

# ---------- 2) 검토 A ----------
# 단어: distractorsEn 74 (W1~W4·W10)
for wid, al in d3['distractorsEn'].items():
    W[wid]['distractorsEn'] = list(al)
# W8 cue · W9 dKo · W11~W13
for wid, v in d1['cue'].items(): W[wid]['cue'] = v
for wid, v in d1['cueKo'].items(): W[wid]['cue'] = v
for wid, v in d1['distractorsKo'].items(): W[wid]['distractorsKo'] = list(v)
for wid, v in d1['ko'].items():
    W[wid]['ko'] = v['ko']
    new_changes.append((('word', wid), {'kind': 'word', 'id': wid, 'fields': ['ko'], 'why': v['why']}))

def set_sentence(key, spec, fields_changed, why):
    x, si, i = sent(key)
    old_en, old_ko = x['en'], x['ko']
    for k, v in spec.items():
        x[k] = copy.deepcopy(v)
    # 이 문장을 예문으로 쓰던 단어: example·exKo를 따라 바꾼다
    for w in doc['words']:
        if w.get('example') == old_en:
            if 'en' in spec: w['example'] = x['en']
            if w.get('exKo') == old_ko: w['exKo'] = x['ko']
            if 'en' in spec and w['id'] not in {r['id'] for r in d1['remove']}:
                new_changes.append((('word', w['id']), {'kind': 'word', 'id': w['id'], 'fields': ['example'], 'why': why}))
    new_changes.append((('sentence', sits[si]['title'], i), {'kind': 'sentence', 'situation': sits[si]['title'], 'index': i, 'fields': fields_changed, 'why': why}))
    return x

# S1 — 0.3 (en·ko·chunks·words + v46 필드). blank는 B 사본 값 유지
s = dict(d2['s0_3'])
set_sentence('0.3', s, ['en', 'ko', 'chunks', 'words'], '몸에 붙인 팔에 손바닥 위(뒤침)는 틀림 — ASA·AORN은 붙인 팔은 중립. 팔 받침대 위 장면으로(검토 A S1 권함 안)')
# S2 — 7.4
set_sentence('7.4', dict(d2['s7_4']), ['en', 'ko', 'chunks'], '근거로 정해진 재평가 간격이 없다 — in an hour를 정해진 간격처럼 말하지 않게(검토 A S2)')
# S3 — chunks만
for key, ch in d2['chunks'].items():
    x, si, i = sent(key)
    assert ' '.join(ch).replace(' .', '.') == x['en'], key
    x['chunks'] = list(ch)
    new_changes.append((('sentence', sits[si]['title'], i), {'kind': 'sentence', 'situation': sits[si]['title'], 'index': i, 'fields': ['chunks'], 'why': '명사구·전치사구를 끊은 chunks를 구 경계로 다시 자름(검토 A S3)'}))
for key, dc in d2['decoy'].items():
    sent(key)[0]['decoy'] = dc
# KO1·KO2 — ko만(en·chunks 그대로)
for key, spec in d2['ko'].items():
    x, si, i = sent(key)
    old_ko = x['ko']
    x['ko'] = spec['ko']
    for k in ('tag', 'distractorsKo'):
        if k in spec: x[k] = spec[k]
    for w in doc['words']:
        if w.get('example') == x['en'] and w.get('exKo') == old_ko:
            w['exKo'] = spec['ko']
    why = {'13.0': '피부는 체온이 아니라 온도 — w-temperature ko를 온도로 고친 이유 그대로(검토 A KO1)',
           '14.0': '주제의 다른 문장은 모두 압력점(검토 A KO2)'}[key]
    new_changes.append((('sentence', sits[si]['title'], i), {'kind': 'sentence', 'situation': sits[si]['title'], 'index': i, 'fields': ['ko'], 'why': why}))
# W5 — 19.1 words에서 w-eight를 뺀다(en·chunks 그대로)
x, si, i = sent('19.1')
x['words'] = [w for w in x['words'] if w != 'w-eight']
new_changes.append((('sentence', sits[si]['title'], i), {'kind': 'sentence', 'situation': sits[si]['title'], 'index': i, 'fields': ['words'], 'why': '쉬운 단어 태그 빼기: w-eight(숫자 단어, 검토 A W5)'}))
# W5·W6 — 단어 지우기
rm = {r['id'] for r in d1['remove']}
doc['words'] = [w for w in doc['words'] if w['id'] not in rm]
for r in d1['remove']:
    new_changes.append((('rm', r['id']), {'kind': 'word-remove', 'id': r['id'], 'why': r['why']}))
for sa in sits:                 # 지운 단어가 어디에도 남지 않았는지
    for x in sa['sentences']:
        assert not (set(x['words']) & rm), x['en']
    for n in sa.get('nuance') or []:
        assert not (set(n.get('words') or []) & rm), n
# N1 — slider 12 exKo
for n in sits[d2['slider_exko']['si']]['nuance']:
    if n['kind'] == 'slider':
        n['exKo'] = d2['slider_exko']['exKo']
# C1 — context 15 OK 장면 [0]
for n in sits[15]['nuance']:
    if n['kind'] == 'context':
        assert 'her hand' in n['scenes'][0]['en']
        n['scenes'][0]['en'] = d2['context15_scene0']
# O1·O2 — order
ln = sits[3]['order']['lines'][0]
ln['en'], ln['ko'] = d2['order3_line0']['en'], d2['order3_line0']['ko']
for si, ko in d2['order_line2_ko'].items():
    sits[si]['order']['lines'][2]['ko'] = ko

# ---------- keyPhrase en·chunks 는 그대로인가 ----------
for sa, sp in zip(sits, pre['situations']):
    for x, y in zip(sa['sentences'], sp['sentences']):
        if y['en'] in KP:
            assert x['en'] == y['en'] and x['chunks'] == y['chunks'], ('KP 변경 금지', y['en'])
for sa in pre['situations']:
    pass

# ---------- 변경 목록: 기존 항목에 합친다 ----------
out = copy.deepcopy(chg)
index = {}
for c in out['changes']:
    if c['kind'] == 'word': index[('word', c['id'])] = c
    elif c['kind'] == 'sentence': index[('sentence', c['situation'], c['index'])] = c
    elif c['kind'] == 'word-remove': index[('rm', c['id'])] = c
for key, e in new_changes:
    if key in index:
        c = index[key]
        if e['kind'] != 'word-remove':
            for f in e['fields']:
                if f not in c.setdefault('fields', []): c['fields'].append(f)
            if e['why'] not in c['why']: c['why'] += ' / ' + e['why']
    else:
        out['changes'].append(e); index[key] = e

yaml.safe_dump(doc, open(P(f'{T}.yaml'), 'w', encoding='utf-8'), allow_unicode=True, sort_keys=False, width=1000)
yaml.safe_dump(out, open(P(f'changes-{T}.yaml'), 'w', encoding='utf-8'), allow_unicode=True, sort_keys=False, width=1000)
print('written; changes', len(out['changes']))
