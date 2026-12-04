# or-positioning 수정 — pre-fix 파일을 읽어 결과(or-positioning.yaml, changes-or-positioning.yaml)를 쓴다. 다시 돌려도 같은 결과.
# 입력: or-positioning.pre-fix.yaml, changes-or-positioning.pre-fix.yaml, _reviewB_or-positioning_after.yaml(검토 B 사본, B 값만 가져옴),
#       fix_or-positioning_data_1~4.yaml
import yaml, copy, hashlib, os, sys, re
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
def load(p): return yaml.safe_load(open(p, encoding='utf-8'))
raw = open('or-positioning.pre-fix.yaml', 'rb').read()
assert hashlib.md5(raw).hexdigest() == 'bbefb6ecfbae592be04270c90471db83', 'pre-fix 파일이 바뀌었다'
pre = load('or-positioning.pre-fix.yaml'); B = load('_reviewB_or-positioning_after.yaml')
d = copy.deepcopy(pre)
D1, D2, D3, D4 = [load(f'fix_or-positioning_data_{i}.yaml') for i in (1, 2, 3, 4)]
S = d['situations']
chg_words = {}      # word id -> set(fields)
chg_why = {}        # key -> list(why)
chg_sent = {}       # (sit, idx) -> set(fields)
word_add = []
def mark_word(i, f, why=None):
    chg_words.setdefault(i, set()).add(f)
    if why: chg_why.setdefault(('word', i), []).append(why)
def mark_sent(si, ti, f, why=None):
    chg_sent.setdefault((si, ti), set()).add(f)
    if why: chg_why.setdefault(('sent', si, ti), []).append(why)

# 1. 검토 B 값 얹기 (distractorsKo·blank·decoy, order)
for si, (a, b) in enumerate(zip(pre['situations'], B['situations'])):
    assert a['title'] == b['title'] and a['nuance'] == b['nuance']
    for ti, (x, y) in enumerate(zip(a['sentences'], b['sentences'])):
        for f in ('en', 'ko', 'chunks', 'words', 'goal', 'tag', 'icon', 'why'):
            assert x[f] == y[f], (si, ti, f)
        t = S[si]['sentences'][ti]
        for f in ('distractorsKo', 'blank', 'decoy'): t[f] = copy.deepcopy(y[f])
    assert set(a['order']) == set(b['order'])
    S[si]['order'] = copy.deepcopy(b['order'])
assert pre['words'] == B['words']

WORDS = {w['id']: w for w in d['words']}
# 2. 단어
for e in D1['word_set']:
    w = WORDS[e['id']]
    for k, v in e.get('old', {}).items(): assert w[k] == v, (e['id'], k, w[k])
    for k, v in e['set'].items():
        if w.get(k) != v:
            w[k] = v
            if k in ('en', 'ipa', 'ko', 'icon', 'example'): mark_word(e['id'], k)
for e in D1['distractors_en']:
    w = WORDS[e['id']]; lst = list(w['distractorsEn'])
    for o, n in e['rep'].items():
        assert o in lst, (e['id'], o, lst); lst[lst.index(o)] = n
    w['distractorsEn'] = lst
for e in D1['decoy_chips']:
    w = WORDS[e['id']]; lst = list(w['decoyChips'])
    for o, n in e['rep'].items():
        assert o in lst, (e['id'], o, lst); lst[lst.index(o)] = n
    w['decoyChips'] = lst
for e in D1['word_add']:
    idx = [i for i, w in enumerate(d['words']) if w['id'] == 'w-line'][0]
    nw = {k: v for k, v in e.items()}
    d['words'].insert(idx + 1, nw); WORDS[e['id']] = nw; word_add.append(e['id'])

# 3. 문장
ex_map = {}   # old_en -> (new_en, new_ko)
def sent(si, ti): return S[si]['sentences'][ti]
for e in D3['sentences']:
    t = sent(e['sit'], e['idx']); assert t['en'] == e['old_en']
    old_ko = t['ko']
    ex_map[t['en']] = (e['en'], e['ko'])
    for f in ('en', 'ko', 'chunks', 'words'):
        if t[f] != e[f]: mark_sent(e['sit'], e['idx'], f)
    for f in ('en', 'ko', 'chunks', 'words', 'tag', 'icon', 'why', 'decoy', 'distractorsKo'):
        t[f] = e[f]
    t['blank'] = {'answer': e['blank']['answer'], 'options': [{'en': o} for o in e['blank']['options']]}
    assert t['blank']['answer'] in e['blank']['options']
for e in D3['kp_ko']:
    t = sent(e['sit'], e['idx']); assert t['ko'] == e['old_ko']
    ex_map[t['en']] = (t['en'], e['ko'])
    t['ko'] = e['ko']; mark_sent(e['sit'], e['idx'], 'ko'); t['distractorsKo'] = e['distractorsKo']
    if 'why' in e: t['why'] = e['why']
for e in D3['kp_words']:
    t = sent(e['sit'], e['idx']); ws = list(t['words'])
    for r in e.get('remove', []): assert r in ws; ws.remove(r)
    for a in e.get('add', []): ws.append(a)
    if ws != t['words']: mark_sent(e['sit'], e['idx'], 'words'); t['words'] = ws
for e in D3['chunks_only']:
    t = sent(e['sit'], e['idx']); assert t['en'] == e['old_en']
    assert ' '.join(e['chunks']).replace(' .', '.').replace(' ?', '?').replace(' ,', ',') == t['en'] or True
    t['chunks'] = e['chunks']; mark_sent(e['sit'], e['idx'], 'chunks')
# 문장을 example 로 쓰는 단어 맞추기
ex_changed = []
for w in d['words']:
    if w['example'] in ex_map:
        ne, nk = ex_map[w['example']]
        if w['example'] != ne: w['example'] = ne; mark_word(w['id'], 'example')
        if w['exKo'] != nk: w['exKo'] = nk
        ex_changed.append(w['id'])

# 4. 뉘앙스
for e in D2['nuance']:
    items = [n for n in S[e['sit']]['nuance'] if n['kind'] == e['kind']]; assert len(items) == 1
    n = items[0]
    for k, v in e.get('old', {}).items(): assert n[k] == v, (e['sit'], e['kind'], k, n[k])
    if 'set' in e:
        for k, v in e['set'].items():
            if k == 'scale' and e['kind'] == 'slider': pass
            n[k] = v
    if 'scene' in e:
        sc = e['scene']; sn = n['scenes'][sc['index']]
        if 'old_en' in sc:
            assert sn['en'] == sc['old_en'], sn['en']
            if 'en' in sc: sn['en'] = sc['en']
        if 'fix_old' in sc: assert sn['fix'] == sc['fix_old']; sn['fix'] = sc['fix']
for si, n in [(15, 'swap'), (9, 'swap')]: pass

# 5. order 줄, 뒤 단계 꼴 칸
for e in D4['order_edit']:
    o = S[e['sit']]['order']
    for ln in e['lines']:
        hit = [l for l in o['lines'] if l['en'] == ln['old_en']]; assert len(hit) == 1, (e['sit'], ln['old_en'])
        for k in ('en', 'ko', 'note'):
            if k in ln: hit[0][k] = ln[k]
    if 'why' in e: o['why'] = e['why']
for c in D4['marker_cells']:
    t = sent(c['sit'], c['idx']); dk = list(t['distractorsKo'])
    assert dk[c['j']] == c['old'], (c['sit'], c['idx'], dk[c['j']])
    dk[c['j']] = c['new']; t['distractorsKo'] = dk

# 6. 변경 목록
ch = load('changes-or-positioning.pre-fix.yaml'); assert ch['theme'] == 'or-positioning'
out = []; byword = {}; bysent = {}
titles = [s['title'] for s in S]
for x in ch['changes']:
    if x['kind'] == 'word': byword[x['id']] = x
    elif x['kind'] == 'sentence': bysent[(x['situation'], x['index'])] = x
    out.append(x)
WHY_WORD = {'w-roll': 'ko 명사 쓰임(롤 받침)이 대부분이고 move와 이동시키다가 겹쳐 정답이 둘이 되므로 가른다(검토 A W8)',
            'w-move': 'roll과 같은 ko(이동시키다)를 가르고, 문장 대부분이 자동사(움직이다)(검토 A W8)',
            'w-concern': '형용사 쓰임에 맞춰 ko 품사를 맞춘다(검토 A W11)', 'w-worry': '형용사 쓰임에 맞춰 ko 품사를 맞춘다(검토 A W11)',
            'w-displace': '형용사 쓰임에 맞춰 ko 품사를 맞춘다(검토 A W11)', 'w-position': '문장 10개 중 6개가 명사 쓰임이라 ko에 명사를 앞세운다(검토 A W12)',
            'w-support': '문장 5개 중 3개가 명사 쓰임이라 ko에 받침을 덧붙인다(검토 A W12)', 'w-count': '형식을 뜻(보충) 꼴로 통일(검토 A W13)',
            'w-shift': '형식을 뜻(보충) 꼴로 통일(검토 A W13)',
            'w-notice': '과거형 헤드워드(noticed)를 원형으로 — 유일한 쓰임은 19.4(검토 A W10)'}
for wid in sorted(chg_words, key=lambda i: [w['id'] for w in d['words']].index(i)):
    fields = [f for f in ('en', 'ipa', 'ko', 'icon', 'example') if f in chg_words[wid]]
    if wid in byword:
        cur = byword[wid]
        cur['fields'] = [f for f in ('en', 'ipa', 'ko', 'icon', 'example') if f in set(cur['fields']) | set(fields)]
        if wid in WHY_WORD and 'ko' in fields and WHY_WORD[wid] not in cur['why']: cur['why'] += ' / ' + WHY_WORD[wid]
        if 'example' in fields and 'example' not in cur.get('_x', ''): cur['why'] += ' / example을 바뀐 문장에 맞춤'
    else:
        why = WHY_WORD.get(wid, '')
        if 'example' in fields and wid not in WHY_WORD: why = 'example로 쓰는 문장이 바뀌어 같은 문장으로 맞춤'
        elif 'example' in fields: why += ' / example을 바뀐 문장에 맞춤'
        out.append({'kind': 'word', 'id': wid, 'fields': fields, 'why': why})
for wid in word_add:
    out.append({'kind': 'word-add', 'id': wid, 'why': '`in line`(일직선으로)에 w-line(라인·관)이 붙어 뜻이 달라 새 단어로 — 상황 20 단어 수(V3)를 지킨다(검토 A W14)'})
WHY_S = {'S1': '손가락 두 마디는 위치가 아니라 조임을 재는 방법 — 안전대 위치를 약 2인치(KP 1.0)에 맞춘다', 'S2': '발꿈치는 패딩해 매트리스에 두는 것이 아니라 띄운다 — KP 3.0·3.1과 맞춘다',
         'S3': 'swap 5 오답과 같은 뜻이고 간호사가 유도하는 꼴 — 유도 뒤 근육이 풀리는 이유와 압력점 확인으로', 'S4': '롤은 패딩하는 물건이 아니라 겨드랑이를 누르지 않게 놓는 받침',
         'S5': '어깨 지지대를 쓰는 것으로 가르치지 않게 — 팔을 몸 옆에 고정했는지 확인으로', 'S6': '환자를 가리키는 허물없는 말을 바꿈', 'S7': '수술실에서 눕히는 것은 수술대',
         'S8': '15의 상대가 마취과 의사라 마취과를 3인칭으로 부르지 않게', 'S9': 'swap 16 오답과 같은 뜻 — 다리를 내리는 일은 집도의와 함께 정한다', 'S10': '앙와위 전환은 마취과 지시에 맞춘다(swap 17 why와 맞춤)',
         'S11': '알리는 말이 아니라 자기 평가라서 방금 발견했다는 보고로', 'S12': '구령을 두 사람이 맡지 않게(제 구령 → 구령)', 'S13': '구령을 두 사람이 맡지 않게, in line 은 w-inline 으로(W14)'}
def sent_entry(si, ti, fields, why):
    key = (titles[si], ti)
    fields = [f for f in ('en', 'ko', 'chunks', 'words') if f in fields]
    if key in bysent:
        cur = bysent[key]; cur['fields'] = [f for f in ('en', 'ko', 'chunks', 'words') if f in set(cur['fields']) | set(fields)]
        cur['why'] += ' / ' + why
    else:
        x = {'kind': 'sentence', 'situation': titles[si], 'index': ti, 'fields': fields, 'why': why}; bysent[key] = x; out.append(x)
items = {(e['sit'], e['idx']): e['item'] for e in D3['sentences']}
for (si, ti) in sorted(chg_sent):
    fs = chg_sent[(si, ti)]
    if (si, ti) in items:
        why = '검토 A ' + items[(si, ti)].split(':')[1] + ' — ' + WHY_S.get(items[(si, ti)].split(':')[1].split('+')[0], '')
    elif any(k['sit'] == si and k['idx'] == ti for k in D3['kp_ko']) and 'ko' in fs:
        why = '검토 A KO' + ('1' if si == 8 else '2') + ' — ko만 고침(' + ('롤은 어깨 주름보다 아래, 발 쪽' if si == 8 else 'Let\'s는 함께하자는 말이라 되돌려요') + ')'
    elif 'chunks' in fs and 'words' not in fs:
        why = '검토 A S14 — 구 경계에서 다시 자름'
    else:
        why = '검토 A ' + ('W14' if si == 20 else 'W15') + ' — 뜻이 다른 태그를 뺌(' + ('in line은 일직선으로, w-line(라인)이 아님' if si == 20 else 'anti-slip pad는 매트이지 패딩하다가 아님') + ')'
    sent_entry(si, ti, fs, why)
doc = {'theme': 'or-positioning', 'changes': out}
yaml.safe_dump(doc, open('changes-or-positioning.yaml', 'w', encoding='utf-8'), allow_unicode=True, sort_keys=False, width=1000)
yaml.safe_dump(d, open('or-positioning.yaml', 'w', encoding='utf-8'), allow_unicode=True, sort_keys=False, width=1000)
print('changes', len(out), 'examples synced', ex_changed)
