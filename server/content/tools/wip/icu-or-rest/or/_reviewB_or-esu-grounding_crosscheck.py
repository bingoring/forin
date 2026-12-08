# 목록 md(fix-or-esu-grounding-B.md)와 사본(_reviewB_or-esu-grounding_after.yaml)을 양방향으로 대조한다.
#  1) yaml diff(원본 → 사본)의 모든 변경이 md에 같은 값으로 적혀 있는가
#  2) md에 적힌 모든 값(옛 값·새 값)이 원본·사본과 같은가, md에 적혔는데 바뀌지 않은 곳은 없는가
# prop 파일은 쓰지 않는다(md 텍스트와 두 yaml만 본다).
import yaml, re, os, sys
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
src = yaml.safe_load(open('or-esu-grounding.yaml'))
aft = yaml.safe_load(open('_reviewB_or-esu-grounding_after.yaml'))
md = open('fix-or-esu-grounding-B.md').read().split('\n')
err = []

# ---------- 1. raw diff ----------
SENT_B = ('distractorsKo', 'blank', 'decoy', 'tag', 'icon', 'why')
diff_s = {}   # (k, field) -> (old, new)   field in d0,d1,blank,decoy,tag,why
diff_o = {}   # (si, line_idx, attr) -> (old,new) ; (si,'why') -> (old,new)
assert len(src['situations']) == len(aft['situations'])
for si, (s, t) in enumerate(zip(src['situations'], aft['situations'])):
    for key in set(s) | set(t):
        if key not in ('sentences', 'order') and s.get(key) != t.get(key):
            err.append(f'상황 {si} 필드 {key}가 바뀜(B 범위 밖)')
    assert len(s['sentences']) == len(t['sentences'])
    for j, (x, y) in enumerate(zip(s['sentences'], t['sentences'])):
        k = f'{si}.{j}'
        for key in set(x) | set(y):
            if key not in SENT_B and x.get(key) != y.get(key):
                err.append(f'{k} 필드 {key}가 바뀜(B 범위 밖)')
        for i in (0, 1):
            if x['distractorsKo'][i] != y['distractorsKo'][i]:
                diff_s[(k, f'd{i}')] = (x['distractorsKo'][i], y['distractorsKo'][i])
        ob = (x['blank']['answer'], [o['en'] for o in x['blank']['options']])
        nb = (y['blank']['answer'], [o['en'] for o in y['blank']['options']])
        if x['blank'] != y['blank']:
            diff_s[(k, 'blank')] = (ob, nb)
        for f in ('decoy', 'tag', 'icon', 'why'):
            if x.get(f) != y.get(f):
                diff_s[(k, f)] = (x.get(f), y.get(f))
    so, to = s['order'], t['order']
    for key in set(so) | set(to):
        if key not in ('lines', 'why', 'ko') and so.get(key) != to.get(key):
            err.append(f'order {si} 필드 {key}가 바뀜')
    for f in ('why', 'ko'):
        if so.get(f) != to.get(f):
            diff_o[(si, f)] = (so.get(f), to.get(f))
    assert len(so['lines']) == len(to['lines']), si
    for li, (a, b) in enumerate(zip(so['lines'], to['lines'])):
        for attr in set(a) | set(b):
            if a.get(attr) != b.get(attr):
                diff_o[(si, li, attr)] = (a.get(attr), b.get(attr))

# ---------- 2. md 파싱 ----------
FMAP = {'오답1': 'd0', '오답2': 'd1', '빈칸': 'blank', 'decoy': 'decoy', 'tag': 'tag', 'icon': 'icon', 'why': 'why'}
md_s = {}; md_o = {}; md_hdr = {}
si = None; k = None; in_order = False; i = 0
start = next(n for n, l in enumerate(md) if l.startswith('## 상황별 고칠 것'))
L = md[start:]
while i < len(L):
    l = L[i]
    m = re.match(r'^### (\d+)\. ', l)
    if m: si = int(m.group(1)); k = None; in_order = False; i += 1; continue
    m = re.match(r'^- \*\*(\d+\.\d+)\*\* `(.*)` — (.*)  \(모양 (\w+)→(\w+)\)$', l)
    if m:
        k = m.group(1); in_order = False; md_hdr[k] = (m.group(2), m.group(3))
        if int(k.split('.')[0]) != si: err.append(f'{k}가 상황 {si} 절 아래에 있음')
        i += 1; continue
    if l.startswith('- **order** ['):
        in_order = True; k = None; md_o[(si, 'listed')] = True; i += 1; continue
    m = re.match(r'^  - (오답1|오답2|빈칸|decoy|tag|icon|why) \[(안전|정답둘|기타)\] (.*)$', l)
    if m and k and not in_order:
        f = FMAP[m.group(1)]; body = m.group(3); nxt = L[i + 1]
        if f in ('d0', 'd1'):
            mo = re.match(r'^"(.*?)" — ', body); mn = re.match(r'^    - 새 값: \*\*"(.*)"\*\*$', nxt)
            md_s[(k, f)] = (mo.group(1) if mo else None, mn.group(1) if mn else None)
        elif f == 'blank':
            mo = re.match(r'^(.*) \(정답 (.*?)\) — ', body); mn = re.match(r'^    - 새 값: answer `(.*?)` · (.*)$', nxt)
            md_s[(k, f)] = ((mo.group(2), mo.group(1).split(' / ')) if mo else None,
                            (mn.group(1), mn.group(2).split(' / ')) if mn else None)
        else:
            mo = re.match(r'^`(.*?)` — ', body); mn = re.match(r'^    - 새 값: `(.*)`$', nxt)
            md_s[(k, f)] = (mo.group(1) if mo else None, mn.group(1) if mn else None)
        if md_s[(k, f)][0] is None or md_s[(k, f)][1] is None: err.append(f'md 파싱 실패 {k} {f}: {l[:60]} / {nxt[:60]}')
        i += 2; continue
    m = re.match(r'^  - (\d+)줄 "(.*)" \(ko: (.*?)\) → \*\*"(.*)"\*\* \(ko: (.*)\)$', l)
    if m and in_order:
        li = int(m.group(1)) - 1; rest = m.group(5); attrs = {'old_ko': m.group(3)}
        for a in ('icon', 'note'):
            p = rest.rfind(f', {a}: ')
            if p >= 0: attrs[a] = rest[p + len(f', {a}: '):]; rest = rest[:p]
        attrs['ko'] = rest; attrs['en'] = m.group(4); attrs['old_en'] = m.group(2)
        md_o[(si, li)] = attrs; i += 1; continue
    m = re.match(r'^  - order (why|ko) "(.*)" → \*\*"(.*)"\*\*$', l)
    if m and in_order: md_o[(si, m.group(1))] = m.group(3); md_o[(si, m.group(1)+'_old')] = m.group(2); i += 1; continue
    i += 1

# ---------- 3. 대조 ----------
def sent(k):
    a, b = map(int, k.split('.')); return src['situations'][a]['sentences'][b]
# 3a. 머리 줄의 en·ko가 원본과 같은가
for k, (en, ko) in md_hdr.items():
    x = sent(k)
    if (en, ko) != (x['en'], x['ko']): err.append(f'{k} 머리 줄 en/ko가 원본과 다름')
# 3b. diff → md
for key, (o, n) in diff_s.items():
    if key not in md_s: err.append(f'사본에서 바뀌었는데 md에 없음: {key} {o!r} → {n!r}'); continue
    mo, mn = md_s[key]
    if mo != o: err.append(f'md 옛 값이 원본과 다름: {key} md={mo!r} 원본={o!r}')
    if mn != n: err.append(f'md 새 값이 사본과 다름: {key} md={mn!r} 사본={n!r}')
# 3c. md → diff (md에 적혔는데 안 바뀐 곳)
for key in md_s:
    if key not in diff_s: err.append(f'md에 있는데 사본에서 안 바뀜: {key}')
# 3d. order: diff → md
orders_changed = {k[0] for k in diff_o}
for (s_, *rest), (o, n) in diff_o.items():
    if rest in (['why'], ['ko']):
        f = rest[0]
        if md_o.get((s_, f)) != n: err.append(f'order {s_} {f}가 md와 다름/없음')
        if md_o.get((s_, f+'_old')) != o: err.append(f'order {s_} {f} 옛 값이 md와 다름')
        continue
    li, attr = rest
    ml = md_o.get((s_, li))
    if ml is None: err.append(f'order {s_} {li+1}줄 {attr} 바뀜, md에 줄 없음'); continue
    if attr in ('note', 'icon') and ml.get(attr) != n: err.append(f'order {s_} {li+1}줄 {attr}: md={ml.get(attr)!r} 사본={n!r}')
# 3e. md → 사본 (order 줄 값)
for key, ml in md_o.items():
    if key[1] in ('listed', 'why', 'ko', 'why_old', 'ko_old'): continue
    s_, li = key
    ol = src['situations'][s_]['order']['lines'][li]; nl = aft['situations'][s_]['order']['lines'][li]
    if ml['old_en'] != ol['en']: err.append(f'order {s_} {li+1}줄 옛 en이 원본과 다름')
    if ml['old_ko'] != ol.get('ko'): err.append(f'order {s_} {li+1}줄 옛 ko가 원본과 다름')
    if ml['en'] != nl['en']: err.append(f'order {s_} {li+1}줄 새 en이 사본과 다름')
    if ml['ko'] != nl.get('ko'): err.append(f'order {s_} {li+1}줄 ko가 사본과 다름: md={ml["ko"]!r} 사본={nl.get("ko")!r}')
    for a in ('note', 'icon'):
        if a in ml and ml[a] != nl.get(a): err.append(f'order {s_} {li+1}줄 {a}가 사본과 다름')
    if ol == nl: err.append(f'order {s_} {li+1}줄은 md에 있는데 사본에서 안 바뀜')
for (s_, x) in [k for k in md_o if k[1] == 'listed']:
    if s_ not in orders_changed: err.append(f'order {s_}가 md에 있는데 사본에서 안 바뀜')
for s_ in orders_changed:
    if (s_, 'listed') not in md_o: err.append(f'order {s_}가 사본에서 바뀌었는데 md에 없음')
for (s_, w) in [k for k in md_o if k[1] in ('why', 'ko')]:
    if (s_, w) not in diff_o: err.append(f'order {s_} {w}가 md에 있는데 안 바뀜')

# ---------- 4. 요약 ----------
cnt = {}
for (k, f) in diff_s: cnt[f] = cnt.get(f, 0) + 1
ol = sum(1 for k in diff_o if k[1] not in ('why', 'ko')); ow = sum(1 for k in diff_o if k[1] in ('why', 'ko'))
print(f'diff: 문장 필드 {len(diff_s)} {cnt} · order {len(orders_changed)}장(줄 속성 {ol}, why·ko {ow})')
print(f'md: 문장 필드 {len(md_s)} · 머리 줄 {len(md_hdr)} · order {sum(1 for k in md_o if k[1]=="listed")}장 줄 {sum(1 for k in md_o if isinstance(k[1], int))}')
print('불일치', len(err))
for e in err: print('  ', e)
sys.exit(1 if err else 0)
