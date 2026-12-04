#!/usr/bin/env python3
"""or-sterile-field 수정 — pre-fix를 읽어 or-sterile-field.yaml과 changes-or-sterile-field.yaml을 다시 쓴다(다시 돌려도 같은 결과).
1) B 검토 사본(_reviewB_..._after.yaml)의 B 몫(distractorsKo·decoy·blank·why·tag·order)을 가져오고
2) A 수정(data_1 문장 · data_2 단어 · data_3 뉘앙스 · data_4 order)을 얹는다.
B 사본의 빈칸 선택지 순서·정답 칸은 그대로 둔다(새로 쓴 16.4만 같은 칸에 정답을 놓음).
changes는 changes-or-sterile-field.pre-fix.yaml(고정 원본)과 base 대비 diff로 만든다."""
import copy, json, os, sys, yaml

D = os.path.dirname(os.path.abspath(__file__))
T = 'or-sterile-field'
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
def swap(lst, old, new, wid, f):
    assert old in lst, (wid, f, old, lst)
    lst[lst.index(old)] = new
for wid, old, new in d2['dEn']: swap(W[wid]['distractorsEn'], old, new, wid, 'dEn')
for wid, old, new in d2['dKo']: swap(W[wid]['distractorsKo'], old, new, wid, 'dKo')
for wid, old, new in d2['decoyChips']: swap(W[wid]['decoyChips'], old, new, wid, 'decoy')
for wid, ch in d2['set'].items():
    for f, v in ch.items(): W[wid][f] = v
for wid in d2['remove']:
    doc['words'] = [w for w in doc['words'] if w['id'] != wid]
    W.pop(wid)
SENT = {x['en']: x for s in doc['situations'] for x in s['sentences']}
OLD2NEW = {old_en[a]: doc['situations'][a[0]]['sentences'][a[1]]['en'] for a in old_en}
for w in doc['words']:
    ex = w['example']
    if ex in OLD2NEW and OLD2NEW[ex] != ex:
        w['example'] = OLD2NEW[ex]        # 예문이 바뀐 문장이면 새 문장으로(17.3)
        ex = w['example']
    if ex in SENT:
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

# 6. changes
base_w = {w['id']: w for w in BASE['words']}
chg = L(f'changes-{T}.pre-fix.yaml')
old = chg['changes']
WHY_S = {
 (0, 4): "멸균된 테이블의 쪽으로 읽힘 — 테이블의 멸균된 쪽으로(A ko)",
 (1, 4): "청크가 marks the sterile / boundary로 끊김 — 구 경계로(A 청크)",
 (2, 0): "w-pack ko를 멸균 팩으로 가르면서 예문 ko 맞춤(A ko)",
 (2, 2): "clear는 닿지 않게 — 깨끗하게 유지는 오역(A ko)",
 (2, 3): "청크가 before I peel / it open으로 끊김 — 구 경계로 / w-check ko를 점검하다로 가르면서 예문 ko 맞춤(A 청크·ko)",
 (3, 2): "is broken은 형용사라 명사 ko(깨짐)와 어긋남 — w-break 태그를 뺌(A 태그)",
 (3, 4): "Let's grab을 명령으로 옮김 — 함께 챙기자는 청유로(A ko)",
 (7, 2): "번역투 — 자연스러운 말로, w-section ko(부분)에 맞춤(A ko)",
 (7, 3): "청크가 over the sterile / side로 끊김 — 구 경계로(A 청크)",
 (9, 3): "risk가 동사(무릅쓰다)라 카드 ko(위험)와 뜻이 다름 — w-risk 태그를 뺌(A 태그)",
 (10, 3): "street clothes를 한 구 헤드워드로 가르쳐 w-clothes를 지움 — 태그를 뺌(A 결정 11)",
 (10, 4): "clear는 깨끗하게가 아니라 비워 둔(A ko)",
 (11, 4): "w-quick ko를 신속히로 가르면서 예문 ko 맞춤(A ko)",
 (12, 1): "the equipment cover는 명사 덮개라 카드 ko(덮다)와 다름 — w-cover 태그를 뺌(A 태그)",
 (13, 1): "pick it back up의 back은 다시 — 카드 ko(뒤로)와 다름, w-back 태그를 뺌(A 태그)",
 (13, 2): "w-note ko를 적어 두다로 가르면서 예문 ko 맞춤(A ko)",
 (15, 0): "break를 붕괴로 옮김 — 무균이 깨졌다(A ko)",
 (15, 1): "Hold the case는 보류하다라 카드 ko(잡다)와 다름 — w-hold 태그를 뺌(A 태그)",
 (15, 3): "break를 붕괴로 옮김 — 무균이 깨졌다(A ko)",
 (16, 4): "지표가 실패한 이번 트레이를 바꾸는 장면인데 다음 케이스 전으로 읽혀 대체를 미루는 듯함 — 바로 꺼내는 문장으로(A 범위)",
 (17, 0): "sterilize를 소독으로 오역 — 멸균, 용어 순서도 바로잡음(A ko)",
 (17, 3): "CMS가 낡은 말(outmoded)로 정한 flash를 문장으로 가르침 — immediate-use sterilization으로(A 사실)",
 (18, 1): "w-zone ko를 영역으로 가르면서 예문 ko 맞춤(A ko)",
 (19, 1): "유지할 잠깐만 주세요는 비문 — 지키게 잠깐만 시간을 주세요(A ko)",
 (19, 2): "risk가 동사(무릅쓰다)라 카드 ko(위험)와 뜻이 다름 — w-risk 태그를 뺌(A 태그)",
 (19, 4): "청크가 than a fast, / contaminated one으로 명사구를 끊음 — 구 경계로 / safe·slow를 부사·구 헤드워드로 바꿔 태그를 뺌(A 청크·태그)",
 (20, 3): "break를 붕괴로 옮김 — 무균이 깨졌다(A ko)",
}
WHY_W = dict(d2.get('whyChanges', {}))
WORDKEYS = ('en', 'ko', 'ipa', 'icon', 'example')
SENTKEYS = ('en', 'ko', 'chunks', 'words', 'goal')
new = []
by_w = {c['id']: c for c in old if c['kind'] == 'word'}
by_s = {(c['situation'], c['index']): c for c in old if c['kind'] == 'sentence'}
for c in old:
    if c['kind'] in ('word-remove', 'word-add'): new.append(c)
for wid in d2['remove']:
    new.append({'kind': 'word-remove', 'id': wid, 'why': '쉬운 말 옷 — street clothes로 한 구 헤드워드가 되어 10.3 태그를 뺌(A 결정 11)'})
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
            if not (c and set(fs) <= set(c['fields'])) or True:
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

# 8. A가 값을 통째로 준 곳은 리터럴과 대조(부분 반영 방지)
def _nu(si, kind): return [n for n in doc['situations'][si]['nuance'] if n['kind'] == kind][0]
assert _nu(4, 'slider')['scale'] == ["I've started on the instruments.", 'The instruments are arranged.', 'Everything is accounted for.'] and _nu(4, 'slider')['answerAt'] == 1
assert _nu(12, 'slider')['scale'] == ['Just be careful here.', 'Try not to bump anything.', 'Please hold the drape steady.'] and _nu(12, 'slider')['answerAt'] == 2
assert _nu(19, 'slider')['scale'] == ['Give me a second.', 'Give me a few minutes.', 'Give me as long as it takes.'] and _nu(19, 'slider')['answerAt'] == 0
_ctx = {(9, 0): ("Not sure it's sterile, so it's out.", "I'm not sure this stayed sterile while I opened it, so I'm opening a new one."),
        (0, 1): ('Sterile drapes are open, so maintain clearance from the field.', 'These drapes are sterile, which means germ-free, so please stay back from the table.'),
        (20, 1): ("Sterility break, so I'll report it per policy.", 'Something touched the sterile area, so I need to report it and write it down.'),
        (2, 0): ('Peeling and dropping now — stay off the edge.', None),
        (7, 0): ('Noted: an unscrubbed arm reached over the open field.', None)}
for (si, sc), (en_, fix_) in _ctx.items():
    s_ = _nu(si, 'context')['scenes'][sc]
    assert s_['en'] == en_ and s_['ok'] is False and (fix_ is None or s_['fix'] == fix_), (si, sc)
assert _nu(0, 'swap')['ko'] == '테이블의 멸균된 쪽에서 떨어져 있어 주세요' and _nu(10, 'swap')['ko'] == '물러서서 필드 주변을 비워 주셔서 감사해요' and _nu(11, 'swap')['ko'] == '새 가운을 신속히 입혀 드릴게요'
print('literal asserts ok')
