import yaml, itertools
W='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools/wip/icu-or-rest/or'
d=yaml.safe_load(open(f'{W}/or-preop-special-age.yaml'))
for w in d['words']:
    ans=[c for p in w['chips'] for c in p]
    if len(ans)<2: continue
    pieces=ans+w['decoyChips']
    target=''.join(ans).lower()
    outs=set()
    for n in range(max(1,len(ans)-1), len(ans)+2):
        for perm in itertools.permutations(range(len(pieces)),n):
            if not any(i>=len(ans) for i in perm): continue
            s=''.join(pieces[i] for i in perm).lower()
            # near-target: same first 2 letters and length within 2
            if s!=target and abs(len(s)-len(target))<=2 and s[:2]==target[:2]:
                outs.add(s)
    print(w['id'], target, sorted(outs)[:40])
