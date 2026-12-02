# 오답 두 칸의 모양(손으로 단 표). S 같은 틀·세부(질문이면 같은 항목을 다른 길로 묻기 포함) / P 앞 단계(정답 동사를 남김) / N 뒤 단계 / F 사실문
import json,yaml,sys,os,importlib
sys.path.insert(0,'.')
_fl=json.load(open('_flags_or-preop-meds_B.json'))
_d=yaml.safe_load(open('or-preop-meds.yaml'))
BEFORE={};_k=0
for _si,_s in enumerate(_d['situations']):
    for _j,_ in enumerate(_s['sentences']):
        BEFORE[f'{_si}.{_j}']='FF' if _fl[_k]=='F' else 'SS'; _k+=1
# 손으로 고친 것: 0.5 오답1 '약국에 들러 볼게요'는 같은 틀(저작자 표는 F) · 3.4·8.4·12.2는 오답 하나가 뒤 단계 약속(~드릴게요)이라 사실문 둘이 아님 · 9.0·20.2는 오답 하나가 사실
BEFORE.update({'0.5':'SF','9.0':'SF','20.2':'SF','3.4':'NF','8.4':'FN','12.2':'FN'})
AFTER=dict(BEFORE)
for _m in ['_reviewB_or-preop-meds_prop1','_reviewB_or-preop-meds_prop2','_reviewB_or-preop-meds_prop3']:
    if os.path.exists(_m+'.py'):
        _mod=importlib.import_module(_m)
        for _k2,_v in _mod.P.items():
            if 'sh' in _v: AFTER[_k2]=_v['sh']
