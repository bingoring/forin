# or-surgical-fire 수정 적용: pre-fix(+검토 B 사본의 v46 값)에 A 목록·데이터 파일을 얹어 결과를 쓴다. 다시 돌려도 같은 결과.
import yaml, copy, os, sys, re
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
ROOT = os.path.abspath(os.path.join(W, '../../..')); sys.path.insert(0, ROOT)
import verify_lesson_content as v
T = 'or-surgical-fire'
def L(p): return yaml.safe_load(open(p, encoding='utf-8'))
pre = L(f'{T[:0]}or-surgical-fire.pre-fix.yaml')
bcp = L('_reviewB_or-surgical-fire_after.yaml')
chg = L('changes-or-surgical-fire.pre-fix.yaml')
D1, D2, D3 = L('fix_or-surgical-fire_data_1.yaml'), L('fix_or-surgical-fire_data_2.yaml'), L('fix_or-surgical-fire_data_3.yaml')
# 검토 B 사본은 pre-fix에서 B 필드(distractorsKo·blank·decoy·why 1개·order)만 바뀐 것
for a, b in zip(pre['situations'], bcp['situations']):
    assert a['title'] == b['title'] and a['nuance'] == b['nuance']
assert pre['words'] == bcp['words']
d = copy.deepcopy(bcp)
S = d['situations']; WD = {w['id']: w for w in d['words']}
def sent(k):
    si, j = map(int, k.split('.')); return S[si]['sentences'][j]
# ---------------------------------------------------------------- 1. 단어
for r in D1['rep']:
    w = WD[r['id']]; lst = list(w[r['f']])
    for o, n in zip(r['o'], r['n']):
        assert o in lst, (r['id'], r['f'], o, lst)
        lst[lst.index(o)] = n
    w[r['f']] = lst
for s in D1['set']:
    WD[s['id']].update(s['v'])
for rid in D1['remove']:
    d['words'] = [w for w in d['words'] if w['id'] != rid]
    for sit in S:
        for x in sit['sentences']:
            if rid in x['words']: x['words'] = [t for t in x['words'] if t != rid]
WD = {w['id']: w for w in d['words']}
# ---------------------------------------------------------------- 2. 뉘앙스
def setpath(obj, path, val):
    ks = path.split('.')
    for k in ks[:-1]: obj = obj[int(k)] if isinstance(obj, list) else obj[k]
    last = ks[-1]
    if isinstance(obj, list): obj[int(last)] = val
    else: obj[last] = val
for op in D2['ops']:
    it = [n for n in S[op['s']]['nuance'] if n['kind'] == op['k']]
    assert len(it) == 1, op
    for p, val in op['set'].items(): setpath(it[0], p, val)
# ---------------------------------------------------------------- 3. 문장
old_en = {}; changed = {}   # key -> set(fields)
for k, e in D3['sent'].items():
    x = sent(k); pre_x = pre['situations'][int(k.split('.')[0])]['sentences'][int(k.split('.')[1])]
    old_en[k] = pre_x['en']
    fl = set()
    for f in ('en', 'ko', 'chunks', 'words'):
        if f in e and e[f] != pre_x[f]: fl.add(f)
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
    changed[k] = fl
# 문장 en/ko가 바뀌면 그 문장을 example로 쓰는 단어의 example·exKo
FALL = []
def first_with(word_en):
    for si, sit in enumerate(S):
        for j, x in enumerate(sit['sentences']):
            if v.word_appears(x['en'], word_en): return f'{si}.{j}', x
    return None, None
exchg = {}
for k, fl in changed.items():
    if not ({'en', 'ko'} & fl): continue
    x = sent(k)
    for w in d['words']:
        if w['example'] == old_en[k]:
            if 'en' in fl and not v.word_appears(x['en'], w['en']):
                kk, y = first_with(w['en']); assert y, w['id']
                FALL.append((w['id'], k, kk)); w['example'], w['exKo'] = y['en'], y['ko']
            else:
                w['example'], w['exKo'] = x['en'], x['ko']
            exchg[w['id']] = True
# 이미 다른 경로로 ko가 바뀐 문장을 쓰는 단어의 exKo(예: 같은 문장이 example)도 맞춘다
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
def addword(wid, fields, why):
    c = find('word', id=wid)
    if c:
        c['fields'] = sorted(set(c['fields']) | set(fields), key=['en','ko','ipa','icon','example'].index)
        if why not in c['why']: c['why'] += ' / ' + why
    else: ch.append({'kind': 'word', 'id': wid, 'fields': list(fields), 'why': why})
def addsent(si, j, fields, why):
    t = pre['situations'][si]['title']
    c = find('sentence', situation=t, index=j)
    order = ['en', 'ko', 'chunks', 'words']
    if c:
        c['fields'] = sorted(set(c['fields']) | set(fields), key=order.index)
        if why not in c['why']: c['why'] += ' / ' + why
    else: ch.append({'kind': 'sentence', 'situation': t, 'index': j, 'fields': sorted(fields, key=order.index), 'why': why})
WHY = {'4.4': 'S1 텐트는 권장 쪽 — 텐트를 결함으로 읽히지 않게', '10.4': 'S2 FiO2는 마취과 의사의 몫', '16.3': 'S3 상대(마취과 의사)가 할 명령이 학습자 문장에 들어 있었다',
       '18.3': 'S4 상대의 명령을 학습자 문장에서 빼고 the source 표현 제거', '6.4': 'S5 상대 앞에서 마취과를 3인칭으로 부르지 않게', '8.3': 'S6 소작 시작은 순회간호사의 일이 아님',
       '12.3': 'S7 소작기를 켜는 사람은 집도의 — 상대 호칭으로', '16.4': 'S8 식염수는 수술 필드가 아니라 기도에(F3) — 튜브 점검 문장으로',
       '18.1': 'KO1 번역투 ko', '3.0': 'KO2 ko', '4.0': 'KO3 ko', '11.2': 'KO4 ko', '2.2': 'KO5 ko', '0.0': 'KO6 ko',
       '1.3': 'S10 ko 중복(확인)', '3.3': 'S10 영어 holster 표기', '3.4': 'S10 영어 holster 표기', '17.3': 'S10 어색한 ko'}
for k, fl in changed.items():
    fl = {f for f in fl if f in ('en', 'ko', 'chunks', 'words')}
    if not fl: continue
    si, j = map(int, k.split('.'))
    addsent(si, j, fl, WHY.get(k, 'S9 구 경계에서 다시 자름') if 'chunks' in fl and len(fl) == 1 else WHY.get(k, '수정'))
# 9.2 에서 w-right 뺌
addsent(9, 2, {'words'}, '쉬운 단어 태그 빼기: w-right')
c = find('sentence', situation=pre['situations'][9]['title'], index=2)
c['why'] = '쉬운 단어 태그 빼기: w-eye, w-right'
ch.append({'kind': 'word-remove', 'id': 'w-right', 'why': '너무 쉬움 — 유일한 쓰임에서 ko의 오른쪽이 오른쪽 눈 보호 장비로 읽힌다(A W14)'})
# 단어 v44 필드 변경: loud·speak 구 헤드워드, transport·clear ko, example 이동
addword('w-loud', ['en', 'ipa', 'ko'], '구 헤드워드 — 유일한 쓰임이 out loud(A W15)')
addword('w-speak', ['en', 'ipa', 'ko'], '구 헤드워드 — 유일한 쓰임이 speak up(A W15)')
addword('w-transport', ['ko'], '유일한 쓰임 before transport가 명사(A W16)')
addword('w-clear', ['ko'], '3문장 중 2문장이 형용사(A W17)')
for wid in exchg:
    wnew = WD[wid]; wold = {w['id']: w for w in pre['words']}[wid]
    if wnew['example'] != wold['example']: addword(wid, ['example'], '예문으로 쓰던 문장이 바뀜')
d_changes = {'theme': chg['theme'], 'changes': ch}
# ---------------------------------------------------------------- 6. 쓰기
kw = dict(allow_unicode=True, sort_keys=False, width=1000)
open('or-surgical-fire.yaml', 'w', encoding='utf-8').write(yaml.dump(d, **kw))
open('changes-or-surgical-fire.yaml', 'w', encoding='utf-8').write(yaml.dump(d_changes, **kw))
print('fallback examples:', FALL)
print('changes:', len(ch), '(pre', len(chg['changes']), ')')
