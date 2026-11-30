#!/usr/bin/env python3
"""or-preop-anxiety 수정 — pre-fix를 읽어 or-preop-anxiety.yaml과 changes-or-preop-anxiety.yaml을 다시 쓴다(다시 돌려도 같은 결과).
1) B 검토 사본(_reviewB_..._after.yaml)의 B 몫(distractorsKo·decoy·blank·why·order)을 가져온다.
2) A 검토 값(data_1 문장 · data_2 단어 · data_3 뉘앙스 · data_4 order)을 그 위에 얹는다.
keyPhrase 문장의 en·chunks는 건드리지 않는다(assert)."""
import copy, json, os, sys, yaml
D = os.path.dirname(os.path.abspath(__file__))
T = 'or-preop-anxiety'
def L(p): return yaml.safe_load(open(os.path.join(D, p), encoding='utf-8'))

P = L(f'{T}.pre-fix.yaml')
B = L(f'_reviewB_{T}_after.yaml')
BASE = L(f'base-{T}.yaml')
d1, d2, d3, d4 = (L(f'fix_{T}_data_{i}.yaml') for i in (1, 2, 3, 4))
doc = copy.deepcopy(P)
old_en = {}

# ---- 1. B 몫 ----
for i, (s, bs) in enumerate(zip(doc['situations'], B['situations'])):
    for k, (x, bx) in enumerate(zip(s['sentences'], bs['sentences'])):
        assert x['en'] == bx['en'] and x['ko'] == bx['ko'] and x['chunks'] == bx['chunks'] and x['words'] == bx['words'], (i, k)
        old_en[(i, k)] = x['en']
        for f in ('distractorsKo', 'decoy', 'blank', 'why'):
            x[f] = copy.deepcopy(bx[f])
    s['order'] = copy.deepcopy(bs['order'])
BLANK_SLOT_B = {(i, k): [o['en'] for o in x['blank']['options']].index(x['blank']['answer'])
                for i, s in enumerate(B['situations']) for k, x in enumerate(s['sentences'])}

# ---- 2. 단어 ----
W = {w['id']: w for w in doc['words']}
for wid, c in d2['dEnSet'].items():
    assert sorted(W[wid]['distractorsEn']) == sorted(c['old']), (wid, W[wid]['distractorsEn'])
    W[wid]['distractorsEn'] = list(c['new'])
for wid, c in d2['dKoSet'].items():
    assert sorted(W[wid]['distractorsKo']) == sorted(c['old']), (wid, W[wid]['distractorsKo'])
    W[wid]['distractorsKo'] = list(c['new'])
for wid, (o, n) in d2['decoyChipsSet'].items():
    assert W[wid]['decoyChips'] == o, (wid, W[wid]['decoyChips'])
    W[wid]['decoyChips'] = list(n)
for wid, fs in d2['set'].items():
    W[wid].update(copy.deepcopy(fs))
for wid in d2['remove']:
    del W[wid]
doc['words'] = [w for w in doc['words'] if w['id'] in W]

# ---- 3. 문장 ----
def blank_of(b, key):
    opts = list(b['options'])
    assert b['answer'] in opts and len(opts) == 4 and len(set(opts)) == 4, key
    return {'answer': b['answer'], 'options': [{'en': o} for o in opts]}
S = {}
for i, s in enumerate(doc['situations']):
    for k, x in enumerate(s['sentences']): S[f'{i}.{k}'] = x
for key, ch in d1['sentences'].items():
    x = S[key]
    for f, v in ch.items():
        if f == 'blank':
            x['blank'] = blank_of(v, key)
            i, k = map(int, key.split('.'))
            assert [o['en'] for o in x['blank']['options']].index(v['answer']) == BLANK_SLOT_B[(i, k)] or key == '13.0' or key in ('19.3', '18.3', '13.3', '7.3', '0.4', '15.3'), key
        else:
            x[f] = copy.deepcopy(v)
SENT = {x['en']: x for s in doc['situations'] for x in s['sentences']}
OLD2NEW = {}
for (i, k), e in old_en.items():
    OLD2NEW[e] = doc['situations'][i]['sentences'][k]['en']
for w in doc['words']:
    ex = w['example']
    if ex in OLD2NEW and OLD2NEW[ex] != ex:
        sys.exit(f"word {w['id']} example still points to a replaced sentence: {ex}")
    assert ex in SENT, (w['id'], ex)
    w['exKo'] = SENT[ex]['ko']

PKO = {x['en']: x['ko'] for s in P['situations'] for x in s['sentences']}
# ---- 4. 뉘앙스 ----
for key, ch in d3['nuance'].items():
    si, kind = key.split(':'); ns = [x for x in doc['situations'][int(si)]['nuance'] if x['kind'] == kind]
    assert len(ns) == 1, key
    n = ns[0]
    for f, v in ch.items():
        if f == 'scale_set':
            for a, b in v.items(): n['scale'][int(a)] = b
        elif f == 'scenes_set':
            for a, b in v.items(): n['scenes'][int(a)].update(b)
        elif f == 'fix_set':
            for a, b in v.items():
                assert n['scenes'][int(a)]['ok'] is False, key
                n['scenes'][int(a)]['fix'] = b
        elif f == 'options_set':
            for a, b in v.items(): n['options'][int(a)] = b
        elif f == 'notes_set':
            for okey, (nkey, nnote) in v.items():
                if nkey != okey:
                    assert okey in n['notes'], (key, okey)
                    del n['notes'][okey]
                n['notes'][nkey] = nnote
        else:
            n[f] = copy.deepcopy(v)
for s in doc['situations']:
    for n in s['nuance']:
        if n['kind'] == 'slider':
            ex = n['example']
            if ex in OLD2NEW and OLD2NEW[ex] != ex:
                n['example'] = OLD2NEW[ex]; ex = n['example']
            if ex in SENT and SENT[ex]['ko'] != PKO.get(ex): n['exKo'] = SENT[ex]['ko']   # 문장 ko가 바뀐 경우만 맞춤
        if n['kind'] == 'swap':
            assert n['answer'] in n['options'] and n['before'][1] in n['options'], n['who']
            assert set(n['notes']) == set(n['options']), (n['who'], set(n['notes']) ^ set(n['options']))

# ---- 5. order ----
for key, ch in d4['order'].items():
    o = doc['situations'][int(key)]['order']
    for ln, v in ch.get('lines', {}).items():
        o['lines'][int(ln) - 1].update(v)
    if 'why' in ch: o['why'] = ch['why']

# ---- 6. 고아 단어 / 참조 확인 ----
tagged = {w for s in doc['situations'] for x in s['sentences'] for w in x['words']}
orph = [w['id'] for w in doc['words'] if w['id'] not in tagged]
if orph: sys.exit(f'orphan words: {orph}')
ids = {w['id'] for w in doc['words']}
for s in doc['situations']:
    for x in s['sentences']:
        for w in x['words']: assert w in ids, (s['title'], w)
    for n in s['nuance']:
        for w in n.get('words', []): assert w in ids, (s['title'], n['kind'], w)

# ---- 7. keyPhrase 보호 ----
IN = json.load(open(os.path.join(D, f'in-{T}.json'), encoding='utf-8'))
KP = {k if isinstance(k, str) else k['en'] for s in IN['situations'] for k in s['keyPhrases']}
for i, s in enumerate(doc['situations']):
    for k, x in enumerate(s['sentences']):
        p = P['situations'][i]['sentences'][k]
        if p['en'] in KP:
            assert x['en'] == p['en'] and x['chunks'] == p['chunks'], ('KP changed', i, k, p['en'])

# ---- 8. changes ----
WHY_S = {
 '19.3': "거부하는 환자에게 just let it happen(그냥 받아들여라)은 거부를 꺾는 말 — 두려움을 인정하고 말하게 하는 문장으로(A 안전 S1)",
 '18.3': "원인을 단정하는 진단성 말 — can make(가능성)로(A 범위 S2)",
 '13.3': "통역사는 설명하지 않고 말을 옮김 — 설명은 간호사, 통역사는 전해 줌(A 사실 S3)",
 '7.3': "마취 위험의 크기 설명은 마취과 몫 — 마취팀에 연결하는 말로(A 범위 S4)",
 '0.4': "대기실 간호사는 수술실 팀에 넘기므로 '내내 곁에'는 못 지킴 — 들어가기 전까지로(A 약속 S5)",
 '15.3': "soon은 시간 약속 — 빼고 this will pass만(A 약속 S6)",
 '9.0': "w-course를 은행에서 뺌(A W6)",
 '13.0': "each other를 한 카드(w-each)로 합치고 w-other 태그를 뺌(A W8)",
 '3.0': "breath(명사)에 w-breathe를 남긴 이중 태그를 w-breath로(A W10)",
 '3.5': "breath 이중 태그 정리 — w-breathe를 뺌(A W10)",
 '15.4': "breath 이중 태그 정리 — w-breathe를 뺌(A W10)",
 '18.4': "breath 이중 태그 정리 — w-breathe를 뺌(A W10)",
 '19.2': "slow breaths는 명사 breath — w-breathe를 w-breath로(A W10)",
 '2.2': "you're feeling은 동사 용법 — w-feeling을 w-feel로(A W11)",
 '2.4': "you're feeling은 동사 용법 — w-feeling을 w-feel로(A W11)",
 '8.3': "feeling unheard는 동사 용법 — w-feeling을 w-feel로(A W11)",
 '17.0': "you're feeling은 동사 용법 — w-feeling을 w-feel로(A W11)",
 '10.0': "I can tell(알아차리다)·you've done에 뜻이 다른 w-tell·w-done 태그를 뺌(A W12)",
 '10.4': "points(요점)에 시점 뜻 w-point 태그를 뺌(A W12)",
 '1.2': "come right back(돌아오다)에 w-back(안쪽으로) 태그를 뺌(A W12)",
 '14.4': "The team is moving(움직이다)에 w-move(옮기다) 태그를 뺌(A W12)",
 '20.0': "how much pain you're carrying(마음의 아픔)에 w-pain(통증) 태그를 뺌(A W12)",
 '17.2': "모셔올게요는 자리를 비우고 데려오는 것으로 읽힘 — 곁에 있으면서 이리 부른다(A KO1 안전)",
 '20.2': "모셔와서·지지팀·단정 어투 — 이리 불러 곁에 있게 하고 싶다(A KO2)",
 '5.1': "closely는 '가까이서'가 아니라 '주의 깊게'(A KO3)",
 '8.2': "closely는 '주의 깊게', stay ahead of는 번역투 — 자연스러운 ko로(A KO4)",
 '7.0': "'매초를 감시' 번역투 — 자연스러운 ko로(A KO5)",
 '12.0': "'졸린 공기'는 졸음을 느끼는 공기로 읽힘 — 잠 오는 공기(A KO6)",
 '9.3': "이 자리의 privacy는 방해받지 않는 공간 — 혼자 계실 공간(A KO7)",
 '0.5': "청크 구 경계 정리(A S7)", '1.4': "청크 구 경계 정리(A S7)", '5.4': "청크 구 경계 정리(A S7)",
 '7.4': "청크 구 경계 정리(A S7)", '6.4': "청크 구 경계 정리(A S7)", '8.4': "청크 구 경계 정리(A S7)",
}
SPLIT = {}
base_w = {w['id']: w for w in BASE['words']}
chg = L(f'changes-{T}.pre-fix.yaml')['changes']
by_w = {c['id']: c for c in chg if c['kind'] == 'word'}
by_s = {(c['situation'], c['index']): c for c in chg if c['kind'] == 'sentence'}
out = []
seen_rm = set()
for c in chg:
    if c['kind'] == 'word-remove': out.append(c); seen_rm.add(c['id'])
for wid, why in d2['remove'].items():
    if wid not in seen_rm: out.append({'kind': 'word-remove', 'id': wid, 'why': why})
for c in chg:
    if c['kind'] == 'word-add':
        assert c['id'] in ids and c['id'] not in base_w
        out.append(c)
WORDKEYS = ('en', 'ko', 'ipa', 'icon', 'example')
SENTKEYS = ('en', 'ko', 'chunks', 'words', 'goal')
for w in doc['words']:
    if w['id'] not in base_w: continue
    b = base_w[w['id']]
    fs = [k for k in WORDKEYS if b.get(k) != w.get(k)]
    if fs:
        c = by_w.get(w['id'])
        why = c['why'] if c else ''
        new = d2['whyChanges'].get(w['id'])
        if new and not (c and set(fs) <= set(c['fields'])):
            why = (why + ' / ' if why else '') + new
        assert why, w['id']
        out.append({'kind': 'word', 'id': w['id'], 'fields': fs, 'why': why})
for i, s in enumerate(doc['situations']):
    bs = BASE['situations'][i]
    for k, x in enumerate(s['sentences']):
        b = bs['sentences'][k]
        fs = [f for f in SENTKEYS if b.get(f) != x.get(f)]
        if fs:
            c = by_s.get((s['title'], k))
            why = c['why'] if c else ''
            key = f'{i}.{k}'
            if key in WHY_S and not (c and set(fs) <= set(c['fields'])):
                why = (why + ' / ' if why else '') + WHY_S[key]
            elif c and key in WHY_S and set(fs) != set(c['fields']):
                why = why + ' / ' + WHY_S[key]
            assert why, (key, fs)
            out.append({'kind': 'sentence', 'situation': s['title'], 'index': k, 'fields': fs, 'why': why})
ORD = {'word-remove': 0, 'word-add': 1, 'word': 2, 'sentence': 3}
out = sorted(out, key=lambda c: ORD[c['kind']])
with open(os.path.join(D, f'changes-{T}.yaml'), 'w', encoding='utf-8') as f:
    yaml.safe_dump({'theme': T, 'changes': out}, f, allow_unicode=True, sort_keys=False, width=1000)
with open(os.path.join(D, f'{T}.yaml'), 'w', encoding='utf-8') as f:
    yaml.safe_dump(doc, f, allow_unicode=True, sort_keys=False, width=1000)
print('changes', len(out), 'words', len(doc['words']))
