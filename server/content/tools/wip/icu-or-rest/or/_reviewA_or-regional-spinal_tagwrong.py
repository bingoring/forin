"""A 검토(or-regional-spinal) 제안 tagline ↔ 같은 상황 학습자 문장·order 줄·오답 대조 — 읽기 전용."""
import pathlib, re, difflib, yaml
HERE = pathlib.Path(__file__).resolve().parent
D = yaml.safe_load(open(HERE / 'or-regional-spinal.yaml'))
TAG = {
 2: "They said you'd check how numb I am — what do I need to do?",
 5: "Here's the local for the spinal — can you check it with me?",
 6: "My hands feel kind of tingly — is that supposed to happen?",
 7: "We're laying her back now — tell me how her numbers look.",
 9: "Is the needle going in now? What if I feel something strange?",
 11: "She's next for the spinal — anything I should know before we start?",
 14: "Is this where you double-check everything before the block?",
 15: "She just said her arms feel heavy — what are you seeing?",
 16: "I'm still injecting — how's she doing on your side?",
 17: "I'm still working at her back — how's her heart rate?",
 18: "My legs still feel numb, and now my back really hurts.",
 19: "Something's wrong — he just stopped answering me!",
}
STOP = set("""a an the and or but so to of in on at for with is are was be been it its i i'm i've you your we we're we'll let's let me my her she she's he he's his him
this that there what how can could would should will just now now right up down out over all any some more much very do does did have has had got get
our us one ones yet while once before after if as from by about here back still""".split())
def cw(s): return {w for w in re.findall(r"[a-z0-9'.]+", s.lower()) if w not in STOP}
def r(a, b): return round(difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio(), 2)
def lines(o): return o['lines'] if isinstance(o, dict) else o
mx = 0; nums = []
for i, st in enumerate(D['situations']):
    if i not in TAG: continue
    t = TAG[i]; nums += re.findall(r'\d+(?:\.\d+)?', t)
    pool = []
    for j, s in enumerate(st['sentences']):
        pool.append((f'S{i}.{j}', s['en']))
        b = s.get('blank') or {}
        for o in b.get('options', []):
            if o['en'] != b.get('answer'): pool.append((f'BLANK{i}.{j}', s['en'].replace(b['answer'], o['en'], 1)))
    for k, l in enumerate(lines(st['order'])): pool.append((f'ORDER{k+1}', l['en'] if isinstance(l, dict) else str(l)))
    for n in st['nuance']:
        if n['kind'] == 'slider':
            for k, o in enumerate(n['scale']): pool.append((f"SLIDER[{k}]{'*' if k == n['answerAt'] else ''}", o))
        if n['kind'] == 'swap':
            for o in n['options']: pool.append((f"SWAP{'*' if o == n['answer'] else ''}", o))
        if n['kind'] == 'context':
            for sc in n['scenes']: pool.append((f"CTX({'ok' if sc.get('ok') else 'BAD'})", sc['en']))
    sims = sorted(((r(t, e), k, e) for k, e in pool), reverse=True)[:2]
    mx = max(mx, sims[0][0])
    kp0 = st['sentences'][0]['en']
    print(f'=== {i} TAG: {t}\n  top sim: {sims}\n  ∩ X.0 {sorted(cw(t) & cw(kp0))}')
print('\nmax sim', mx, '| tagline 속 수치', nums)
print('\n## goal 묶음')
for i in (2, 4, 8, 17, 20):
    st = D['situations'][i]
    print(i, [(j, s.get('goal')) for j, s in enumerate(st['sentences'])])
print('\n## order 줄 대명사')
for i, st in enumerate(D['situations']):
    for l in lines(st['order']):
        e = l['en'] if isinstance(l, dict) else str(l)
        if re.search(r"\b(she|her|he|his|him)\b", e, re.I): print(' ', i, e)
