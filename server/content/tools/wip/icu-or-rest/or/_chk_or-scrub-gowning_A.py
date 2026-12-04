import glob, os, re, sys, yaml, collections
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'build_or-scrub-gowning_A.py')).read().split('def main')[0]
exec(src)
base = yaml.safe_load(open(BASE))
ko = {w['id']: w['ko'] for w in base['words']}
en = {w['id']: w['en'] for w in base['words']}
for k, (f, _) in WORD_FIX.items():
    ko[k] = f.get('ko', ko[k]); en[k] = f.get('en', en[k])
wd = {}
for fn in sorted(glob.glob(os.path.join(HERE, 'add_or-scrub-gowning_A_words_*.yaml'))):
    wd.update(yaml.safe_load(open(fn, encoding='utf-8')))
need = [w['id'] for w in base['words'] if w['id'] not in REMOVED]
print('have', len(wd), 'need', len(need), 'missing', [n for n in need if n not in wd][:8], 'extra', [k for k in wd if k not in need])
TAGS = collections.Counter()
def L(s): return len(re.sub(r'\s', '', s))
def tell(a, o):
    x, y = L(a), L(o)
    return max(x, y) > 1.25 * min(x, y) and abs(x - y) > 3
def rebuild(e, pool):
    target = e.replace(' ', '')
    pool = list(pool)
    seen = set()
    def dfs(pos, used):
        if pos == len(target): return True
        for i, p in enumerate(pool):
            if i in used: continue
            if target.startswith(p.lower(), pos) and p:
                if dfs(pos + len(p), used | {i}): return True
        return False
    return dfs(0, frozenset())
OFF = set("ass arse anal anus butt cum cunt cock dick fag fuck homo jizz naff nig piss porn rape shit slut sux tit tits twat wank whore bra bonzo dork dwarf flog grope hearse hell lust oriental slay sow stab strangle tomb tramp underwear witch nasty".split())
for wid in need:
    d = wd.get(wid)
    if not d: continue
    E, K = en[wid], ko[wid]
    TAGS[d['t']] += 1
    bad=[x for x in sum(d['ch'],[])+d['d']+d['e']+d['k'] if not isinstance(x,str)]
    if bad: print(wid,'BOOL',bad); continue
    j = ' '.join(''.join(w) for w in d['ch'])
    if j != E: print(wid, 'CHIPS', j, '!=', E)
    if sum(len(w) for w in d['ch']) > 6 or any(len(w) > 4 for w in d['ch']): print(wid, 'too many frags')
    for o in d['e']:
        if o.lower() == E.lower(): print(wid, 'e is answer', o)
        if tell(E, o): print(wid, 'W16 en', E, o)
        if o.lower() in OFF: print(wid, 'OFF', o)
    if len(d['e']) != 2 or len(d['k']) != 2 or len(set(d['e'])) != 2 or len(set(d['k'])) != 2: print(wid, 'count')
    for o in d['k']:
        if tell(K, o): print(wid, 'W16 ko', K, o)
        if o == K: print(wid, 'ko is answer')
    real = {f.lower() for w in d['ch'] for f in w}
    for x in d['d']:
        if x.lower() in real: print(wid, 'decoy real frag', x)
        if x.lower() in OFF: print(wid, 'OFF decoy', x)
    pool = [f for w in d['ch'] for f in w] + d['d']
    # decoy 하나 이상을 써서 정답을 다시 만들 수 있나
    for x in d['d']:
        p2 = [f for w in d['ch'] for f in w] + [x]
        t = E.replace(' ', '').lower()
        # decoy를 반드시 쓰는 조합만
        def dfs(pos, used, usedx):
            if pos == len(t): return usedx
            for i, p in enumerate(p2):
                if i in used: continue
                if t.startswith(p.lower(), pos):
                    if dfs(pos + len(p), used | {i}, usedx or p2[i] == x and i == len(p2) - 1): return True
            return False
        if len(p2) > 1 and dfs(0, frozenset(), False) and len(d['ch']) and sum(len(w) for w in d['ch']) > 1:
            print(wid, 'REBUILD with decoy', x)
    if re.search(r'[A-Za-z]', d['c']): print(wid, 'Latin in cue')
    if len(d['t']) > 10: print(wid, 'tag long')
    for lst in (d['e'], d['k'], d['d']):
        for x in lst:
            if str(x).lower() in ('on', 'off', 'no', 'yes', 'y', 'n', 'true', 'false', 'null') and not isinstance(x, str): print(wid, 'bool!')
print(TAGS)
