# or-hypothermia 수정 적용: pre-fix(+검토 B 사본의 v46 값)에 A 목록·데이터 파일을 얹어 결과를 쓴다. 다시 돌려도 같은 결과.
import yaml, copy, os, sys, re
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
ROOT = os.path.abspath(os.path.join(W, '../../..')); sys.path.insert(0, ROOT)
import verify_lesson_content as v
def L(p): return yaml.safe_load(open(p, encoding='utf-8'))
pre = L('or-hypothermia.pre-fix.yaml')
bcp = L('_reviewB_or-hypothermia_after.yaml')
chg = L('changes-or-hypothermia.pre-fix.yaml')
D1, D2, D3 = L('fix_or-hypothermia_data_1.yaml'), L('fix_or-hypothermia_data_2.yaml'), L('fix_or-hypothermia_data_3.yaml')
# 검토 B 사본은 pre-fix에서 B 필드(distractorsKo·blank·decoy·why 일부·order)만 바뀐 것
for a, b in zip(pre['situations'], bcp['situations']):
    assert a['title'] == b['title'] and a['nuance'] == b['nuance']
    for x, y in zip(a['sentences'], b['sentences']):
        for f in ('en', 'ko', 'chunks', 'words', 'goal'): assert x.get(f) == y.get(f), (a['title'], x['en'], f)
assert pre['words'] == bcp['words']
d = copy.deepcopy(bcp)
S = d['situations']; WD = {w['id']: w for w in d['words']}
def sent(k):
    si, j = map(int, k.split('.')); return S[si]['sentences'][j]
# ---------------------------------------------------------------- 1. 단어
for s in D1['set']:
    w = WD[s['id']]
    for o in s.get('old', []):
        assert any(o in (x if isinstance(x, list) else [x]) or o == x for f in ('distractorsEn', 'distractorsKo', 'decoyChips') for x in [w[f]]), (s['id'], o)
    w.update(copy.deepcopy(s['v']))
for wid, lst in D1['dEn'].items():
    assert wid in WD, wid
    WD[wid]['distractorsEn'] = list(lst)
for k, rm in D1['sent_words_remove'].items():
    x = sent(k)
    for r in rm:
        assert r in x['words'], (k, r)
        x['words'] = [t for t in x['words'] if t != r]
# ---------------------------------------------------------------- 2. 뉘앙스
def setpath(obj, path, val):
    ks = path.split('.')
    for k in ks[:-1]: obj = obj[int(k)] if isinstance(obj, list) else obj[k]
    last = ks[-1]
    if isinstance(obj, list): obj[int(last)] = val
    else: obj[last] = val
def getpath(obj, path):
    for k in path.split('.'): obj = obj[int(k)] if isinstance(obj, list) else obj[k]
    return obj
for op in D2['ops']:
    it = [n for n in S[op['s']]['nuance'] if n['kind'] == op['k']]
    assert len(it) == 1, op
    n = it[0]
    if 'rename_answer' in op:
        o, nw = op['rename_answer']['old'], op['rename_answer']['new']
        assert n['answer'] == o
        n['answer'] = nw
        n['options'] = [nw if t == o else t for t in n['options']]
        n['notes'] = {(nw if k2 == o else k2): v2 for k2, v2 in n['notes'].items()}
    for p, val in op['set'].items(): setpath(n, p, val)
for op in D2['allcase']:
    n = [n for n in S[op['s']]['nuance'] if n['kind'] == op['k']][0]
    if op['path'] == 'answer':
        o = n['answer']; assert 'all case' in o
        nw = o.replace('all case', 'the whole case')
        n['answer'] = nw; n['options'] = [nw if t == o else t for t in n['options']]
        n['notes'] = {(nw if k2 == o else k2): v2 for k2, v2 in n['notes'].items()}
    else:
        o = getpath(n, op['path']); assert 'all case' in o, op
        setpath(n, op['path'], o.replace('all case', 'the whole case'))
# ---------------------------------------------------------------- 3. 문장
old_en = {}; changed = {}
for k, e in D3['sent'].items():
    x = sent(k); pre_x = pre['situations'][int(k.split('.')[0])]['sentences'][int(k.split('.')[1])]
    old_en[k] = pre_x['en']
    fl = set()
    for f in ('en', 'ko', 'chunks', 'words'):
        if f in e: x[f] = e[f]
    for f in ('tag', 'icon', 'why', 'decoy'):
        if f in e: x[f] = e[f]
    dk = list(x['distractorsKo'])
    if 'd' in e: dk = list(e['d'])
    if 'd0' in e: dk[0] = e['d0']
    if 'd1' in e: dk[1] = e['d1']
    x['distractorsKo'] = dk
    if 'blank' in e:
        slot = [o['en'] for o in x['blank']['options']].index(x['blank']['answer'])
        ops = list(e['blank']['others']); ops.insert(slot, e['blank']['answer'])
        x['blank'] = {'answer': e['blank']['answer'], 'options': [{'en': o} for o in ops]}
    for f in ('en', 'ko', 'chunks', 'words'):
        if x[f] != pre_x[f]: fl.add(f)
    changed[k] = fl
# 문장 en/ko가 바뀌면 그 문장을 example로 쓰는 단어의 example·exKo
FALL = []
def first_with(word_en):
    for si, sit in enumerate(S):
        for j, x in enumerate(sit['sentences']):
            if v.word_appears(x['en'], word_en): return f'{si}.{j}', x
    return None, None
for k, fl in changed.items():
    if 'en' not in fl: continue
    x = sent(k)
    for w in d['words']:
        if w['example'] == old_en[k]:
            if not v.word_appears(x['en'], w['en']):
                kk, y = first_with(w['en']); assert y, w['id']
                FALL.append((w['id'], k, kk)); w['example'], w['exKo'] = y['en'], y['ko']
            else:
                w['example'], w['exKo'] = x['en'], x['ko']
# gentle -> gently 로 헤드워드가 바뀌어도 example은 19.2 그대로(gently가 들어 있다)
by_en = {x['en']: x for sit in S for x in sit['sentences']}
for w in d['words']:
    if w['example'] in by_en and w['exKo'] != by_en[w['example']]['ko']:
        w['exKo'] = by_en[w['example']]['ko']
# ---------------------------------------------------------------- 4. order
for si, o in D3['order'].items():
    od = S[int(si)]['order']
    if 'why' in o: od['why'] = o['why']
    for i, ch in o.get('lines', {}).items(): od['lines'][int(i)].update(ch)
# ---------------------------------------------------------------- 5. changes
ch = copy.deepcopy(chg['changes'])
def find(kind, **kw):
    for c in ch:
        if c['kind'] == kind and all(c.get(a) == b for a, b in kw.items()): return c
WORD_ORDER = ['id', 'en', 'ko', 'ipa', 'icon', 'example']
def addword(wid, fields, why):
    c = find('word', id=wid)
    if c:
        c['fields'] = sorted(set(c['fields']) | set(fields), key=WORD_ORDER.index)
        if why not in c['why']: c['why'] += ' / ' + why
    else: ch.append({'kind': 'word', 'id': wid, 'fields': sorted(fields, key=WORD_ORDER.index), 'why': why})
SORD = ['en', 'ko', 'chunks', 'words']
def addsent(si, j, fields, why):
    t = pre['situations'][si]['title']
    c = find('sentence', situation=t, index=j)
    if c:
        c['fields'] = sorted(set(c['fields']) | set(fields), key=SORD.index)
        if why not in c['why']: c['why'] += ' / ' + why
    else: ch.append({'kind': 'sentence', 'situation': t, 'index': j, 'fields': sorted(fields, key=SORD.index), 'why': why})
WHY = {'5.3': 'S1 재기 전에 눈대중으로 정상이라 하지 않게(reads)', '9.2': 'S2 남자 환자 상황인데 her·9.1과 거의 같은 말',
       '17.4': 'S3 떨림 약을 간호사가 고려하겠다는 꼴 — 처방을 묻는 말로', '3.5': 'S4 번역투·그녀', '9.5': 'S4 그가', '20.3': 'S4 가온을 줄이는 말인데 몸을 빼는 말로 읽힘',
       '0.0': 'KO1 그녀', '1.0': 'KO2 온풍기·놓다 -> 가온기·적용', '6.2': 'KO3 trend는 기록이 아니라 흐름을 보는 말', '12.2': 'KO4 그녀', '13.2': 'KO5 온풍기 -> 가온기', '19.0': 'KO6 그녀·고위험군',
       '0.5': 'S5 구 경계에서 다시 자름', '6.3': 'S5 구 경계에서 다시 자름', '11.3': 'S5 구 경계에서 다시 자름', '3.1': 'W10 비교급 형용사 A warmer room에 가온기 태그가 붙었다'}
for k, fl in changed.items():
    if not fl: continue
    si, j = map(int, k.split('.'))
    addsent(si, j, fl, WHY[k])
WWHY = {'w-warmer': '태그된 7문장 가운데 4문장이 수액·혈액 가온기라 온풍기는 틀린 ko(A W9)', 'w-put': '두 쓰임 모두 puts her at higher risk — 처하게 하다, place와 같은 ko를 가름(A W11)',
        'w-close': 'closeby와 같은 핵심어를 가르고 부사 쓰임에 맞춤(A W12)', 'w-start': '4쓰임 중 3쓰임이 동사(A W14)', 'w-trendv': '흐름을 보는 말이지 기록이 아님(A W15)',
        'w-backoff': '가온을 한 단계 줄이는 말인데 몸을 빼는 말로 읽힘(A W16)', 'w-drop': '명사·자동사 쓰임이 절반이라 하강을 병기(A W17)',
        'w-gentle': '유일한 쓰임이 gently(부사) — 문장이 부사를 쓰면 헤드워드도 부사(A W13)'}
pw = {w['id']: w for w in pre['words']}
for w in d['words']:
    fl = [f for f in ('en', 'ko', 'ipa', 'icon', 'example') if w[f] != pw[w['id']][f]]
    if fl:
        addword(w['id'], fl, WWHY.get(w['id'], '예문으로 쓰던 문장이 바뀜') if set(fl) - {'example'} else '예문으로 쓰던 문장이 바뀜')
d_changes = {'theme': chg['theme'], 'changes': ch}
# ---------------------------------------------------------------- 6. 쓰기
kw = dict(allow_unicode=True, sort_keys=False, width=1000)
open('or-hypothermia.yaml', 'w', encoding='utf-8').write(yaml.dump(d, **kw))
open('changes-or-hypothermia.yaml', 'w', encoding='utf-8').write(yaml.dump(d_changes, **kw))
print('fallback examples:', FALL)
print('changes:', len(ch), '(pre', len(chg['changes']), ')')
