# md의 JSON 줄만 읽어 새 사본을 만든다(대상: 검토 B의 사본). 그리고 md와 새 사본을 다시 읽어 대조한다.
import yaml,copy,importlib.util
from pathlib import Path
H=Path(__file__).parent; s=importlib.util.spec_from_file_location('a',H/'_reviewB2_or-pacu-emergence_add.py'); a=importlib.util.module_from_spec(s); s.loader.exec_module(a)
d=yaml.safe_load(open(a.SRC)); base=copy.deepcopy(d); its=a.items()
for x in its:
    v,ops,o=a.get(d,x['at']); assert (ops if ops else v)==x['now'],(x,v)
    p=x['at'].split('.')
    if p[-1]=='blank':
        assert o['blank']['answer'] in x['new'] and len(x['new'])==len(ops)
        for q,n in zip(o['blank']['options'],x['new']): q['en']=n
    else:
        t=o
        ks=p[2:]
        for k in ks[:-1]: t=t[int(k)] if isinstance(t,list) else t[k]
        k=int(ks[-1]) if isinstance(t,list) else ks[-1]; t[k]=x['new']
txt=yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1000)
for q in (H/'_reviewB2_or-pacu-emergence_after.yaml',H/'_reviewB2_or-pacu-emergence_verify/_reviewB2_or-pacu-emergence_after.yaml'): q.write_text(txt)
# 대조: 새 사본을 다시 읽어 md 값과 같은지, md에 없는 곳은 B 사본과 같은지
n=yaml.safe_load(open(H/'_reviewB2_or-pacu-emergence_after.yaml'))
def flat(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items(): yield from flat(v,f'{p}.{k}')
    elif isinstance(x,list):
        for i,v in enumerate(x): yield from flat(v,f'{p}[{i}]')
    else: yield p,x
f0,f1=dict(flat(base)),dict(flat(n)); diff=[k for k in set(f0)|set(f1) if f0.get(k)!=f1.get(k)]
ok=sum((lambda v,ops:(ops if ops else v)==x['new'])(*a.get(n,x['at'])[:2]) for x in its)
exp=sum((sum(p!=q for p,q in zip(x['now'],x['new'])) if x['at'].endswith('blank') else 1) for x in its)
print('md 항목',len(its),'새 사본과 같음',ok,'| B 사본과 다른 값',len(diff),'(기대',exp,')')
