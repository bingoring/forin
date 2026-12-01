import yaml, json, re
W = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools/wip/icu-or-rest/or'
T = 'or-preop-meds'
d = yaml.safe_load(open(f'{W}/{T}.yaml'))
base = yaml.safe_load(open(f'{W}/base-{T}.yaml'))
inj = json.load(open(f'{W}/in-{T}.json'))
insit = {s['title']: s for s in inj['situations']}
bw = {w['id']: w for w in base['words']}
uses = {}
for si, s in enumerate(d['situations']):
    for ji, x in enumerate(s['sentences']):
        for wid in x.get('words', []):
            uses.setdefault(wid, []).append(f'{si}.{ji}')
nuses = {}
for si, s in enumerate(d['situations']):
    for ni, n in enumerate(s.get('nuance', [])):
        for wid in n.get('words', []):
            nuses.setdefault(wid, []).append(f'{si}n{ni}{n["kind"][0]}')

# ---- words
out = open(f'{W}/_reviewA_{T}_words.txt', 'w')
def L(s=''): out.write(s + '\n')
for w in d['words']:
    b = bw.get(w['id'])
    chg = ''
    if b is None:
        chg = '[NEW]'
    else:
        for k in ['en', 'ko', 'ipa', 'icon', 'example']:
            if b.get(k) != w.get(k):
                chg += f'[{k}: {b.get(k)!r}->{w.get(k)!r}]'
    L(f"{w['id']} | {w['en']} | ko={w['ko']} | {w['ipa']} | icon={w['icon']} | tag={w['tag']} {chg}")
    L(f"   ex: {w['example']} / {w['exKo']}")
    L(f"   cue: {w['cue']}")
    L(f"   dEn={w['distractorsEn']} dKo={w['distractorsKo']} chips={w['chips']} decoy={w['decoyChips']}")
    L(f"   used: {uses.get(w['id'])} nuance: {nuses.get(w['id'])}")
removed = [i for i in bw if i not in {w['id'] for w in d['words']}]
L(f'REMOVED({len(removed)}): {removed}')
L(f'COUNT words={len(d["words"])} base={len(base["words"])}')
out.close()

# ---- sentences
out = open(f'{W}/_reviewA_{T}_sents.txt', 'w')
bsit = {s['title']: s for s in base['situations']}
for si, s in enumerate(d['situations']):
    ins = insit[s['title']]
    L(f"=== {si} {s['title']}  [{ins['role']}] room={ins.get('room')}")
    L(f"  tagline: {ins['tagline']}")
    L(f"  brief: {ins['brief']}")
    L(f"  goals: {ins['goals']}")
    kps = ins['keyPhrases']
    bs = bsit[s['title']]['sentences']
    for ji, x in enumerate(s['sentences']):
        b = bs[ji] if ji < len(bs) else {}
        diff = ''
        for k in ['en', 'ko', 'chunks', 'words', 'goal']:
            if b.get(k) != x.get(k):
                diff += f' [{k}: {b.get(k)} -> {x.get(k)}]'
        kp = 'KP' if x['en'] in kps else '  '
        L(f"{si}.{ji} {kp} g{x['goal']} {x['en']}")
        L(f"    ko: {x['ko']}")
        L(f"    chunks: {' / '.join(x['chunks'])}")
        L(f"    words: {x['words']}{diff}")
        L(f"    v46: tag={x.get('tag')} icon={x.get('icon')} decoy={x.get('decoy')!r} blank={x.get('blank',{}).get('answer')!r} opts={[o['en'] for o in x.get('blank',{}).get('options',[])]}")
        L(f"    dKo: {x.get('distractorsKo')}")
        L(f"    why: {x.get('why')}")
    o = s.get('order')
    if o:
        L(f"  ORDER ko={o.get('ko')} why={o.get('why')}")
        for ln in o['lines']:
            L(f"    - {ln['en']} | {ln.get('ko')} | {ln.get('note')}")
out.close()

# ---- nuance
out = open(f'{W}/_reviewA_{T}_nuance.txt', 'w')
for si, s in enumerate(d['situations']):
    L(f"=== {si} {s['title']}")
    for ni, n in enumerate(s.get('nuance', [])):
        k = n['kind']
        L(f"-- n{ni} {k} words={n.get('words')}")
        if k == 'slider':
            L(f"   cue: {n['cue']}")
            for i, sc in enumerate(n['scale']):
                L(f"   [{i}]{'*' if i == n['answerAt'] else ' '} ({len(sc)}) {sc}")
            L(f"   why: {n['why']}")
            L(f"   ex: {n.get('example')} / {n.get('exKo')}")
        elif k == 'pair':
            L(f"   pairs: {n['pairs']}  decoys: {n['decoys']}")
            L(f"   why: {n['why']}")
        elif k == 'context':
            L(f"   word={n.get('word')!r} ko={n.get('ko')!r}")
            for i, sc in enumerate(n['scenes']):
                has = (n.get('word') or '').lower() in sc['en'].lower()
                L(f"   [{i}] {'OK ' if sc['ok'] else 'BAD'} {sc['who']} ({sc.get('icon')}) has={has}: {sc['en']}")
                if not sc['ok']:
                    L(f"        fix: {sc.get('fix')}")
            L(f"   why: {n['why']}")
        elif k == 'swap':
            L(f"   who={n['who']} icon={n.get('icon')}")
            L(f"   before={n['before']}")
            for op in n['options']:
                L(f"   {'*' if op == n['answer'] else ' '} {op}  ::  {n['notes'].get(op)}")
            L(f"   ko: {n.get('ko')}")
            L(f"   why: {n['why']}")
        elif k == 'reel':
            L(f"   word={n.get('word')}")
            for sc in n['scenes']:
                L(f"   {sc}")
            L(f"   feels={n.get('feels')} why={n.get('why')}")
        else:
            L(f"   {n}")
out.close()

# ---- pair combos & swap concat
out = open(f'{W}/_reviewA_{T}_combos.txt', 'w')
for si, s in enumerate(d['situations']):
    for ni, n in enumerate(s.get('nuance', [])):
        if n['kind'] == 'pair':
            L(f"=== {si} n{ni} PAIR")
            rights = [p[1] for p in n['pairs']] + list(n['decoys'])
            for p in n['pairs']:
                for r in rights:
                    mark = '==' if r == p[1] else '  '
                    L(f"  {mark} {p[0]} {r}")
        if n['kind'] == 'swap':
            L(f"=== {si} n{ni} SWAP")
            b = n['before']
            L(f"   orig: {b[0]}{b[1]}{b[2]}  (b1 in options: {b[1] in n['options']})")
            for op in n['options']:
                L(f"   {'*' if op == n['answer'] else ' '} {b[0]}{op}{b[2]}")
out.close()
print('ok')
