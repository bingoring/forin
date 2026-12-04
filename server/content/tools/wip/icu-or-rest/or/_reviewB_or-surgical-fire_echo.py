# 새 오답(원본과 다른 칸)과 같은 상황 다른 문장 정답 ko의 글자 두 개짜리 겹침(Jaccard) — 0.3 이상만 출력
import yaml,re
src=yaml.safe_load(open('or-surgical-fire.yaml')); aft=yaml.safe_load(open('_reviewB_or-surgical-fire_after.yaml'))
def bg(s):
    s=re.sub(r'[\s\W]','',s); return {s[i:i+2] for i in range(len(s)-1)}
for si,(s,t) in enumerate(zip(src['situations'],aft['situations'])):
    for j,(x,y) in enumerate(zip(s['sentences'],t['sentences'])):
        for n in (0,1):
            if x['distractorsKo'][n]==y['distractorsKo'][n]: continue
            a=bg(y['distractorsKo'][n])
            for jj,z in enumerate(t['sentences']):
                if jj==j: continue
                b=bg(z['ko']); sc=len(a&b)/max(1,len(a|b))
                if sc>=0.3: print(f'{si}.{j}/{n+1} "{y["distractorsKo"][n]}"  vs {si}.{jj} "{z["ko"]}"  {sc:.2f}')
        # order lines too
    for li,l in enumerate(t['order']['lines']): pass
