import yaml,itertools
d=yaml.safe_load(open('or-preop-anxiety.yaml'))
try: DICT=set(w.strip().lower() for w in open('/usr/share/dict/words'))
except Exception: DICT=set()
print('dict size',len(DICT))
for w in d['words']:
    corr=[c for word in w['chips'] for c in word]
    if len(corr)<2: continue
    dec=w['decoyChips']; pool=corr+dec
    hits=set()
    for n in range(1,min(5,len(pool))+1):
        for perm in itertools.permutations(range(len(pool)),n):
            parts=[pool[i] for i in perm]
            if not any(i>=len(corr) for i in perm): continue
            s=''.join(parts).lower()
            if s==w['en'].lower().replace(' ','') or (len(s)>=3 and s in DICT):
                hits.add(s+('  <==ANSWER-LIKE' if s.replace('ae','e')==w['en'].lower().replace(' ','') or s==w['en'].lower() else ''))
    if hits: print(w['id'], corr, dec, sorted(hits))
