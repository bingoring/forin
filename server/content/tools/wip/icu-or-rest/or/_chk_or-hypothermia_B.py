import yaml, re, collections, sys
T='or-hypothermia'
y=yaml.safe_load(open(f'{T}.B.yaml',encoding='utf-8'))
L=lambda s: len(re.sub(r'\s','',s))
viol=0
dec=collections.Counter(); bw=collections.Counter(); ko_only=collections.Counter()
pos=collections.Counter()
MK={'cond':r'(면|ㄹ 때|을 때|때는)','next':r'(았으면|었으면|고 나서|뒤에|한 뒤|뒤 )','before':r'기에 앞서','bu':r'부터','ryo':r'려고|려면'}
cok=collections.Counter(); dk_m=collections.Counter(); tot=0
dkall=[]; stemsall=collections.Counter()
for i,s in enumerate(y['situations']):
    for j,x in enumerate(s['sentences']):
        ko=x['ko']; a,b=x['distractorsKo']; k=L(ko)
        for o in (a,b):
            if L(o)/k>1.25 and abs(L(o)-k)>3 or k/L(o)>1.25 and abs(L(o)-k)>3: print('V20',i,j,L(o),k,o); viol+=1
        if not (L(a)<=k or L(b)<=k): print('NOSHORT',i,j,k,L(a),L(b)); viol+=1
        if len(x['tag'])>10: print('TAG',i,j)
        en=x['en']
        if x['decoy'].lower() in en.lower(): print('DECOY in en',i,j)
        if x['decoy'] in x['chunks']: print('DECOY chunk',i,j)
        dec[x['decoy'].lower()]+=1
        bl=x['blank']; ans=bl['answer']
        if len(re.findall(r'(?<![A-Za-z\-])'+re.escape(ans)+r'(?![A-Za-z\-])',en))!=1: print('BLANKans',i,j,ans)
        for o in bl['options']:
            if o['en']!=ans: bw[o['en'].lower()]+=1
        pos[[o['en'] for o in bl['options']].index(ans)]+=1
        mine=set(t[:2] for t in re.findall(r'[가-힣]+',ko))
        for d in (a,b):
            for st in set(t[:2] for t in re.findall(r'[가-힣]+',d))-mine: ko_only[st]+=1
        for key,pat in MK.items():
            if re.search(pat,ko): cok[key]+=1
            for d in (a,b):
                if re.search(pat,d): dk_m[key]+=1
        tot+=1
        if re.search(r'\d',x['why']): print('WHYNUM',i,j)
        # endings
        dkall.append((i,j,ko,a,b))
print('decoy>=3',[(d,c) for d,c in dec.items() if c>=3])
print('blankwrong>=3',[(d,c) for d,c in bw.items() if c>=3])
print('ko_only top',ko_only.most_common(12))
print('pos',pos)
print('markers in correct ko',dict(cok),'in distractors(of 224)',dict(dk_m))
# endings
def end(s): return s[-3:]
ce=collections.Counter(end(x[2]) for x in dkall); de=collections.Counter(end(d) for x in dkall for d in x[3:])
print('end correct',ce.most_common(8)); print('end dk',de.most_common(8))
