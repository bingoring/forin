# 형제 메아리: 새(바뀐) 오답 ko가 같은 상황의 다른 정답 ko·tagline과 겹치는지(글자 2-gram Jaccard)
import yaml,re
src=yaml.safe_load(open('or-sterile-field.yaml')); aft=yaml.safe_load(open('_reviewB_or-sterile-field_after.yaml'))
def bg(s): s=re.sub(r'\s|[.,!?—·~]','',s); return {s[i:i+2] for i in range(len(s)-1)}
def jac(a,b): A,B=bg(a),bg(b); return len(A&B)/max(1,len(A|B))
rows=[]
for si,(s,t) in enumerate(zip(src['situations'],aft['situations'])):
    answers=[(f'{si}.{j}',x['ko']) for j,x in enumerate(t['sentences'])]
    tl=t.get('tagline') or {}
    if isinstance(tl,dict) and tl.get('ko'): answers.append((f'{si}.tag',tl['ko']))
    for j,(x,y) in enumerate(zip(s['sentences'],t['sentences'])):
        for i in (0,1):
            if x['distractorsKo'][i]==y['distractorsKo'][i]: continue
            d=y['distractorsKo'][i]
            for k,a in answers:
                if k==f'{si}.{j}': continue
                v=jac(d,a)
                if v>=0.25: rows.append((round(v,2),f'{si}.{j} d{i}',d,k,a))
for r in sorted(rows,reverse=True): print(r)
print('n',len(rows))
