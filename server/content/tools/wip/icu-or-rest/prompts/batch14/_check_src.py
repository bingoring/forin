"""수정 뒤 단어·뉘앙스·order에 새로 생긴 문자열이 검토 A 문서나 B 사본에 있는 값인지 본다. 없는 것만 찍는다."""
import io, os, sys, yaml
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'or'); t = sys.argv[1]
R = lambda p: io.open(os.path.join(H, p), encoding='utf-8').read()
L = lambda p: yaml.safe_load(R(p))
A = R(f'fix-{t}-A.md') + R(f'../prompts/batch14/fix-{t}.md')
def walk(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, f'{p}.{k}')
    elif isinstance(o, list):
        for k, v in enumerate(o): yield from walk(v, f'{p}[{k}]')
    else: yield p, o
P, B, N = L(f'{t}.pre-fix.yaml'), L(f'_reviewB_{t}_after.yaml'), L(f'{t}.yaml')
def part(d): return [({w['id']: w for w in d['words']}, 'words')] + [({'nuance': s['nuance'], 'order': s['order']}, str(i)) for i, s in enumerate(d['situations'])]
norm = lambda s: str(s).strip(' .?!`')
for (p, k), (b, _), (n, _) in zip(part(P), part(B), part(N)):
    old = {norm(v) for _, v in walk(p)} | {norm(v) for _, v in walk(b)}
    sents = {norm(v) for x in N['situations'] for s in x['sentences'] for v in (s['en'], s['ko'])}
    for path, v in walk(n):
        if isinstance(v, str) and norm(v) not in old and norm(v) not in A and norm(v) not in sents: print(k, path, '|', v)
