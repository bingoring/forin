import collections, glob, os, re, sys, yaml
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(f'{H}/../../..'))
import verify_lesson_content as v
T = 'or-pacu-emergence'
d = yaml.safe_load(open(f'{H}/{T}.B.yaml', encoding='utf-8'))
forms = {}
for p in sorted(glob.glob(f'{H}/add_{T}_B_v46_*.yaml')):
    for s in yaml.safe_load(open(p, encoding='utf-8')):
        forms[s['title']] = [(r[5], r[7]) for r in s['s']]
ln = lambda t: len(re.sub(r'\s', '', t))
def fam(t):
    t = t.rstrip('.!')
    if t.endswith('?'): return '의문'
    if t.endswith('시다') or re.search(r'[갑옵춥둡립읍]시다$', t): return '청유'
    if re.search(r'세요$', t) and not t.endswith('계세요'): return '명령'
    return '해요'
long_, ko_only, both, endm, pos, decoys, blanks = [], collections.Counter(), [], [], collections.Counter(), collections.Counter(), collections.Counter()
mk = {'~면':r'[^하]면(?!서)|하면(?!서)', '~면서':r'면서', '~ㄹ 때':r'[을를할울일릴길줄볼을]\s?때', '~고 나서':r'고 나서', '~ㄴ 뒤':r'[한은운] (뒤|후)', '~기 전에':r'기 전', '~ㄹ수록':r'수록', '~해도':r'[해써워아어]도(?![록기])', '~는데':r'는데', '안 ~':r'(^| )안 ', '거의':r'거의', '아직':r'아직', '~부터':r'부터', '목적(~게·도록·러·려고)':r'[가-힣](게|도록|러|려고) ', '~며':r'며', 'ㄹ+명사':r'(쓸|잴|댈|줄|부를|짤|알릴|전할|올|놓을|넣을|살필|걸|볼|늘릴|요청할|확인할) ', '~려고':r'려고', '~동안':r'동안'}
ca, cd = collections.Counter(), collections.Counter()
dump = []
for i, s in enumerate(d['situations']):
    for j, x in enumerate(s['sentences']):
        ko, ds = x['ko'], x['distractorsKo']
        if min(ln(o) for o in ds) > ln(ko): long_.append((i, j, ko, ds))
        for o in ds:
            if fam(o) != fam(ko): endm.append((i, j, fam(ko), o))
            for st in v._ko_stems(o) - v._ko_stems(ko): ko_only[st] += 1
        for k_, r in mk.items():
            ca[k_] += len(re.findall(r, ko)); cd[k_] += sum(len(re.findall(r, o)) for o in ds)
        if forms[s['title']][j] == ('F', 'F'): both.append(f'{i}.{j}')
        opts = [o['en'] for o in x['blank']['options']]
        pos[opts.index(x['blank']['answer'])] += 1
        for o in opts:
            if o != x['blank']['answer']: blanks[o] += 1
        decoys[x['decoy']] += 1
        dump.append(f"{i}.{j} {ko} | {ds[0]} | {ds[1]}")
print('long', len(long_)); [print('  ', r) for r in long_]
print('ending mismatch', len(endm)); [print('  ', r) for r in endm]
print('both-fact', len(both), both)
print('pos', dict(sorted(pos.items())))
print('ko-only top', ko_only.most_common(25))
print('markers ans/distr', {k_: (ca[k_], cd[k_]) for k_ in mk})
print('decoy>1', [(a, c) for a, c in decoys.items() if c > 1])
print('blank>2', [(a, c) for a, c in blanks.items() if c > 2])
for i, s in enumerate(d['situations']):
    for l in s['order']['lines']:
        if len(l['en'].split()) > 15: print('long line', i, l['en'])
if '--dump' in sys.argv: print('\n'.join(dump))
