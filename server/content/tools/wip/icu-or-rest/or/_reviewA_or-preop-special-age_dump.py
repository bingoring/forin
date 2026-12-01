import yaml, json, sys
W='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools/wip/icu-or-rest/or'
d=yaml.safe_load(open(f'{W}/or-preop-special-age.yaml'))
base=yaml.safe_load(open(f'{W}/base-or-preop-special-age.yaml'))
bw={w['id']:w for w in base['words']}
uses={}
for si,s in enumerate(d['situations']):
    for ji,x in enumerate(s['sentences']):
        for wid in x.get('words',[]):
            uses.setdefault(wid,[]).append(f'{si}.{ji}')
out=open(f'{W}/_reviewA_or-preop-special-age_words.txt','w')
def L(s): out.write(s+'\n')
for w in d['words']:
    b=bw.get(w['id'])
    chg=''
    if b is None: chg='[NEW]'
    else:
        for k in ['en','ko','ipa','icon','example']:
            if b.get(k)!=w.get(k): chg+=f'[{k}: {b.get(k)!r}->{w.get(k)!r}]'
    L(f"{w['id']} | {w['en']} | ko={w['ko']} | {w['ipa']} | icon={w['icon']} | tag={w['tag']} {chg}")
    L(f"   ex: {w['example']} / {w['exKo']}")
    L(f"   cue: {w['cue']}")
    L(f"   dEn={w['distractorsEn']} dKo={w['distractorsKo']} chips={w['chips']} decoy={w['decoyChips']}")
    L(f"   used: {uses.get(w['id'])}")
removed=[i for i in bw if i not in {w['id'] for w in d['words']}]
L(f'REMOVED: {removed}')
out.close()
# sentences
out=open(f'{W}/_reviewA_or-preop-special-age_sents.txt','w')
bsit={s['title']:s for s in base['situations']}
for si,s in enumerate(d['situations']):
    L(f"=== {si} {s['title']}")
    bs=bsit[s['title']]['sentences']
    for ji,x in enumerate(s['sentences']):
        b=bs[ji]
        diff=''
        for k in ['en','ko','chunks','words','goal']:
            if b.get(k)!=x.get(k): diff+=f' [{k}: {b.get(k)} -> {x.get(k)}]'
        L(f"{si}.{ji} g{x['goal']} {x['en']}")
        L(f"    ko: {x['ko']}")
        L(f"    chunks: {' / '.join(x['chunks'])}")
        L(f"    words: {x['words']}{diff}")
out.close()
