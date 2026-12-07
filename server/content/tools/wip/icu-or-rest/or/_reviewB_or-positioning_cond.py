# 조건절 표지 셈 — 「~(았/었)으면」(받침 ㅆ + 으면)과 그 밖의 「~면」을 정답 ko와 오답 칸에서 센다. 인자: yaml
import sys,yaml,re
def has_ss_myeon(t):
    for m in re.finditer('으면',t):
        i=m.start()-1
        if i>=0 and 0xAC00<=ord(t[i])<=0xD7A3 and (ord(t[i])-0xAC00)%28==20: return True
    return False
def other_myeon(t):
    t2=re.sub(r'(?<=[가-힣])으면','',t) if False else t
    return bool(re.search(r'[가-힣]면(?=\s|$|[,.?!—])',t)) and not has_ss_myeon(t) and not re.search(r'(려면|으려면)',t)
d=yaml.safe_load(open(sys.argv[1]))['situations']
C={'ss':[0,0],'myeon':[0,0],'na':[0,0],'dwi':[0,0]}; W={'ss':[], 'myeon':[]}
for si,s in enumerate(d):
    for ti,t in enumerate(s['sentences']):
        for j,txt in enumerate([t['ko']]+list(t['distractorsKo'])):
            col=0 if j==0 else 1
            if has_ss_myeon(txt): C['ss'][col]+=1; col and W['ss'].append(f'{si}.{ti}')
            elif other_myeon(txt): C['myeon'][col]+=1; col and W['myeon'].append(f'{si}.{ti}')
            if re.search('고 나면|고 나서',txt): C['na'][col]+=1
            if re.search('뒤에는|뒤에|다음에',txt): C['dwi'][col]+=1
print('「~았/었으면」 정답/오답칸',C['ss'],'· 그 밖 「~면」(려면 제외)',C['myeon'],'· 고 나면/나서',C['na'],'· 뒤에(는)/다음에',C['dwi'])
print(' ss 오답:',W['ss']); print(' 면 오답:',W['myeon'])
