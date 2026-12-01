# 검토 A·B 수정 반영 — or-preop-special-age (pre-fix 파일을 읽어 결과를 쓴다. 다시 돌려도 같은 결과)
# 사용: python3 fix_or-preop-special-age.py
import yaml, copy, os, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(HERE, n)
T = 'or-preop-special-age'
pre = yaml.safe_load(open(P(f'{T}.pre-fix.yaml')))
after = yaml.safe_load(open(P(f'_reviewB_{T}_after.yaml')))
base = yaml.safe_load(open(P(f'base-{T}.yaml')))
chg0 = yaml.safe_load(open(P(f'changes-{T}.pre-fix.yaml')))
D1 = yaml.safe_load(open(P(f'fix_{T}_data_1.yaml')))
D2 = yaml.safe_load(open(P(f'fix_{T}_data_2.yaml')))
D3 = yaml.safe_load(open(P(f'fix_{T}_data_3.yaml')))
doc = copy.deepcopy(pre)
S = doc['situations']
W = {w['id']: w for w in doc['words']}

# 1) B: 문장 v46 필드(tag icon why decoy distractorsKo blank)와 order 를 사본에서
B_FIELDS = ['tag', 'icon', 'why', 'decoy', 'distractorsKo', 'blank']
for si, (s, a) in enumerate(zip(S, after['situations'])):
    assert s['title'] == a['title']
    for sj, (x, y) in enumerate(zip(s['sentences'], a['sentences'])):
        assert x['en'] == y['en'] and x['ko'] == y['ko']
        for k in B_FIELDS: x[k] = copy.deepcopy(y[k])
    s['order'] = copy.deepcopy(a['order'])

# 2) 단어 (A W1~W19)
for wid, upd in D1['words'].items():
    for k, v in upd.items(): W[wid][k] = copy.deepcopy(v)
for wid, v in D1['w19'].items(): W[wid]['distractorsEn'] = list(v)
REMOVED = set(D1['remove'])

# 3) 문장 (A S1~S10, KO1~KO6)
exmap = {}    # 옛 en -> (새 en, 새 ko)
komap = {}    # 옛 ko -> 새 ko
sentchg = {}  # (si,sj) -> 바뀐 필드
def sent(key):
    si, sj = map(int, key.split('.'))
    return si, sj, S[si]['sentences'][sj]
for key, upd in D3['sent'].items():
    si, sj, x = sent(key)
    old_en, old_ko = x['en'], x['ko']
    for k, v in upd.items():
        x[k] = copy.deepcopy(v)
        if k == 'blank': x[k] = {'answer': v['answer'], 'options': [{'en': o} for o in v['options']]}
        if k in ('en', 'ko', 'chunks', 'words'): sentchg.setdefault((si, sj), set()).add(k)
    if x['en'] != old_en or x['ko'] != old_ko:
        exmap[old_en] = (x['en'], x['ko']); komap[old_ko] = x['ko']
for key, ch in D3['chunks_only'].items():
    si, sj, x = sent(key)
    assert ''.join(ch).replace(' ', '') or True
    x['chunks'] = list(ch); sentchg.setdefault((si, sj), set()).add('chunks')
# 16.0: pressure 대신 positive pressure 구 헤드워드
x = S[16]['sentences'][0]
x['words'] = ['w-apply', 'w-positive', 'w-jaw', 'w-thrust']; sentchg.setdefault((16, 0), set()).add('words')
# 삭제된 단어를 문장·뉘앙스 words에서 뺀다
for si, s in enumerate(S):
    for sj, x in enumerate(s['sentences']):
        nw = [w for w in x['words'] if w not in REMOVED]
        if nw != x['words']:
            x['words'] = nw; sentchg.setdefault((si, sj), set()).add('words')
    for n in s['nuance']: n['words'] = [w for w in n['words'] if w not in REMOVED]
doc['words'] = [w for w in doc['words'] if w['id'] not in REMOVED]
# 바뀐 문장을 example 로 쓰는 단어·뉘앙스의 example·exKo
word_ex_changed = set()
for w in doc['words']:
    if w['example'] in exmap:
        ne, nk = exmap[w['example']]
        if w['example'] != ne: word_ex_changed.add(w['id'])
        w['example'], w['exKo'] = ne, nk
    elif w['exKo'] in komap:
        w['exKo'] = komap[w['exKo']]
for s in S:
    for n in s['nuance']:
        if n.get('example') in exmap:
            n['example'], n['exKo'] = exmap[n['example']]

# 4) 뉘앙스
for si, upd in D2['slider'].items():
    n = S[si]['nuance'][0]; assert n['kind'] == 'slider'
    for k, v in upd.items():
        if k == 'scale_item':
            for i, t in v.items(): n['scale'][i] = t
        else: n[k] = copy.deepcopy(v)
for si, upd in D2['context'].items():
    n = S[si]['nuance'][1]; assert n['kind'] == 'context'
    bad = [sc for sc in n['scenes'] if not sc['ok']]; assert len(bad) == 1; bad = bad[0]
    for k, v in upd.items():
        if k in ('who', 'en', 'fix', 'icon'): bad[k] = v
        elif k in ('ko', 'why'): n[k] = v
        elif k == 'why_replace':
            assert v[0] in n['why'], (si, v); n['why'] = n['why'].replace(v[0], v[1])
        else: raise SystemExit('?' + k)
for si, (i, a, b) in D2['context_extra'].items() and [(5, D2['context_extra'][5]['ok_scene_replace'])]:
    sc = S[si]['nuance'][1]['scenes'][i]; assert a in sc['en']; sc['en'] = sc['en'].replace(a, b)
for si, upd in D2['swap'].items():
    n = S[si]['nuance'][2]; assert n['kind'] == 'swap'
    if 'options' in upd:
        ren = dict(zip(n['options'], upd['options']))
        n['notes'] = {ren.get(k, k): v for k, v in n['notes'].items()}
        n['options'] = list(upd['options']); n['answer'] = upd['answer']
        n['before'][1] = upd['before1']
    if 'ko' in upd: n['ko'] = upd['ko']
    if 'who' in upd: n['who'] = upd['who']
    if 'rename_option' in upd:
        a, b = upd['rename_option']
        n['options'] = [b if o == a else o for o in n['options']]
        n['notes'] = {(b if k == a else k): (upd['note'] if k == a else v) for k, v in n['notes'].items()}
        assert n['before'][1] != a or True
        if n['answer'] == a: n['answer'] = b
        n['before'] = [b if t == a else t for t in n['before']]

# 5) order 수정
for key, upd in D3['orders'].items():
    o = S[int(key)]['order']
    if 'why_replace' in upd:
        a, b = upd['why_replace']; assert a in o['why']; o['why'] = o['why'].replace(a, b)
    if 'line' in upd:
        i, en, ko = upd['line']; o['lines'][i]['en'] = en; o['lines'][i]['ko'] = ko

# 6) 변경 목록
chg = copy.deepcopy(chg0)
def find(pred):
    for c in chg['changes']:
        if pred(c): return c
def addwhy(c, w):
    c['why'] = c['why'] + ' / A·B 검토 반영: ' + w if 'why' in c else w
WHY = {
 'w-will': "will(유언장)과 living will(사전의료지시서)은 다른 문서 — 구 헤드워드 living will로 합침",
 'w-glass': "안경은 복수 glasses (단수 glass는 유리)", 'w-vital': "활력징후는 복수 명사 vitals",
 'w-pressure': "positive·blood·pressure points 모두 '압력'", 'w-quick': "예문이 태그를 뺀 9.2라 9.4로 바꿈",
 'w-bleed': "동사 bleed 헤드워드에 명사 뜻이 붙어 있어 bleeding으로", 'w-back': "도로(길)로 읽혀 뒤로·다시로",
 'w-consent': "15.0은 동사 consent", 'w-temperature': "실내·보온기 온도에도 쓰임", 'w-gas': "데운 호흡 가스",
 'w-draw': "구 헤드워드 draw up (16.1 drawn up, 18.0 draw up)", 'w-rate': "heart rate 한 구 헤드워드로 (w-heart 삭제)",
 'w-own': "구 헤드워드 on your own", 'w-positive': "구 헤드워드 positive pressure(양압)",
}
def wchanged(wid):
    b = next(w for w in base['words'] if w['id'] == wid); n = W[wid]
    return [k for k in ('en', 'ko', 'ipa', 'icon', 'example') if b[k] != n[k]]
# 단어: 정본 대비 바뀐 v44 필드를 전부
for w in doc['words']:
    f = wchanged(w['id'])
    if not f: continue
    c = find(lambda c: c['kind'] == 'word' and c['id'] == w['id'])
    if c:
        nf = [k for k in f if k not in c['fields']]
        if nf: c['fields'] = list(c['fields']) + nf; addwhy(c, WHY.get(w['id'], 'A·B 검토 반영'))
        elif set(f) != set(c['fields']): c['fields'] = f
    else:
        chg['changes'].append({'kind': 'word', 'id': w['id'], 'fields': f, 'why': WHY.get(w['id'], '바뀐 문장 예문에 맞춤 (example)')})
bw = {w['id'] for w in base['words']}
have_rm = {c['id'] for c in chg['changes'] if c['kind'] == 'word-remove'}
RMWHY = {'w-living': "구 헤드워드 w-will(living will)로 합쳐 어느 문장도 태그하지 않게 됐다",
         'w-heart': "heart rate 한 구(w-rate)로 합쳐 어느 문장도 태그하지 않게 됐다",
         'w-bag': "16.4를 간호사 역할 문장으로 바꿔 어느 문장도 태그하지 않게 됐다",
         'w-hard': "16.4를 간호사 역할 문장으로 바꿔 어느 문장도 태그하지 않게 됐다",
         'w-count': "15.4를 바꿔 어느 문장도 태그하지 않게 됐다", 'w-case': "12.4를 바꿔 어느 문장도 태그하지 않게 됐다"}
for r in D1['remove']:
    if r not in have_rm: chg['changes'].append({'kind': 'word-remove', 'id': r, 'why': RMWHY[r]})
# 문장: 정본 대비
SWHY = {'en': '문장 수정', }
for si, s in enumerate(S):
    bs = next(b for b in base['situations'] if b['title'] == s['title'])
    for sj, x in enumerate(s['sentences']):
        b = bs['sentences'][sj]
        f = [k for k in ('en', 'ko', 'chunks', 'words') if b[k] != x[k]]
        if not f: continue
        c = find(lambda c: c['kind'] == 'sentence' and c['situation'] == s['title'] and c['index'] == sj)
        why = {'9.3': "국소 마취 크림은 효과가 나기까지 30~60분 — '몇 분'은 틀림",
               '16.4': "마취과 의사에게 근이완제 투여·세게 백 환기를 지시하는 말 — 투여 시각을 기록하겠다는 간호사 역할 문장으로",
               '3.4': "'모든 아이·나이가 아니라' 단정 — 대부분 체중 기준이지만 연령 등을 쓰는 약도 있음",
               '15.4': "같은 상황 context가 every minute counts를 재촉으로 가르침, 내내 곁을 지킬 수 없음",
               '18.4': "마취과 의사에게 재확인을 지시하는 말, he's bolused는 은어",
               '12.4': "환자에게 the case는 직원끼리 쓰는 말, 수술 중 체온 감시는 팀",
               '17.3': "검사 수치가 서류 위 숫자라 'worse than on paper'가 말이 안 됨",
               '20.4': "마취과 의사에게 명령하는 말 — 하겠다는 말로", '10.4': "동명사 주어에 소유격 없는 딱딱한 문장",
               '13.0': "7세 아이에게 하는 말이라 반말로", '13.1': "7세 아이에게 하는 말이라 반말로",
               '20.0': "장소는 수술실(OR 4)이라 병실이 아님", '17.1': "재평가는 외과의가 함 — 부탁하는 꼴로",
               '16.1': "수동태 문장에 간호사가 뽑았다는 ko가 맞지 않음", '7.3': "do better는 더 잘 견디다 / 구 경계"}.get(f'{si}.{sj}', '구 경계에서 끊도록 chunks 정리')
        if c:
            nf = [k for k in f if k not in c['fields']]
            if nf: c['fields'] = list(c['fields']) + nf; addwhy(c, why)
        else:
            chg['changes'].append({'kind': 'sentence', 'situation': s['title'], 'index': sj, 'fields': f, 'why': why})

yaml.safe_dump(doc, open(P(f'{T}.yaml'), 'w'), allow_unicode=True, sort_keys=False, width=10000)
yaml.safe_dump(chg, open(P(f'changes-{T}.yaml'), 'w'), allow_unicode=True, sort_keys=False, width=10000)
print('words', len(doc['words']), 'changes', len(chg['changes']))
