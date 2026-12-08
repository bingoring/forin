# 오답 두 칸 모양(검토 B 재판정). S 같은 틀·세부·전달 방식·묻는 길·덜 안심되는 상태·참인 다른 이유 / W 더 엄격한 범위
# / P 앞 단계 / N 뒤 단계 / F 사실(정답 틀을 버린 일반 진술).
# BEFORE = 저작자 _kinds_or-esu-grounding_B.json(a·v·q·s→S, p→P, f→F)을 옮기고 아래 AUDIT으로 바로잡은 것.
# AFTER = BEFORE에 제안(prop*.py)의 shape를 덮은 것.
import json,os,glob,importlib,sys
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W)
_raw=json.load(open(os.path.join(W,'_kinds_or-esu-grounding_B.json')))
MAP={'a':'S','v':'S','q':'S','s':'S','p':'P','f':'F'}
BEFORE={k:''.join(MAP[c] for c in v[0]) for k,v in _raw.items()}
AUDIT={
 '3.4':'FF',  # 저작자 sf — 오답1 「경보가 울리면 사용을 멈추고 점검합니다」도 정답 틀(이상 없으면 진행)을 버린 일반 진술
 '2.5':'SP',  # 저작자 fp — 오답1 「눈으로 천천히 훑어보세요」는 같은 요청 틀에서 방법만 바꾼 말(사실문 아님)
 '3.0':'SF',  # 저작자 pf — 오답1은 확인 대상만 바꾼 같은 틀
 '3.1':'SF',  # 저작자 pf — 오답1은 정답 확인 + 전원 켜기(같은 틀에 하나 더함)
 '3.5':'SS',  # 저작자 vp — 오답2는 기록 + 한 번 더 보기(같은 틀에 하나 더함)
}
BEFORE.update(AUDIT)
def after():
    A=dict(BEFORE)
    for p in sorted(glob.glob(os.path.join(W,'_reviewB_or-esu-grounding_prop*.py'))):
        m=importlib.import_module(os.path.splitext(os.path.basename(p))[0])
        for k,v in m.P.items():
            if 'shape' in v: A[k]=v['shape']
    return A
def ff(d): return sorted([k for k,v in d.items() if v=='FF'],key=lambda k:tuple(map(int,k.split('.'))))
if __name__=='__main__':
    A=after()
    print('사실 둘 전',len(ff(BEFORE)),ff(BEFORE))
    print('사실 둘 후',len(ff(A)),ff(A))
