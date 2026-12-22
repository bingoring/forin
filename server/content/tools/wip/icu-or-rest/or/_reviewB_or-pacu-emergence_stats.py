# 검토 B 세기(or-pacu-emergence): 표지·문형·어미·길이·빈칸 위치·decoy/빈칸 되풀이·어간. 인자: yaml(없으면 원본), -v
import yaml,re,collections,sys,os,importlib
W=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(W,'../../..')); sys.path[:0]=[ROOT,W]
from verify_lesson_content import _ko_stems
T='or-pacu-emergence'; S=importlib.import_module(f'_reviewB_{T}_seed')
a=[x for x in sys.argv[1:] if not x.startswith('-')]; f=a[0] if a else os.path.join(W,f'{T}.yaml'); VERB='-v' in sys.argv
d=yaml.safe_load(open(f)); L=lambda s: len(re.sub(r'\s','',s)); FZ=set(S.FROZEN)
jong=lambda ch: (ord(ch)-0xAC00)%28 if '가'<=ch<='힣' else -1
def adn(t):  # 「동사+ㄹ+명사」: ~ㄹ로 끝난 어절 + 명사 어절(을/를/로/ 등). 의존명사(때·수·만큼)와 추측(~ㄹ 거예요)은 뺀다
    w=re.findall(r'[가-힣]+',t); out=[]
    for x,y in zip(w,w[1:]):
        if jong(x[-1])==8 and x not in ('잘','늘','말','물','올','덜','뭘','걸','제일','수술','퇴실','오늘','목요일') and not re.match(r'(때|수|만|뿐|거|것|게|지|줄|듯|테)',y) and (x in ('부를','누를','들을') or not re.search(r'[을를]$',x)): out.append(x+' '+y)
    return out
MARK={'~면(면서·려면 제외)':r'(?<![려화])면(?!서|밀)','~ㄹ 때':r'[가-힣] 때(?!문)','~고 나서':r'고 나(서|면)','~면서·~며':r'[가-힣](면서|며)(?=[ ,])','~는 동안':r'동안','~ㄴ 뒤(「수술 뒤」 제외)':r'(?<!수술)(?<!혀가) 뒤(?!로 처)','~기 전에':r'기 전에','~려고':r'려고','~ㄹ수록':r'수록','~해도':r'[가-힣]+(아|어|해|려|러|워|써|봐)도(?= )','~는데':r'는데','안 ~(부정)':r'(?<![가-힣])안 [가-힣]','거의':r'거의','아직':r'아직','관형절+부터':r'(은|는|ㄴ|인지)부터','~게·~도록·~러(부사 포함)':r'[가-힣]+(?:게|도록|러)(?= )'}
def form(t):
    t=t.strip()
    if t.endswith('?'): return '질문'
    if re.search(r'게요[.!]?$',t): return '약속'
    if re.search(r'(세요|시다)[.!]?$',t): return '요청'
    return '상태'
def end(t):
    t=t.strip()
    for n,r in (('질문',r'\?$'),('약속 ~게요',r'게요\.?$'),('청유 ~시다',r'시다\.?$'),('명령·부탁 ~세요',r'세요\.?$')):
        if re.search(r,t): return n
    return '평서'
WRAP=r'(압시다|유의합시다|기억합시다|잊지 맙시다|새깁시다)[.]?$'
c={k:[0,0] for k in MARK}; wh={k:[] for k in MARK}; k1=[];k2=[];miss=[];both=[];tell=[];wrap=[];cmd=[];v20=[];lon=[]
pos=collections.Counter();dec=collections.Counter();bw=collections.Counter();st=collections.Counter();sw=collections.defaultdict(list)
for si,s in enumerate(d['situations']):
    for j,x in enumerate(s['sentences']):
        k=f'{si}.{j}'; ko=x['ko']; dk=x['distractorsKo']
        for m,r in MARK.items():
            c[m][0]+=len(re.findall(r,ko)) if '도록' in m else bool(re.search(r,ko))
            for i,t in enumerate(dk):
                n=len(re.findall(r,t)) if '도록' in m else int(bool(re.search(r,t))); c[m][1]+=n; wh[m]+=[f'{k}/{i+1}']*n
        k1+=[f'{k}:{h}' for h in adn(ko)]; k2+=[f'{k}/{i+1}:{h}' for i,t in enumerate(dk) for h in adn(t)]
        md=[i for i,t in enumerate(dk) if end(t)!=end(ko)]; miss+=[f'{k}/{i+1}' for i in md]
        if len(md)==2: both.append(k)
        if form(ko) in ('약속','요청') and all(form(t)!=form(ko) for t in dk): tell.append(k)
        wrap+=[f'{k}/{i+1}' for i,t in enumerate(dk) if re.search(WRAP,t)]
        if end(ko)=='명령·부탁 ~세요': cmd+=[f'{k}/{i+1}' for i,t in enumerate(dk) if end(t)=='평서']
        for i,t in enumerate(dk):
            p,q=L(ko),L(t)
            if abs(p-q)>3 and max(p,q)>1.25*min(p,q): v20.append((k,i+1,p,q))
        if min(map(L,dk))>L(ko): lon.append(k)
        ops=[o['en'] for o in x['blank']['options']]; pos[ops.index(x['blank']['answer'])+1]+=1; dec[x['decoy'].lower()]+=1
        for o in ops:
            if o!=x['blank']['answer']: bw[o.lower()]+=1
        mine=_ko_stems(ko)
        for i,t in enumerate(dk):
            for h in _ko_stems(t)-mine: st[h]+=1; sw[h].append(f'{k}/{i+1}')
fz=lambda l: [z for z in l if re.split(r'[/:]',z)[0] in FZ]
print('파일',os.path.basename(f)); print('표지 (정답 문장 / 오답 칸):')
for m,(p,q) in c.items(): print(f'  {m}: {p} / {q}   {wh[m]}')
print(f'  동사+ㄹ+명사(근사): {len(k1)} / {len(k2)}\n     정답 {k1}\n     오답 {k2}')
for n,l in (('정답과 어미 계열이 다른 오답 칸',miss),('  오답 둘 다 어미가 다른 문장',both),('정답이 약속·요청인데 오답 둘 다 다른 문형인 문장',tell),('감싼 사실 청유 칸',wrap),('명령 정답 + 평서 오답 칸',cmd)):
    print(f'{n}: {len(l)} (en이 바뀔 KP 몫 {len(fz(l))}) {l}')
print('V20 위반',len(v20),v20); print('오답 둘 다 정답보다 긺',len(lon),lon)
print('빈칸 정답 위치',[pos[i] for i in (1,2,3,4)]); print('decoy 2회 이상',[(a,b) for a,b in dec.items() if b>1]); print('빈칸 오답 4회 이상',[(a,b) for a,b in bw.items() if b>3],'최대',max(bw.values()))
print('어간 상위'); [print('  ',h,n,sw[h]) for h,n in st.most_common(14)]
