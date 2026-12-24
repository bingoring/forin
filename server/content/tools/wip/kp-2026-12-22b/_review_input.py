"""독립 리뷰 입력(2026-12-22, OR 묶음 15 — kp-2026-12-22 사본) — 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부.

    python3 _review_input.py <주제>   → REVIEW-input-<주제>.md

기준: wip/icu-or-rest/or/_reviewB_<주제>_after.yaml(검토 B가 통과시킨 값) ↔ merge/<주제>.yaml(최종).
- seed가 바뀌는 상황(or/seed-<주제>.yaml): 문장·뉘앙스·order를 **전부** 적는다.
- 그 밖의 상황: 문장 en·ko·chunks·v46 필드, 뉘앙스 문항, order 가운데 B 사본과 다른 것만 적는다(옛 값도 함께).
머리에는 새 seed(persona·tagline·brief·goals, 바뀐 값 표시)를 붙인다. 정본 seed는 아직 옛 값이므로 seed 파일을 덧씌운다.
keyPhrases는 정본이 아니라 or/in-<주제>.json(교체 결과)에서 읽는다. 정본 kp를 적용하기 전에 돌려도 새 keyPhrase가 실리게 하려는 것이다.
"""
import copy, io, os, sys, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
t = sys.argv[1]
L = lambda p: yaml.safe_load(io.open(p, encoding='utf-8'))
B = L(os.path.join(HERE, '..', 'icu-or-rest', 'or', f'_reviewB_{t}_after.yaml'))
N = L(os.path.join(HERE, 'merge', f'{t}.yaml'))
SEEDS = [s for s in L(os.path.join(HERE, '..', '..', '..', 'nurse', 'topics', 'or.yaml')) if s['theme'] == t]
import json
INJ = json.load(io.open(os.path.join(HERE, 'or', f'in-{t}.json'), encoding='utf-8'))['situations']
assert len(INJ) == len(SEEDS)
OLD = copy.deepcopy(SEEDS)
for s, j in zip(SEEDS, INJ):
    s['keyPhrases'] = list(j['keyPhrases'])
CHANGED = {}
for fn, mark in [(f'seed-{t}.yaml', '')]:
    p = os.path.join(HERE, 'or', fn)
    if not os.path.exists(p):
        continue
    for e in L(p):
        s = SEEDS[e['situation']]
        f = e['field']
        if f.startswith('persona.'):
            s['persona'][f.split('.', 1)[1]] = e['new']
        else:
            s[f] = e['new']
        CHANGED.setdefault(e['situation'], []).append(f + mark)
for si, (s, o) in enumerate(zip(SEEDS, OLD)):
    if s['keyPhrases'] != o['keyPhrases']:
        CHANGED.setdefault(si, []).append('keyPhrases')
F = ('en', 'ko', 'chunks', 'goal', 'tag', 'icon', 'why', 'decoy', 'distractorsKo', 'blank')


def join(ch):
    out = ''
    for c in ch:
        out = out + (c if (not out or c[:1] in ',.?!;') else ' ' + c)
    return out


def fmt(x):
    b = x.get('blank') or {}
    return (f"en: {x['en']}\n  ko: {x['ko']}\n  chunks: {' / '.join(x['chunks'])}\n  goal: {x.get('goal')} · tag: {x.get('tag')} · icon: {x.get('icon')}\n"
            f"  why: {x.get('why')}\n  distractorsKo: {x.get('distractorsKo')}\n"
            f"  blank: {b.get('answer')} ← {[o['en'] for o in b.get('options', [])]}\n  decoy: {x.get('decoy')}")


def dump(o):
    return '\n'.join('    ' + l for l in yaml.safe_dump(o, allow_unicode=True, sort_keys=False, width=1000).rstrip('\n').split('\n'))


def order_lines(o):
    r = [f"  ko {o.get('ko')} · why {o.get('why')}"]
    r += [f"  - {l['en']} | {l.get('ko')} | {l.get('note')}" for l in o['lines']]
    return r


out = [f'# {t} — 독립 리뷰 입력: 검토 B를 거치지 않은 값과 seed가 바뀐 상황 전부', '',
       '각 상황 머리: 새 seed(바뀐 필드 표시, 옛 값 함께). 「seed 바뀜 — 전부」 상황은 문장·뉘앙스·order를 모두 싣고, B 사본과 다른 필드를 표시했다.',
       '그 밖의 상황은 B 사본과 다른 문장·뉘앙스·order만 싣는다. decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.', '']
n_sent = n_nu = n_order = 0
for si, (bs, ns) in enumerate(zip(B['situations'], N['situations'])):
    seed, old = SEEDS[si], OLD[si]
    full = si in CHANGED
    p, po = seed['persona'], old['persona']
    head = [f"## {si}. {ns['title']}" + (' — seed 바뀜, 전부 실음' if full else ''),
            f"- persona: {p.get('name')} ({p.get('sub')}) · mood {p.get('mood')} · {p.get('personality')} · {p.get('speakingStyle')} · role {seed['role']}",
            f"- tagline: {seed['tagline']}", f"- brief: {seed['brief']}", f"- goals: {seed['goals']}",
            f"- keyPhrases: {seed['keyPhrases']}"]
    if full:
        head.append(f"- 바뀐 seed 필드: {', '.join(CHANGED[si])}")
        head.append(f"  - 옛 persona: {po.get('sub')} · {po.get('mood')} · {po.get('personality')} · {po.get('speakingStyle')}")
        for k in ('tagline', 'brief', 'goals', 'keyPhrases'):
            if old[k] != seed[k]:
                head.append(f"  - 옛 {k}: {old[k]}")
    head.append('')
    body = []
    for i, (bx, nx) in enumerate(zip(bs['sentences'], ns['sentences'])):
        diff = [k for k in F if bx.get(k) != nx.get(k)]
        if not diff and not full:
            continue
        n_sent += 1
        kp = ' (keyPhrase)' if nx['en'] in seed['keyPhrases'] else ''
        body.append(f"### {si}.{i}{kp} — B와 다른 필드: {', '.join(diff) if diff else '없음'}")
        body.append('지금:\n  ' + fmt(nx))
        for k in range(len(nx['chunks']) - 1):
            body.append('    decoy@' + str(k) + ': ' + join(nx['chunks'][:k] + [nx['decoy']] + nx['chunks'][k + 1:]))
        if diff:
            body.append('검토 B가 본 옛 값:\n  ' + fmt(bx))
        body.append('')
    for j, (bn, nn) in enumerate(zip(bs.get('nuance', []), ns.get('nuance', []))):
        if bn == nn and not full:
            continue
        n_nu += 1
        body.append(f"### 뉘앙스 {si}·{j} {nn.get('kind')} — {'B와 같음' if bn == nn else 'B와 다름'}")
        body.append('지금:\n' + dump(nn))
        if bn != nn:
            body.append('검토 B가 본 옛 값:\n' + dump(bn))
        body.append('')
    if bs.get('order') != ns.get('order') or full:
        n_order += 1
        body.append(f"### order {si} — {'B와 같음' if bs.get('order') == ns.get('order') else 'B와 다름'}")
        body.append('지금:')
        body += order_lines(ns['order'])
        if bs.get('order') != ns.get('order'):
            body.append('검토 B가 본 옛 order:')
            body += order_lines(bs['order'])
        body.append('')
    if body or full:
        out += head + body
out.insert(4, f'실은 문장 {n_sent}개, 뉘앙스 {n_nu}문항, order {n_order}장. seed 바뀐 상황: {sorted(CHANGED)}.\n')
p = os.path.join(HERE, f'REVIEW-input-{t}.md')
io.open(p, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(p, '문장', n_sent, '뉘앙스', n_nu, 'order', n_order, 'seed', sorted(CHANGED))
