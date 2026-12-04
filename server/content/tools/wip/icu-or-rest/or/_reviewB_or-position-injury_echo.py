# 형제 메아리: 오답 ko가 같은 상황의 다른 정답 ko와 겹치는지(글자 2-gram Jaccard). 인자 all이면 원본 값도 전부, 아니면 바뀐 칸만.
import yaml,re,sys,os
W=os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
src=yaml.safe_load(open('or-position-injury.yaml')); aft=yaml.safe_load(open('_reviewB_or-position-injury_after.yaml')) if os.path.exists('_reviewB_or-position-injury_after.yaml') else src
ALL=len(sys.argv)>1 and sys.argv[1]=='all'
def bg(s): s=re.sub(r'\s|[.,!?—·~]','',s); return {s[i:i+2] for i in range(len(s)-1)}
def jac(a,b): A,B=bg(a),bg(b); return len(A&B)/max(1,len(A|B))
rows=[]
for si,(s,t) in enumerate(zip(src['situations'],aft['situations'])):
    answers=[(f'{si}.{j}',x['ko']) for j,x in enumerate(t['sentences'])]
    for j,(x,y) in enumerate(zip(s['sentences'],t['sentences'])):
        for i in (0,1):
            if not ALL and x['distractorsKo'][i]==y['distractorsKo'][i]: continue
            dd=y['distractorsKo'][i]
            for k,a in answers:
                if k==f'{si}.{j}': continue
                v=jac(dd,a)
                if v>=0.25: rows.append((round(v,2),f'{si}.{j} d{i}',dd,k,a))
for r in sorted(rows,reverse=True): print(r)
print('n',len(rows))
