# 검토 B 세기(or-regional-spinal): 문형 단서·표지(정답 ko/오답 칸)·어미 계열·길이 규칙·빈칸 정답 위치·decoy/빈칸 되풀이·W19·3인칭·와 달라
#   python3 _reviewB_or-regional-spinal_stats.py [yaml] [-v]
import yaml,re,collections,sys,os
W=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(W,'../../..'))
sys.path.insert(0,ROOT)
from verify_lesson_content import _ko_stems
args=[a for a in sys.argv[1:] if not a.startswith('-')]
f=args[0] if args else os.path.join(W,'or-regional-spinal.yaml')
VERB='-v' in sys.argv
d=yaml.safe_load(open(f))
canon={x['title']:x for x in yaml.safe_load(open(os.path.join(ROOT,'../nurse/topics/or.yaml'))) if x.get('theme')=='or-regional-spinal'}
def L(s): return len(re.sub(r'\s','',s))

def form(t):
    t=t.strip()
    if re.search(r'(게요|께요|겠습니다)[.!]?$',t): return '약속'
    if re.search(r'(세요|시겠어요\?|시다|셔야 해요)[.!]?$',t): return '요청'
    if t.endswith('?'): return '질문'
    return '상태'
def fam(t):
    t=t.strip()
    if re.search(r'니다[.!?]?$',t): return '합쇼'
    if re.search(r'시다(?![가-힣])',t): return '청유'
    return '해요'
FAM_GIVEN={'합쇼':set('11.1 11.3 20.1 20.3'.split()),
           '청유':set('5.2 5.4 7.1 10.4 11.2 11.4 14.0 14.3 15.1 15.4 16.1 16.2 16.4 17.1 19.0 19.4'.split())}  # 지시문 목록 + 10.4(「봅시다」 — 지시문 목록에서 빠짐)

def has_final_l(syl):
    o=ord(syl)-0xAC00
    return 0<=o<11172 and o%28==8
PREP_N=r'(자리|라인|곳|길|천|공간|위치|장비|도구|물건|시트|패드|담요|이불)'
def prep_rel(t):  # 「동사+ㄹ+명사」 앞 단계 꼴: 「둘 자리」「쓸 자리」「투여할 라인」「페이싱할 자리」
    for m in re.finditer(r'([가-힣]+) '+PREP_N+r'(?=[를을에가이도은는]|\s|$|[.,?!])',t):
        w=m.group(1)
        if has_final_l(w[-1]) and w[-1]!='를' and w not in ('일','말','길','발','팔','달'): return True
    return False
MARK={
 '~면(면서·려면 제외)':lambda t: re.search(r'(?<![려화표])면(?!서|밀)',t),
 '~ㄹ 때':lambda t: re.search(r'때(?!문)',t),
 '~았/었으면':lambda t: re.search(r'(았|었|했|웠|렸|켰|졌)으면',t),
 '~고 나서/나면':lambda t: re.search(r'고 (나서|나면)',t),
 '~기에 앞서':lambda t: re.search(r'기에 앞서',t),
 '~기 전에':lambda t: re.search(r'기 전에',t),
 '관형절+부터':lambda t: re.search(r'부터',t),
 '동사+ㄹ+명사(앞 단계)':prep_rel,
 '~게/~도록(목적)+동작':lambda t: re.search(r'(기 쉽게|수 있게|보이게|해지게|되게|되도록|이도록|도록) [가-힣]',t),
 '먼저':lambda t: re.search(r'먼저',t),
 '~러 (가다)':lambda t: re.search(r'러 (갈|가|올)',t),
}
CORE=['~면(면서·려면 제외)','~ㄹ 때','~았/었으면','~고 나서/나면','~기에 앞서','~기 전에','관형절+부터','동사+ㄹ+명사(앞 단계)','~게/~도록(목적)+동작']
def LROLE(sub):
    if '마취과' in sub or sub.startswith('Anesthesiologist'): return r'(마취과|마취 ?의사|선생님께)', r'(?<!neuraxial )(?<!general )(?<!regional )\b(anesthesia|anesthesiologist)\b'
    return r'(환자분이|환자분께|환자분은|환자가)', r'\b(the patient)\b'
COME_KO=r'(와 주세요|오세요|와 달라|와 주시겠어요|와 줘)'
COME_EN=r'\bcome (here|over|in)\b|\bcome to\b'

cnt={k:[0,0] for k in MARK}; where={k:[] for k in MARK}
pos=collections.Counter(); dec=collections.Counter(); bw=collections.Counter()
stem=collections.Counter(); swhere=collections.defaultdict(list)
fa=collections.Counter(); fd=collections.Counter(); tell=[]; tell2=[]; role=[]; come=[]; lenv=[]; noshort=[]; famx=[]; onlyc=[]
famck=collections.defaultdict(set)
n=0
for si,s in enumerate(d['situations']):
    c=canon[s['title']]; sub=c['persona']['sub']
    rk,re_en=LROLE(sub)
    for j,x in enumerate(s['sentences']):
        n+=1; k=f'{si}.{j}'; ko=x['ko']; dk=x['distractorsKo']
        for m,fn in MARK.items():
            if fn(ko): cnt[m][0]+=1; where[m].append(k)
            for i,t in enumerate(dk):
                if fn(t): cnt[m][1]+=1; where[m].append(f'{k}/{i+1}')
        mk=lambda t:any(MARK[m](t) for m in CORE)
        if not mk(ko) and all(mk(t) for t in dk): onlyc.append(k)
        fa[form(ko)]+=1
        for t in dk: fd[form(t)]+=1
        fk=form(ko)
        if fk in ('약속','요청') and all(form(t)=='상태' for t in dk): tell.append(k)
        if fk in ('약속','요청') and all(form(t)!=fk for t in dk): tell2.append(k)
        famck[fam(ko)].add(k)
        for i,t in enumerate(dk):
            if fam(t)!=fam(ko): famx.append((f'{k}/{i+1}',fam(ko),fam(t),t))
            if re.search(rk,t) and not re.search(rk,ko): role.append((k,sub,f'오답{i+1}',t))
            if re.search(COME_KO,t): come.append((k,f'오답{i+1}',t))
            a,b=L(t),L(ko)
            if max(a,b)/min(a,b)>1.25 and abs(a-b)>3: lenv.append((k,i+1,a,b,t))
        if not any(L(t)<=L(ko) for t in dk): noshort.append(k)
        ops=[o['en'] for o in x['blank']['options']]
        pos[ops.index(x['blank']['answer'])+1]+=1
        dec[x['decoy'].strip().lower()]+=1
        for o in ops:
            if o!=x['blank']['answer']: bw[o.lower()]+=1
        mine=_ko_stems(ko)
        for i,t in enumerate(dk):
            for st in _ko_stems(t)-mine: stem[st]+=1; swhere[st].append(f'{k}/{i+1}')
    for li,l in enumerate(s['order']['lines']):
        if re.search(rk,l.get('ko') or '') or re.search(re_en,l['en'],re.I): role.append((f'{si}.order{li+1}',sub,'order',l['en']+' / '+(l.get('ko') or '')))
        if re.search(COME_KO,l.get('ko') or '') or re.search(COME_EN,l['en'],re.I): come.append((f'{si}.order{li+1}','order',l['en']))
print('sentences',n,' file',os.path.basename(f))
for fm,ks in FAM_GIVEN.items():
    if famck[fm]!=ks: print(f'  [!] 정답 어미 계열 {fm}: 스크립트 {sorted(famck[fm])} / 지시문 {sorted(ks)}')
print('표지 (정답 ko 문장 수 / 오답 칸 수):')
for m,(a,b) in cnt.items(): print(f'  {m}: {a} / {b}' + (f'   {where[m]}' if VERB else ''))
print(f'정답만 표지 없는 행동문(오답 둘 다 표지): {len(onlyc)} {onlyc}')
print('문형 정답:',dict(fa),' 오답 칸:',dict(fd))
print(f'문형 단서(정답 약속·요청인데 오답 둘 다 상태·일반론): {len(tell)} {tell}')
print(f'  (넓게: 정답 약속·요청인데 오답 둘 다 정답과 다른 문형 {len(tell2)} {tell2})')
print(f'어미 계열이 다른 오답 칸: {len(famx)}'); [print('  ',r) for r in famx]
print('역할어(대화 상대를 3인칭으로?):'); [print('  ',r) for r in role]
print('와 달라:',come)
print('길이 규칙 V20 위반:',len(lenv),lenv)
print('오답 둘 다 정답보다 긺(한쪽은 정답 길이 이하 규칙 위반):',len(noshort),noshort)
print('빈칸 정답 위치(1~4칸):',[pos[i] for i in (1,2,3,4)])
print('decoy 2회 이상:',sorted([(k,v) for k,v in dec.items() if v>=2],key=lambda x:-x[1]))
print('빈칸 오답 3회 이상:',sorted([(k,v) for k,v in bw.items() if v>=3],key=lambda x:-x[1]))
print('W19(어간) 상위:',[(t,c) for t,c in stem.most_common(12)])
over=[(t,c,swhere[t]) for t,c in stem.items() if c>(7 if re.match(r'^(무엇|어디|언제|누가|누구|왜|어떻|몇|얼마|[0-9]|한|두|세|네|다섯)',t) else 5)]
print('W19 초과:',over)
if VERB:
    for t,c in stem.most_common(8): print('  ',t,c,swhere[t])
