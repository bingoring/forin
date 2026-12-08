# 새로 쓴 오답이 같은 상황의 다른 정답 ko·order 줄 ko와 겹치는지(글자 2-gram 자카드) — 0.45 이상을 뽑아 사람이 읽음
import yaml,re,sys
T='or-esu-grounding'
src=yaml.safe_load(open(f'{T}.yaml')); aft=yaml.safe_load(open(f'_reviewB_{T}_after.yaml'))
def g(s):
    s=re.sub(r'[\s.,?!]','',s); return {s[i:i+2] for i in range(len(s)-1)}
def J(a,b):
    A,B=g(a),g(b); return len(A&B)/max(1,len(A|B))
TH=float(sys.argv[1]) if len(sys.argv)>1 else 0.45
n=0
for si,(s0,s1) in enumerate(zip(src['situations'],aft['situations'])):
    others=[(f'{si}.{j}',x['ko']) for j,x in enumerate(s1['sentences'])]+[(f'{si}.order{i+1}',l.get('ko') or '') for i,l in enumerate(s1['order']['lines'])]
    for j,(x0,x1) in enumerate(zip(s0['sentences'],s1['sentences'])):
        for i,(a,b) in enumerate(zip(x0['distractorsKo'],x1['distractorsKo'])):
            if a==b: continue
            for k,o in others:
                if k==f'{si}.{j}': continue
                v=J(b,o)
                if v>=TH: n+=1; print(f'{si}.{j}/{i+1} {b} ~ {k} {o} ({v:.2f})')
print('pairs',n)
