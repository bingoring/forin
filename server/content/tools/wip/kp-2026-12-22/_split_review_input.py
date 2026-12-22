"""REVIEW-input-<주제>.md를 상황 0~10·11~20 나눔본 둘로 가른다(묶음 12 나눔본 꼴).
    python3 _split_review_input.py <주제>  → REVIEW-input-<주제>-1.md, -2.md
"""
import io, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); t = sys.argv[1]
src = io.open(os.path.join(HERE, f'REVIEW-input-{t}.md'), encoding='utf-8').read()
parts = re.split(r'(?m)^(?=## \d+\. )', src)
head, secs = parts[0], parts[1:]
num = lambda s: int(re.match(r'## (\d+)\. ', s).group(1))
assert [num(s) for s in secs] == sorted(num(s) for s in secs)
for n, lo, hi in [(1, 0, 10), (2, 11, 20)]:
    body = ''.join(s for s in secs if lo <= num(s) <= hi)
    out = head.rstrip('\n') + f'\n\n(이 파일은 상황 {lo}~{hi}만 담은 나눔본이다.)\n\n' + body
    io.open(os.path.join(HERE, f'REVIEW-input-{t}-{n}.md'), 'w', encoding='utf-8').write(out)
    print(f'REVIEW-input-{t}-{n}.md', sorted({num(s) for s in secs if lo <= num(s) <= hi}))
