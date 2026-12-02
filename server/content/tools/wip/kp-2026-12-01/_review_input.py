"""독립 리뷰 입력 — 검토 B를 거치지 않은 값만 뽑는다(2026-12-02, OR 묶음 9).

    python3 _review_input.py <주제>   → REVIEW-input-<주제>.md

기준: wip/icu-or-rest/or/_reviewB_<주제>_after.yaml(검토 B가 통과시킨 값) ↔ or/<주제>.yaml(keyPhrase 교체 뒤 최종).
문장 en·ko·chunks·v46 필드, 상황 order가 다르면 지금 값을 전부 적는다(옛 값도 함께).
"""
import io, os, sys, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
t = sys.argv[1]
B = yaml.safe_load(io.open(os.path.join(HERE, '..', 'icu-or-rest', 'or', f'_reviewB_{t}_after.yaml'), encoding='utf-8'))
N = yaml.safe_load(io.open(os.path.join(HERE, 'or', f'{t}.yaml'), encoding='utf-8'))
SEEDS = [s for s in yaml.safe_load(io.open(os.path.join(HERE, '..', '..', '..', 'nurse', 'topics', 'or.yaml'), encoding='utf-8'))
         if s['theme'] == t]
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


out = [f'# {t} — 검토 B를 거치지 않은 값 (독립 리뷰 입력)', '',
       '각 항목: 상황 번호.문장 번호, 바뀐 필드, 지금 값 전부, 검토 B가 본 옛 값.',
       'decoy 줄 아래에는 decoy를 청크 자리마다 넣어 읽은 문장을 붙였다.', '']
n_sent = n_order = 0
for si, (bs, ns) in enumerate(zip(B['situations'], N['situations'])):
    seed = SEEDS[si]
    head = [f"## {si}. {ns['title']}",
            f"- persona: {seed['persona'].get('name')} ({seed['persona'].get('sub')}) · role: {seed['role']}",
            f"- tagline: {seed['tagline']}", f"- brief: {seed['brief']}", f"- goals: {seed['goals']}",
            f"- keyPhrases: {seed['keyPhrases']}", '']
    body = []
    for i, (bx, nx) in enumerate(zip(bs['sentences'], ns['sentences'])):
        diff = [k for k in F if bx.get(k) != nx.get(k)]
        if not diff:
            continue
        n_sent += 1
        kp = ' (keyPhrase)' if nx['en'] in seed['keyPhrases'] else ''
        body.append(f'### {si}.{i}{kp} — 바뀐 필드: {", ".join(diff)}')
        body.append('지금:\n  ' + fmt(nx))
        for k in range(len(nx['chunks']) - 1):
            body.append('    decoy@' + str(k) + ': ' + join(nx['chunks'][:k] + [nx['decoy']] + nx['chunks'][k + 1:]))
        body.append('검토 B가 본 옛 값:\n  ' + fmt(bx))
        body.append('')
    if bs.get('order') != ns.get('order'):
        n_order += 1
        o = ns['order']
        body.append(f'### order {si} — 바뀜')
        body.append(f"지금: ko {o.get('ko')} · why {o.get('why')}")
        for l in o['lines']:
            body.append(f"  - {l['en']} | {l.get('ko')} | {l.get('note')}")
        body.append('검토 B가 본 옛 order:')
        for l in bs['order']['lines']:
            body.append(f"  - {l['en']} | {l.get('ko')}")
        body.append('')
    if body:
        out += head + body
out.insert(4, f'바뀐 문장 {n_sent}개, 바뀐 order {n_order}장.\n')
p = os.path.join(HERE, f'REVIEW-input-{t}.md')
io.open(p, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(p, n_sent, n_order)
