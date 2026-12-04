# 고치기 전(pre-fix)과 후(or-positioning.yaml)를 필드 단위로 비교해 바뀐 것 전부를 _fixcheck_or-positioning.txt 에 쓴다. 읽기 전용.
import yaml, sys, io
def load(p): return yaml.safe_load(open(p, encoding='utf-8'))
a = load('or-positioning.pre-fix.yaml'); b = load('or-positioning.yaml')
B = load('_reviewB_or-positioning_after.yaml')
out = []
def P(*x): out.append(' '.join(str(i) for i in x))
def ln(s): return len(''.join(s.split()))
# 단어
wa = {w['id']: w for w in a['words']}; wb = {w['id']: w for w in b['words']}
P('=== 단어 (pre-fix → 수정 후) ===')
for i in [w['id'] for w in b['words']]:
    if i not in wa: P(f'[word-add] {i}', {k: v for k, v in wb[i].items()}); continue
    for k in wb[i]:
        if wa[i].get(k) != wb[i][k]: P(f'[{i}] {k}: {wa[i].get(k)!r} → {wb[i][k]!r}')
for i in wa:
    if i not in wb: P(f'[word-remove] {i}')
# 문장
P(); P('=== 문장 (상황.문장) — 검토 B 값(_reviewB after)에서 더 바뀐 것은 [B 위에 A] 표시 ===')
SF = ['en', 'ko', 'chunks', 'words', 'goal', 'tag', 'icon', 'why', 'decoy', 'distractorsKo', 'blank']
nB = nA = 0
for si, (sa, sb, sB) in enumerate(zip(a['situations'], b['situations'], B['situations'])):
    for ti, (x, y, z) in enumerate(zip(sa['sentences'], sb['sentences'], sB['sentences'])):
        for f in SF:
            if x[f] != y[f]:
                tag = 'B 값' if y[f] == z[f] else 'A·새 값'
                P(f'[{si}.{ti}] {f} ({tag}): {x[f]!r} → {y[f]!r}')
# 뉘앙스
P(); P('=== 뉘앙스 ===')
for si, (sa, sb) in enumerate(zip(a['situations'], b['situations'])):
    for na, nb in zip(sa['nuance'], sb['nuance']):
        for k in nb:
            if na.get(k) != nb[k]: P(f'[{si} {nb["kind"]}] {k}: {na.get(k)!r} → {nb[k]!r}')
# order
P(); P('=== order (pre-fix → 수정 후, 검토 B 사본 기준 구분) ===')
for si, (sa, sb, sB) in enumerate(zip(a['situations'], b['situations'], B['situations'])):
    oa, ob, oB = sa['order'], sb['order'], sB['order']
    for k in ob:
        if k == 'lines':
            for li, (la, lb, lB) in enumerate(zip(oa['lines'], ob['lines'], oB['lines'])):
                for kk in lb:
                    if la.get(kk) != lb[kk]:
                        P(f'[order {si} 줄{li+1}] {kk} ({"B 값" if lb[kk]==lB.get(kk) else "A 값(B 위)"}): {la.get(kk)!r} → {lb[kk]!r}')
        elif oa.get(k) != ob[k]:
            P(f'[order {si}] {k} ({"B 값" if ob[k]==oB.get(k) else "A 값(B 위)"}): {oa.get(k)!r} → {ob[k]!r}')
open('_fixcheck_or-positioning.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(out), 'lines')
