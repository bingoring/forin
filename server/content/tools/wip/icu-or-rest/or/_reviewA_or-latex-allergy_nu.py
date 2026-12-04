import yaml, json, sys
D=yaml.safe_load(open('or-latex-allergy.yaml'))
rng=range(int(sys.argv[1]),int(sys.argv[2]))
for i in rng:
    s=D['situations'][i]
    print(f"=== {i} {s['title']}")
    for n in s.get('nuance',[]):
        k=n['kind']
        if k=='slider':
            print(f" [slider] words={n['words']} answerAt={n['answerAt']}")
            print(f"   cue: {n['cue']}")
            for j,x in enumerate(n['scale']): print(f"   {j}{'*' if j==n['answerAt'] else ' '} {x}")
            print(f"   why: {n['why']}")
            print(f"   ex: {n.get('example')} / {n.get('exKo')}")
        elif k=='pair':
            print(f" [pair] words={n['words']} pairs={n['pairs']} decoys={n['decoys']}")
            print(f"   why: {n['why']}")
        elif k=='context':
            print(f" [context] word={n.get('word')} ko={n.get('ko')} words={n['words']}")
            for sc in n['scenes']:
                print(f"   {'OK ' if sc['ok'] else 'BAD'} [{sc['who']}] {sc['en']}" + (f"\n        fix: {sc['fix']}" if not sc['ok'] else ''))
            print(f"   why: {n['why']}")
        elif k=='swap':
            print(f" [swap] who={n['who']} words={n['words']} answer={n['answer']!r}")
            print(f"   before={n['before']}")
            for o in n['options']: print(f"   {'*' if o==n['answer'] else ' '} {o}  -- {n['notes'].get(o)}")
            print(f"   why: {n['why']}")
            print(f"   ko: {n.get('ko')}")
        else:
            print(json.dumps(n,ensure_ascii=False))
