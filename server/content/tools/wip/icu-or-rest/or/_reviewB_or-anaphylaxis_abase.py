# 원본 or-anaphylaxis.yaml(읽기만) 위에 검토 A의 최종 값(_reviewA_…_vals.py, 읽기만)을 얹은 바탕.
# 검토 B의 새 값은 이 바탕 위에 쓴다. 17.3만 코디네이터가 정한 값으로 덮는다. 넣는 것: 13문장 en·chunks·words·ko·why, ko만 바뀌는 문장, 4.2·15.2·17.0 why,
# 그 문장을 예문으로 쓰는 단어 카드의 example·exKo, 쓰는 문장이 없어진 w-disappear 삭제. 나머지 단어·뉘앙스는 넣지 않는다(수정 단계).
import copy,importlib,os,sys,yaml
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); T='or-anaphylaxis'
A=importlib.import_module(f'_reviewA_{T}_vals')
SENT={k:v[1:6] for k,v in A.SENT.items()}   # en, chunks, words, ko, why
SENT['17.3']=("Start chest compressions if systolic is under 50, even with a pulse.",["Start","chest compressions","if systolic is under 50",", even with a pulse","."],
  ['w-chest','w-compression','w-pulse'],"수축기 혈압이 50 아래면, 맥박이 있어도 흉부 압박을 시작하세요.",
  "맥박이 없을 때만이 아니라, 맥박이 있어도 수축기 혈압이 50 아래면 바로 압박을 시작해요. 마취과가 부르면 바로 움직여요.")
KO={**A.KO,**A.KPKO}
WHY={k:A.WHY[k][2] for k in ('4.2','15.2','17.0')}
DROP=['w-disappear']
key=lambda k:tuple(map(int,k.split('.')))
def load(): return yaml.safe_load(open(os.path.join(W,f'{T}.yaml')))
def build():
    src=load(); d=copy.deepcopy(src); add=[]; S=lambda q,k:q['situations'][key(k)[0]]['sentences'][key(k)[1]]
    assert not set(SENT)&set(KO)
    for k in sorted(set(SENT)|set(KO),key=key):
        x=S(d,k); o=S(src,k)
        if k in SENT: x['en'],x['chunks'],x['words'],x['ko'],x['why']=copy.deepcopy(SENT[k])
        else: x['ko']=KO[k]
        assert ''.join(x['chunks']).replace(' ','')==x['en'].replace(' ',''),(k,'chunks')
        fs=[f for f in ('en','ko','chunks','words') if x[f]!=o[f]]
        if fs: add.append({'kind':'sentence','situation':d['situations'][key(k)[0]]['title'],'index':key(k)[1],'fields':fs,'why':'검토 A 반영'+('(17.3은 코디네이터가 정한 값)' if k=='17.3' else '')})
    for k,w in WHY.items(): S(d,k)['why']=w
    for w in list(d['words']):
        if w['id'] in DROP: d['words'].remove(w); add.append({'kind':'word-remove','id':w['id'],'why':'17.3의 새 en에 없고 다른 문장이 쓰지 않음'}); continue
        for k in list(SENT)+list(KO):
            if w.get('example')==S(src,k)['en']:
                en,ko=S(d,k)['en'],S(d,k)['ko']
                if w['example']!=en: add.append({'kind':'word','id':w['id'],'fields':['example'],'why':f'예문으로 쓰는 {k}의 en이 바뀜'})
                w['example'],w['exKo']=en,ko
    return src,d,add
if __name__=='__main__':
    s,d,a=build(); print(len(a)); [print(x) for x in a]
    c=yaml.safe_load(open(os.path.join(W,f'changes-{T}.yaml')))   # 읽기만
    print([ (x.get('id') or (x['situation'],x['index'])) for x in c['changes'] for y in a if (x['kind'],x.get('id'),x.get('situation'),x.get('index'))==(y['kind'],y.get('id'),y.get('situation'),y.get('index'))])
    used={q for s in d['situations'] for x in s['sentences'] for q in x['words']}; print('고아',[w['id'] for w in d['words'] if w['id'] not in used])
