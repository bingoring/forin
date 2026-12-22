# 검토 B 세기(or-induction-airway): 문형 단서·표지(정답 ko 문장 / 오답 칸)·길이·빈칸 위치·decoy/빈칸 되풀이·W19·3인칭
# 문형: 정답은 en이 Let's·명령이면 요청, 그 밖은 ko 어미(게요=약속, 세요·시다=요청, ?=질문, 그 밖 상태).
# 오답은 ko 어미로 정하고, 해요체 청유(정답이 Let's인 문장의 같은 틀 오답)는 아래 REQ 목록으로 정한다(검토 B가 손으로 매김).
import yaml,re,collections,sys,os
W=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(W,'../../..')); sys.path.insert(0,ROOT)
from verify_lesson_content import _ko_stems
T='or-induction-airway'
f=sys.argv[1] if len(sys.argv)>1 and not sys.argv[1].startswith('-') else os.path.join(W,f'{T}.yaml')
VERB='-v' in sys.argv
d=yaml.safe_load(open(f))
canon={x['title']:x for x in yaml.safe_load(open(os.path.join(ROOT,'../nurse/topics/or.yaml'))) if x.get('theme')==T}
def L(s): return len(re.sub(r'\s','',s))
REQ={  # 해요체 청유 오답(원본·새 값)
 '이 깊이에서 튜브를 확인해요.','이 깊이로 튜브 테이프를 잘라요.','지금부터는 방 안을 환하게 유지해요.','지금부터는 방 안 문을 닫아 둬요.',
 '튜브 들어갔어요 — 이제 의자를 낮춰요.','튜브 들어갔어요 — 이제 침대를 낮춰요.','더 빡빡해지면 구강 기도기를 추가해요.','여전히 빡빡하면 구강 기도기 크기를 재요.',
 '두 번째 시도 안 됐으니 뭔가 바꿔요.','첫 시도가 안 됐으니 뭔가 더 준비해 봐요.','수액을 급속 주입할 라인을 재확인해요.','마스크에 달린 풍선을 잡게 해요.','마스크에 달린 풍선을 보게 해요.',
 '구조할 후두마스크 사이즈를 골라요.','깨끗지 않아 보여 흡인해요.','깨끗해 보이니 고정 테이프를 가져와요.','이상해 보여 회로 확인해요.','회로를 확인할 연결부를 잡아요.',
 '지금부터는 수술실 문을 닫아 둬요.','다시 시도하기 전에 백을 마스크에 연결해요.','첫 시도가 안 됐으니 뭔가 적어 둬요.','튜브가 준비됐으니 고정해요.','경보가 울리니 회로를 확인해요.','삽관이 안 되니 후두마스크로 구조해요.',
 '시작하기 전에 마스크를 다시 맞춰요.','환자분이 눕기 전에 블레이드 사이즈를 확인해요.','블레이드 사이즈를 확인하게 카트를 열어 둬요.',
}
def form_ans(x):
    en=x['en'].strip(); ko=x['ko'].strip()
    if re.search(r"\blet's\b",en,re.I): return '요청'
    if en.endswith('?'): return '질문'
    return form_ko(ko)
def form_ko(t):
    t=t.strip()
    if t in REQ: return '요청'
    if re.search(r'(게요|께요)[.!]?$',t): return '약속'
    if re.search(r'(세요|시다)[.!]?$',t): return '요청'
    if t.endswith('?'): return '질문'
    return '상태'
def jong(ch): return (ord(ch)-0xAC00)%28 if '가'<=ch<='힣' else -1
VERB_R={'누를','부를','바를','고를','자를','마를','들를'}
def kwan(t):  # 관형절 앞 단계 꼴 「~할 X를/을」 근사
    toks=re.findall(r'[가-힣]+',t); out=[]
    for a,b in zip(toks,toks[1:]):
        if jong(a[-1])==8 and (a in VERB_R or a[-1] not in '를을') and len(a)>=2 and re.search(r'[을를]$',b) and b not in VERB_R:
            out.append(a+' '+b)
    return out
MARK={'~면(려면·면서 제외)':r'(?<![려화])면(?!서|밀)','~ㄹ 때/땐':r'[ㄹ을할] 때|때는|때까지|[할될] 땐','~았/었으면':r'(았|었|했|웠|렸|켰|졌)으면','~고 나서/나면':r'고 (나서|나면)',
      '~기 전에':r'기 전에','~기에 앞서':r'기에 앞서','부터':r'부터','먼저':r'먼저','~려고':r'려고','~려면':r'려면','~도록':r'도록','~게(목적: 넣게·누르게)':r'[가-힣]게 (?!요)',
      '~수 있어요':r'수 있어','~하는 동안':r'는 동안'}
COND=r'(?<![려화])면(?!서|밀)|[ㄹ을할] 때|때는|때까지|[할될] 땐'
def roles(sub):
    if '마취과' in sub: return r'(마취과|마취 ?의사|마취의)', r'\b(anesthesia|anesthesiologist)\b'
    if 'CRNA' in sub: return r'(CRNA|마취 ?간호사|마취과)', r'\b(CRNA|anesthesia)\b'
    return r'(환자분이|환자분께|환자분은|환자분을|환자가)', r'\bthe patient\b'
COME=r'(와 주세요|와 주시|오세요|와 달라|와 줘)'
cnt={k:[0,0] for k in MARK}; where={k:[] for k in MARK}; cond=[0,0]; kw=[[],[]]
pos=collections.Counter(); dec=collections.Counter(); bw=collections.Counter()
stem=collections.Counter(); swhere=collections.defaultdict(list)
fa=collections.Counter(); fd=collections.Counter(); tell=[]; tell2=[]; role=[]; lenv=[]; noshort=[]; onlybare=[]
n=0
for si,s in enumerate(d['situations']):
    c=canon[s['title']]; sub=c['persona']['sub']; rk,re_en=roles(sub)
    for j,x in enumerate(s['sentences']):
        n+=1; k=f'{si}.{j}'; ko=x['ko']; dk=x['distractorsKo']
        for m,r in MARK.items():
            if re.search(r,ko): cnt[m][0]+=1
            for i,t in enumerate(dk):
                if re.search(r,t): cnt[m][1]+=1; where[m].append(f'{k}/{i+1}')
        if re.search(COND,ko): cond[0]+=1
        cond[1]+=sum(1 for t in dk if re.search(COND,t))
        kw[0]+= [f'{k}:{h}' for h in kwan(ko)]
        kw[1]+= [f'{k}/{i+1}:{h}' for i,t in enumerate(dk) for h in kwan(t)]
        mk=lambda t: any(re.search(r,t) for r in MARK.values()) or bool(kwan(t))
        if not mk(ko) and all(mk(t) for t in dk): onlybare.append(k)
        fk=form_ans(x); fa[fk]+=1
        for t in dk: fd[form_ko(t)]+=1
        if fk in ('약속','요청') and all(form_ko(t)=='상태' for t in dk): tell.append(k)
        if fk in ('약속','요청') and all(form_ko(t)!=fk for t in dk): tell2.append(k)
        for i,t in enumerate(dk):
            if re.search(rk,t) and not re.search(rk,ko): role.append((k,sub,f'오답{i+1}',t))
            if re.search(COME,t): role.append((k,sub,f'오답{i+1} 와 달라?',t))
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
print('sentences',n)
print('표지 (정답 ko 문장 수 / 오답 칸 수):')
for m,(a,b) in cnt.items(): print(f'  {m}: {a} / {b}' + (f'   {where[m]}' if VERB else ''))
print(f'  조건·때 절 합: {cond[0]} / {cond[1]}')
print(f'  관형절 앞 단계 꼴(근사): {len(kw[0])} / {len(kw[1])}' + (f'\n     정답 {kw[0]}\n     오답 {kw[1]}' if VERB else ''))
print(f'정답만 표지 없는 행동문 틀(정답 표지 0, 오답 두 칸 모두 표지): {len(onlybare)} {onlybare}')
print('문형 정답:',dict(fa),' 오답 칸:',dict(fd))
print(f'문형 단서(정답 약속·요청인데 오답 둘 다 상태·일반론): {len(tell)} {tell}')
print(f'  (넓게: 오답 둘 다 정답과 다른 문형 {len(tell2)} {tell2})')
print('역할어(대화 상대 3인칭·와 달라):'); [print('  ',r) for r in role]
print('길이 규칙 V20 위반:',len(lenv),lenv)
print('오답 둘 다 정답보다 긺:',len(noshort),noshort)
print('빈칸 정답 위치(1~4칸):',[pos[i] for i in (1,2,3,4)])
print('decoy 2회 이상:',sorted([(k,v) for k,v in dec.items() if v>=2],key=lambda x:-x[1]))
print('빈칸 오답 3회 이상:',sorted([(k,v) for k,v in bw.items() if v>=3],key=lambda x:-x[1]))
print('W19(어간) 상위:',stem.most_common(15))
over=[(t,c,swhere[t]) for t,c in stem.items() if c>(7 if re.match(r'^(무엇|어디|언제|누가|누구|왜|어떻|몇|얼마|[0-9]|한|두|세|네|다섯)',t) else 5)]
print('W19 초과:'); [print('  ',o) for o in over]
