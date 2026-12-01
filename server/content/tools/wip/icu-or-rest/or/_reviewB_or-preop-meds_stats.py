import yaml,re,collections,sys
sys.path.insert(0,'.')
f=sys.argv[1] if len(sys.argv)>1 else 'or-preop-meds.yaml'
which=sys.argv[2] if len(sys.argv)>2 else 'BEFORE'
d=yaml.safe_load(open(f))
T=__import__('_reviewB_or-preop-meds_tags'); SH=getattr(T,which)
def fam(t):
    t=t.strip().rstrip('.?!').strip()
    if re.search(r'(답|랍)니다$',t): return '답니다/랍니다'
    if t.endswith('니다'): return '~니다'
    if t.endswith('죠'): return '~죠'
    if t.endswith('거든요'): return '~거든요'
    if t.endswith('요'): return '~요'
    return 'other'
def typ(t,en=None):
    s=t.strip()
    if s.endswith('?'): return '질문'
    s=s.rstrip('.!').strip()
    if re.search(r'(게요|께요)$',s): return '약속(~ㄹ게요)'
    if re.search(r'(주세요|보세요|마세요)$',s): return '요청(~주세요)'
    if re.search(r'봐요$',s) or (en and en.startswith("Let's") and re.search(r'(해요|봐요)$',s) and t is not None and False): return '제안(~봐요)'
    return '서술'
MK={'기 전에':r'기 전에|하기 전|드리기 전','관형절 앞단계(~할 X)':None,'고 나서/뒤/후':r'고 나서|ㄴ 뒤|은 뒤|한 뒤|난 뒤|운 뒤|본 뒤|된 뒤|직후|다음에|뒤에','먼저/부터':r'먼저|부터','려고':r'려고|려면','~면(조건)':r'[가-힣]면 |으면|다면|라면','~도록':r'도록','동안':r'동안'}
C=collections.Counter();D=collections.Counter();pos=collections.Counter()
TC=collections.Counter();TD=collections.Counter();nomatch=[];qnomatch=[]
mkC=collections.Counter();mkD=collections.Counter()
for si,s in enumerate(d['situations']):
    for j,x in enumerate(s['sentences']):
        k=f'{si}.{j}'
        C[fam(x['ko'])]+=1
        for t in x['distractorsKo']: D[fam(t)]+=1
        ops=[o['en'] for o in x['blank']['options']]; pos[ops.index(x['blank']['answer'])+1]+=1
        tc=typ(x['ko']); TC[tc]+=1
        tds=[typ(t) for t in x['distractorsKo']]
        for t in tds: TD[t]+=1
        if tc not in tds: nomatch.append(k+f'({tc})')
        for name,rx in MK.items():
            if not rx: continue
            if re.search(rx,x['ko']): mkC[name]+=1
            for t in x['distractorsKo']:
                if re.search(rx,t): mkD[name]+=1
n=sum(C.values())
ff=[k for k,v in SH.items() if v=='FF']
print('문장',n)
print('오답 둘 다 사실문(FF):',len(ff))
print('  ',' '.join(sorted(ff,key=lambda k:tuple(map(int,k.split('.'))))))
sc=collections.Counter(c for v in SH.values() for c in v); print('칸 모양:',dict(sc))
print('정답 어미',dict(C)); print('오답 어미',dict(D))
print('정답 문장 유형',dict(TC)); print('오답 칸 유형',dict(TD))
print('정답 유형과 같은 오답이 하나도 없는 문장',len(nomatch))
qn=[k for k in nomatch if '질문' in k]; print('  그중 정답이 질문인데 오답에 질문 없음',len(qn),' '.join(qn))
print('  ',' '.join(nomatch))
print('표지(정답 문장 수 / 오답 칸 수):',{k:(mkC[k],mkD[k]) for k in MK if MK[k]})
print('관형절 앞 단계 칸(P 모양):',sum(v.count('P') for v in SH.values()))
print('빈칸 정답 위치',dict(sorted(pos.items())))
