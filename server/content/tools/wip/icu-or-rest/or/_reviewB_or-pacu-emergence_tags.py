# 오답 두 칸의 모양(검토 B). 원본은 저작자의 add_or-pacu-emergence_B_v46_{1,2,3}.yaml(A=행동·상태, F=사실)에서 읽는다.
# 전: A=정답과 같은 행동·상태 꼴, F=사실문. 후: 새로 쓴 칸만 S/P/N/F를 매기고, 그대로 둔 칸은 전 값을 쓴다.
# S 같은 틀·세부·덜 안심되는 상태·참인 다른 이유 / P 앞 단계 / N 뒤 단계 / F 사실(정답 틀을 버린 진술)
import os,sys,glob,importlib,collections,yaml
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); T='or-pacu-emergence'
SRC=yaml.safe_load(open(os.path.join(W,f'{T}.yaml')))
FORM={}
def walk(o):
    if isinstance(o,list):
        if len(o)>=9 and all(isinstance(v,str) for v in o[:9]) and o[5] in ('A','F') and o[7] in ('A','F'):
            FORM[o[4]]=o[5]; FORM[o[6]]=o[7]
        else: [walk(v) for v in o]
    elif isinstance(o,dict): [walk(v) for v in o.values()]
for p in sorted(glob.glob(os.path.join(W,f'add_{T}_B_v46_*.yaml'))): walk(yaml.safe_load(open(p)))
BEFORE={}; MISS=[]
for si,s in enumerate(SRC['situations']):
    for j,x in enumerate(s['sentences']):
        v=[FORM.get(t) for t in x['distractorsKo']]
        if None in v: MISS.append(f'{si}.{j}')
        BEFORE[f'{si}.{j}']=''.join(a or '?' for a in v)
INSTR_FF='0.0 0.2 2.3 5.2 6.0 6.2 7.0 7.1 8.1 10.0 11.0 11.2 13.0 13.3 14.2 17.3 18.1 18.2 18.4 19.0 20.0 20.1 20.3'.split()
def key(k): return tuple(map(int,k.split('.')))
def props():
    return importlib.import_module(f'_reviewB_{T}_patch').load()[0]
def after(P=None):
    P=props() if P is None else P; A=dict(BEFORE)
    for k,v in P.items():
        c=list(A[k])
        for f,i in (('d0',0),('d1',1)):
            if f in v: c[i]=v['shape'][f]
        A[k]=''.join(c)
    return A
def ff(D): return sorted([k for k,v in D.items() if v=='FF'],key=key)
if __name__=='__main__':
    print('모양 못 읽은 문장',MISS)
    print('원본 FF',len(ff(BEFORE)),'지시문과의 차',sorted(set(INSTR_FF)^set(ff(BEFORE)),key=key))
    A=after(); print('후 FF',len(ff(A)),ff(A)); print('칸',collections.Counter(c for v in A.values() for c in v))
