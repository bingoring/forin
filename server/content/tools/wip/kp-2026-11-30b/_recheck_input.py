"""독립 리뷰 재확인 입력 — 리뷰어가 본 커밋의 값과 지금 값을 값만 나란히 적는다(2026-11-30, OR 묶음 8).

    python3 _recheck_input.py <주제> <리뷰어가 본 커밋>   → REVIEW-recheck-input-<주제>.md
"""
import io, os, subprocess, sys, yaml

HERE = os.path.dirname(os.path.abspath(__file__))
t, rev = sys.argv[1], sys.argv[2]
rel = f'server/content/tools/wip/kp-2026-11-30b/or/{t}.yaml'
top = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True, cwd=HERE).stdout.strip()
A = yaml.safe_load(subprocess.run(['git', 'show', f'{rev}:{rel}'], capture_output=True, text=True, cwd=top).stdout)
B = yaml.safe_load(io.open(os.path.join(HERE, 'or', f'{t}.yaml'), encoding='utf-8'))
F = ('en', 'ko', 'chunks', 'goal', 'tag', 'icon', 'why', 'decoy', 'distractorsKo', 'blank')


def join(ch):
    out = ''
    for c in ch:
        out = out + (c if (not out or c[:1] in ',.?!;') else ' ' + c)
    return out


def val(x, k):
    v = x.get(k)
    if k == 'blank' and v:
        return f"{v['answer']} ← {[o['en'] for o in v['options']]}"
    if k == 'chunks':
        return ' / '.join(v)
    return v


out = [f'# {t} — 리뷰 뒤에 바뀐 값 (재확인 입력)', '', f'기준: 리뷰어가 본 커밋 {rev} → 지금. 바뀐 필드만, 값만 적는다.', '']
for si, (sa, sb) in enumerate(zip(A['situations'], B['situations'])):
    body = []
    for i, (xa, xb) in enumerate(zip(sa['sentences'], sb['sentences'])):
        diff = [k for k in F if xa.get(k) != xb.get(k)]
        if not diff:
            continue
        body.append(f'### {si}.{i} {xb["en"]}')
        body.append(f'- ko(지금): {xb["ko"]} · chunks: {" / ".join(xb["chunks"])}')
        for k in diff:
            body.append(f'- {k}: {val(xa, k)}  →  {val(xb, k)}')
        if 'decoy' in diff:
            for k in range(len(xb['chunks']) - 1):
                body.append(f'  - decoy@{k}: ' + join(xb['chunks'][:k] + [xb['decoy']] + xb['chunks'][k + 1:]))
        body.append('')
    if sa.get('order') != sb.get('order'):
        body.append(f'### order {si}')
        body.append('- 전:')
        body += [f"  {k + 1}. {l['en']} | {l.get('ko')}" for k, l in enumerate(sa['order']['lines'])]
        body.append('- 지금:')
        body += [f"  {k + 1}. {l['en']} | {l.get('ko')}" for k, l in enumerate(sb['order']['lines'])]
        body.append(f"- why(지금): {sb['order'].get('why')}")
        body.append('')
    for n_a, n_b in zip(sa.get('nuance', []), sb.get('nuance', [])):
        if n_a != n_b:
            body.append(f"### nuance {si} {n_b['kind']} — 바뀜(지금 값)")
            body.append('  ' + yaml.safe_dump(n_b, allow_unicode=True, sort_keys=False, width=10000).replace('\n', '\n  '))
    if body:
        out += [f"## {si}. {sb['title']}", ''] + body
for wa, wb in zip(A['words'], B['words']):
    if wa != wb:
        out.append(f"- 단어 {wb['id']}: exKo {wa.get('exKo')} → {wb.get('exKo')}")
p = os.path.join(HERE, f'REVIEW-recheck-input-{t}.md')
io.open(p, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(p)
