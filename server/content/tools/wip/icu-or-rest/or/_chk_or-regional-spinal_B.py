import yaml,re,collections,sys
d=yaml.safe_load(open('or-regional-spinal.B.yaml',encoding='utf-8'))
def L(s): return len(re.sub(r'\s','',s))
def stems(t): 
    o=set()
    for tok in re.findall(r'[가-힣]+',t or ''):
        o.add(tok[:2] if len(tok)>=2 else tok)
    return o
MK={'조건·때절':r'(면|때)\b|때,|ㄹ 때|할 때|실 때','다음단계':r'(고 나서|았으면|었으면|한 뒤|뒤에|후에)','기에앞서/전에':r'(기에 앞서|기 전에|하기 전|전에)','려고':r'(려고|으러|하러|러 )','ㄹ수록':r'수록','부터':r'부터'}
def endfam(s):
    s=s.strip().rstrip('.?!')
    if re.search(r'(니다|습니다)$',s) : return 'ㅂ니다'
    if re.search(r'(합시다|읍시다|ㅂ시다|봅시다|립시다|옵시다|둡시다|줍시다)$',s) or s.endswith('시다'): return '청유'
    return '해요'
rows=[];ko_only=collections.Counter();mk_c=collections.Counter();mk_w=collections.Counter()
bad_len=[];bad_short=[];bad_end=[];pos=collections.Counter()
for i,s in enumerate(d['situations']):
    for j,x in enumerate(s['sentences']):
        ko=x['ko'];dk=x['distractorsKo']
        lk=L(ko)
        ok=True
        for k in dk:
            lo=L(k)
            if max(lk,lo)/min(lk,lo)>1.25 and abs(lk-lo)>3: bad_len.append((i,j,k))
        if not any(L(k)<=lk for k in dk): bad_short.append((i,j,lk,[L(k) for k in dk]))
        for k in dk:
            for st in stems(k)-stems(ko): ko_only[st]+=1
            if endfam(k)!=endfam(ko): bad_end.append((i,j,endfam(ko),endfam(k),k))
        for m,r in MK.items():
            if re.search(r,ko): mk_c[m]+=1
            for k in dk:
                if re.search(r,k): mk_w[m]+=1
        b=x['blank'];opts=[o['en'] for o in b['options']];pos[opts.index(b['answer'])]+=1
print('len violations',bad_len)
print('none <= ko len',bad_short)
print('ending mismatch',len(bad_end)); 
for e in bad_end: print('  ',e)
print('blank pos',sorted(pos.items()))
print('markers ko(correct)',dict(mk_c),'dk(wrong)',dict(mk_w))
print('top stems',[(s,c) for s,c in ko_only.most_common(40)])
