# 고치기 전(pre-fix)·B 사본·결과를 필드 단위로 비교해 _fixcheck_or-position-injury.txt 로 낸다
import yaml, os
D = os.path.dirname(os.path.abspath(__file__)); T = 'or-position-injury'
L = lambda n: yaml.safe_load(open(os.path.join(D, n), encoding='utf-8'))
pre, aft, res = L(f'{T}.pre-fix.yaml'), L(f'_reviewB_{T}_after.yaml'), L(f'{T}.yaml')
chp, chr_ = L(f'changes-{T}.pre-fix.yaml'), L(f'changes-{T}.yaml')
out = []
def p(s): out.append(s)

def diffdict(a, b, path):
    r = []
    for k in list(a) + [k for k in b if k not in a]:
        if a.get(k) != b.get(k): r.append((f'{path}.{k}', a.get(k), b.get(k)))
    return r

def tag_sent(k, old, new, bnew):
    if k in ('distractorsKo', 'blank', 'decoy', 'why') and new == bnew: return 'B'
    return 'A'

p('=== 1. pre-fix → 결과 : 바뀐 것 전부 (B = 검토 B 값 그대로, A = 검토 A 항목 또는 A 때문에 B 값에서 벗어난 것) ===')
# words
pw = {w['id']: w for w in pre['words']}; rw = {w['id']: w for w in res['words']}
p(f'-- 단어: 은행 {len(pw)} → {len(rw)}; 지운 단어 {sorted(set(pw) - set(rw))}')
nw = {k: 0 for k in ('distractorsEn', 'distractorsKo', 'cue', 'ko', 'exKo', 'example')}
for wid in pw:
    if wid not in rw: continue
    for k, a, b in diffdict(pw[wid], rw[wid], wid):
        f = k.split('.')[-1]; nw[f] = nw.get(f, 0) + 1
        if f != 'distractorsEn': p(f'  [word {k}] {a!r} -> {b!r}')
p(f'  distractorsEn 바뀐 단어 {nw["distractorsEn"]}개 (W1~W4·W10) — ' + ', '.join(f'{wid.replace("w-","")}:{"/".join(pw[wid]["distractorsEn"])}→{"/".join(rw[wid]["distractorsEn"])}' for wid in pw if wid in rw and pw[wid]['distractorsEn'] != rw[wid]['distractorsEn']))
p(f'  필드별 단어 수: {nw}')
# situations
nB = nA = 0
for si, (sa, sr, sb) in enumerate(zip(pre['situations'], res['situations'], aft['situations'])):
    for i, (x, y, z) in enumerate(zip(sa['sentences'], sr['sentences'], sb['sentences'])):
        for k, a, b in diffdict(x, y, f'{si}.{i}'):
            f = k.split('.')[-1]; t = tag_sent(f, a, b, z.get(f))
            nB += t == 'B'; nA += t == 'A'
            p(f'  [{t}] sentence {si}.{i} {f}: {a!r} -> {b!r}')
    for k, a, b in diffdict({q: v for q, v in sa.items() if q not in ('sentences', 'nuance', 'order')}, {q: v for q, v in sr.items() if q not in ('sentences', 'nuance', 'order')}, f'sit{si}'):
        p(f'  [A] {k}: {a!r} -> {b!r}')
    if sa['order'] != sr['order']:
        for k, a, b in diffdict({q: v for q, v in sa['order'].items() if q != 'lines'}, {q: v for q, v in sr['order'].items() if q != 'lines'}, f'order{si}'):
            p(f'  [{"B" if b == sb["order"].get(k.split(".")[-1]) else "A"}] {k}: {a!r} -> {b!r}')
        for li, (a, b, c) in enumerate(zip(sa['order']['lines'], sr['order']['lines'], sb['order']['lines'])):
            for k, aa, bb in diffdict(a, b, f'order{si}.line{li+1}'):
                p(f'  [{"B" if bb == c.get(k.split(".")[-1]) else "A"}] {k}: {aa!r} -> {bb!r}')
    if sa.get('nuance') != sr.get('nuance'):
        for ni, (a, b) in enumerate(zip(sa['nuance'], sr['nuance'])):
            if a != b:
                for k, aa, bb in diffdict(a, b, f'nuance{si}.{ni}({a["kind"]})'): p(f'  [A] {k}: {aa!r} -> {bb!r}')
p(f'-- 문장 v46 필드 바뀐 칸: B값 그대로 {nB}, A 때문에 다른 값 {nA}')

p('')
p('=== 2. B 사본 → 결과 : B와 다르게 들어간 값 (필드 단위) ===')
if pre['words'] and aft['words'] != pre['words']: p('  (B 사본의 단어 은행은 pre-fix와 같음)')
for si, (sr, sb) in enumerate(zip(res['situations'], aft['situations'])):
    for i, (y, z) in enumerate(zip(sr['sentences'], sb['sentences'])):
        for k, a, b in diffdict(z, y, f'{si}.{i}'): p(f'  sentence {k}: B {a!r} -> 결과 {b!r}')
    if sr['order'] != sb['order']:
        for k, a, b in diffdict({q: v for q, v in sb['order'].items() if q != 'lines'}, {q: v for q, v in sr['order'].items() if q != 'lines'}, f'order{si}'): p(f'  {k}: B {a!r} -> 결과 {b!r}')
        for li, (a, b) in enumerate(zip(sb['order']['lines'], sr['order']['lines'])):
            for k, aa, bb in diffdict(a, b, f'order{si}.line{li+1}'): p(f'  {k}: B {aa!r} -> 결과 {bb!r}')

p('')
p('=== 3. 변경 목록 ===')
p(f'  {len(chp["changes"])}건 → {len(chr_["changes"])}건')
key = lambda c: (c['kind'], c.get('id'), c.get('situation'), c.get('index'))
pk = {key(c): c for c in chp['changes']}
for c in chr_['changes']:
    o = pk.get(key(c))
    if o is None: p(f'  + {c["kind"]} {c.get("id") or c.get("situation")+"#"+str(c.get("index"))} fields={c.get("fields")} — {c["why"]}')
    elif o != c: p(f'  ~ {c["kind"]} {c.get("id") or c.get("situation")+"#"+str(c.get("index"))} fields {o.get("fields")} -> {c.get("fields")}')
open(os.path.join(D, f'_fixcheck_{T}.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('ok', len(out))
