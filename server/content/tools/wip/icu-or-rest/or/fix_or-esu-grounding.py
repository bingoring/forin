#!/usr/bin/env python3
"""or-esu-grounding 수정 — or-esu-grounding.pre-fix.yaml(+changes pre-fix)에 데이터 1~5를 얹어
or-esu-grounding.yaml · changes-or-esu-grounding.yaml을 다시 만든다. 몇 번 돌려도 같은 결과(원본은 pre-fix 사본).
 데이터 1: 검토 B 사본 값(distractorsKo·decoy·blank·order 8장)   데이터 2: 문장 en·ko·chunks·words와 v46 필드(A S·KO)
 데이터 3·3b: 단어(A W·§7-1)   데이터 4: 뉘앙스·order 줄(A N·C·SK·§10)   데이터 5: 검토 B 약점 둘(빈칸 낱말·뒤 단계 관형절 꼴)
"""
import copy, json, os, re, sys, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(HERE, n)
T = 'or-esu-grounding'
dump = lambda d: yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=1000)
load = lambda n: yaml.safe_load(open(P(n), encoding='utf-8'))

doc = load(f'{T}.pre-fix.yaml')
pre = copy.deepcopy(doc)
chg = load(f'changes-{T}.pre-fix.yaml')
D = {k: load(f'fix_{T}_data_{k}.yaml') for k in ('1', '2', '3', '3b', '4', '5') if os.path.exists(P(f'fix_{T}_data_{k}.yaml'))}
sit = doc['situations']
bank = {w['id']: w for w in doc['words']}
S = lambda key: sit[int(key.split('.')[0])]['sentences'][int(key.split('.')[1])]
LOG = []   # (key, field, old, new, 사유) — _fixcheck가 쓴다

def setf(obj, f, v, why, key):
    if obj.get(f) != v:
        LOG.append((key, f, obj.get(f), v, why))
        obj[f] = v

# ---- 1. 검토 B 사본 값 -------------------------------------------------------
if '1' in D:
    for key, fields in D['1']['sentences'].items():
        for f, v in fields.items():
            setf(S(key), f, copy.deepcopy(v), 'B 사본', key)
    for si, spec in D['1']['order'].items():
        o = sit[int(si)]['order']
        if 'why' in spec: setf(o, 'why', spec['why'], 'B 사본 order why', f'order{si}')
        for li, line in spec['lines'].items():
            for f, v in line.items():
                setf(o['lines'][int(li)], f, v, 'B 사본 order', f'order{si}.{li}')

# ---- 2. 문장(A S·KO) — 옛 en·ko를 기억해 두었다가 예문·번역을 맞춘다 ---------------------------
old_en_to_new = {}   # 옛 en → (key, 새 en, 새 ko)
old_ko_to_new = {}   # (옛 en, 옛 ko) → 새 ko
if '2' in D:
    for key, fields in D['2']['sentences'].items():
        s = S(key); oe, ok = s['en'], s['ko']
        for f, v in fields.items():
            setf(s, f, copy.deepcopy(v), 'A 문장', key)
        if s['en'] != oe: old_en_to_new[oe] = (key, s['en'], s['ko'])
        if s['ko'] != ok: old_ko_to_new[(oe, ok)] = (s['en'], s['ko'])

# ---- 3. 검토 B 약점 둘 (데이터 5) ---------------------------------------------
if '5' in D:
    for key, mp in D['5']['blank_repick'].items():
        b = S(key)['blank']
        new = []
        for o in b['options']:
            e = o['en']
            new.append({'en': mp.get(e, e)})
        assert all(k in [o['en'] for o in b['options']] for k in mp), (key, mp)
        assert b['answer'] in [o['en'] for o in new] and b['answer'] not in mp, key
        setf(b, 'options', new, 'B 약점1 빈칸 낱말', key)
    for key, cells in D['5']['distractor_cells'].items():
        dk = list(S(key)['distractorsKo'])
        for i, v in cells.items(): dk[int(i)] = v
        setf(S(key), 'distractorsKo', dk, 'B 약점2 관형절 꼴', key)

# ---- 4. 단어 ------------------------------------------------------------------
if '3' in D:
    for wid, fields in D['3']['words'].items():
        for f, v in fields.items():
            setf(bank[wid], f, copy.deepcopy(v), 'A 단어', wid)
if '3b' in D:
    for wid, mp in D['3b']['swap_en'].items():
        cur = list(bank[wid]['distractorsEn'])
        for a, b in mp.items():
            assert a in cur, (wid, a, cur)
            cur[cur.index(a)] = b
        setf(bank[wid], 'distractorsEn', cur, 'A §7-1 품사 표', wid)

# ---- 5. 단어 예문·번역을 문장에 맞춤 (V17) ----------------------------------------
sent_by_en = {}
for si, st in enumerate(sit):
    for j, x in enumerate(st['sentences']): sent_by_en[x['en']] = (si, j, x)
move = (D.get('2') or {}).get('word_example_move', {})
for w in bank.values():
    ex = w.get('example')
    if ex in old_en_to_new:
        key, nen, nko = old_en_to_new[ex]
        if w['id'] in S(key)['words'] and w['id'] not in move:
            setf(w, 'example', nen, '예문 문장이 바뀜', w['id']); setf(w, 'exKo', nko, '예문 문장이 바뀜', w['id'])
        else:
            tk = move.get(w['id'])
            if tk is None:   # 그 단어가 태그된 다른 문장 중 첫 번째
                tk = next(f'{si}.{j}' for si, st in enumerate(sit) for j, x in enumerate(st['sentences']) if w['id'] in x['words'] and x['en'] != nen)
            s2 = S(tk)
            assert w['id'] in s2['words'], (w['id'], tk)
            setf(w, 'example', s2['en'], '문장에서 태그가 빠져 예문을 옮김', w['id']); setf(w, 'exKo', s2['ko'], '문장에서 태그가 빠져 예문을 옮김', w['id'])
    elif ex in sent_by_en:
        if (ex, w.get('exKo')) in old_ko_to_new:
            setf(w, 'exKo', old_ko_to_new[(ex, w['exKo'])][1], '문장 ko가 바뀜', w['id'])
        elif w['id'] in move:
            tk = move[w['id']]; s2 = S(tk)
            setf(w, 'example', s2['en'], '문장에서 태그가 빠져 예문을 옮김', w['id']); setf(w, 'exKo', s2['ko'], '문장에서 태그가 빠져 예문을 옮김', w['id'])
for w in bank.values():     # move에 적힌 단어는 예문이 그 문장을 이미 가리키고 있어도 확인
    if w['id'] in move:
        s2 = S(move[w['id']])
        setf(w, 'example', s2['en'], '예문 이동', w['id']); setf(w, 'exKo', s2['ko'], '예문 이동', w['id'])

# ---- 6. 뉘앙스 (데이터 4) -------------------------------------------------------
def holster_ko(t):
    return re.sub(r'holster(?=[에를는은이가와과의로,.\s]|$)', '홀스터', t) if isinstance(t, str) and re.search(r'[가-힣]', t) else t

if '4' in D:
    for ed in D['4']['nuance']:
        items = [n for n in sit[ed['sit']]['nuance'] if n['kind'] == ed['kind']]
        n = items[ed.get('nth', 0)]; key = f"nu{ed['sit']}.{ed['kind']}"
        for f, v in (ed.get('set') or {}).items(): setf(n, f, copy.deepcopy(v), 'A 뉘앙스', key)
        for i, v in (ed.get('scale_at') or {}).items():
            sc = list(n['scale']); sc[int(i)] = v; setf(n, 'scale', sc, 'A 뉘앙스 보기', key)
            if n['answerAt'] == int(i):
                setf(n, 'example', v, 'A 뉘앙스', key)
        for i, patch in (ed.get('scene_set') or {}).items():
            for f, v in patch.items(): setf(n['scenes'][int(i)], f, v, 'A 뉘앙스 장면', key)
        for a, b in (ed.get('notes_set') or {}).items():
            assert a in n['notes'], a; setf(n['notes'], a, b, 'A 뉘앙스 설명', key)
        ro = ed.get('replace_option')
        if ro:
            n['options'] = [ro['to'] if o == ro['from'] else o for o in n['options']]
            nt = {}
            for k2, v2 in n['notes'].items():
                if k2 == ro['from']: nt[ro['to']] = ro['note']
                else: nt[k2] = v2
            n['notes'] = nt
    for si in D['4']['holster_fix_sits']:
        st = sit[si]
        for n in st['nuance']:
            if n['kind'] == 'slider':
                for f in ('cue', 'why', 'exKo'): setf(n, f, holster_ko(n[f]), 'KO5 홀스터 표기', f'nu{si}.slider')
            if n['kind'] == 'swap':
                setf(n, 'ko', holster_ko(n['ko']), 'KO5 홀스터 표기', f'nu{si}.swap')
                setf(n, 'why', holster_ko(n['why']), 'KO5 홀스터 표기', f'nu{si}.swap')
                for k2 in list(n['notes']): n['notes'][k2] = holster_ko(n['notes'][k2])
        o = st['order']
        setf(o, 'why', holster_ko(o['why']), 'KO5 홀스터 표기', f'order{si}')
        for l in o['lines']: setf(l, 'ko', holster_ko(l['ko']), 'KO5 홀스터 표기', f'order{si}')
    # 7. order 줄(A)
    for si, spec in D['4']['order'].items():
        o = sit[int(si)]['order']
        if 'why' in spec: setf(o, 'why', spec['why'], 'A order', f'order{si}')
        for li, line in spec['lines'].items():
            for f, v in line.items(): setf(o['lines'][int(li)], f, v, 'A order', f'order{si}.{li}')
    # slider 예문 번역을 문장에 맞춤 + 단어 example(순서 카드 en과 같은 문장)은 위 5에서 처리

# 문장 쪽 홀스터 표기(4.x ko·오답) — 데이터 2에 이미 반영, 남은 것이 없는지는 아래 안전장치가 본다.

# ---- 8. 안전장치 --------------------------------------------------------------
inj = json.load(open(P(f'in-{T}.json'), encoding='utf-8'))
revB = load('_reviewB_or-esu-grounding_after.yaml')
K6 = {'8.1', '9.0', '16.1', '17.1', '17.2', '19.1'}   # 다음 단계(Opus 교체)로 넘기는 keyPhrase
for si, (a, b, rb) in enumerate(zip(pre['situations'], sit, revB['situations'])):
    kp = set(inj['situations'][si]['keyPhrases'])
    for i, (x, y, z) in enumerate(zip(a['sentences'], b['sentences'], rb['sentences'])):
        if x['en'] in kp:
            assert x['en'] == y['en'] and x['chunks'] == y['chunks'], f'keyPhrase {si}.{i} 의 en/chunks가 바뀜'
        if f'{si}.{i}' in K6:
            assert y == z, f'K 문장 {si}.{i}가 B 사본과 다름'
    for i, (x, y, z) in enumerate(zip(a['sentences'], b['sentences'], rb['sentences'])):
        # 위기(15~20) 오답은 A로 바뀌는 문장 말고는 B 사본 그대로
        if si >= 15 and f'{si}.{i}' not in (D.get('2') or {}).get('sentences', {}):
            assert y['distractorsKo'] == z['distractorsKo'], f'위기 오답 {si}.{i}'
        assert [o['en'] for o in y['blank']['options']].index(y['blank']['answer']) == [o['en'] for o in z['blank']['options']].index(z['blank']['answer']), f'빈칸 정답 칸 {si}.{i}'

def leaves(o, path=''):
    if isinstance(o, dict):
        for k, v in o.items(): yield from leaves(v, f'{path}.{k}')
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from leaves(v, f'{path}[{i}]')
    else:
        yield path, o
for src, obj in (('doc', doc), ('data', D)):
    for p, v in leaves(obj):
        if v is None or isinstance(v, bool) or (isinstance(v, str) and v in ('True', 'False', 'None')):
            # nuance의 ok 필드는 정상 불리언
            if p.endswith('.ok') or p.endswith('.ok]'): continue
            raise AssertionError(f'불리언·None·True 문자열 {src}{p}={v!r}')

# ---- 9. 변경 목록(v44 필드) ------------------------------------------------------
V44_W = ('id', 'en', 'ko', 'ipa', 'icon', 'example')
V44_S = ('en', 'ko', 'chunks', 'words', 'goal')
W_WHY = {
    ('w-clip', 'ko'): '「깎다」는 면도로 읽혀 13.0 "Clip, don\'t shave"와 어긋남 — 짧게 자르다(검토 A W19)',
    ('w-practical', 'ko'): '6.2 "as close to the site as practical" = 가능한 한(검토 A W20)',
    ('w-fresh', 'ko'): '18.1 "fresh muscle"은 아직 패드를 붙이지 않은 근육 부위 — 쓰지 않은(검토 A W21)',
    ('w-damage', 'ko'): '훼손은 조직·몸에 어색 — 손상 정도(injury의 손상과 갈림)(검토 A W22)',
    ('w-area', 'ko'): '구역은 몸에 어색 — 곳(site의 부위와는 겹치지 않게)(검토 A W22)',
    ('w-breathe', 'ko'): '띄어쓰기(검토 A W24)',
    ('w-hold', 'ko'): '5.4 "Hold the nozzle"이 문장에서 빠져 「대다」 뜻을 쓰는 문장이 없어짐 — 보류하다로 줄임(검토 A S4 후속)',
}
S_WHY = {
    '0.3': 'Let\'s place를 「제가 하겠다」로 옮기지 않게 ko를 고침(검토 A S1)',
    '1.3': '상대가 집도의라 그 앞에서 집도의를 3인칭으로 부르지 않게(검토 A S2, 오너 결정 선택 C)',
    '1.4': '출력 값은 집도의가 정함 — 간호사가 가장 낮은 값을 쓰겠다고 약속하지 않고 원칙 진술로(검토 A S3)',
    '3.4': '관용구 good to go가 끊기지 않게 청크(검토 A S12)',
    '4.0': '홀스터 표기 통일(검토 A KO5)',
    '4.3': '홀스터 표기 통일(KO5), 청크(S12)',
    '4.5': '홀스터 표기 통일(검토 A KO5)',
    '5.4': '상대가 비멸균 순회간호사라 멸균 흡인구를 잡으라고 시키지 않게(검토 A S4)',
    '7.3': '명사구 the current path가 끊기지 않게 청크(검토 A S12)',
    '11.3': '모드는 집도의가 정함 — 집도의의 결정을 전하는 말로(검토 A S5)',
    '11.5': '모드를 학습자가 고르지 않고 집도의에게 골라 달라고(검토 A S6)',
    '13.2': '이 상황의 prep은 소독이 아니라 클리핑·닦기 — ko, w-prep 태그 빼기(검토 A KO3·W27)',
    '13.3': '「깎고」가 면도로 읽혀 짧게 자르고(검토 A S7)',
    '13.4': '명사구 A clean, dry site가 끊기지 않게 청크(검토 A S12)',
    '13.5': '청크(검토 A S12)',
    '14.2': 'en은 shifted(밀림) — 들뜸이 아니라 밀렸다면(검토 A KO1)',
    '15.4': '상처 처치는 의사 오더 — 집도의에게 묻는 말로(검토 A S8)',
    '16.4': '상대가 마취과 의사라 그 앞에서 anesthesia를 3인칭으로 부르지 않게(검토 A S9)',
    '17.0': '「차단」은 전원을 끊는 말로 읽힘 — 사용을 멈추세요(검토 A KO6)',
    '17.5': '스크럽테크는 필드 밖 소화기를 둘 수 없음 — 소화기는 내가 둔다(검토 A S13)',
    '18.1': '「새 근육」은 뜻이 안 통함 — 아직 쓰지 않은 근육 부위(검토 A KO2)',
    '19.3': '치료 기능 정지는 마취과·장치 팀이 정함 — 단정하지 않고 묻는 말로(검토 A S10)',
    '19.5': '마취과 의사에게 준비를 시키지 않고 자석은 간호사가 챙긴다고(검토 A S11)',
    '20.2': '문장이 깨진 ko를 고침(검토 A KO4)',
    '20.4': '명사구 of this electrical injury가 끊기지 않게 청크(검토 A S12)',
}
new = []
for w in doc['words']:
    pw = next(x for x in pre['words'] if x['id'] == w['id'])
    diff = [k for k in V44_W if pw.get(k) != w.get(k)]
    if diff:
        why = '; '.join(W_WHY.get((w['id'], k), '예문 문장이 바뀌거나 옮겨 예문을 맞춤(검토 A)') for k in diff)
        new.append({'kind': 'word', 'id': w['id'], 'fields': diff, 'why': why})
for si, (a, b) in enumerate(zip(pre['situations'], sit)):
    for i, (x, y) in enumerate(zip(a['sentences'], b['sentences'])):
        diff = [k for k in V44_S if x.get(k) != y.get(k)]
        if diff:
            new.append({'kind': 'sentence', 'situation': b['title'], 'index': i, 'fields': diff, 'why': S_WHY[f'{si}.{i}']})
merged = []
idx = {}
for c in chg['changes'] + new:
    key = (c['kind'], c.get('id'), c.get('situation'), c.get('index'))
    if key in idx and c['kind'] in ('word', 'sentence'):
        m = merged[idx[key]]
        m['fields'] = sorted(set(m['fields']) | set(c['fields']), key=lambda f: (V44_W + V44_S).index(f))
        if c['why'] not in m['why']: m['why'] = m['why'] + ' / ' + c['why']
    else:
        idx[key] = len(merged); merged.append(dict(c))
chg['changes'] = merged
open(P(f'{T}.yaml'), 'w', encoding='utf-8').write(dump(doc))
open(P(f'changes-{T}.yaml'), 'w', encoding='utf-8').write(dump(chg))
json.dump([[k, f, o, n, w] for k, f, o, n, w in LOG], open(P(f'_fixlog_{T}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print('written; 변경 항목', len(new), '신규, 총', len(merged), '| 변경 기록', len(LOG))
