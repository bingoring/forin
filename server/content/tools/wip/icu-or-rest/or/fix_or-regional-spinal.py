# or-regional-spinal 수정: pre-fix + 검토 B 사본 값 + 데이터 파일(1~4) → 결과 yaml, changes.
# 입력은 pre-fix·B 사본·data 뿐이라 다시 돌려도 결과가 같다.
import yaml, os, copy
H = os.path.dirname(os.path.abspath(__file__)); T = 'or-regional-spinal'
def load(n): return yaml.safe_load(open(os.path.join(H, n)))
pre = load(f'{T}.pre-fix.yaml'); B = load(f'_reviewB_{T}_after.yaml')
D = {}
for i in range(1, 5):
    d = load(f'fix_{T}_data_{i}.yaml'); d['_n'] = i; D[i] = d
out = copy.deepcopy(pre)
S = out['situations']

# 1) 검토 B 사본 병합: 문장 distractorsKo·blank·decoy·why 와 order
for s, b in zip(S, B['situations']):
    assert s['title'] == b['title']
    for x, y in zip(s['sentences'], b['sentences']):
        for k in set(x) | set(y):
            if k not in ('distractorsKo', 'blank', 'decoy', 'why'):
                assert x.get(k) == y.get(k), (s['title'], x['en'], k)
        for k in ('distractorsKo', 'blank', 'decoy', 'why'):
            x[k] = y[k]
    s['order'] = copy.deepcopy(b['order'])

# 2) 단어
W = {w['id']: w for w in out['words']}
for wid, v in D[1]['words'].items():
    W[wid].update(v['set'])

# 3) 문장
for i in (3, 4):
    for key, v in D[i]['sentences'].items():
        si, j = map(int, key.split('.'))
        x = S[si]['sentences'][j]
        x.update(copy.deepcopy(v['set']))
old_new = {}
for s, p in zip(S, pre['situations']):
    for x, o in zip(s['sentences'], p['sentences']):
        if (x['en'], x['ko']) != (o['en'], o['ko']):
            old_new[o['en']] = (x['en'], x['ko'])
for w in out['words']:
    if w['example'] in old_new:
        w['example'], w['exKo'] = old_new[w['example']]

# 4) 뉘앙스
def sub(text, pairs):
    for a, b in pairs:
        assert text.count(a) == 1, (a, text)
        text = text.replace(a, b)
    return text

def nu(si, kind):
    return next(n for n in S[si]['nuance'] if n['kind'] == kind)

N = D[2]
for si, v in N['slider'].items():
    n = nu(si, 'slider'); n.update(v.get('set', {}))
    for k, (a, b) in v.get('replace', {}).items():
        n[k] = sub(n[k], [(a, b)])
    if 'example' in v:
        a, b = v['example']; x = S[a]['sentences'][b]
        n['example'], n['exKo'] = x['en'], x['ko']
for si, v in N['swap'].items():
    n = nu(si, 'swap')
    if 'option' in v:
        o = v['option']; old, new = o['old'], o['new']
        assert old in n['options']
        n['options'] = [new if t == old else t for t in n['options']]
        n['before'] = [new if t == old else t for t in n['before']]
        if n['answer'] == old: n['answer'] = new
        n['notes'] = {(new if k == old else k): (o.get('note', t) if k == old else t) for k, t in n['notes'].items()}
    n.update(v.get('set', {}))
    for k, (a, b) in v.get('replace', {}).items():
        n[k] = sub(n[k], [(a, b)])
for si, v in N['context'].items():
    n = nu(si, 'context')
    hit = set()
    for sc in n['scenes']:
        e = sc['en']
        if e in v.get('scenes', {}):
            sc.update(v['scenes'][e]); hit.add(e)
    assert hit == set(v.get('scenes', {})), (si, set(v.get('scenes', {})) - hit)
    if 'why' in v: n['why'] = sub(n['why'], v['why'])
    if 'whySet' in v: n['why'] = v['whySet']
# N20·N25: 어색한 장면의 who 에서 「같은」과 괄호를 뺀다(맞는 장면의 (전화)는 둔다)
import re
for s in S:
    for sc in next(n for n in s['nuance'] if n['kind'] == 'context')['scenes']:
        if not sc['ok']:
            sc['who'] = re.sub(r'\s*\([^)]*\)$', '', sc['who']).replace('같은 환자', '환자')

# 5) 정답 칸 섞기 (options·scenes 순서만)
def move(lst, i, j):
    lst[i], lst[j] = lst[j], lst[i]
for si, s in enumerate(S):
    n = nu(si, 'swap'); move(n['options'], n['options'].index(n['answer']), int(N['slots']['swap'][si]))
    c = nu(si, 'context'); at = [sc['ok'] for sc in c['scenes']].index(False)
    move(c['scenes'], at, int(N['slots']['context'][si]))

# 6) order 예외
for si, v in N['order'].items():
    o = S[si]['order']
    for li, val in v.get('lines', {}).items():
        o['lines'][li].update(val)
    for a, b in v.get('koReplace', []):
        n = 0
        for l in o['lines']:
            if a in l['ko']: l['ko'] = l['ko'].replace(a, b); n += 1
        assert n
        if a in o['why']: o['why'] = o['why'].replace(a, b)
    if v.get('why'): o['why'] = sub(o['why'], v['why'])

yaml.safe_dump(out, open(os.path.join(H, f'{T}.yaml'), 'w'), allow_unicode=True, sort_keys=False, width=100)

# 7) changes: pre-fix 목록에 이번 v44 변경을 덧붙인다
ch = load(f'changes-{T}.pre-fix.yaml')
ids = {}
for i in (1, 3, 4):
    for k, v in D[i].get('words', D[i].get('sentences', {})).items():
        ids.setdefault(k, []).extend(x for x in v['ids'] if x != 'v46')
pw = {w['id']: w for w in pre['words']}
for w in out['words']:
    f = [k for k in ('en', 'ko', 'ipa', 'icon', 'example') if w.get(k) != pw[w['id']].get(k)]
    if f:
        why = '검토 A ' + '·'.join(i for i in ids.get(w['id'], []) if i.startswith('W')) + ' — 겹치는 뜻 ko 가르기' if 'ko' in f else '예문 문장이 바뀌어 example을 새 문장으로'
        ch['changes'].append({'kind': 'word', 'id': w['id'], 'fields': f, 'why': why})
for si, (s, p) in enumerate(zip(S, pre['situations'])):
    for j, (x, o) in enumerate(zip(s['sentences'], p['sentences'])):
        f = [k for k in ('en', 'ko', 'chunks', 'words') if x.get(k) != o.get(k)]
        if f:
            ch['changes'].append({'kind': 'sentence', 'situation': s['title'], 'index': j, 'fields': f,
                                  'why': '검토 A ' + '·'.join(i for i in ids[f'{si}.{j}'] if i[0] in 'SK') + ' 반영(안전·역할·번역·청크 경계)'})
yaml.safe_dump(ch, open(os.path.join(H, f'changes-{T}.yaml'), 'w'), allow_unicode=True, sort_keys=False, width=100)
print('changes', len(load(f'changes-{T}.pre-fix.yaml')['changes']), '->', len(ch['changes']))
