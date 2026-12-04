#!/usr/bin/env python3
"""or-latex-allergy 수정 — pre-fix를 읽어 or-latex-allergy.yaml과 changes-or-latex-allergy.yaml을 다시 쓴다(다시 돌려도 같은 결과).
1) B 검토 사본(_reviewB_..._after.yaml)의 B 몫(distractorsKo·decoy·blank·order)을 가져오고
2) A 수정(data_1 문장 · data_2 단어 · data_3 뉘앙스 · data_4 order)을 얹는다.
이 단계에서 건드리지 않는 것(다음 단계 — keyPhrase 교체의 연쇄): swap 19, w-worsen, w-remove 예문, order 16 줄 3, order 19 줄 4, keyPhrase en·chunks.
changes는 changes-or-latex-allergy.pre-fix.yaml(고정 원본)과 base 대비 diff로 만든다."""
import copy, json, os, sys, yaml

D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(D, '../../..'))
sys.path.insert(0, ROOT)
import verify_lesson_content as V

T = 'or-latex-allergy'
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
        for f in ('distractorsKo', 'decoy', 'blank'):
            x[f] = copy.deepcopy(bx[f])
    s['order'] = copy.deepcopy(bs['order'])
assert doc['words'] == B['words']

# 2. 문장
WHY_S = {}
for key, ch in d1['sentences'].items():
    i, k = map(int, key.split('.'))
    x = doc['situations'][i]['sentences'][k]
    assert x['en'] == ch['old'], (key, x['en'])
    for f, v in ch.items():
        if f == 'old':
            continue
        elif f == 'changes_why':
            WHY_S[(i, k)] = v
        elif f == 'blank':
            old_opts = [o['en'] for o in x['blank']['options']]
            slot = old_opts.index(x['blank']['answer'])      # B 사본과 같은 칸에 정답
            ops = list(v['options'])
            assert ops[0] == v['answer'] and len(ops) == 4 and len(set(ops)) == 4, key
            ops.insert(slot, ops.pop(0))
            x['blank'] = {'answer': v['answer'], 'options': [{'en': o} for o in ops]}
        elif f == 'words_remove':
            for wid in v:
                assert wid in x['words'], (key, wid)
                x['words'].remove(wid)
        else:
            x[f] = v

# 3. 단어
W = {w['id']: w for w in doc['words']}
for wid, new in d2['dEn'].items():
    assert wid in W and len(new) == 2 and W[wid]['distractorsEn'] != new, wid
    W[wid]['distractorsEn'] = list(new)
for wid, new in d2['dKo'].items():
    assert wid in W and len(new) == 2, wid
    W[wid]['distractorsKo'] = list(new)
for wid, new in d2['decoyChips'].items():
    assert wid in W
    W[wid]['decoyChips'] = list(new)
for wid, ch in d2['set'].items():
    assert wid in W, wid
    for f, v in ch.items(): W[wid][f] = v
for wid in d2['remove']:
    doc['words'] = [w for w in doc['words'] if w['id'] != wid]
    W.pop(wid)
SENT = {x['en']: x for s in doc['situations'] for x in s['sentences']}
OLD2NEW = {old_en[a]: doc['situations'][a[0]]['sentences'][a[1]]['en'] for a in old_en}
for w in doc['words']:
    ex = w['example']
    if ex in OLD2NEW and OLD2NEW[ex] != ex:
        new_ex = OLD2NEW[ex]
        if not V.word_appears(new_ex, w['en']):
            sys.exit(f'{w["id"]}: 새 문장에 헤드워드가 없다 — 예문을 따로 정해야 한다: {new_ex}')
        w['example'] = new_ex
        ex = new_ex
    assert ex in SENT, (w['id'], ex)
    assert V.word_appears(ex, w['en']), (w['id'], w['en'], ex)
    w['exKo'] = SENT[ex]['ko']

# 4. 뉘앙스
for key, ch in d3['nuance'].items():
    si, kind = key.split(':')
    n = [x for x in doc['situations'][int(si)]['nuance'] if x['kind'] == kind]
    assert len(n) == 1, key
    n = n[0]
    for f, v in ch.items():
        if f == 'scale_set':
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
for s in doc['situations']:
    for n in s['nuance']:
        if n['kind'] == 'slider':
            ex = n['example'] if 'example' in n else None
            if ex is None:
                continue
            if ex in OLD2NEW and OLD2NEW[ex] != ex:
                n['example'] = ex = OLD2NEW[ex]
            if ex in SENT: n['exKo'] = SENT[ex]['ko']

# 5. order
for key, ch in d4['order'].items():
    o = doc['situations'][int(key)]['order']
    for ln, v in ch.get('lines', {}).items():
        o['lines'][int(ln) - 1].update(v)
    if 'why' in ch: o['why'] = ch['why']

# 6. changes
base_w = {w['id']: w for w in BASE['words']}
chg = L(f'changes-{T}.pre-fix.yaml')
old = chg['changes']
WHY_W = dict(d2.get('whyChanges', {}))
WORDKEYS = ('en', 'ko', 'ipa', 'icon', 'example')
SENTKEYS = ('en', 'ko', 'chunks', 'words', 'goal')
new = []
by_w = {c['id']: c for c in old if c['kind'] == 'word'}
by_s = {(c['situation'], c['index']): c for c in old if c['kind'] == 'sentence'}
for c in old:
    if c['kind'] in ('word-remove', 'word-add'): new.append(c)
for wid in d2['remove']:
    new.append({'kind': 'word-remove', 'id': wid, 'why': d2['removeWhy'][wid]})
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
        elif fs == ['example']:
            why = (why + ' / ' if why else '') + '예문으로 쓰는 문장이 바뀌어 새 문장으로 맞춤(A 문장 수정)'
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

# 8. 이 단계에서 건드리지 않는 것 — pre-fix 그대로
def _nu(d, si, kind): return [n for n in d['situations'][si]['nuance'] if n['kind'] == kind][0]
assert _nu(doc, 19, 'swap') == _nu(P, 19, 'swap'), 'swap 19(N1)은 다음 단계'
assert next(w for w in doc['words'] if w['id'] == 'w-worsen') == next(w for w in P['words'] if w['id'] == 'w-worsen'), 'w-worsen(W18)은 다음 단계'
assert W['w-remove']['example'] == "Let's use a latex-free vial or remove the stopper.", 'w-remove 예문 옮기기(K1)는 다음 단계'
assert doc['situations'][16]['order']['lines'][2] == B['situations'][16]['order']['lines'][2], 'order 16 줄 3(K4)'
assert doc['situations'][19]['order']['lines'][3] == B['situations'][19]['order']['lines'][3], 'order 19 줄 4(K3)'

out = {'theme': T, 'changes': new}
with open(os.path.join(D, f'changes-{T}.yaml'), 'w', encoding='utf-8') as f:
    yaml.safe_dump(out, f, allow_unicode=True, sort_keys=False, width=1000)
with open(os.path.join(D, f'{T}.yaml'), 'w', encoding='utf-8') as f:
    yaml.safe_dump(doc, f, allow_unicode=True, sort_keys=False, width=1000)
print('changes', len(new), '| words', len(doc['words']))
