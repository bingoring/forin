# or-preop-meds 수정 — pre-fix 사본을 읽어 or-preop-meds.yaml 과 changes-or-preop-meds.yaml 을 다시 쓴다(다시 돌려도 같은 결과).
# 입력: or-preop-meds.pre-fix.yaml, changes-or-preop-meds.pre-fix.yaml, _reviewB_or-preop-meds_after.yaml(검토 B 값),
#       fix_or-preop-meds_data_1.yaml(단어) · _2(뉘앙스) · _3(문장·order)
import copy, os, sys
import yaml

H = os.path.dirname(os.path.abspath(__file__)); T = 'or-preop-meds'
def load(n): return yaml.safe_load(open(os.path.join(H, n)))
pre = load(f'{T}.pre-fix.yaml'); chg0 = load(f'changes-{T}.pre-fix.yaml')
B = load(f'_reviewB_{T}_after.yaml')
D1 = load(f'fix_{T}_data_1.yaml'); D2 = load(f'fix_{T}_data_2.yaml'); D3 = load(f'fix_{T}_data_3.yaml')

cur = copy.deepcopy(pre)
S = cur['situations']
W = {w['id']: w for w in cur['words']}
changes = copy.deepcopy(chg0['changes'])
new_changes = []   # (kind, key, fields, why)

def note_word(wid, fields, why):
    new_changes.append(('word', wid, fields, why))
def note_sent(si, j, fields, why):
    new_changes.append(('sentence', (si, j), fields, why))

def sent(key):
    si, j = [int(x) for x in key.split('.')]
    return si, j, S[si]['sentences'][j]

# ---------------------------------------------------------------- 0. 검토 B 값 얹기(문장 distractorsKo·decoy·blank, order)
assert B['words'] == pre['words']
for si, (s, t) in enumerate(zip(S, B['situations'])):
    assert s['title'] == t['title']
    for x, y in zip(s['sentences'], t['sentences']):
        assert x['en'] == y['en'] and x['ko'] == y['ko'] and x['chunks'] == y['chunks'] and x['words'] == y['words']
        for k in ('distractorsKo', 'decoy', 'blank'):
            x[k] = copy.deepcopy(y[k])
    assert s['nuance'] == t['nuance']
    s['order'] = copy.deepcopy(t['order'])

# ---------------------------------------------------------------- 1. 단어(A W1~W20)
word_why = {
    'w-goback': 'ko 돌아가다는 수술방 안쪽으로 들어가는 말(수술실로 들어가시기 전에)과 어긋난다. w-goin(들어가다)과 같아지지 않게 수술실로 가다',
    'w-d50': 'ko에 영어 답 (D50)이 그대로 있어 듣고 뜻 고르기에서 보기만 보고 고를 수 있다',
    'w-full': '태그된 문장은 a full dose(전체 용량). 가득 찬은 그릇이 찬 것',
    'w-ask': '태그된 문장 asked you to do는 하라고 한 것(요청)',
    'w-bleed': '태그된 6문장이 모두 bleeding(명사 출혈·진행형). 활용형이 아니라 문장에 쓰인 모습으로 헤드워드를 정한다. id는 그대로',
    'w-reversal': '15.1은 reversal agent 한 구. ko 역전제는 agent까지 포함한 뜻이라 구 헤드워드로',
    'w-stay': '태그된 12.2 Stay with me(정신 놓지 말라)·15.2 stay on it(계속 챙기다) 어느 쪽도 머무르다가 아니다',
}
v44_word_fields = {'en', 'ipa', 'ko', 'icon', 'example'}
for wid, upd in D1['words'].items():
    w = W[wid]
    ch = []
    for k, v in upd.items():
        if w.get(k) != v:
            w[k] = v
            if k in v44_word_fields: ch.append(k)
    if ch: note_word(wid, ch, word_why[wid])
# distractorsEn 표(A §7)
explicit_dEn = {wid for wid, u in D1['words'].items() if 'distractorsEn' in u}
by_en = {w['en']: w for w in cur['words']}
for en, alt in D1['dEn'].items():
    w = by_en[en]
    if w['id'] in explicit_dEn: continue
    w['distractorsEn'] = list(alt)

# w-agent 삭제 (15.1 words, swap 15 words)
si15 = [i for i, s in enumerate(S) if s['title'] == '항응고제 미중단 응급 출혈'][0]
s151 = S[si15]['sentences'][1]
assert 'w-agent' in s151['words']
s151['words'] = [x for x in s151['words'] if x != 'w-agent']
note_sent(si15, 1, ['words'], '뺌 w-agent — w-reversal을 reversal agent 구로 바꿔 한 단어가 되었다')
cur['words'] = [w for w in cur['words'] if w['id'] != 'w-agent']
W = {w['id']: w for w in cur['words']}
new_changes.append(('word-remove', 'w-agent', None, 'w-reversal이 reversal agent 구 헤드워드가 되어 어느 문장도 따로 태그하지 않게 됐다'))

# ---------------------------------------------------------------- 2. 뉘앙스
def nu(si, kind):
    r = [n for n in S[si]['nuance'] if n['kind'] == kind]; assert len(r) == 1; return r[0]
for si, d in D2['slider'].items():
    n = nu(si, 'slider')
    if 'scale' in d: n['scale'] = list(d['scale'])
    if 'answerAt' in d: n['answerAt'] = d['answerAt']
    if 'scale1' in d: n['scale'][1] = d['scale1']
    if 'scale2' in d: n['scale'][2] = d['scale2']
    if 'why' in d: n['why'] = d['why']
    if 'why_append' in d: n['why'] = n['why'].rstrip() + d['why_append']
    if 'cue' in d: n['cue'] = d['cue']
    for r in d.get('words_remove', []):
        assert r in n['words']; n['words'] = [x for x in n['words'] if x != r]
for si, ws in D2['swap_words'].items():
    nu(si, 'swap')['words'] = list(ws)
for si, d in D2['context'].items():
    n = nu(si, 'context')
    bad = [k for k, sc in enumerate(n['scenes']) if not sc['ok']]; assert len(bad) == 1
    sc = n['scenes'][bad[0]]
    sc['who'] = d['who']; sc['en'] = d['en']
    if d['fix']: sc['fix'] = d['fix']
    n['why'] = d['why']
    if 'scene1' in d:
        n['scenes'][1].update(d['scene1'])
    if 'scene0_who' in d:
        n['scenes'][0]['who'] = d['scene0_who']
n = nu(17, 'context')
bad = [k for k, sc in enumerate(n['scenes']) if not sc['ok']][0]
n['scenes'][bad]['fix'] = D2['context_17']['fix']
assert n['why'].endswith(D2['context_17']['why_tail_old'])
n['why'] = n['why'][:-len(D2['context_17']['why_tail_old'])] + D2['context_17']['why_tail_new']
nu(5, 'swap')['ko'] = D2['swap5_ko']

# ---------------------------------------------------------------- 3. 문장
old_en, old_ko = {}, {}
def rec(key, s):
    old_en[key] = s['en']; old_ko[key] = s['ko']
for key, d in D3['sentences'].items():
    si, j, s = sent(key); rec(key, s)
    ch = ['en', 'ko', 'chunks']
    if s['words'] != d['words']: ch.append('words')
    for k in ('en', 'ko', 'chunks', 'words', 'tag', 'icon', 'why', 'decoy', 'distractorsKo', 'blank'):
        s[k] = copy.deepcopy(d[k])
    s['blank'] = {'answer': d['blank']['answer'], 'options': [{'en': o} for o in d['blank']['options']]}
    note_sent(si, j, ch, 'A 검토 반영 — 문장 수정(' + key + ')')
for key, d in D3['ko_only'].items():
    si, j, s = sent(key); rec(key, s)
    s['ko'] = d['ko']; s['distractorsKo'] = list(d['distractorsKo'])
    if 'why' in d: s['why'] = d['why']
    note_sent(si, j, ['ko'], 'A 검토 반영 — ko만 고침(' + key + ')')
for key, d in D3['chunks_only'].items():
    si, j, s = sent(key)
    s['chunks'] = list(d['chunks'])
    if 'decoy' in d: s['decoy'] = d['decoy']
    note_sent(si, j, ['chunks'], 'A 검토 반영 — 청크 구 경계(' + key + ')')
for key, why in D3['why_only'].items():
    si, j, s = sent(key); s['why'] = why
# order 줄이 옛 문장 en 그대로면 새 문장으로(B가 17 줄 4를 옛 17.4 그대로 두었다)
for key in D3['sentences']:
    si, j, s_ = sent(key)
    for ln in S[si]['order']['lines']:
        if ln['en'] == old_en[key]:
            ln['en'] = s_['en']; ln['ko'] = s_['ko'].rstrip('.')
for si, why in D3.get('order_why', {}).items():
    old, new = why
    assert old in S[si]['order']['why']
    S[si]['order']['why'] = S[si]['order']['why'].replace(old, new)
for si, lines in D3['order'].items():
    for j, upd in lines.items():
        S[si]['order']['lines'][j].update(upd)

# ---------------------------------------------------------------- 4. 딸린 것: 단어 example·exKo, 뉘앙스 example·exKo
ex_en_new = {}
for key in D3['sentences']: ex_en_new[old_en[key]] = (S[int(key.split('.')[0])]['sentences'][int(key.split('.')[1])]['en'], S[int(key.split('.')[0])]['sentences'][int(key.split('.')[1])]['ko'])
ex_ko_new = {}
for key in list(D3['sentences']) + list(D3['ko_only']):
    si, j, s = sent(key); ex_ko_new[old_ko[key]] = s['ko']
for w in cur['words']:
    if w['id'] == 'w-together': continue
    if w['example'] in ex_en_new:
        en2, ko2 = ex_en_new[w['example']]
        if w['id'] in ('w-hard', 'w-risk'):
            w['example'] = en2; w['exKo'] = ko2; note_word(w['id'], ['example'], '예문으로 쓰던 문장을 고쳐 예문도 새 문장으로')
        else:
            raise SystemExit('예문이 바뀐 단어 처리 누락: ' + w['id'])
    elif w['exKo'] in ex_ko_new:
        w['exKo'] = ex_ko_new[w['exKo']]
W['w-together']['example'] = "Let's look at your pump and your last blood sugar together."
W['w-together']['exKo'] = '펌프와 마지막 혈당을 함께 살펴봐요.'
note_word('w-together', ['example'], '예문으로 쓰던 8.3을 고쳐 20.0 문장으로')
for s in S:
    for n in s['nuance']:
        if 'example' in n:
            if n['example'] in ex_en_new:
                n['example'], n['exKo'] = ex_en_new[n['example']]
            elif n.get('exKo') in ex_ko_new:
                n['exKo'] = ex_ko_new[n['exKo']]
        if n['kind'] == 'swap' and n['ko'] in ex_ko_new: n['ko'] = ex_ko_new[n['ko']]

# ---------------------------------------------------------------- 5. changes 병합
def find_word(wid):
    for c in changes:
        if c['kind'] == 'word' and c['id'] == wid: return c
def find_sent(title, j):
    for c in changes:
        if c['kind'] == 'sentence' and c['situation'] == title and c['index'] == j: return c
seen_w = {}
for kind, key, fields, why in new_changes:
    if kind == 'word-remove':
        changes.append({'kind': 'word-remove', 'id': key, 'why': why}); continue
    if kind == 'word':
        c = find_word(key)
        if c:
            for f in fields:
                if f not in c['fields']: c['fields'].append(f)
            c['why'] += '; ' + why
        else:
            changes.append({'kind': 'word', 'id': key, 'fields': list(fields), 'why': why})
    else:
        si, j = key; title = S[si]['title']
        c = find_sent(title, j)
        if c:
            for f in fields:
                if f not in c['fields']: c['fields'].append(f)
            if why not in c['why']: c['why'] += '; ' + why
        else:
            changes.append({'kind': 'sentence', 'situation': title, 'index': j, 'fields': list(fields), 'why': why})
# w-example 이 w-hard·w-risk 처럼 두 번 기록될 수 있어 같은 id 는 위에서 병합됨

yaml.safe_dump(cur, open(os.path.join(H, f'{T}.yaml'), 'w'), allow_unicode=True, sort_keys=False, width=100000)
yaml.safe_dump({'theme': T, 'changes': changes}, open(os.path.join(H, f'changes-{T}.yaml'), 'w'), allow_unicode=True, sort_keys=False, width=100000)
print('words', len(cur['words']), 'changes', len(changes))
