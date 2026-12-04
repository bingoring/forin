import yaml,json,sys,re,collections
sys.path.insert(0,'../../..')
from verify_lesson_content import _ko_stems,length_tell
T='or-positioning'
d=yaml.safe_load(open(f'{T}.B.yaml',encoding='utf-8'))
kinds=json.load(open(f'_kinds_{T}_B.json'))
ko_only=collections.Counter(); dec=collections.Counter(); bw=collections.Counter()
kc=collections.Counter(); pos=collections.Counter(); ff=[]; end_c=collections.Counter(); end_d=collections.Counter()
ryo_ans=ryo_dk=0
def end(s): 
    s=s.strip().rstrip('.?!')
    return s[-2:]
n=0
for si,s in enumerate(d['situations']):
    for j,x in enumerate(s['sentences']):
        if 'blank' not in x: continue
        n+=1
        key=f'{si}.{j}'
        mine=_ko_stems(x['ko'])
        ko=x['ko']; L=len(re.sub(r'\s','',ko))
        ds=x['distractorsKo']
        lens=[len(re.sub(r'\s','',o)) for o in ds]
        for o in ds:
            for st in _ko_stems(o)-mine: ko_only[st]+=1
            if length_tell(ko,o): print('V20',key,len(re.sub(r'\s','',o)),L,o)
            if o.rstrip('.?!').endswith('니다')!=ko.rstrip('.?!').endswith('니다'): print('END',key,'|',o)
            end_d[end(o)]+=1
        end_c[end(ko)]+=1
        if min(lens)>L: print('LEN-both-longer',key,L,lens)
        dec[x['decoy'].lower()]+=1
        a=x['blank']['answer']
        ops=[o['en'] for o in x['blank']['options']]
        pos[ops.index(a)]+=1
        for o in ops:
            if o!=a: bw[o.lower()]+=1
        k=kinds[key]
        for q in k: kc[q]+=1
        if k==['F','F']: ff.append(key)
        if '려고' in ko: ryo_ans+=1
        ryo_dk+=sum('려고' in o for o in ds)
print('sentences',n)
print('pos',sorted(pos.items()))
print('kinds',dict(kc))
print('both-F',len(ff),ff)
print('ryo ans/dk',ryo_ans,ryo_dk)
print('ko_only>=4',[(k,v) for k,v in ko_only.most_common() if v>=4])
print('top ko_only',ko_only.most_common(8))
print('decoy>=3',[(k,v) for k,v in dec.items() if v>=3])
print('blankwrong>=3',[(k,v) for k,v in bw.items() if v>=3])
print('end ans',end_c.most_common(8)); print('end dk',end_d.most_common(8))
