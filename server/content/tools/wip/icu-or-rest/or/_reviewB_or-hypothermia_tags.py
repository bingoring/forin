# 오답 두 칸의 모양(검토 B 손 판정 — 저작자 kinds 파일이 없어 224칸을 직접 매김).
# S 같은 틀·세부·참인 다른 이유·덜 안심되는 상태 / W 더 엄격·넓은 범위 / P 앞 단계(준비) / N 뒤 단계 / F 사실(정답 틀을 버린 진술)
# BEFORE의 FF는 저작자 notes의 29문장과 같아야 한다(아래 assert).
# K = 관형절 앞 단계 꼴(「~할 X를 꺼낼게요」류) 칸, T = 「~도록」 앞 단계 칸. AFTER = BEFORE에 prop*.py의 shape를 덮은 것.
import os,sys,glob,importlib,collections
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W)
_B='''0.0 PF 0.1 PF 0.2 SF 0.3 PS 0.4 FF 0.5 SF
1.0 PP 1.1 SF 1.2 PS 1.3 PF 1.4 SS 1.5 PF
2.0 PS 2.1 FF 2.2 PS 2.3 SP 2.4 PP 2.5 SS
3.0 PS 3.1 SS 3.2 FF 3.3 PF 3.4 PF 3.5 FF
4.0 PS 4.1 FF 4.2 PS 4.3 SS 4.4 PS 4.5 NS
5.0 PS 5.1 FF 5.2 SS 5.3 SS 5.4 SS 5.5 SS
6.0 FF 6.1 PP 6.2 PF 6.3 PP 6.4 SS
7.0 PS 7.1 SF 7.2 PS 7.3 PF 7.4 FF
8.0 SF 8.1 PP 8.2 PF 8.3 FF 8.4 SS
9.0 FF 9.1 PS 9.2 PS 9.3 PS 9.4 SF 9.5 FS
10.0 PS 10.1 FF 10.2 PS 10.3 PS 10.4 FF
11.0 SS 11.1 PF 11.2 PS 11.3 PS 11.4 PF
12.0 FF 12.1 FF 12.2 PS 12.3 FF 12.4 SP
13.0 FF 13.1 PS 13.2 PS 13.3 FF 13.4 PP
14.0 FF 14.1 FF 14.2 PS 14.3 SS 14.4 FF
15.0 FF 15.1 PF 15.2 FF 15.3 SS 15.4 PF
16.0 FF 16.1 PF 16.2 PF 16.3 FF 16.4 PF
17.0 FF 17.1 PF 17.2 PF 17.3 SS 17.4 PS
18.0 SS 18.1 PF 18.2 FF 18.3 SS 18.4 FF
19.0 SS 19.1 PF 19.2 SS 19.3 FF 19.4 FF
20.0 SS 20.1 PF 20.2 PF 20.3 SS 20.4 PF'''.split()
BEFORE=dict(zip(_B[0::2],_B[1::2]))
AUTHOR_FF='0.4 2.1 3.2 3.5 4.1 5.1 6.0 7.4 8.3 9.0 10.1 10.4 12.0 12.1 12.3 13.0 13.3 14.0 14.1 14.4 15.0 15.2 16.0 16.3 17.0 18.2 18.4 19.3 19.4'.split()
K_BEFORE=set('''0.0/1 0.3/1 1.0/1 1.3/1 2.0/1 2.2/1 2.3/2 3.3/1 4.0/1 4.2/1 4.4/1 4.5/1 5.0/1 6.1/2 6.3/1 6.3/2 7.0/1 7.2/1 8.1/1 8.2/1
9.1/1 9.2/1 9.3/1 10.0/1 10.2/1 10.3/1 11.1/1 11.3/1 11.4/1 12.2/1 12.4/2 13.1/1 13.2/1 13.4/1 13.4/2 14.2/1 15.4/1 16.2/1 16.4/1 17.4/1
20.1/1 20.2/1 20.4/1'''.split())
T_BEFORE=set('15.1/1 16.1/1 17.1/1 17.2/1 19.1/1'.split())
CRISIS=set(range(15,21))
def key(k): return tuple(map(int,k.split('.')))
def props():
    P={}
    for p in sorted(glob.glob(os.path.join(W,'_reviewB_or-hypothermia_prop*.py'))):
        m=importlib.import_module(os.path.splitext(os.path.basename(p))[0]); P.update(m.P)
    return P
def after(P=None):
    P=props() if P is None else P
    A=dict(BEFORE); K=set(K_BEFORE); T=set(T_BEFORE)
    for k,v in P.items():
        A[k]=v['shape']
        for f,i in (('d0',1),('d1',2)):
            if f in v: K.discard(f'{k}/{i}'); T.discard(f'{k}/{i}')
        for c in v.get('newK',()): K.add(c)
    return A,K,T
def summary(D):
    ff=sorted([k for k,v in D.items() if v=='FF'],key=key)
    cells=collections.Counter(c for v in D.values() for c in v)
    pc=[k for k,v in D.items() for c in v if c=='P']
    crisis=[k for k in pc if key(k)[0] in CRISIS]
    two=sorted([k for k,v in D.items() if v=='PP'],key=key)
    return ff,pc,crisis,two,cells
assert sorted(AUTHOR_FF,key=key)==summary(BEFORE)[0], (set(AUTHOR_FF)^set(summary(BEFORE)[0]))
if __name__=='__main__':
    A,K,T=after()
    for name,D,k,t in (('전',BEFORE,K_BEFORE,T_BEFORE),('후',A,K,T)):
        ff,pc,crisis,two,cells=summary(D)
        print(f'[{name}] 사실 둘 {len(ff)} {ff}')
        print(f'      P칸 {len(pc)} (위기 15~20 {len(crisis)}) · 두 칸 P {two} · 칸 {dict(cells)}')
        print(f'      관형절 앞 단계 칸 {len(k)} · 「~도록」 칸 {len(t)} {sorted(t)}')
