import yaml, collections, itertools
d=yaml.safe_load(open('or-induction-airway.A.yaml',encoding='utf-8'))
W=d['words']
tags=collections.Counter(w['tag'] for w in W); print(tags)
# reassembly via decoys
def forms(target, pool):
    # can target be made by concatenating pieces from pool (multiset), using at least one decoy
    pieces=list(pool)
    res=[]
    def rec(rem, used, usedDecoy):
        if not rem:
            if usedDecoy: res.append(1)
            return
        for i,(p,isd) in enumerate(pieces):
            if i in used: continue
            if rem.startswith(p):
                rec(rem[len(p):], used|{i}, usedDecoy or isd)
    rec(target,frozenset(),False)
    return bool(res)
for w in W:
    tgt=''.join(''.join(x) for x in w['chips'])
    pool=[(p,False) for x in w['chips'] for p in x]+[(p,True) for p in w['decoyChips']]
    if forms(tgt.replace(' ',''),pool): print('REASSEMBLE',w['id'])
    en=w['en'].lower()
    if en in w['cue'].lower(): print('CUE has en',w['id'])
    for k in ('distractorsEn','distractorsKo'):
        a=w['en'] if k=='distractorsEn' else w['ko']
        la=len(a.replace(' ',''))
        for o in w[k]:
            lo=len(o.replace(' ',''))
            if not (max(la,lo)/min(la,lo)<=1.25 or abs(la-lo)<=3): print('LEN',w['id'],k,o)
    if w['distractorsEn'][0]==w['distractorsEn'][1]: print('dup',w['id'])
c=collections.Counter(w['ko'] for w in W)
print('ko dups',[k for k,v in c.items() if v>1])
# distractors that equal another bank word's en/ko
ens={w['en'].lower() for w in W}; kos={w['ko'] for w in W}
for w in W:
    for o in w['distractorsEn']:
        if o.lower() in ens: print('de in bank',w['id'],o)
    for o in w['distractorsKo']:
        if o in kos: print('dk in bank',w['id'],o)
print(len(W))
