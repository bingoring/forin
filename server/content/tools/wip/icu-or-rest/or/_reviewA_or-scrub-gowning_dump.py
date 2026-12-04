import yaml, json, sys
W='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch10-ff4f44/server/content/tools/wip/icu-or-rest/or'
d=yaml.safe_load(open(f'{W}/or-scrub-gowning.yaml'))
b=yaml.safe_load(open(f'{W}/base-or-scrub-gowning.yaml'))
inn=json.load(open(f'{W}/in-or-scrub-gowning.json'))
mode=sys.argv[1]
if mode=='words':
    # which sentences use each word
    use={}
    for si,s in enumerate(d['situations']):
        for j,se in enumerate(s['sentences']):
            for w in se.get('words',[]): use.setdefault(w,[]).append(f'{si}.{j}')
    bw={w['id']:w for w in b['words']}
    for w in d['words']:
        chips='|'.join('+'.join(x) for x in w['chips'])
        old=bw.get(w['id'])
        diff=''
        if old:
            dd=[k for k in ['en','ko','ipa','icon','example'] if old.get(k)!=w.get(k)]
            if dd: diff=' CHG:'+','.join(f"{k}[{old.get(k)}]" for k in dd)
        else: diff=' NEW'
        print(f"{w['id']} | {w['en']} | {w['ko']} | {w['ipa']} | icon {w['icon']} | tag {w['tag']}{diff}")
        print(f"   ex: {w['example']} / {w['exKo']}")
        print(f"   cue: {w['cue']}")
        print(f"   dEn: {w['distractorsEn']}  dKo: {w['distractorsKo']}  chips: {chips}  decoy: {w['decoyChips']}  used: {use.get(w['id'])}")
elif mode=='sents':
    for si,s in enumerate(d['situations']):
        i=inn['situations'][si] if 'situations' in inn else inn[si]
        print(f"=== {si} {s['title']}")
        for j,se in enumerate(s['sentences']):
            kp='KP ' if se['en'] in i.get('keyPhrases',[]) else '   '
            print(f" {kp}{si}.{j} {se['en']} | {se['ko']} | {' / '.join(se['chunks'])} | {se['words']} | g{se['goal']}")
elif mode=='nuance':
    for si,s in enumerate(d['situations']):
        print(f"=== {si} {s['title']}")
        for n in s.get('nuance',[]):
            print(yaml.safe_dump(n,allow_unicode=True,sort_keys=False,width=200))
