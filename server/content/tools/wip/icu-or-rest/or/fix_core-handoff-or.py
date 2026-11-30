# core-handoff-or 수정 스크립트 — pre-fix 파일을 읽어 결과를 쓴다(다시 돌려도 같은 결과).
# 입력: core-handoff-or.pre-fix.yaml · changes-core-handoff-or.pre-fix.yaml · _reviewB_core-handoff-or_after.yaml(검토 B 새 값)
#       fix_core-handoff-or_data_{1,2,3,4}.yaml · fix-core-handoff-or-A.md(§7 표, §4-3 SW1 표)
# 출력: core-handoff-or.yaml · changes-core-handoff-or.yaml · _fixcheck_core-handoff-or.txt
import yaml, re, copy, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(HERE, n)
dump = lambda o, f: yaml.safe_dump(o, open(f, 'w'), allow_unicode=True, sort_keys=False, width=1000)

pre = yaml.safe_load(open(P('core-handoff-or.pre-fix.yaml')))
B = yaml.safe_load(open(P('_reviewB_core-handoff-or_after.yaml')))
base = yaml.safe_load(open(P('base-core-handoff-or.yaml')))
chg_pre = yaml.safe_load(open(P('changes-core-handoff-or.pre-fix.yaml')))
D1 = yaml.safe_load(open(P('fix_core-handoff-or_data_1.yaml')))
D2 = yaml.safe_load(open(P('fix_core-handoff-or_data_2.yaml')))
D3 = yaml.safe_load(open(P('fix_core-handoff-or_data_3.yaml')))
D4 = yaml.safe_load(open(P('fix_core-handoff-or_data_4.yaml'))) if os.path.exists(P('fix_core-handoff-or_data_4.yaml')) else {}
d = copy.deepcopy(pre)
W = {w['id']: w for w in d['words']}
S = d['situations']
log = []


def sent(k):
    si, j = map(int, k.split('.'))
    return S[si]['sentences'][j]


# ---- 1. 검토 B 값 얹기 (문장 distractorsKo·blank·decoy·why, order 전체) ----
BF = ('distractorsKo', 'blank', 'decoy', 'why')
for si, (a, b) in enumerate(zip(S, B['situations'])):
    assert a['title'] == b['title']
    for j, (x, y) in enumerate(zip(a['sentences'], b['sentences'])):
        assert x['en'] == y['en'] and x['ko'] == y['ko'], (si, j)
        for f in BF:
            x[f] = copy.deepcopy(y[f])
    a['order'] = copy.deepcopy(b['order'])

# ---- 2. 단어 ----
for wid, patch in D1['words'].items():
    for f, v in patch.items():
        W[wid][f] = copy.deepcopy(v)
# W18: A 목록 §7 표 (data_1이 distractorsEn을 직접 준 단어는 그쪽이 이긴다)
by_en = {}
for w in d['words']:
    by_en.setdefault(w['en'].lower(), []).append(w['id'])
old_en = {w['id']: w['en'] for w in pre['words']}
byold = {}
for i, e in old_en.items():
    byold.setdefault(e.lower(), []).append(i)
A_lines = open(P('fix-core-handoff-or-A.md')).read().split('\n')
sec7 = [i for i, l in enumerate(A_lines) if l.startswith('## 7.')][0]
sec8 = [i for i, l in enumerate(A_lines) if l.startswith('**합계')][0]
w18 = 0
for l in A_lines[sec7:sec8]:
    if not l.startswith('|'):
        continue
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    if len(c) < 4:
        continue
    name = re.sub(r'^[★(약술) ]+', '', c[0])
    name = re.sub(r'\s*\(.*$', '', name).strip()
    m = re.search(r'`\[(.*?)\]`', c[3])
    ids = byold.get(name.lower())
    if not ids or not m:
        continue
    wid = ids[0]
    if 'distractorsEn' in D1['words'].get(wid, {}):
        continue
    W[wid]['distractorsEn'] = [x.strip() for x in m.group(1).split(',')]
    w18 += 1
log.append(f'W18 표 반영 {w18}단어')

# ---- 3. 문장 ----
old_sent = {}   # k -> (old en, old ko)
for k, patch in D3['en_changed'].items():
    x = sent(k)
    old_sent[k] = (x['en'], x['ko'])
    for f, v in patch.items():
        if f == 'blank':
            x['blank'] = {'answer': v['answer'], 'options': [{'en': o} for o in v['options']]}
        else:
            x[f] = copy.deepcopy(v)
for k, patch in D3['ko_only'].items():
    x = sent(k)
    old_sent[k] = (x['en'], x['ko'])
    x['ko'] = patch['ko']
    x['distractorsKo'] = list(patch['distractorsKo'])
for k, patch in D3['v46_only'].items():
    x = sent(k)
    for f, v in patch.items():
        x[f] = copy.deepcopy(v)
for k, ch in D3['chunks_only'].items():
    sent(k)['chunks'] = list(ch)
# 부르는 쪽 추가(data_4): 재판정으로 고친 decoy·blank·distractorsKo
for k, patch in (D4.get('sentences') or {}).items():
    x = sent(k)
    for f, v in patch.items():
        if f == 'blank':
            x['blank'] = {'answer': v['answer'], 'options': [{'en': o} for o in v['options']]}
        else:
            x[f] = copy.deepcopy(v)

# ---- 4. order ----
for si, patch in D3['order'].items():
    o = S[si]['order']
    for i, ln in (patch.get('lines') or {}).items():
        for f, v in ln.items():
            o['lines'][i][f] = v
    if 'why' in patch:
        o['why'] = patch['why']
for si, patch in (D4.get('order') or {}).items():
    o = S[si]['order']
    for i, ln in (patch.get('lines') or {}).items():
        for f, v in ln.items():
            o['lines'][i][f] = v
    if 'why' in patch:
        o['why'] = patch['why']

# ---- 5. 뉘앙스 ----
for si, patch in D2['sliders'].items():
    n = next(x for x in S[si]['nuance'] if x['kind'] == 'slider')
    for i, v in (patch.get('scale_set') or {}).items():
        n['scale'][i] = v
    for f in ('words', 'cue', 'example', 'exKo', 'why'):
        if f in patch:
            n[f] = copy.deepcopy(patch[f])
# slider 16 exKo (SK2): 예문이 문장과 달라 직접 지정
next(x for x in S[16]['nuance'] if x['kind'] == 'slider')['exKo'] = '불안정한 동안에는 어떤 라인도 분리하지 마세요.'
sl17 = next(x for x in S[17]['nuance'] if x['kind'] == 'slider')
assert sl17['example'].replace(',', '') == S[17]['sentences'][3]['en']   # 쉼표만 다름
sl17['exKo'] = S[17]['sentences'][3]['ko']   # SK1
for si, patch in D2['contexts'].items():
    n = next(x for x in S[si]['nuance'] if x['kind'] == 'context')
    for i, sc in (patch.get('scene_set') or {}).items():
        n['scenes'][i].update(sc)
    if 'why' in patch:
        n['why'] = patch['why']
for si, patch in D2['swaps'].items():
    n = next(x for x in S[si]['nuance'] if x['kind'] == 'swap')
    if 'rename_option' in patch:
        a, b = patch['rename_option']['from'], patch['rename_option']['to']
        assert a in n['options'] and n['before'][1] == a
        n['options'] = [b if o == a else o for o in n['options']]
        n['before'][1] = b
        n['notes'] = {(b if k == a else k): v for k, v in n['notes'].items()}
    for f in ('options', 'answer', 'words', 'notes'):
        if f in patch:
            n[f] = copy.deepcopy(patch[f])

# ---- 6. 파생: 예문·exKo·swap ko ----
by_en_sent = {}
for si, s in enumerate(S):
    for j, x in enumerate(s['sentences']):
        by_en_sent[x['en']] = (si, j)
new_en_of_old = {v[0]: sent(k) for k, v in old_sent.items() if sent(k)['en'] != v[0]}
# (a) 예문이 옛 문장인 단어 -> 새 문장 (그 단어가 새 문장에 태그돼 있을 때), 아니면 수동 표
manual_example = {'w-anesthesia': 'General anesthesia, estimated blood loss was minimal.'}
for w in d['words']:
    ex = w['example']
    if ex in new_en_of_old:
        ns = new_en_of_old[ex]
        if w['id'] in ns['words']:
            w['example'] = ns['en']
        elif w['id'] in manual_example:
            w['example'] = manual_example[w['id']]
        else:
            log.append(f'예문 미해결 {w["id"]}: {ex}')
# (b) exKo = 예문 문장의 ko
for w in d['words']:
    if w['example'] in by_en_sent:
        si, j = by_en_sent[w['example']]
        ko = S[si]['sentences'][j]['ko']
        if w['exKo'] != ko:
            log.append(f'exKo 맞춤 {w["id"]}: {w["exKo"]} -> {ko}')
            w['exKo'] = ko
    else:
        log.append(f'예문이 문장이 아님 {w["id"]}: {w["example"]}')
# (c) 뉘앙스 exKo: 예문이 문장이고 exKo가 그 문장의 옛 ko였으면 새 ko로
oldko_of_en = {v[0]: v[1] for v in old_sent.values()}
for s in S:
    for n in s['nuance']:
        if n['kind'] == 'slider' and n.get('example') in by_en_sent:
            si, j = by_en_sent[n['example']]
            ko = S[si]['sentences'][j]['ko']
            if n['exKo'] != ko and n['exKo'] == oldko_of_en.get(n['example']):
                log.append(f'slider exKo {s["title"]}: {n["exKo"]} -> {ko}')
                n['exKo'] = ko
# (d) swap ko = 정답 문장의 ko (마침표 뺌) — SW1
sw_rows = {}
for l in A_lines:
    m = re.match(r'^\| SW1-(\d+) \| (.*?) \| (.*?) \| (.*?) \|$', l)
    if m:
        sw_rows[int(m.group(1))] = m.group(4)
sw_diff = []
for si, s in enumerate(S):
    for n in s['nuance']:
        if n['kind'] != 'swap':
            continue
        if n['answer'] in by_en_sent and by_en_sent[n['answer']][0] == si:
            ko = S[si]['sentences'][by_en_sent[n['answer']][1]]['ko'].rstrip('.')
        else:
            ko = sw_rows[si]
            log.append(f'swap {si}: 정답이 문장이 아님 -> A 표 사용')
        if si in sw_rows and sw_rows[si] != ko:
            sw_diff.append((si, sw_rows[si], ko))
        n['ko'] = ko
log.append('SW1 A 표와 다른 값: ' + str(sw_diff))
# (e) 고아 단어: w-skip 삭제, 그 밖의 고아는 보고
used = set(w for s in S for x in s['sentences'] for w in x['words'])
for wid in ('w-skip',):
    assert wid not in used, wid
    d['words'] = [w for w in d['words'] if w['id'] != wid]
used_n = set(w for s in S for n in s['nuance'] for w in n['words'])
orph = [w['id'] for w in d['words'] if w['id'] not in used]
log.append(f'고아 단어(문장 태그 없음): {orph}')

yaml.safe_dump(d, open(P('core-handoff-or.yaml'), 'w'), allow_unicode=True, sort_keys=False, width=1000)

# ---- 7. changes: base(정본)와 비교해 전부 다시 만든다. 이미 있던 항목의 why는 이어 쓴다 ----
CHG_WHY = {
    ('word', 'w-line'): 'ko를 `라인(줄)`로 맞췄으므로 옛 문장(line up)을 가리키던 예문도 8.2로 옮긴다',
    ('word', 'w-response'): '18.1의 response는 처치에 대한 환자의 반응이라 `대응`(우리의 조치)이 아니다 — 문장 ko·예문도 같이',
    ('word', 'w-bleeding'): '태그한 문장 18.0·18.3과 뉘앙스가 모두 명사(bleeding)라 헤드워드를 맞춘다',
    ('word', 'w-file'): '유일한 문장이 `on file`이라 구 단위 헤드워드로',
    ('word', 'w-sure'): '태그한 세 문장이 모두 `make sure`라 구 단위 헤드워드로',
    ('word', 'w-take'): 'receive(받다)와 ko가 같아 듣고 뜻 고르기에서 정답이 둘이 된다',
    ('word', 'w-log'): 'chart(기록하다)와 ko가 같아 정답이 둘이 된다',
    ('word', 'w-report'): '문장의 report는 사건을 알리는 동사 용법이라 카드 ko를 맞춘다',
    ('word', 'w-mark'): '문장의 mark는 명사 용법(the mark, marking)이라 명·동을 함께 담는다',
    ('word', 'w-flag'): '문장 4.3이 바뀌어 예문을 새 문장으로 (KP 4.1 혈색소 정상과 모순 해소)',
    ('word', 'w-low'): '문장 4.3이 바뀌어 예문을 새 문장으로',
    ('word', 'w-note'): '문장 4.4가 바뀌어 예문을 새 문장으로',
    ('word', 'w-anesthesia'): '문장 6.4에서 3인칭 마취 언급을 뺐으므로 예문을 7.1로',
    ('word', 'w-chart'): '문장 0.4가 바뀌어 예문을 새 문장으로 (식별자 두 가지)',
    ('word', 'w-rest'): '문장 15.4가 바뀌어 예문을 새 문장으로',
    ('word-remove', 'w-skip'): '문장 15.4를 고치면서 skip을 쓰지 않게 됐다',
}
SENT_WHY = {
    '0.4': '이름 하나만 확인했다고 말하지 않도록 이름과 생년월일 두 가지 식별자로 (Joint Commission NPSG.01.01.01)',
    '4.3': 'KP 4.1이 혈색소·응고를 정상 범위라고 하므로 부딪히지 않는 다른 검사(칼륨)로',
    '4.4': 'KP 4.1이 응고를 정상 범위라고 하므로 부딪히지 않는 다른 검사(혈당)로',
    '6.3': '`line up our stories`는 입을 맞춘다는 어감이고 ko `돌아가기 전에`는 오역(go back은 수술실 입실)',
    '6.4': '대화 상대(마취과 의사) 앞에서 마취를 3인칭으로 부르지 않게',
    '15.4': '위기 인계에서 나머지를 건너뛰지 않고 도착 뒤 침상에서 마저 넘긴다고',
    '16.3': '조절 목표는 오더 — 간호사가 `안정될 때까지`로 정하지 않게',
    '0.0': 'KP ko 오역: comes back은 수술실로 들어온다는 뜻',
    '1.2': 'KP ko 번역투 `멈춰 세워 주세요`',
    '7.1': 'KP ko 오역: estimated blood loss는 추정 출혈량',
    '12.3': 'too는 allergy history에 걸린다',
    '15.1': 'KP ko: 무엇이 두 팩인지(혈액) 빠졌다',
    '16.2': 'KP ko: 동료에게 `당신`은 어색하고 comfortable with her는 환자를 맡는 것',
    '16.4': 'disconnect는 분리하다(빼다는 제거)',
    '17.3': 'ko에 `다르게`가 두 번',
    '18.0': '18.3과 ko가 글자까지 같아 듣고 뜻 고르기에서 구별되지 않는다',
    '18.1': 'KP ko 오역: response는 처치에 대한 환자의 반응',
}
# 구 경계 때문에 chunks만 바꾼 문장
for k in D3['chunks_only']:
    SENT_WHY.setdefault(k, 'chunks를 구 경계에서 다시 자름')

W_FIELDS = ('en', 'ko', 'ipa', 'icon', 'example')
S_FIELDS = ('en', 'ko', 'chunks', 'words')
old_w = {(e['kind'], e['id']): e for e in chg_pre['changes'] if 'id' in e}
old_s = {(e['situation'], e['index']): e for e in chg_pre['changes'] if e['kind'] == 'sentence'}
entries = []
bw = {w['id']: w for w in base['words']}
fw = {w['id']: w for w in d['words']}
for wid in bw:
    if wid not in fw:
        e = old_w.get(('word-remove', wid))
        entries.append({'kind': 'word-remove', 'id': wid, 'why': (e or {}).get('why') or CHG_WHY.get(('word-remove', wid), '고아 단어')})
    else:
        fs = [f for f in W_FIELDS if bw[wid].get(f) != fw[wid].get(f)]
        if fs:
            e = old_w.get(('word', wid))
            why = CHG_WHY.get(('word', wid)) or (e or {}).get('why') or ''
            entries.append({'kind': 'word', 'id': wid, 'fields': fs, 'why': why})
for wid in fw:
    if wid not in bw:
        entries.append({'kind': 'word-add', 'id': wid, 'why': CHG_WHY.get(('word-add', wid), '')})
bsit = {s['title']: s for s in base['situations']}
for si, s in enumerate(S):
    bs = bsit[s['title']]
    for j, x in enumerate(s['sentences']):
        y = bs['sentences'][j]
        fs = [f for f in S_FIELDS if x.get(f) != y.get(f)]
        if fs:
            e = old_s.get((s['title'], j))
            k = f'{si}.{j}'
            why = SENT_WHY.get(k) or (e or {}).get('why') or ''
            if e and k in SENT_WHY and 'words' in e.get('fields', []):
                why = (e['why'] + ' · ' + SENT_WHY[k])
            entries.append({'kind': 'sentence', 'situation': s['title'], 'index': j, 'fields': fs, 'why': why})
# 기존 항목 순서를 따라 정렬(기존 먼저)
order_key = {}
for i, e in enumerate(chg_pre['changes']):
    order_key[(e['kind'], e.get('id'), e.get('situation'), e.get('index'))] = i
entries.sort(key=lambda e: order_key.get((e['kind'], e.get('id'), e.get('situation'), e.get('index')), 10**6))
dump({'theme': chg_pre['theme'], 'changes': entries}, P('changes-core-handoff-or.yaml'))
log.append(f'changes {len(entries)}건')

# ---- 8. 고치기 전후 비교 ----
lines = []


def walk(a, b, path):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in list(a) + [k for k in b if k not in a]:
            if k not in a:
                lines.append(f'{path}/{k}: (없음) -> {b[k]!r}')
            elif k not in b:
                lines.append(f'{path}/{k}: {a[k]!r} -> (삭제)')
            else:
                walk(a[k], b[k], f'{path}/{k}')
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b) and all(isinstance(x, (dict, list)) for x in a):
        for i, (x, y) in enumerate(zip(a, b)):
            walk(x, y, f'{path}[{i}]')
    else:
        if a != b:
            lines.append(f'{path}: {a!r} -> {b!r}')


pw = {w['id']: w for w in pre['words']}
for wid in pw:
    if wid not in fw:
        lines.append(f'words/{wid}: 삭제')
    else:
        walk(pw[wid], fw[wid], f'words/{wid}')
for si, (a, b) in enumerate(zip(pre['situations'], S)):
    t = a['title']
    for j, (x, y) in enumerate(zip(a['sentences'], b['sentences'])):
        walk(x, y, f'S{si} {t} sent[{j}] {x["en"][:40]}')
    walk(a['nuance'], b['nuance'], f'S{si} {t} nuance')
    walk(a['order'], b['order'], f'S{si} {t} order')
open(P('_fixcheck_core-handoff-or.txt'), 'w').write('\n'.join(lines) + '\n')
log.append(f'_fixcheck {len(lines)}줄')
print('\n'.join(log))
