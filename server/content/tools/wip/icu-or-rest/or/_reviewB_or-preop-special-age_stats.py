# 세기 — 사실문 둘·표지 몰림·길이·빈칸 위치·빈칸 오답 되풀이·decoy 모양·3인칭·관사
# 사용: python3 _reviewB_or-preop-special-age_stats.py <yaml> before|after
import yaml, sys, re, collections, importlib.util, os
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('sh', os.path.join(HERE, '_reviewB_or-preop-special-age_shapes.py'))
SH = importlib.util.module_from_spec(spec); spec.loader.exec_module(SH)
d = yaml.safe_load(open(sys.argv[1])); TAG = SH.BEFORE if sys.argv[2] == 'before' else SH.AFTER
def ln(s): return len(re.sub(r'\s', '', s))
MARK = {'~려고/~려면': r'려고|려면', '~기 전에(전에)': r'(?<![가-힣])전에', '~는 동안/동안': r'동안', '~도록': r'도록',
        '~면(조건)': r'[가-힣]면 |[가-힣]면서', '~고 나서/뒤·후': r'고 나서|(?<![가-힣])뒤|(?<![가-힣])후(?:에|\s)', '~게(목적)': r'수 있게|시게 '}
mk_d = collections.Counter(); mk_k = collections.Counter(); hits = collections.defaultdict(list); both = []
longer = []; bpos = collections.Counter(); bw = collections.Counter(); dw = collections.Counter(); dshape = collections.Counter()
for si, s in enumerate(d['situations']):
    for j, x in enumerate(s['sentences']):
        k = f'{si}.{j}'; ko = x['ko']; ds = x['distractorsKo']
        for m, r in MARK.items():
            if re.search(r, ko): mk_k[m] += 1
            dd = [bool(re.search(r, t)) and not re.search(r, ko) for t in ds]
            for t, h in zip(ds, dd):
                if h: mk_d[m] += 1; hits[m].append(k)
            if all(dd): both.append(f'{k}({m})')
        if min(ln(t) for t in ds) > ln(ko): longer.append(k)
        b = x['blank']; opts = [o['en'] for o in b['options']]
        bpos[opts.index(b['answer']) + 1] += 1
        for o in opts:
            if o != b['answer']: bw[o.lower()] += 1
        dc = x['decoy']; w = dc.split()
        if re.match(r'(in|on|at|from|to|for|by|before|after|with|than|of|until|since)\b', dc, re.I): dshape['전치사구'] += 1
        elif re.match(r'(and|or)\b', dc, re.I): dshape['and/or 구'] += 1
        elif len(w) == 1: dshape['한 낱말'] += 1
        else: dshape['명사구·동사구·절'] += 1
        for t in set(re.findall(r"[a-z']+", dc.lower())) - set("the a an and to of in on at for his her he him your my i i'll is it".split()): dw[t] += 1
print('표지(오답에만 있는 칸 / 정답 ko 문장)')
for m in MARK: print(f'   {m}: {mk_d[m]} / {mk_k[m]}   ' + ' '.join(hits[m]))
print('오답 둘 다 같은 표지 틀:', len(both), ' '.join(both))
ff = [k for k, v in TAG.items() if v == 'FF']
print('오답 둘 다 사실문:', len(ff), ' '.join(ff))
print('칸 모양(S/P/N/F):', dict(collections.Counter(ch for v in TAG.values() for ch in v)))
print('오답 둘 다 정답보다 긴 문장:', len(longer), ' '.join(longer))
print('빈칸 정답 위치(1~4):', [bpos[i] for i in range(1, 5)])
print('빈칸 오답 3회 이상:', {w: c for w, c in bw.items() if c >= 3})
print('decoy 모양:', dict(dshape), ' 낱말 3회 이상:', {w: c for w, c in dw.items() if c >= 3})
# 3인칭 — 대화 상대가 마취과 의사인 S16·17·18·20에서 anesthesia/마취과
for si in (16, 17, 18, 20):
    s = d['situations'][si]
    for j, x in enumerate(s['sentences']):
        for t in [x['en']] + x['distractorsKo']:
            if re.search(r'anesthesia|마취과', t): print(f'   3인칭? {si}.{j}: {t}')
    for i, l in enumerate(s['order']['lines']):
        if re.search(r'anesthesia|마취과', l['en'] + (l.get('ko') or '')): print(f'   3인칭? S{si} order {i+1}: {l["en"]}')
# 관사 — a/an 뒤 빈칸 선택지
VOW = re.compile(r'^(?:[aeiou]|hour|honest|x-|mri|ekg|eeg|f\b|l\b|m\b|n\b|s\b|x\b)', re.I)
for si, s in enumerate(d['situations']):
    for j, x in enumerate(s['sentences']):
        b = x['blank']; m = re.search(r'\b(a|an)\s+(?:\w+\s+)?' + re.escape(b['answer']) + r'\b', x['en'])
        if not m: continue
        pre = x['en'][m.start():m.end()].split()
        if len(pre) != 2: continue
        for o in b['options']:
            e = o['en']; vow = bool(VOW.match(e)) or e.upper() in ('EKG', 'EEG', 'MRI', 'X-RAY')
            if (pre[0].lower() == 'an') != vow: print(f'   관사? {si}.{j}: {pre[0]} {e}')

def _end(t):
    t = t.strip()
    if t.endswith('?'): return 'Q'
    if re.search(r'(세요|주세요|하죠|죠)\.?$', t): return 'R'
    return 'S'
cue = []
for si, s_ in enumerate(d['situations']):
    for j, x in enumerate(s_['sentences']):
        e = _end(x['ko'])
        if e != 'S' and e not in [_end(t) for t in x['distractorsKo']]: cue.append(f'{si}.{j}({e})')
print('정답만 질문·청유·지시 모양(오답 둘 다 평서문):', len(cue), ' '.join(cue))
