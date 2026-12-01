# prop*.py의 제안을 fix-or-preop-anxiety-B.md로 펼친다(머리말은 _head.md).
import yaml, glob, os, collections
d=yaml.safe_load(open('or-preop-anxiety.yaml'))
NS={'P':{}, 'O':{}, 'SH':{}}
for f in sorted(glob.glob('_reviewB_or-preop-anxiety_prop*.py')):
    exec(open(f).read(), NS)
P,O,SH=NS['P'],NS['O'],NS['SH']
FN={'d1':'오답1','d2':'오답2','blank':'빈칸','decoy':'decoy','tag':'tag','why':'why','icon':'icon'}
cnt=collections.Counter(); byf=collections.defaultdict(collections.Counter)
body=[]
for si,s in enumerate(d['situations']):
    body.append(f"\n### {si}. {s['title']}")
    n0=len(body)
    for j,x in enumerate(s['sentences']):
        key=f'{si}.{j}'
        if key not in P: continue
        it=P[key]
        sh=SH.get(key,'??'); sh2=it.get('shape',sh)
        body.append(f"- **{key}** `{x['en']}` — {x['ko']}  (모양 {sh}→{sh2})")
        for k in ('d1','d2','blank','decoy','tag','why','icon'):
            if k not in it: continue
            v=it[k]; cnt[v['cat']]+=1; byf[FN[k]][v['cat']]+=1
            if k in ('d1','d2'):
                old=x['distractorsKo'][0 if k=='d1' else 1]
                body.append(f"  - {FN[k]} [{v['cat']}] \"{old}\" — {v['why']}")
                body.append(f"    - 새 값: **\"{v['new']}\"**")
            elif k=='blank':
                ob=x['blank']; oo=' / '.join(q['en'] for q in ob['options'])
                body.append(f"  - 빈칸 [{v['cat']}] {oo} (정답 {ob['answer']}) — {v['why']}")
                body.append(f"    - 새 값: answer `{v.get('answer',ob['answer'])}` · {' / '.join(v['new'])}")
            elif k=='decoy':
                body.append(f"  - decoy [{v['cat']}] `{x['decoy']}` — {v['why']}")
                body.append(f"    - 새 값: `{v['new']}`")
            else:
                body.append(f"  - {FN[k]} [{v['cat']}] `{x[k]}` — {v['why']}")
                body.append(f"    - 새 값: `{v['new']}`")
    if si in O:
        it=O[si]; cnt[it['cat']]+=1; byf['order'][it['cat']]+=1
        od=s['order']
        body.append(f"- **order** [{it['cat']}] {it['why']}")
        for idx,ln in sorted(it.get('lines',{}).items()):
            old=od['lines'][idx]
            extra=', '.join(f"{k}: {v}" for k,v in ln.items() if k!='en')
            if 'en' in ln:
                body.append(f"  - {idx+1}줄 \"{old['en']}\" → **\"{ln['en']}\"**" + (f" ({extra})" if extra else ''))
            else:
                body.append(f"  - {idx+1}줄 \"{old['en']}\" — {extra}")
        if 'ko_new' in it: body.append(f"  - 머리말 ko → {it['ko_new']}")
        if 'why_new' in it: body.append(f"  - why → {it['why_new']}")
    if len(body)==n0: body.append("- 고칠 것 없음")
head=open('_reviewB_or-preop-anxiety_head.md').read() if os.path.exists('_reviewB_or-preop-anxiety_head.md') else '# or-preop-anxiety — B 검토 (작성 중)\n'
tot=sum(cnt.values())
summ=f"\n## 고칠 것 — {tot}건 (안전 {cnt['안전']} · 정답 둘 {cnt['정답둘']} · 기타 {cnt['기타']})\n"
summ+=' · '.join(f"{f} {sum(c.values())}(안전 {c['안전']} · 정답둘 {c['정답둘']} · 기타 {c['기타']})" for f,c in byf.items())+'\n'
summ+="\n[안전]·[정답둘]·[기타]의 사유는 **원래 값**에 대한 것이고, 모양은 오답 두 칸(S 같은 틀·세부 / P 앞 단계 / N 뒤 단계 / F 사실) 원본→권고입니다. 빈칸 정답 칸 자리는 원래와 같게 두었습니다(옮긴 빈칸 포함). 값은 전부 사본 `_reviewB_or-preop-anxiety_after.yaml`에 들어 있습니다.\n"
open('fix-or-preop-anxiety-B.md','w').write(head+summ+'\n'.join(body)+'\n')
print(tot, dict(cnt))
