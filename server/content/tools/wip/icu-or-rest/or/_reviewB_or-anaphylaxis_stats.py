# 검토 B 세기(or-anaphylaxis): 문형 단서·어미·표지·길이(옛 ko·새 ko)·빈칸 위치·되풀이·3인칭
import yaml,re,collections,sys,os,importlib
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); T='or-anaphylaxis'
B=importlib.import_module(f'_reviewB_{T}_base'); PT=importlib.import_module(f'_reviewB_{T}_patch')
f=sys.argv[1] if len(sys.argv)>1 and not sys.argv[1].startswith('-') else os.path.join(W,f'{T}.yaml'); V='-v' in sys.argv
d=yaml.safe_load(open(f)); ln=PT.ln
MARK={'~면':r'[가-힣]면(?=[\s,.?!]|$)','~ㄹ 때':r'[가-힣] ?때(?=[\s,.?!]|에|는|도|마다|$)|땐','~고 나서':r'고 나(서|면)','~ㄴ 뒤':r'[가-힣] 뒤(?=[\s,에의엔]|$)',
 '전에':r'전에','~려고':r'려고','~ㄹ수록':r'수록','~는데':r'는데','안 ~':r'(?<![가-힣])안 ','거의':r'거의','아직':r'아직','도록':r'도록','부터':r'[가-힣]부터','앞서':r'앞서','~도':r'[가-힣]도 (?=[가-힣])','동안':r'동안'}
GE=r'(?<!급)(하게|좋게|들리게|드러나게|보이게|참고하게|듣게|쉽게|올라오게) '   # ~게(목적)
STATE={'알레르기를 다시 읽으면 빠진 항목이 드러나요.','알레르기는 손목밴드에 색으로도 표시돼요.','그녀의 혈압은 자동으로도 재져요.','그녀의 혈압이 아직 낮게 나와요.','초기 아나필락시스는 피부 증상이 가려져 늦게 눈에 띄기도 해요.'}
def form(t,lets=False):
    t=t.strip()
    if t.endswith('?'): return '질문'
    if re.search(r'게요\.?$',t): return '약속'
    if re.search(r'(세요|시다|시오)\.?$',t): return '요청'
    if lets and t not in STATE: return '요청'
    return '상태'
def end(x):
    x=x.rstrip('.?! ')
    for a,b in (('시다','청유'),('세요','하세요'),('게요','할게요'),('까요','할까요')):
        if x.endswith(a): return b
    return '해요' if x.endswith('요') else x[-2:]
def rieul(t):  # 「동사 + ㄹ + 명사」 근사: 받침 ㄹ로 끝난 짧은 용언 + 명사(수·때·것·만 제외)
    out=[]
    for m in re.finditer(r'([가-힣]+) ([가-힣]+)',re.sub(r'[,.?!]','',t)): pass
    w=re.sub(r'[,.?!]','',t).split()
    for a,b in zip(w,w[1:]):
        if (ord(a[-1])-0xAC00)%28==8 and not re.match(r'(수|때|것|만|거|땐)',b) and a not in ('을','를','팔','손','줄','월','일') and not re.search(r'(를|을)$',a): out.append(a+' '+b)
        elif re.search(r'(을|를)$',a) and len(a)>=2 and a[:-1] in ('볼','있','없','찾','읽','적','받') : out.append(a+' '+b)
    return out
cnt={m:[0,0] for m in MARK}; cnt['~게(목적)']=[0,0]; cnt['ㄹ+명사']=[0,0]; wh=collections.defaultdict(list)
fa=collections.Counter(); fd=collections.Counter(); tell=[];wide=[];cells=[];endall=[];pos=collections.Counter();dec=collections.Counter();bw=collections.Counter();vio=[];sh={'옛':[],'새':[]};role=[]
for si,s in enumerate(d['situations']):
    for j,x in enumerate(s['sentences']):
        k=f'{si}.{j}'; ko=x['ko']; nk=B.NEWKO.get(k,ko); dk=x['distractorsKo']; lets=bool(re.search(r"\blet's\b",x['en'],re.I)) 
        for m,r in list(MARK.items())+[('~게(목적)',GE)]:
            cnt[m][0]+=bool(re.search(r,ko))
            for i,t in enumerate(dk):
                if re.search(r,t): cnt[m][1]+=1; wh[m].append(f'{k}/{i+1}')
        cnt['ㄹ+명사'][0]+=bool(rieul(ko))
        for i,t in enumerate(dk):
            if rieul(t): cnt['ㄹ+명사'][1]+=1; wh['ㄹ+명사'].append(f'{k}/{i+1}:{rieul(t)[0]}')
        a=form(ko,lets); fs=[form(t,lets) for t in dk]; fa[a]+=1; fd.update(fs)
        if a in('약속','요청') and all(q=='상태' for q in fs): tell.append(k)
        if a in('약속','요청') and all(q!=a for q in fs): wide.append(k)
        ec=[f'{k}/{i+1}' for i,t in enumerate(dk) if end(t)!=end(ko)]; cells+=ec
        if len(ec)==2: endall.append(k)
        for which,kk in (('옛',ko),('새',nk)):
            if k in B.NEWEN and which=='새': continue
            vio+=[(k,which,t) for t in dk if PT.v20(kk,t)]
            if min(map(ln,dk))>ln(kk): sh[which].append(k)
        ops=[o['en'] for o in x['blank']['options']]; pos[ops.index(x['blank']['answer'])+1]+=1; dec[x['decoy']]+=1
        bw.update(o for o in ops if o!=x['blank']['answer'])
        if si in B.ANES and k not in B.NEWEN: role+=[(k,t) for t in dk if '마취과' in t]+([(k,'정답 ko',ko)] if '마취과' in ko else [])
    for li,l in enumerate(s['order']['lines']):
        if si in B.ANES and ('마취과' in l['ko'] or re.search(r'\banesthesia\b',l['en'],re.I)): role.append((f'{si}.order{li+1}',l['en']))
print('파일',os.path.basename(f))
print('표지(정답 문장/오답 칸):',' · '.join(f'{m} {a}/{b}' for m,(a,b) in cnt.items()))
if V: [print('   ',m,v) for m,v in wh.items()]
print('문형 정답',dict(fa),'오답 칸',dict(fd))
print('문형 단서(정답 약속·요청, 오답 둘 다 상태)',len(tell),tell,'/ 넓게(둘 다 다른 문형)',len(wide),wide)
print('어미 계열이 정답과 다른 오답 칸',len(cells),cells,'/ 두 칸 모두',len(endall),endall)
print('V20 위반',len(vio),vio); print('오답 둘 다 정답보다 긺 — 옛 ko',sh['옛'],'새 ko',sh['새'])
print('빈칸 정답 위치',[pos[i] for i in(1,2,3,4)]); print('decoy 되풀이',{k:v for k,v in dec.items() if v>1},'빈칸 오답 3회',[k for k,v in bw.items() if v>=3])
print('마취 제공자 앞 3인칭',role)
