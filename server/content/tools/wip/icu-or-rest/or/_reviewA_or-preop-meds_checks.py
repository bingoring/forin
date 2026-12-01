import yaml, json, itertools, sys, re
sys.path.insert(0, '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools')
import verify_lesson_content as v
W = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools/wip/icu-or-rest/or'
T = 'or-preop-meds'
d = yaml.safe_load(open(f'{W}/{T}.yaml'))
inj = json.load(open(f'{W}/in-{T}.json'))
insit = {s['title']: s for s in inj['situations']}
out = open(f'{W}/_reviewA_{T}_checks.txt', 'w')
def L(s=''): out.write(s + '\n')

# positions
sl = {0: 0, 1: 0, 2: 0}; sw = {0: 0, 1: 0, 2: 0}; cx = {0: 0, 1: 0, 2: 0}
slider_len = []
for si, s in enumerate(d['situations']):
    for n in s['nuance']:
        if n['kind'] == 'slider':
            sl[n['answerAt']] += 1
            lens = [len(x) for x in n['scale']]
            a = n['answerAt']
            tag = 'mid'
            if lens[a] == max(lens) and lens.count(max(lens)) == 1: tag = 'LONGEST'
            elif lens[a] == max(lens): tag = 'tie-longest'
            elif lens[a] == min(lens) and lens.count(min(lens)) == 1: tag = 'SHORTEST'
            elif lens[a] == min(lens): tag = 'tie-shortest'
            slider_len.append((si, lens, a, tag))
        if n['kind'] == 'swap':
            sw[n['options'].index(n['answer'])] += 1
        if n['kind'] == 'context':
            bad = [i for i, sc in enumerate(n['scenes']) if not sc['ok']]
            cx[bad[0]] += 1
L(f'slider answerAt: {sl}  swap answer idx: {sw}  context bad idx: {cx}')
for x in slider_len:
    L(f'  slider {x}')

# chunks
L('\n=== CHUNKS')
for si, s in enumerate(d['situations']):
    kps = insit[s['title']]['keyPhrases']
    for ji, x in enumerate(s['sentences']):
        kp = 'KP' if x['en'] in kps else '  '
        L(f"{si}.{ji} {kp} {' / '.join(x['chunks'])}")

# cue leakage
L('\n=== CUE LEAK')
for w in d['words']:
    cue = w['cue'].lower()
    for tok in re.findall(r"[a-zA-Z][a-zA-Z0-9'-]*", w['en']):
        if len(tok) >= 2 and tok.lower() in cue:
            L(f"  {w['id']} en={w['en']} cue has {tok}: {w['cue']}")
    if w['ko'] in w['cue']:
        L(f"  {w['id']} cue repeats ko {w['ko']}: {w['cue']}")
    if re.search(r'[A-Za-z]{2,}', w['cue']):
        L(f"  {w['id']} cue has latin: {w['cue']}")

# ko leak of english in distractorsKo / ko
L('\n=== LENGTH (ko/en distractors)')
def nlen(s): return len(s.replace(' ', ''))
for w in d['words']:
    for k, ans in (('distractorsEn', w['en']), ('distractorsKo', w['ko'])):
        for o in w[k]:
            if v.length_tell(ans, o):
                L(f"  {w['id']} {k} {o!r} vs {ans!r}")

# decoy chips: build answer via other route
L('\n=== DECOY CHIPS')
for w in d['words']:
    frags = [f for word in w['chips'] for f in word]
    pool = frags + list(w['decoyChips'])
    target = w['en'].replace(' ', '').lower()
    # check any decoy used in a permutation that builds target
    hit = False
    for r in range(1, min(len(pool), 5) + 1):
        for perm in itertools.permutations(pool, r):
            if ''.join(perm).lower() == target and any(p in w['decoyChips'] for p in perm):
                L(f"  ALT ROUTE {w['id']}: {perm}")
                hit = True
                break
        if hit: break
    for dc in w['decoyChips']:
        if dc.lower() in v.OFFENSIVE_CHIPS:
            L(f"  OFFENSIVE {w['id']} {dc}")
    # 2-3 chip combos offensive
    for r in (2, 3):
        for perm in itertools.permutations(pool, r):
            s_ = ''.join(perm).lower()
            if s_ in v.OFFENSIVE_CHIPS and any(p in w['decoyChips'] for p in perm):
                L(f"  OFFENSIVE COMBO {w['id']} {perm}")
L('all decoys: ' + ', '.join(f"{w['en']}:{'/'.join(w['decoyChips'])}" for w in d['words']))

# words with same ko in bank
L('\n=== SAME KO IN BANK / ko collisions with distractorsKo of others')
kos = {}
for w in d['words']:
    kos.setdefault(w['ko'], []).append(w['id'])
for k, ids in kos.items():
    if len(ids) > 1:
        L(f'  same ko {k}: {ids}')
# distractorsEn that are bank words
ens = {w['en'].lower(): w for w in d['words']}
for w in d['words']:
    for o in w['distractorsEn']:
        if o.lower() in ens:
            L(f"  dEn is bank word: {w['id']} -> {o} (ko {ens[o.lower()]['ko']})")
    for o in w['distractorsKo']:
        if o in kos:
            L(f"  dKo is bank ko: {w['id']} -> {o} ({kos[o]})")

# context word in all scenes (stem-aware)
L('\n=== CONTEXT word appears')
for si, s in enumerate(d['situations']):
    for n in s['nuance']:
        if n['kind'] == 'context':
            res = [v.word_appears(sc['en'], n['word']) for sc in n['scenes']]
            L(f"  {si} {n['word']!r} {res} who={[sc['who'] for sc in n['scenes']]}")

# nuance words in situation sentences
L('\n=== nuance words used by situation sentences')
for si, s in enumerate(d['situations']):
    used = {wid for x in s['sentences'] for wid in x['words']}
    for n in s['nuance']:
        for wid in n['words']:
            if wid not in used:
                L(f'  {si} {n["kind"]} {wid} not in situation sentences')
    L(f"  {si} distinct words={len(used)}")
out.close()
print('ok')
