#!/usr/bin/env python3
"""or-scrub-gowning 수정 — pre-fix를 읽어 or-scrub-gowning.yaml과 changes-or-scrub-gowning.yaml을 다시 쓴다(다시 돌려도 같은 결과).
1) B 검토 사본(_reviewB_..._after.yaml)의 B 몫(distractorsKo·decoy·blank·why·tag·order)을 가져오고
2) A 수정(data_1 문장 · data_2 단어 · data_3 뉘앙스 · data_4 order)을 얹는다.
B 사본의 빈칸 선택지 순서·정답 칸은 그대로 둔다(A 때문에 정답이 바뀐 12.4·14.0·14.4만 같은 칸에 새 정답을 놓음).
changes는 changes-or-scrub-gowning.pre-fix.yaml(고정 원본)과 base 대비 diff로 만든다."""
import copy, json, os, sys, yaml

D = os.path.dirname(os.path.abspath(__file__))
T = 'or-scrub-gowning'
def L(p): return yaml.safe_load(open(os.path.join(D, p), encoding='utf-8'))

P = L(f'{T}.pre-fix.yaml')
B = L(f'_reviewB_{T}_after.yaml')
BASE = L(f'base-{T}.yaml')
IN = json.load(open(os.path.join(D, f'in-{T}.json'), encoding='utf-8'))
d1, d2, d3, d4 = (L(f'fix_{T}_data_{i}.yaml') for i in (1, 2, 3, 4))
doc = copy.deepcopy(P)
old_en = {}

# 1. B 몫
for i, (s, bs) in enumerate(zip(doc['situations'], B['situations'])):
    for k, (x, bx) in enumerate(zip(s['sentences'], bs['sentences'])):
        assert x['en'] == bx['en'] and x['ko'] == bx['ko'], (i, k)
        old_en[(i, k)] = x['en']
        for f in ('distractorsKo', 'decoy', 'blank', 'why', 'tag'):
            x[f] = copy.deepcopy(bx[f])
    s['order'] = copy.deepcopy(bs['order'])

# 2. 문장
for key, ch in d1['sentences'].items():
    i, k = map(int, key.split('.'))
    x = doc['situations'][i]['sentences'][k]
    assert x['en'] == ch['old'], (key, x['en'])
    for f, v in ch.items():
        if f == 'old':
            continue
        elif f == 'blank':
            old_opts = [o['en'] for o in x['blank']['options']]
            slot = old_opts.index(x['blank']['answer'])
            ops = list(v['options'])
            assert ops[0] == v['answer'] and len(ops) == 4 and len(set(ops)) == 4, key
            ops.insert(slot, ops.pop(0))          # 정답을 B 사본과 같은 칸에
            x['blank'] = {'answer': v['answer'], 'options': [{'en': o} for o in ops]}
        elif f == 'words_remove':
            for wid in v:
                assert wid in x['words'], (key, wid)
                x['words'].remove(wid)
        elif f == 'why_append':
            x['why'] = x['why'].rstrip() + ' ' + v
        else:
            x[f] = v

# 3. 단어
W = {w['id']: w for w in doc['words']}
for wid, lst in d2['dEn_set'].items():
    assert wid in W and len(lst) == 2, wid
    W[wid]['distractorsEn'] = list(lst)
for wid, lst in d2['dKo_set'].items():
    assert wid in W and len(lst) == 2, wid
    W[wid]['distractorsKo'] = list(lst)
for wid, lst in d2['decoyChips_set'].items():
    assert wid in W, wid
    W[wid]['decoyChips'] = list(lst)
for wid, ch in d2['set'].items():
    for f, v in ch.items(): W[wid][f] = v
SENT = {x['en']: x for s in doc['situations'] for x in s['sentences']}
OLD2NEW = {old_en[a]: doc['situations'][a[0]]['sentences'][a[1]]['en'] for a in old_en}
for w in doc['words']:
    ex = w['example']
    if ex in OLD2NEW and OLD2NEW[ex] != ex:
        w['example'] = OLD2NEW[ex]        # 예문이 바뀐 문장이면 새 문장으로
        ex = w['example']
    if ex in SENT:
        w['exKo'] = SENT[ex]['ko']
for wid, ch in d2['set'].items():
    if 'exKo' in ch:                      # 예문을 직접 지정한 단어(w-break)의 exKo는 지정값과 문장 ko가 같아야 한다
        assert W[wid]['exKo'] == ch['exKo'], (wid, W[wid]['exKo'], ch['exKo'])

# 4. 뉘앙스
for key, ch in d3['nuance'].items():
    si, kind = key.split(':')
    n = [x for x in doc['situations'][int(si)]['nuance'] if x['kind'] == kind]
    assert len(n) == 1, key
    n = n[0]
    for f, v in ch.items():
        if f == 'answer_rename':
            old, new = v['old'], v['new']
            assert old in n['options'], (key, old)
            n['options'] = [new if o == old else o for o in n['options']]
            n['before'] = [new if o == old else o for o in n['before']]
            if n['answer'] == old: n['answer'] = new
            assert old in n['notes'], (key, old)
            n['notes'] = {(new if a == old else a): b for a, b in n['notes'].items()}
        elif f == 'scale_set':
            for a, b in v.items(): n['scale'][int(a)] = b
        elif f == 'scene_set':
            for a, b in v.items(): n['scenes'][int(a)].update(b)
        elif f == 'notes_set':
            for a, b in v.items():
                assert a in n['notes'], (key, a)
                n['notes'][a] = b
        elif f == 'words_remove':
            for wid in v:
                assert wid in n['words'], (key, wid)
                n['words'].remove(wid)
        else:
            n[f] = v
    if kind == 'context':
        assert sum(1 for sc in n['scenes'] if not sc['ok']) == 1, key
    if kind == 'swap':
        assert n['answer'] in n['options'] and n['before'][1] in n['options'] and set(n['notes']) == set(n['options']), key
for s in doc['situations']:
    for n in s['nuance']:
        if n['kind'] == 'slider':
            ex = n['example']
            if ex in OLD2NEW and OLD2NEW[ex] != ex:
                sys.exit(f'slider example stale: {ex}')
            if ex in SENT: n['exKo'] = SENT[ex]['ko']

# 5. order
for key, ch in d4['order'].items():
    o = doc['situations'][int(key)]['order']
    for ln, v in ch.get('lines', {}).items():
        o['lines'][int(ln) - 1].update(v)
    if 'why' in ch: o['why'] = ch['why']
    if 'why_replace' in ch:
        a, b = ch['why_replace']
        assert a in o['why'], (key, a)
        o['why'] = o['why'].replace(a, b)

# 6. changes
base_w = {w['id']: w for w in BASE['words']}
chg = L(f'changes-{T}.pre-fix.yaml')
old = chg['changes']
WHY_S = {
 (2, 0): "청크가 through the closed-glove / technique으로 명사구를 끊음 — 구 경계로(A 청크)",
 (4, 3): "ko가 손목 위쪽으로는이라 en(손부터 손목 너머까지)과 범위가 다름 — 손부터 손목 너머까지로, w-nothing·w-past·w-wrist 예문 ko 맞춤(A ko)",
 (5, 4): "장갑을 끼워 주는 사람은 이미 장갑을 껴 피부가 드러나지 않음 — 지킬 것은 착용자의 맨손이 멸균 장갑에 닿지 않는 것(A 사실). 당신 표현도 뺌",
 (6, 0): "break scrub은 가운·장갑을 벗고 필드를 떠나는 큰 일(장갑 한 짝 교체가 아님) — 물러나서 다시 끼기로(A 사실, 같은 상황 swap·slider와 맞춤)",
 (6, 4): "break scrub을 장갑 한 짝 교체에 씀 — 물러나서 새 장갑을 받기로(A 사실)",
 (8, 0): "청크가 so that arm / isn't sterile anymore로 구를 끊음 — 구 경계로(A 청크)",
 (10, 3): "swap out은 구동사라 w-out(밖으로) 태그와 뜻이 다름 — 태그를 뺌(A 권장)",
 (11, 3): "ko의 당신·회복시키다를 무균 맥락으로 — 스친 자리는 저희가 다시 무균 상태로 되돌릴게요, w-recover·w-where 예문 ko 맞춤(A ko)",
 (12, 2): "sit … out은 구동사라 w-out(밖으로) 태그와 뜻이 다름 — 태그를 뺌(A 권장)",
 (12, 4): "덮을 수 있으면 스크럽해도 되는 것으로 읽힘 — 손 상처로 스크럽에 들어갈지는 규정·담당자 판단이라 규정에 따라로(A 범위). sit … out 구동사의 w-out 태그도 뺌",
 (14, 0): "가운 등을 멸균으로 가르침(랩어라운드여도 등은 멸균으로 보지 않음) — before we go any further로, w-too·w-small·w-wrap·w-fully 예문 ko 맞춤(A 사실)",
 (14, 4): "가운 등을 멸균으로 가르침 — 뒤가 끝까지 감싸지도록으로(A 사실)",
 (15, 0): "break scrub을 장갑 한 짝 교체에 씀 — 물러나서 새 장갑을 요청하기로, w-retractor 예문 ko 맞춤(A 사실)",
 (15, 3): "ko의 장갑 위반(glove breach)은 장갑이 뚫린 일 — 장갑 파손으로, w-document·w-breach 예문 ko 맞춤(A ko)",
 (15, 4): "ko의 위반 사항을 파손으로(A ko)",
 (16, 2): "ko의 공여 환자는 기증자라는 뜻 — 노출원 환자로, w-source·w-lab·w-form 예문 ko 맞춤(A ko)",
 (17, 1): "구동사 bleed it out의 out 태그를 뺌(A 권장)",
 (17, 4): "자상을 짜내는 처치를 가르침(CDC는 비누와 물로 씻기, 짜내기가 위험을 줄인다는 근거 없음) — 비누와 물로 씻기로(A 사실)",
 (18, 0): "청크가 I saw that break / in technique으로 break in technique을 끊음 — 구 경계로(A 청크)",
 (18, 1): "call(ed) out은 구동사라 w-out(밖으로) 태그와 뜻이 다름 — 태그를 뺌(A 권장)",
 (18, 4): "청크가 so let's call / it out으로 call it out을 끊음 — 구 경계로 / call it out의 w-out 태그를 뺌(A 청크·권장)",
 (19, 2): "call out은 구동사라 w-out(밖으로) 태그와 뜻이 다름 — 태그를 뺌(A 권장)",
 (19, 4): "call out은 구동사라 w-out(밖으로) 태그와 뜻이 다름 — 태그를 뺌(A 권장)",
 (20, 2): "ko의 당신을 뺌(A ko)",
 (20, 4): "ko의 당신을 뺌(A ko)",
}
WHY_W = dict(d2.get('whyChanges', {}))
WORDKEYS = ('en', 'ko', 'ipa', 'icon', 'example')
SENTKEYS = ('en', 'ko', 'chunks', 'words', 'goal')
new = []
by_w = {c['id']: c for c in old if c['kind'] == 'word'}
by_s = {(c['situation'], c['index']): c for c in old if c['kind'] == 'sentence'}
for c in old:
    if c['kind'] in ('word-remove', 'word-add'): new.append(c)
bank_ids = {w['id'] for w in doc['words']}
for c in new:
    if c['kind'] == 'word-add': assert c['id'] in bank_ids, c
    if c['kind'] == 'word-remove': assert c['id'] not in bank_ids, c
for w in doc['words']:
    b = base_w.get(w['id'])
    if b is None:
        continue
    fs = [k for k in WORDKEYS if b.get(k) != w.get(k)]
    if fs:
        c = by_w.get(w['id'])
        why = (c['why'] if c else '')
        if w['id'] in WHY_W:
            why = (why + ' / ' if why else '') + WHY_W[w['id']]
        elif not why:
            sys.exit(f'no why for word {w["id"]} {fs}')
        new.append({'kind': 'word', 'id': w['id'], 'fields': fs, 'why': why})
for i, s in enumerate(doc['situations']):
    bs = BASE['situations'][i]
    for k, x in enumerate(s['sentences']):
        b = bs['sentences'][k]
        fs = [f for f in SENTKEYS if b.get(f) != x.get(f)]
        if fs:
            c = by_s.get((s['title'], k))
            why = c['why'] if c else ''
            if (i, k) in WHY_S:
                why = (why + ' / ' if why else '') + WHY_S[(i, k)]
            elif not why:
                sys.exit(f'no why for {(i, k)} {fs}')
            new.append({'kind': 'sentence', 'situation': s['title'], 'index': k, 'fields': fs, 'why': why})
new = sorted(new, key=lambda c: {'word-remove': 0, 'word-add': 1, 'word': 2, 'sentence': 3}[c['kind']])

# 7. keyPhrase 보호 — en·chunks가 pre-fix 그대로
kps = [k if isinstance(k, str) else k['en'] for s in IN['situations'] for k in s['keyPhrases']]
PS = {x['en']: x for s in P['situations'] for x in s['sentences']}
DS = {x['en']: x for s in doc['situations'] for x in s['sentences']}
assert len(kps) == 63, len(kps)
for kp in kps:
    assert kp in DS, f'keyPhrase en 바뀜: {kp}'
    assert DS[kp]['chunks'] == PS[kp]['chunks'], f'keyPhrase chunks 바뀜: {kp}'

out = {'theme': T, 'changes': new}
with open(os.path.join(D, f'changes-{T}.yaml'), 'w', encoding='utf-8') as f:
    yaml.safe_dump(out, f, allow_unicode=True, sort_keys=False, width=1000)
with open(os.path.join(D, f'{T}.yaml'), 'w', encoding='utf-8') as f:
    yaml.safe_dump(doc, f, allow_unicode=True, sort_keys=False, width=1000)
print('changes', len(new), '| words', len(doc['words']))
