import yaml,os
D=os.path.dirname(os.path.abspath(__file__))
a=yaml.safe_load(open(os.path.join(D,'or-scrub-gowning.pre-fix.yaml')));b=yaml.safe_load(open(os.path.join(D,'or-scrub-gowning.yaml')))
out=[]
def walk(x,y,p,ctx):
    if isinstance(x,dict) and isinstance(y,dict):
        for k in list(x)+[k for k in y if k not in x]:
            if k not in x: out.append(f'{ctx}{p}/{k}: (없음) -> {y[k]!r}')
            elif k not in y: out.append(f'{ctx}{p}/{k}: {x[k]!r} -> (삭제)')
            else: walk(x[k],y[k],p+'/'+str(k),ctx)
    elif isinstance(x,list) and isinstance(y,list) and len(x)==len(y):
        for i,(u,v) in enumerate(zip(x,y)): walk(u,v,p+f'[{i}]',ctx)
    elif x!=y: out.append(f'{ctx}{p}: {x!r} -> {y!r}')
wa={w['id']:w for w in a['words']}; wb={w['id']:w for w in b['words']}
for i in wa:
    if i not in wb: out.append(f'단어 {i} (삭제)')
for i in wa:
    if i in wb: walk(wa[i],wb[i],'','단어 '+i+' ')
for si,(sa,sb) in enumerate(zip(a['situations'],b['situations'])):
    for j,(x,y) in enumerate(zip(sa['sentences'],sb['sentences'])): walk(x,y,'',f'S{si}.{j} ')
    for k,(x,y) in enumerate(zip(sa['nuance'],sb['nuance'])): walk(x,y,'',f'S{si} nuance[{k}]({x["kind"]}) ')
    walk(sa['order'],sb['order'],'',f'S{si} order ')
open(os.path.join(D,'_fixcheck_or-scrub-gowning.txt'),'w').write('\n'.join(out)+'\n'); print(len(out))
