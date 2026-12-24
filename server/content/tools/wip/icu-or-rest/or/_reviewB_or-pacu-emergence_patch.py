# 새 값 적용 → _reviewB_or-pacu-emergence_after.yaml. 대상 or-pacu-emergence.yaml은 읽기만 한다.
# 바탕(base2) = 대상 + A §5-1(비KP 18문장 en·ko·chunks·words)·§5-1 끝/§5-2(ko 11)·§5-4(why 14). en이 바뀔 KP 9문장은 옛 값 그대로.
# P: d0 d1 blank(틀린 보기 셋, 정답은 원래 칸) answer(정답 낱말이 문장에서 사라졌을 때만) decoy why icon tag + c(사유) + shape{d0,d1}. note만 있는 문장은 en이 바뀔 KP.
# ORD: lines{i:{en,ko,note,icon}} why ko + c + src.
import yaml,re,copy,sys,os,importlib,glob
W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); os.chdir(W); T='or-pacu-emergence'
S=importlib.import_module(f'_reviewB_{T}_seed')
CLS=('안전','정답둘','기타','새문장')
def load():
    P={};O={}
    for p in sorted(glob.glob(os.path.join(W,f'_reviewB_{T}_prop*.py'))):
        m=importlib.import_module(os.path.splitext(os.path.basename(p))[0])
        for k in getattr(m,'ORD',{}): assert k not in O,k
        O.update(getattr(m,'ORD',{}))
        for k,v in m.P.items():  # 같은 문장은 필드가 겹치지 않을 때만 합친다
            t=P.setdefault(k,{}); f=set(v)-{'c','shape'}; assert not f&set(t),(k,f&set(t))
            for a,b in v.items():
                if a in ('c','shape'): t.setdefault(a,{}).update(b)
                else: t[a]=b
    return P,O
F=('d0','d1','blank','decoy','why','icon','tag')
def ln(s): return len(re.sub(r'\s','',s))
def build(P,O):
    orig=yaml.safe_load(open(f'{T}.yaml')); base=S.overlay(copy.deepcopy(orig))
    # V17: ko만 바뀐 문장을 예문으로 쓰는 카드의 exKo(검사가 실패하는 값만 넣는다)
    for a,b in zip(orig['situations'],base['situations']):
        for x,y in zip(a['sentences'],b['sentences']):
            if x['ko']!=y['ko']:
                for w in base['words']:
                    if w.get('example')==y['en'] and w.get('exKo')==x['ko']: w['exKo']=y['ko']
    d=copy.deepcopy(base)
    for k,v in P.items():
        si,j=map(int,k.split('.')); x=d['situations'][si]['sentences'][j]
        if 'note' in v:
            assert k in S.FROZEN and set(v)=={'note'},k; continue
        assert k not in S.FROZEN,(k,'en이 바뀔 KP는 note만')
        fs=[f for f in F if f in v]; assert fs and set(v['c'])==set(fs),(k,set(v['c'])^set(fs))
        for f in fs: assert v['c'][f][0] in CLS and v['c'][f][1],(k,f)
        assert set(v.get('shape',{}))=={f for f in fs if f in ('d0','d1')},(k,'shape')
        dk=list(x['distractorsKo'])
        for f,i in (('d0',0),('d1',1)):
            if f in v: assert v[f]!=dk[i],(k,f); dk[i]=v[f]
        x['distractorsKo']=dk
        if 'blank' in v:
            old=[o['en'] for o in x['blank']['options']]; i=old.index(x['blank']['answer']); a=v.get('answer',x['blank']['answer'])
            ops=list(v['blank']); assert len(ops)==3,k; ops.insert(i,a); assert ops!=old,k; x['blank']={'answer':a,'options':[{'en':o} for o in ops]}
        for f in ('decoy','why','icon','tag'):
            if f in v: assert v[f]!=x[f],(k,f); x[f]=v[f]
    for i,v in O.items():
        o=d['situations'][i]['order']; assert v['c'][0] in CLS and v['src'] in ('A','B','AB')
        for li,ch in v.get('lines',{}).items():
            for f,val in ch.items(): assert val!=o['lines'][li].get(f),(i,li,f,val)
            o['lines'][li].update(ch)
        for f in ('why','ko'):
            if f in v: assert v[f]!=o[f],(i,f); o[f]=v[f]
    return orig,base,d
if __name__=='__main__':
    sys.path.insert(0,os.path.abspath(os.path.join(W,'../../..')))
    from verify_lesson_content import NB_ICONS
    P,O=load(); orig,base,d=build(P,O); errs=[]
    for si,s in enumerate(d['situations']):
        for j,x in enumerate(s['sentences']):
            k=f'{si}.{j}'; dk=x['distractorsKo']; ko=x['ko']
            if len(set(dk))!=2 or ko in dk: errs.append((k,'dk dup'))
            if k not in S.FROZEN:
                for t in dk:
                    a,b=ln(ko),ln(t)
                    if abs(a-b)>3 and max(a,b)>1.25*min(a,b): errs.append((k,'V20',t,a,b))
                    if '마취팀' in t: errs.append((k,'마취팀',t))
                if min(ln(t) for t in dk)>ln(ko): errs.append((k,'both longer',ko,ln(ko),dk,[ln(t) for t in dk]))
                if '마취팀' in ko+x['why']+x['tag']: errs.append((k,'마취팀 ko/why/tag'))
            ops=[o['en'] for o in x['blank']['options']]; a=x['blank']['answer']
            if len(set(ops))!=4: errs.append((k,'blank ops'))
            if len(re.findall(r'(?<![A-Za-z])'+re.escape(a)+r'(?![A-Za-z])',x['en']))!=1: errs.append((k,'blank answer not once',a))
            for ch in [x['chunks']]+([S.CH[k]] if k in S.CH else []):
                if x['decoy'] in ch: errs.append((k,'decoy in chunks'))
            if x['decoy'].lower().strip(' ,—') in x['en'].lower(): errs.append((k,'decoy in en',x['decoy']))
            if x['icon'] not in NB_ICONS: errs.append((k,'icon',x['icon']))
            if len(x['tag'])>10: errs.append((k,'tag len'))
        for l in s['order']['lines']:
            if len([w for w in l['en'].split() if re.search(r'\w',w)])>15: errs.append((si,'order >15',l['en']))
            if l['icon'] not in NB_ICONS: errs.append((si,'order icon',l['icon']))
            if '마취팀' in l['ko']: errs.append((si,'order 마취팀'))
        if '마취팀' in s['order']['why']: errs.append((si,'order why 마취팀'))
    for si,(a,b) in enumerate(zip(base['situations'],d['situations'])):
        for f in a:
            if f not in ('sentences','order'): assert a[f]==b[f],(si,f)
        for x,y in zip(a['sentences'],b['sentences']):
            for f in x:
                if f not in ('distractorsKo','blank','decoy','why','icon','tag'): assert x[f]==y[f],(si,f)
    assert base['words']==d['words'] and orig['theme']==d['theme']
    print('errors',len(errs)); [print('  ',e) for e in errs]
    yaml.safe_dump(d,open(f'_reviewB_{T}_after.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
    # 검사용 폴더: 변경 목록(원본 46건 + 이 사본이 더한 v44 필드 변경)과 사본을 나란히 둔다
    V=f'_reviewB_{T}_verify'; os.makedirs(V,exist_ok=True)
    chg=yaml.safe_load(open(f'changes-{T}.yaml')); add=[]
    for a,b in zip(orig['situations'],d['situations']):
        for j,(x,y) in enumerate(zip(a['sentences'],b['sentences'])):
            fs=[f for f in ('en','ko','chunks','words','goal') if x[f]!=y[f]]
            if fs: add.append(dict(kind='sentence',situation=a['title'],index=j,fields=fs,why='검토 A §5-1' if 'en' in fs else '검토 A §5-1·§5-2(ko만)'))
    for x,y in zip(orig['words'],d['words']):
        assert x['id']==y['id'] and all(x[f]==y[f] for f in x if f!='exKo')
        if x.get('exKo')!=y.get('exKo'): add.append(dict(kind='word',id=x['id'],fields=['exKo'],why='예문의 ko가 바뀜(V17)'))
    yaml.safe_dump(dict(theme=T,changes=chg['changes']+add),open(f'{V}/changes-{T}.yaml','w'),allow_unicode=True,sort_keys=False,width=1000)
    open(f'{V}/_reviewB_{T}_after.yaml','w').write(open(f'_reviewB_{T}_after.yaml').read())
    print('더한 변경 목록',len(add),'(문장',len([a for a in add if a['kind']=='sentence']),'· 단어 exKo',len([a for a in add if a['kind']=='word']),')')
    print('문장',len([k for k,v in P.items() if 'note' not in v]),'메모',len([k for k,v in P.items() if 'note' in v]),'order',len(O))
