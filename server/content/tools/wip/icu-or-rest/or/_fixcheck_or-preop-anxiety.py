import yaml, collections, sys
T='or-preop-anxiety'
P=yaml.safe_load(open(f'{T}.pre-fix.yaml',encoding='utf-8')); B=yaml.safe_load(open(f'_reviewB_{T}_after.yaml',encoding='utf-8')); F=yaml.safe_load(open(f'{T}.yaml',encoding='utf-8'))
out=[]
def tag(p,b,f):
    if f==p: return None
    return 'B' if f==b else ('B→A' if b!=p else 'A')
cnt=collections.Counter()
# 단어
PW={w['id']:w for w in P['words']}; FW={w['id']:w for w in F['words']}
for wid in PW:
    if wid not in FW: out.append(f'[A] 단어 삭제 {wid} ({PW[wid]["en"]} {PW[wid]["ko"]})'); cnt['단어 삭제']+=1
for wid,w in FW.items():
    p=PW[wid]
    for k in w:
        if w[k]!=p.get(k): out.append(f'[A] 단어 {wid}.{k}: {p.get(k)!r} -> {w[k]!r}'); cnt['단어 필드']+=1
# 상황
for i,(ps,bs,fs) in enumerate(zip(P['situations'],B['situations'],F['situations'])):
    for k,(p,b,f) in enumerate(zip(ps['sentences'],bs['sentences'],fs['sentences'])):
        for fld in p:
            t=tag(p[fld],b[fld],f[fld])
            if t:
                out.append(f'[{t}] 문장 {i}.{k}.{fld}: {p[fld]!r} -> {f[fld]!r}'); cnt[f'문장.{fld}.{t}']+=1
    for pn,bn,fn in zip(ps['nuance'],bs['nuance'],fs['nuance']):
        assert pn['kind']==fn['kind']
        for fld in set(pn)|set(fn):
            t=tag(pn.get(fld),bn.get(fld),fn.get(fld))
            if t:
                out.append(f'[{t}] 뉘앙스 {i}:{pn["kind"]}.{fld}: {pn.get(fld)!r} -> {fn.get(fld)!r}'); cnt[f'뉘앙스.{pn["kind"]}.{t}']+=1
    po,bo,fo=ps['order'],bs['order'],fs['order']
    for fld in po:
        if fld=='lines':
            for j,(pl,bl,fl) in enumerate(zip(po['lines'],bo['lines'],fo['lines'])):
                for g in pl:
                    t=tag(pl[g],bl[g],fl[g])
                    if t: out.append(f'[{t}] order {i} 줄{j+1}.{g}: {pl[g]!r} -> {fl[g]!r}'); cnt[f'order.{t}']+=1
        else:
            t=tag(po[fld],bo[fld],fo[fld])
            if t: out.append(f'[{t}] order {i}.{fld}: {po[fld]!r} -> {fo[fld]!r}'); cnt[f'order.{fld}.{t}']+=1
    for fld in ps:
        if fld not in('sentences','nuance','order') and ps[fld]!=fs[fld]: out.append(f'[?] 상황 {i}.{fld}')
open(f'_fixcheck_{T}.txt','w',encoding='utf-8').write('\n'.join(out)+'\n\n'+'집계: '+str(dict(cnt))+'\n')
print(len(out)); print(dict(cnt))
