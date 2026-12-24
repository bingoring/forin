# -*- coding: utf-8 -*-
"""최종 파일의 keyPhrase en·chunks·ko와 seed가 요청서 값(커밋 31875818의 kpdata·seed 자료)과 다른 곳을 적는다.
    python3 _vs_request.py <주제> [파일]   파일 기본값은 or/<주제>.yaml. 다른 곳은 모두 결과 검토의 「정할 것」에 올린다."""
import io, os, subprocess, sys, yaml
HERE = os.path.dirname(os.path.abspath(__file__)); t = sys.argv[1]
L = lambda p: yaml.safe_load(io.open(os.path.join(HERE, p), encoding='utf-8'))
old = lambda f: yaml.safe_load(subprocess.check_output(['git', 'show', f'31875818:./or/{f}'], cwd=HERE).decode())
N = L(sys.argv[2] if len(sys.argv) > 2 else f'or/{t}.yaml'); n = 0
for k in old(f'kpdata-{t}.yaml'):
    i, j = map(int, k['sentence'].split('.')); x = N['situations'][i]['sentences'][j]
    for f in ('en', 'chunks', 'ko'):
        if f in k and k[f] != x[f]:
            n += 1; print(f"{k['sentence']} {f}: {k[f]} → {x[f]}")
a, b = old(f'seed-{t}.yaml'), L(f'or/seed-{t}.yaml')
for e in b:
    if e not in a:
        n += 1; print('seed', e['situation'], e['field'], '→', e['new'])
assert len(a) == len(b), (len(a), len(b))
print(t, '요청서와 다른 곳', n)
