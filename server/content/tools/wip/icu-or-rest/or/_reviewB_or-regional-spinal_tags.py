# 오답 두 칸의 모양(검토 B 손 판정, 106문장 212칸). AFTER = BEFORE에 prop*.py의 shape를 덮은 것.
# S 같은 틀·세부·참인 다른 결과·덜 안심되는 상태 / W 더 엄격·넓은 범위 / P 앞 단계(준비) / N 뒤 단계 / F 사실(정답 틀을 버린 진술)
# G 일반론·조직 행동(「침착하게 대응합시다」「역할을 나눕시다」「서로 알립시다」 — 위기에서 정답 행동을 뺀 청유)
# 저작자 notes의 「오답 둘 다 사실문」 8문장(6.2 6.4 9.2 9.4 16.1 16.4 17.2 19.3)은 저작자 기준이 넓다(자리 만들기·일반론까지 사실문으로 셈).
# 손 판정에서 그 8문장은 모두 정답 행동이 빠진 칸(F·G·「자리」 P)만 남은 문장이고, 그 밖에 19.1(위치 사실 둘)·15.4·19.0·19.4(G 둘)도 같은 꼴이다.
import collections
_B='''0.0 SP 0.1 SS 0.2 SS 0.3 SS 0.4 SS 0.5 SS
1.0 SS 1.1 SS 1.2 SF 1.3 SS 1.4 SS
2.0 SP 2.1 SS 2.2 SP 2.3 SF 2.4 SP
3.0 SS 3.1 SF 3.2 SS 3.3 SS 3.4 SF
4.0 SS 4.1 SS 4.2 SS 4.3 SS 4.4 SS
5.0 SS 5.1 SS 5.2 PS 5.3 PS 5.4 PS
6.0 PS 6.1 SS 6.2 FF 6.3 PS 6.4 FF
7.0 SS 7.1 PP 7.2 SF 7.3 SS 7.4 SP
8.0 PF 8.1 SS 8.2 SS 8.3 PS 8.4 SS
9.0 PF 9.1 SS 9.2 FF 9.3 SP 9.4 FF
10.0 SS 10.1 PS 10.2 SS 10.3 SS 10.4 PS
11.0 SS 11.1 SS 11.2 PS 11.3 SS 11.4 SS
12.0 SS 12.1 PS 12.2 SS 12.3 SS 12.4 SS
13.0 SS 13.1 SS 13.2 SS 13.3 SF 13.4 SS
14.0 SS 14.1 SS 14.2 SS 14.3 SS 14.4 SS
15.0 SS 15.1 PG 15.2 FP 15.3 SS 15.4 GG
16.0 SS 16.1 PG 16.2 SS 16.3 WS 16.4 PG
17.0 SS 17.1 PP 17.2 PF 17.3 SS 17.4 PP
18.0 PF 18.1 SS 18.2 SS 18.3 WS 18.4 SS
19.0 GG 19.1 FF 19.2 SS 19.3 GF 19.4 GG
20.0 SS 20.1 SS 20.2 SS 20.3 SP 20.4 SS'''.split()
BEFORE=dict(zip(_B[0::2],_B[1::2]))
assert len(BEFORE)==106
AUTHOR_FF='6.2 6.4 9.2 9.4 16.1 16.4 17.2 19.3'.split()
NOACT=set('FG')  # 정답 행동이 빠진 칸
def noact(sh,k):  # 저작자 기준 「사실문 둘」: 두 칸 모두 F·G이거나, 저작자가 사실문으로 센 「자리 만들기」 P(16.1 16.4 17.2 원본)
    return all(c in NOACT for c in sh)
for k in AUTHOR_FF:
    sh=BEFORE[k]
    assert noact(sh,k) or k in ('16.1','16.4','17.2'),(k,sh)
def after(P):
    A=dict(BEFORE)
    for k,v in P.items(): A[k]=v['shape']
    return A
def key(k): return tuple(map(int,k.split('.')))
def summary(A):
    ff=sorted([k for k,v in A.items() if v=='FF'],key=key)
    na=sorted([k for k,v in A.items() if noact(v,k)],key=key)
    g=sorted([k for k,v in A.items() if 'G' in v],key=key)
    auth=[k for k in AUTHOR_FF if noact(A[k],k) or (A[k]==BEFORE[k])]
    cells=collections.Counter(c for v in A.values() for c in v)
    return f"FF {len(ff)} {ff} · 두 칸 모두 F·G {len(na)} {na} · G 든 문장 {len(g)} {g} · 저작자 8 가운데 그대로 {len(auth)} {auth} · 칸 {dict(sorted(cells.items()))}"
