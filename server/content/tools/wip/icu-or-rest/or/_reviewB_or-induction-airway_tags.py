# 오답 두 칸의 모양(검토 B). 원본은 저작자 _kinds_or-induction-airway_B.json을 바탕으로 M(덜 안심되는 상태)→S로 옮기고,
# 10.2(오답1 「혈압 커프는 매분 위팔을 조여요」는 사실문)를 FF로 바로잡았다. 지시문의 사실 둘 23문장과 같아야 한다(assert).
# S 같은 틀·세부·덜 안심되는 상태·참인 다른 이유 / W 더 엄격·넓은 범위 / P 앞 단계 / N 뒤 단계 / F 사실(정답 틀을 버린 진술)
import os,sys,glob,importlib,collections,json
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W)
_k=json.load(open(os.path.join(W,'_kinds_or-induction-airway_B.json')))
BEFORE={k:v[0].replace('M','S') for k,v in _k.items()}
BEFORE['10.2']='FF'
INSTR_FF='1.1 1.4 3.1 3.3 6.1 6.3 7.3 8.4 9.1 9.2 10.2 11.3 12.2 12.4 13.2 14.2 14.3 15.3 17.4 17.5 18.2 19.1 20.4'.split()
CRISIS=set(range(15,21))
def key(k): return tuple(map(int,k.split('.')))
def props():
    P={}
    for p in sorted(glob.glob(os.path.join(W,'_reviewB_or-induction-airway_prop*.py'))):
        m=importlib.import_module(os.path.splitext(os.path.basename(p))[0]); P.update(m.P)
    return P
def after(P=None):
    P=props() if P is None else P
    A=dict(BEFORE)
    for k,v in P.items():
        if 'shape' in v: A[k]=v['shape']
    return A
def summary(D):
    ff=sorted([k for k,v in D.items() if v=='FF'],key=key)
    cells=collections.Counter(c for v in D.values() for c in v)
    pc=[k for k,v in D.items() for c in v if c=='P']
    crisis=[k for k in pc if key(k)[0] in CRISIS]
    two=sorted([k for k,v in D.items() if v=='PP'],key=key)
    return ff,pc,crisis,two,cells
assert sorted(INSTR_FF,key=key)==summary(BEFORE)[0],(set(INSTR_FF)^set(summary(BEFORE)[0]))
if __name__=='__main__':
    for name,D in (('전',BEFORE),('후',after())):
        ff,pc,crisis,two,cells=summary(D)
        print(f'[{name}] 사실 둘 {len(ff)} {ff}')
        print(f'      P칸 {len(pc)} (위기 15~20 {len(crisis)}) · 두 칸 P {two} · 칸 {dict(cells)}')
