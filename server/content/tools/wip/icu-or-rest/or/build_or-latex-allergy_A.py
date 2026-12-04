#!/usr/bin/env python3
"""or-latex-allergy A(단어·뉘앙스) 빌드 — base에 v45 필드와 nuance를 얹고 결정 11 정리를 적용한다."""
import copy, glob, os, sys, yaml, collections

HERE = os.path.dirname(os.path.abspath(__file__))
T = 'or-latex-allergy'
def P(n): return os.path.join(HERE, n)

base = yaml.safe_load(open(P(f'base-{T}.yaml'), encoding='utf-8'))
sits = base['situations']

# ── 결정 11 정리 ──────────────────────────────────────────────
REMOVE = {  # id -> 이유
    'w-hand': '너무 쉬움(공통 목록)', 'w-know': '너무 쉬움(공통 목록)', 'w-room': '너무 쉬움(공통 목록)',
    'w-come': '너무 쉬움(공통 목록)', 'w-go': '너무 쉬움(공통 목록) — 문장에서는 붙다·진행하다로 쓰여 헤드워드 ko와도 어긋남',
    'w-today': '너무 쉬움(공통 목록)', 'w-day': '너무 쉬움(공통 목록)', 'w-morning': '너무 쉬움(공통 목록)',
    'w-patient': '너무 쉬움(공통 목록)', 'w-now': '너무 쉬움(공통 목록)', 'w-minute': '너무 쉬움(공통 목록)',
    'w-see': '너무 쉬움(공통 목록)',
    'w-thank': '너무 쉬움', 'w-put': '너무 쉬움', 'w-show': '너무 쉬움', 'w-hear': '너무 쉬움',
}
# (상황 index, 문장 index) -> 더 뺄 태그와 이유
DROP_TAG = {
    (4, 0): ({'w-sign'}, 'sign: 4번 상황은 표지(sign board), 헤드워드 ko는 징후 — 뜻이 어긋나 태그를 뺌'),
    (4, 3): ({'w-sign'}, 'sign: 표지 뜻이라 헤드워드 ko(징후)와 어긋남'),
    (4, 4): ({'w-sign'}, 'sign: 표지 뜻이라 헤드워드 ko(징후)와 어긋남'),
    (12, 5): ({'w-count'}, 'count: 이 문장은 명사(particle count)라 헤드워드 ko(해당하다)와 어긋남'),
    (6, 5): ({'w-record'}, 'record: 이 문장은 동사(recording)라 명사 헤드워드와 어긋남'),
    (6, 2): ({'w-help'}, 'help: 헤드워드를 명사(도움)로 맞추면서 동사 문장의 태그를 뺌'),
    (5, 1): ({'w-start'}, 'start: 이 문장은 명사(the start of the day)라 헤드워드 ko(시작하다)와 어긋남'),
}
# 12.4의 air는 동사(air the room out): w-air 태그를 빼고 새 단어 w-airout을 태그
SENT_SWAP = {}
KO_CHANGE = {
    'w-help': ('도움', 'help: 문장 15.1·15.5에서 명사(calling for help)로 쓰임'),
    'w-care': ('주의', 'care: take extra care는 돌봄보다 주의'),
    'w-check': ('점검하다', 'confirm과 ko가 같아 듣고 뜻 고르기에서 정답이 둘이 됨'),
    'w-supply': ('소모품', 'item과 ko가 같음(물품)'),
    'w-pack': ('팩', 'packaging과 ko가 같음(포장)'),
    'w-drug': ('약', 'medication과 ko가 같음(약물)'),
    'w-document': ('기록으로 남기다', 'note와 ko가 같음(기록하다)'),
    'w-speak': ('말을 꺼내다', 'tell과 ko가 같음(말하다) — speak up의 뜻'),
}
EXAMPLE_CHANGE = {
    'w-help': ("I'm opening fluids wide and calling for help.", '예문 문장에서 help 태그를 뺐으므로 15.1로 바꿈'),
}

# ── 새 단어 데이터 + 기존 단어 필드 ──────────────────────────────
add = {}
for f in sorted(glob.glob(P(f'add_{T}_A_words_*.yaml'))):
    for r in yaml.safe_load(open(f, encoding='utf-8')):
        assert r['id'] not in add, r['id']
        add[r['id']] = r
words = base['words']
bank = {w['id']: w for w in words}

# 문장 태그 정리
changes = []
touched = collections.OrderedDict()
for si, s in enumerate(sits):
    for xi, x in enumerate(s['sentences']):
        old = list(x['words'])
        new = [w for w in old if w not in REMOVE]
        why = []
        if (si, xi) in DROP_TAG:
            drop, y = DROP_TAG[(si, xi)]
            new = [w for w in new if w not in drop]; why.append(y)
        if (si, xi) in SENT_SWAP:
            drop, addw, y = SENT_SWAP[(si, xi)]
            new = [w for w in new if w not in drop] + addw; why.append(y)
        assert new, (si, xi, x['en'])
        if new != old:
            x['words'] = new
            reasons = [REMOVE[w] and f'{w}: {REMOVE[w]}' for w in old if w in REMOVE]
            changes.append({'kind': 'sentence', 'situation': s['title'], 'index': xi, 'fields': ['words'],
                            'why': '쉬운 단어·뜻이 어긋난 태그 정리 — ' + '; '.join(why or ['공통 쉬운 단어 태그 빼기'])})

# 새 단어 추가
new_word_ids = [r['id'] for r in add.values() if 'new' in r]
for wid in new_word_ids:
    n = add[wid]['new']
    words.append({'id': wid, 'en': n['en'], 'ipa': n['ipa'], 'ko': n['ko'], 'icon': n['icon'], 'example': n['example']})
    changes.append({'kind': 'word-add', 'id': wid, 'why': '12.4의 동사 air(air the room out)를 명사 air 대신 가르칠 구 — 문장에 이미 있다'})
bank = {w['id']: w for w in words}

# 쓰이지 않게 된 단어 제거
used = collections.Counter(w for s in sits for x in s['sentences'] for w in x['words'])
for wid, why in REMOVE.items():
    assert wid in bank, wid
    assert used[wid] == 0, wid
    changes.append({'kind': 'word-remove', 'id': wid, 'why': why})
words[:] = [w for w in words if w['id'] not in REMOVE]
bank = {w['id']: w for w in words}
unused = [w['id'] for w in words if used[w['id']] == 0]
assert not unused, unused

# ko·예문 수정
for wid, (ko, why) in KO_CHANGE.items():
    bank[wid]['ko'] = ko
    changes.append({'kind': 'word', 'id': wid, 'fields': ['ko'], 'why': why})
for wid, (ex, why) in EXAMPLE_CHANGE.items():
    bank[wid]['example'] = ex
    changes.append({'kind': 'word', 'id': wid, 'fields': ['example'], 'why': why})

# 예문 → exKo (같은 문장의 ko)
ex_ko = {}
for s in sits:
    for x in s['sentences']:
        ex_ko.setdefault(x['en'], x['ko'])
for wid, w in bank.items():
    r = add.get(wid)
    assert r is not None, f'단어 데이터 없음 {wid}'
    assert w['example'] in ex_ko, (wid, w['example'])
    w['exKo'] = ex_ko[w['example']]
    w['cue'] = r['cue']; w['tag'] = r['tag']
    w['distractorsEn'] = r['de']; w['distractorsKo'] = r['dk']
    w['chips'] = r['ch']; w['decoyChips'] = r['dc']
extra = set(add) - set(bank)
assert not extra, extra

# 예문이 그 단어를 태그한 문장인지 확인
tagged = collections.defaultdict(set)
for s in sits:
    for x in s['sentences']:
        for w in x['words']: tagged[w].add(x['en'])
for wid, w in bank.items():
    assert w['example'] in tagged[wid], f'{wid}: 예문 문장이 태그하지 않음 {w["example"]}'

# ── nuance ─────────────────────────────────────────────────
by_sit = {}
for f in sorted(glob.glob(P(f'add_{T}_A_nuance_*.yaml'))):
    for r in yaml.safe_load(open(f, encoding='utf-8')):
        assert r['sit'] not in by_sit
        by_sit[r['sit']] = r['nuance']
assert sorted(by_sit) == list(range(len(sits))), sorted(by_sit)
for si, s in enumerate(sits):
    out = []
    for n in by_sit[si]:
        n = copy.deepcopy(n)
        if 'ex' in n:
            sent = s['sentences'][n.pop('ex')]
            n['example'] = sent['en']; n['exKo'] = sent['ko']
        out.append(n)
    s['nuance'] = out

# 자체 점검: 위치 분포
sw = collections.Counter(); cx = collections.Counter(); sl = collections.Counter(); longest = 0; nsl = 0
for s in sits:
    for n in s['nuance']:
        if n['kind'] == 'swap':
            sw[n['options'].index(n['answer'])] += 1
        elif n['kind'] == 'context':
            cx[[sc['ok'] for sc in n['scenes']].index(False)] += 1
        elif n['kind'] == 'slider':
            sl[n['answerAt']] += 1; nsl += 1
            if max(range(3), key=lambda i: len(n['scale'][i])) == n['answerAt']: longest += 1
print('swap', dict(sorted(sw.items())), 'context', dict(sorted(cx.items())), 'slider', dict(sorted(sl.items())), 'slider-longest', longest, '/', nsl)

# 출력
doc = {'theme': base['theme'], 'words': words, 'situations': sits}
with open(P(f'{T}.A.yaml'), 'w', encoding='utf-8') as fh:
    yaml.safe_dump(doc, fh, allow_unicode=True, sort_keys=False, width=100000)
with open(P(f'changes-{T}.yaml'), 'w', encoding='utf-8') as fh:
    yaml.safe_dump({'theme': T, 'changes': changes}, fh, allow_unicode=True, sort_keys=False, width=100000)
print('words', len(words), 'situations', len(sits), 'changes', len(changes))
