# 형제 메아리: 새(바뀐) 오답 ko가 같은 상황의 다른 정답 ko·tagline(정본)과 겹치는지(글자 2-gram Jaccard)
import yaml,re,os
W=os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
ROOT=os.path.abspath(os.path.join(W,'../../..'))
src=yaml.safe_load(open('or-positioning.yaml')); aft=yaml.safe_load(open('_reviewB_or-positioning_after.yaml'))
canon={x['title']:x for x in yaml.safe_load(open(os.path.join(ROOT,'../nurse/topics/or.yaml'))) if x.get('theme')=='or-positioning'}
def bg(s): s=re.sub(r'\s|[.,!?—·~]','',s); return {s[i:i+2] for i in range(len(s)-1)}
def jac(a,b): A,B=bg(a),bg(b); return len(A&B)/max(1,len(A|B))
rows=[]
for si,(s,t) in enumerate(zip(src['situations'],aft['situations'])):
    answers=[(f'{si}.{j}',x['ko']) for j,x in enumerate(t['sentences'])]
    answers+= [(f'{si}.ord{i+1}',l.get('ko') or '') for i,l in enumerate(t['order']['lines'])]
    for j,(x,y) in enumerate(zip(s['sentences'],t['sentences'])):
        for i in (0,1):
            if x['distractorsKo'][i]==y['distractorsKo'][i]: continue
            dd=y['distractorsKo'][i]
            for k,a in answers:
                if k==f'{si}.{j}': continue
                v=jac(dd,a)
                if v>=0.3: rows.append((round(v,2),f'{si}.{j} d{i+1}',dd,k,a))
for r in sorted(rows,reverse=True): print(r)
print('n',len(rows))
