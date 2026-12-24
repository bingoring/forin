# 새 값 적용 → _reviewB_or-anaphylaxis_after.yaml (+ _proposal.json). 대상 or-anaphylaxis.yaml은 읽기만 한다.
# 문장: d0 d1 blank decoy why icon tag (c에 분류·사유, shape에 고친 뒤 모양). order: lines{i:{en,ko,note,icon}} why ko (c).
import yaml,re,copy,json,sys,os,importlib,glob,collections
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); os.chdir(W)
sys.path.insert(0,os.path.abspath(os.path.join(W,'../../..')))
from verify_lesson_content import NB_ICONS,_ko_stems,_KO_QUESTION_OR_NUMBER
T='or-anaphylaxis'
B=importlib.import_module(f'_reviewB_{T}_base'); AB=importlib.import_module(f'_reviewB_{T}_abase')
def props():
    P={};O={}
    for m in sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(W,f'_reviewB_{T}_prop*.py'))):
        mod=importlib.import_module(m)
        new={k:v for k,v in mod.P.items() if m.endswith('prop5') or k not in AB.SENT}   # A가 en을 바꾼 13문장은 prop5만 쓴다
        for k in new: assert k not in P,k
        P.update(new); O.update(getattr(mod,'ORD',{}))
    return P,O
F=('d0','d1','blank','decoy','why','icon','tag')
CLS={'안전','정답둘','기타'}
def ln(s): return len(re.sub(r'\s','',s))
def v20(ko,t): a,b=ln(ko),ln(t); return abs(a-b)>3 and max(a,b)>1.25*min(a,b)
def main():
    P,ORD=props(); src,base,cadd=AB.build(); d=copy.deepcopy(base); errs=[]; notes=[]
    for k in P: assert k not in B.NEWEN,(k,'en이 바뀌는 문장은 고칠 값을 쓰지 않는다')
    for k,v in P.items():
        si,j=map(int,k.split('.')); x=d['situations'][si]['sentences'][j]
        for f in v['c']: assert f in F and f in v and v['c'][f][0] in CLS,(k,f)
        for f in F:
            if f in v: assert f in v['c'],(k,'사유 없음',f)
        if 'd0' in v or 'd1' in v: assert re.fullmatch(r'[SPNF]{2}',v['shape']),(k,'shape')
        dk=list(x['distractorsKo'])
        for i,f in enumerate(('d0','d1')):
            if f in v: assert v[f]!=dk[i],(k,f); dk[i]=v[f]
        x['distractorsKo']=dk
        if 'blank' in v:
            a,ops=v['blank']; old=[o['en'] for o in x['blank']['options']]
            assert ops!=old,k
            if a!=x['blank']['answer'] and k not in AB.SENT: errs.append((k,'answer changed'))
            if old.index(x['blank']['answer'])!=ops.index(a): errs.append((k,'answer slot moved',old.index(a),ops.index(a)))
            x['blank']={'answer':a,'options':[{'en':o} for o in ops]}
        for f in ('decoy','why','icon','tag'):
            if f in v: assert v[f]!=x[f],(k,f); x[f]=v[f]
    for k,v in ORD.items():
        o=d['situations'][int(k)]['order']; assert v['c'][0] in CLS
        for i,ch in v.get('lines',{}).items():
            for f in list(ch):
                assert f in ('en','ko','note','icon')
                if ch[f]==o['lines'][i].get(f): del ch[f]
            assert ch,(k,i,'바뀐 것 없음'); o['lines'][i].update(ch)
        for f in ('why','ko'):
            if f in v: assert v[f]!=o[f],(k,f); o[f]=v[f]
    st={'old':collections.Counter(),'new':collections.Counter()}; sw=collections.defaultdict(list)
    for si,s in enumerate(d['situations']):
        for j,x in enumerate(s['sentences']):
            k=f'{si}.{j}'; ko=x['ko']; nk=B.NEWKO.get(k,ko); dk=x['distractorsKo']
            if len(set(dk))!=2 or ko in dk or nk in dk: errs.append((k,'오답 중복'))
            if k not in B.NEWEN:
                for which,kk in (('옛 ko',ko),('새 ko',nk)):
                    for t in dk:
                        if v20(kk,t): errs.append((k,'V20',which,t,ln(kk),ln(t)))
                    if min(map(ln,dk))>ln(kk): errs.append((k,'둘 다 정답보다 긺',which,ln(kk),[ln(t) for t in dk]))
            if k in AB.SENT or k in AB.KO: assert nk==ko,(k,'새 ko 어긋남')
            for t in dk:
                for q in _ko_stems(t)-_ko_stems(ko): st['old'][q]+=1; sw[q].append(k)
                for q in _ko_stems(t)-_ko_stems(nk): st['new'][q]+=1
            a=x['blank']['answer']; ops=[o['en'] for o in x['blank']['options']]
            if a not in ops or len(set(ops))!=4: errs.append((k,'blank ops'))
            if len(re.findall(r'(?<![A-Za-z])'+re.escape(a)+r'(?![A-Za-z])',x['en']))!=1: errs.append((k,'빈칸 정답이 en에 한 번이 아님'))
            if x['decoy'] in x['chunks'] or x['decoy'].lower() in x['en'].lower(): errs.append((k,'decoy가 en에 있음',x['decoy']))
            if x['icon'] not in NB_ICONS: errs.append((k,'icon',x['icon']))
            if len(x['tag'])>10: errs.append((k,'tag 길이'))
        for l in s['order']['lines']:
            if len(l['en'].split())>15: errs.append((si,'order 15낱말 넘음',l['en']))
            if l['icon'] not in NB_ICONS: errs.append((si,'order icon',l['icon']))
        if len({l['en'] for l in s['order']['lines']})!=4: errs.append((si,'order 중복'))
    for w,c in st.items():
        for t,n in c.items():
            cap=7 if _KO_QUESTION_OR_NUMBER.match(t) else 5
            if n>cap: errs.append(('W19',w,t,n,sw[t]))
    for si,(a,b) in enumerate(zip(base['situations'],d['situations'])):
        assert {k:v for k,v in a.items() if k not in('sentences','order')}=={k:v for k,v in b.items() if k not in('sentences','order')}
        for x,y in zip(a['sentences'],b['sentences']):
            assert set(x)==set(y)
            for f in x:
                if f not in ('distractorsKo','blank','decoy','why','icon','tag'): assert x[f]==y[f],(si,f)
        assert set(a['order'])==set(b['order'])
    assert {k:v for k,v in base.items() if k!='situations'}=={k:v for k,v in d.items() if k!='situations'}
    print('오류',len(errs)); [print('  ',e) for e in errs]
    print('예외(보고함)',notes)
    yaml.safe_dump(d,open(f'_reviewB_{T}_after.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
    ch=yaml.safe_load(open(f'changes-{T}.yaml')); ch['changes']+=cadd   # 원래 목록은 읽기만
    yaml.safe_dump(ch,open(f'_reviewB_{T}_changes-merged.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
    json.dump({'P':P,'ORD':ORD},open(f'_reviewB_{T}_proposal.json','w'),ensure_ascii=False,indent=1)
    A={k:P.get(k,{}).get('shape',v) for k,v in B.SHAPE0.items()}
    key=lambda k:tuple(map(int,k.split('.')))
    ff=sorted([k for k,v in A.items() if v=='FF'],key=key)
    cr=[k for k,v in A.items() if key(k)[0]>=15 and 'P' in v]
    print('고친 문장',len(P),'· order',len(ORD),f'· 사실 둘 {len(ff)} {ff}')
    print('위기 P 문장',cr,'· 칸',dict(collections.Counter(c for v in A.values() for c in v)))
    print('W19 5 이상:',{t:n for t,n in st['old'].most_common() if n>=5})
if __name__=='__main__': main()
