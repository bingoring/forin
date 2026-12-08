# 검토 B 세기(or-hypothermia): 문형 단서·표지(정답 ko/오답 칸)·「~해요」 계열·길이 규칙·빈칸 정답 위치·decoy/빈칸 되풀이·W19·3인칭
import yaml,re,collections,sys,os,json
W=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(W,'../../..'))
sys.path.insert(0,ROOT)
from verify_lesson_content import _ko_stems
f=sys.argv[1] if len(sys.argv)>1 else os.path.join(W,'or-hypothermia.yaml')
VERB='-v' in sys.argv
d=yaml.safe_load(open(f))
canon={x['title']:x for x in yaml.safe_load(open(os.path.join(ROOT,'../nurse/topics/or.yaml'))) if x.get('theme')=='or-hypothermia'}
def L(s): return len(re.sub(r'\s','',s))
# 해요체 지시문(「~둬요」「~만들어요」)은 문장으로 정한다: 16.2 정답과 원본 16.2 오답1만 지시. 그 밖의 「~줘요/둬요」(1.1·3.1·7.4/1·12.1/1·14.0/1)는 상태.
PIN_REQ={'응급 카트를 가까이에 둬요.','카트를 둘 자리를 만들어요.','카트를 옮겨 오면 말해 줘요.'}  # 마지막은 검토 B 새 값(16.2 오답1)
def form(t):
    t=t.strip()
    if t in PIN_REQ: return '요청'
    if re.search(r'(게요|께요)[.!]?$',t): return '약속'
    if re.search(r'(세요|시겠어요\?|시다)[.!]?$',t): return '요청'
    if t.endswith('?'): return '질문'
    return '상태'
MARK={'~면(려면·면서·면밀·화면 제외)':r'(?<![려화])면(?!서|밀)', '~ㄹ/을 때':r'[ㄹ을할] 때|때는|때까지','~았/었으면':r'(았|었|했|웠|렸|켰|졌)으면','~고 나서/나면':r'고 (나서|나면)',
      '~ㄴ/은 뒤(에)':r'(ㄴ|은|한|운|린|른|친|인|킨|된|진|던|선|간|온|본|낸|붙인|켠|단|늘린|알린|덮은|데운|높인|올린|시작한) 뒤','~기 전에':r'기 전에','~기에 앞서':r'기에 앞서','부터':r'부터','먼저':r'먼저','~려고/려면':r'(려고|려면)','~도록':r'도록',
      '「~해요」 계열(필요해요·중요해요·야 해요)':r'(필요해요|중요해요|야 해요)'}
ROLE=r'(마취과|마취 ?의사|순회 ?간호사|스크럽|소아 ?간호사|회복실|환자분이|환자분께|환자분은|의사에게|선생님께)'
ROLE_EN=r'\b(anesthesia|anesthesiologist|the circulator|recovery|PACU|the patient)\b'
def LROLE(sub):  # 대화 상대(persona sub)를 3인칭으로 부르는 말만
    if sub.startswith('Anesthesiologist'): return r'(마취과|마취 ?의사)', r'\b(anesthesia|anesthesiologist)\b'
    if sub.startswith('PACU'): return r'(회복실에|회복실 간호사)', r'\b(PACU|recovery)\b'
    if sub.startswith('Circulating'): return r'(순회 ?간호사)', r'\b(the circulator|circulating nurse)\b'
    if sub.startswith('Scrub'): return r'(스크럽)', r'\b(the scrub|scrub tech)\b'
    if sub.startswith('Pediatric'): return r'(소아 ?간호사)', r'\b(peds nurse|pediatric nurse)\b'
    return r'(환자분이|환자분께|환자분은|환자가)', r'\b(the patient|she|her)\b(?!.*\byou\b)'
cnt={k:[0,0] for k in MARK}; where={k:[] for k in MARK}
pos=collections.Counter(); dec=collections.Counter(); bw=collections.Counter()
stem=collections.Counter(); swhere=collections.defaultdict(list)
fa=collections.Counter(); fd=collections.Counter(); tell=[]; tell2=[]; role=[]; lenv=[]; noshort=[]
n=0
for si,s in enumerate(d['situations']):
    c=canon[s['title']]; sub=c['persona']['sub']
    for j,x in enumerate(s['sentences']):
        n+=1; k=f'{si}.{j}'; ko=x['ko']; dk=x['distractorsKo']
        for m,r in MARK.items():
            if re.search(r,ko): cnt[m][0]+=1
            for i,t in enumerate(dk):
                if re.search(r,t): cnt[m][1]+=1; where[m].append(f'{k}/{i+1}')
        fa[form(ko)]+=1
        for t in dk: fd[form(t)]+=1
        fk=form(ko)
        if fk in ('약속','요청') and all(form(t)=='상태' for t in dk): tell.append(k)
        if fk in ('약속','요청') and all(form(t)!=fk for t in dk): tell2.append(k)
        rk,_=LROLE(sub)
        for i,t in enumerate(dk):
            if re.search(rk,t) and not re.search(rk,ko): role.append((k,sub,f'오답{i+1}',t))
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
        rk,re_en=LROLE(sub)
        if sub[0].isdigit(): re_en=r'\b(the patient)\b'
        if re.search(rk,l.get('ko') or '') or re.search(re_en,l['en'],re.I): role.append((f'{si}.order{li+1}',sub,'order',l['en']+' / '+(l.get('ko') or '')))
print('sentences',n)
print('표지 (정답 ko 문장 수 / 오답 칸 수):')
for m,(a,b) in cnt.items(): print(f'  {m}: {a} / {b}' + (f'   {where[m]}' if VERB else ''))
print('문형 정답:',dict(fa),' 오답 칸:',dict(fd))
print(f'문형 단서(정답 약속·요청인데 오답 둘 다 상태·일반론 — 지시문 정의): {len(tell)} {tell}')
print(f'  (넓게: 오답 둘 다 정답과 다른 문형 {len(tell2)} {tell2})')
print('역할어(대화 상대를 3인칭으로?):'); [print('  ',r) for r in role]
print('길이 규칙 V20 위반:',len(lenv),lenv)
print('오답 둘 다 정답보다 긺(한쪽은 정답 길이 이하 규칙 위반):',len(noshort),noshort)
print('빈칸 정답 위치(1~4칸):',[pos[i] for i in (1,2,3,4)])
print('decoy 2회 이상:',sorted([(k,v) for k,v in dec.items() if v>=2],key=lambda x:-x[1]))
print('빈칸 오답 3회 이상:',sorted([(k,v) for k,v in bw.items() if v>=3],key=lambda x:-x[1]))
print('W19(어간) 상위:',stem.most_common(12))
over=[(t,c,swhere[t]) for t,c in stem.items() if c>(7 if re.match(r'^(무엇|어디|언제|누가|누구|왜|어떻|몇|얼마|[0-9]|한|두|세|네|다섯)',t) else 5)]
print('W19 초과:',over)
