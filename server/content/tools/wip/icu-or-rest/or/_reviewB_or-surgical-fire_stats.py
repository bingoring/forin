# 검토 B 세기(or-surgical-fire): 어미 단서·관형절 앞 단계·칠판 틀·~려고·역할어(3인칭)·빈칸 정답 위치·W18·W19(검사기 방식)·W21·어간 직접 셈
# 사용: python3 _reviewB_or-surgical-fire_stats.py <yaml> [tags=before|after]
import yaml,re,collections,sys,os,json
W=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(W,'../../..'))
sys.path.insert(0,ROOT)
import verify_lesson_content as v
f=sys.argv[1]; which=sys.argv[2] if len(sys.argv)>2 else None
d=yaml.safe_load(open(f))
canon={x['title']:x for x in yaml.safe_load(open(os.path.join(ROOT,'../nurse/topics/or.yaml'))) if x.get('theme')=='or-surgical-fire'}
def jong(ch):
    o=ord(ch)-0xAC00
    return o%28 if 0<=o<11172 else -1
def endcls(t):
    t=t.strip().rstrip('.?!').strip()
    if t.endswith('니다') or t.endswith('니까'): return '합쇼'
    if t.endswith('시다'): return '청유'
    if t.endswith('요'): return '해요'
    return '기타'
NOUN_L={'말','물','불','일','알','날','칼','줄','길','달','쌀','팔','발','털','술','글','열','설','얼','절','실','틀','할','들','을','를','걸','갈','볼','때'}
PREPV=r'(챙|집|찾|따|정하|정합|정할|정해|고르|고릅|골라|뽑|잡|꺼내|꺼냅|확인|점검|떠올|적|알려|보관|준비|볼까|봅|살펴)'
def adn_prep(t):
    toks=t.replace('—',' ').split()
    for i,tok in enumerate(toks):
        w=re.sub(r'[^가-힣]','',tok)
        if len(w)<1 or w in NOUN_L: continue
        if jong(w[-1])!=8: continue
        rest=' '.join(toks[i+1:i+7])
        if w.endswith('을') or w.endswith('를'):
            # 목적격 조사가 아니라 관형형(부을·닦을·돌려놓을)일 때만: 바로 다음 낱말이 명사+을/를이고 준비 동사로 이어짐
            if not re.match(r'^\S+(을|를)\s+(\S+\s+)?'+PREPV,rest): continue
        if re.search(r'^(\S+\s+)?\S+(을|를)\s+(\S+\s+)?'+PREPV,rest): return w
    return None
BOARD=r'(칠판|보드|벽 지도)'
ROLE={'Anesthesiologist':r'마취과','Circulating RN':r'순회 ?간호사','Scrub Tech':r'(스크럽|수술기사)','Surgical Tech':r'(스크럽|수술기사)','Charge Nurse':r'책임 ?간호사'}
ROLE_EN={'Anesthesiologist':r'\banesthesia\b|\banesthesiologist\b','Circulating RN':r'\bcirculat','Scrub Tech':r'\bscrub\b','Surgical Tech':r'\bscrub\b|\btech\b','Charge Nurse':r'\bcharge nurse\b'}
tells=[];rev=[];dap=[];adn=[];adn_ans=[];board=[];ryeo=[0,0];role=[];pos=collections.Counter()
dec=collections.Counter();bw=collections.Counter();w21=[];ko_only=collections.Counter();where=collections.defaultdict(list)
endc=collections.Counter()
for si,s in enumerate(d['situations']):
    sub=canon[s['title']]['persona']['sub'].split(' / ')[0]
    for j,x in enumerate(s['sentences']):
        k=f'{si}.{j}'; ko=x['ko']; ek=endcls(ko)
        if adn_prep(ko): adn_ans.append(k)
        ryeo[0]+=len(re.findall('려고',ko))
        for i,dk in enumerate(x['distractorsKo']):
            ed=endcls(dk); endc[(ek,ed)]+=1
            if ek in ('해요','청유') and ed=='합쇼': tells.append(f'{k}/{i+1}')
            if ek=='합쇼' and ed=='해요': rev.append(f'{k}/{i+1}')
            if re.search(r'(답니다|랍니다|답니까|이랍니다)',dk): dap.append(f'{k}/{i+1}')
            a=adn_prep(dk)
            if a and not adn_prep(ko): adn.append(f'{k}/{i+1}:{a}')
            if re.search(BOARD,dk) and not re.search(BOARD,ko): board.append(f'{k}/{i+1}')
            ryeo[1]+=len(re.findall('려고',dk))
            if re.search(ROLE.get(sub,'XX'),dk): role.append((k,i+1,sub,dk))
            for st in v._ko_stems(dk)-v._ko_stems(ko): ko_only[st]+=1; where[st].append(f'{k}/{i+1}')
        ops=[o['en'] for o in x['blank']['options']]; a=x['blank']['answer']
        pos[ops.index(a)+1]+=1
        dec[x['decoy'].strip().lower()]+=1
        for o in ops:
            if o!=a:
                bw[o.lower()]+=1
                if o.lower() in v.NEGATING_BLANKS: w21.append((k,o))
    for li,l in enumerate(s['order']['lines']):
        if re.search(ROLE_EN.get(sub,'XX'),l['en'],re.I): role.append((f'S{si} order',li+1,sub,l['en']))
print('문장',sum(len(s['sentences']) for s in d['situations']))
print('어미 단서(정답 해요/청유, 오답 합쇼):',len(tells),' '.join(tells))
print('반대(정답 합쇼, 오답 해요):',len(rev),' '.join(rev))
print('오답 ~답니다/~랍니다:',len(dap),dap)
print('어미 짝(정답,오답):',dict(endc))
print('관형절 앞 단계(오답 칸, 정답에 없는 것):',len(adn),' '.join(adn))
print('  정답 ko에 관형절 앞 단계 꼴:',len(adn_ans),adn_ans)
print('칠판·보드·벽 지도(오답에만):',len(board),board)
print('~려고 정답/오답:',ryeo)
print('역할어(대화 상대를 3인칭으로):'); [print('  ',r) for r in role]
print('빈칸 정답 위치(1~4):',[pos[i] for i in (1,2,3,4)])
print('W18 decoy 4회 이상:',[(k,c) for k,c in dec.items() if c>=4],' 2회 이상:',[(k,c) for k,c in dec.items() if c>=2])
print('W18 빈칸 오답 4회 이상:',[(k,c) for k,c in bw.items() if c>=4],' 3회:',[(k,c) for k,c in bw.items() if c==3])
print('W21:',w21)
over=[(t,c) for t,c in ko_only.items() if c>(7 if v._KO_QUESTION_OR_NUMBER.match(t) else 5)]
print('W19 초과:',over)
print('W19 상위:',ko_only.most_common(20))
if len(sys.argv)>3:
    for t in sys.argv[3].split(','): print('  ',t,where[t])
