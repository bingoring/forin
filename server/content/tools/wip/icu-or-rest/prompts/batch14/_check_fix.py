"""메인 세션 점검(2026-12-22) — Sonnet 수정 결과를 pre-fix·검토 B 사본과 직접 비교한다.
    python3 _check_fix.py <주제> [--all]
1) keyPhrase en·chunks 변경 0  2) 빈칸에 검토 B가 뺀 낱말이 되돌아온 칸  3) 검토 B 사본과 다른 v46 필드·order·nuance·words
4) 목록 필드의 불리언·'True'  5) why의 저작 메모"""
import io, os, sys, json, yaml
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'or'); t = sys.argv[1]
L = lambda p: yaml.safe_load(io.open(os.path.join(H, p), encoding='utf-8'))
P, B, N = L(f'{t}.pre-fix.yaml'), L(f'_reviewB_{t}_after.yaml'), L(f'{t}.yaml')
KPS = [set(s['keyPhrases']) for s in json.load(io.open(os.path.join(H, f'in-{t}.json'), encoding='utf-8'))['situations']]
opt = lambda x: [str(o['en']) for o in x['blank']['options']]
bad = kp = 0
for i, (p, b, n) in enumerate(zip(P['situations'], B['situations'], N['situations'])):
    for j, (x, y, z) in enumerate(zip(p['sentences'], b['sentences'], n['sentences'])):
        if x['en'] in KPS[i]:
            kp += 1
            if x['en'] != z['en'] or x['chunks'] != z['chunks']:
                bad += 1; print('!! KP 변경', i, j, x['en'], '→', z['en'], z['chunks'])
        gone = {o.lower() for o in opt(x)} - {o.lower() for o in opt(y)}
        back = [o for o in opt(z) if o.lower() in gone and o != z['blank']['answer']]
        if back and x['en'] == z['en']: print('!! B가 뺀 낱말 복귀', f'{i}.{j}', back, z['en'])
        if opt(y).index(y['blank']['answer']) != opt(z).index(z['blank']['answer']): print('!! 정답 칸 이동', f'{i}.{j}')
        d = [k for k in ('en', 'ko', 'chunks', 'words', 'goal', 'tag', 'icon', 'why', 'decoy', 'distractorsKo', 'blank') if y.get(k) != z.get(k)]
        if d:
            print(f"\n{i}.{j}{' KP' if x['en'] in KPS[i] else ''} {d}\n  en {z['en']}\n  ko {z['ko']}")
            if 'chunks' in d or 'decoy' in d: print('  chunks', ' / '.join(z['chunks']), '| decoy', y['decoy'], '→', z['decoy'])
            if 'distractorsKo' in d or 'ko' in d: print('  오답', y['distractorsKo'], '→', z['distractorsKo'])
            if 'blank' in d: print('  빈칸', z['blank']['answer'], opt(y), '→', opt(z))
            if 'why' in d: print('  why', z['why'])
            if 'tag' in d or 'icon' in d: print('  tag·icon', z['tag'], z['icon'])
    if b['order'] != n['order']:
        print(f'\norder {i} why {n["order"]["why"]}')
        for k, (l, m) in enumerate(zip(b['order']['lines'], n['order']['lines'])):
            print('  ' + ('*' if l != m else ' '), k + 1, m['en'], '|', m['ko'], '|', m.get('note'))
print('\nKP', kp, '변경', bad)
def walk(o, path=''):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, f'{path}.{k}')
    elif isinstance(o, list):
        for k, v in enumerate(o): yield from walk(v, f'{path}[{k}]')
    else: yield path, o
for path, v in walk(N):
    if (isinstance(v, bool) and not path.endswith('.ok')) or v is None or str(v) in ('True', 'False', 'None') and not path.endswith('.ok'): print('!! 불리언·빈 값', path, v)
    if isinstance(v, str) and 'notes에' in v: print('!! 저작 메모', path, v)
