"""A 검토(or-hypothermia) 제안 tagline ↔ 같은 상황 학습자 문장·order 줄·오답 대조 — 읽기 전용."""
import pathlib, re, difflib, yaml
HERE = pathlib.Path(__file__).resolve().parent
D = yaml.safe_load(open(HERE / 'or-hypothermia.yaml'))
SEED = [t for t in yaml.safe_load(open(HERE.parents[3] / 'nurse' / 'topics' / 'or.yaml'))['seeds'] if t.get('theme') == 'or-hypothermia'] if False else None
TAG = {
 0: "We're almost ready to start — anything you want set up before we prep?",
 1: "She's on the table and uncovered right now — what do you want on her?",
 2: "I've got her IV bags spiked and ready to hang.",
 3: "Room's set up — I'm heading out to bring her back now.",
 4: "My table's almost ready — are we close to prepping her?",
 6: "Heads up — the surgeon says this one could go most of the day.",
 7: "I'm going to need irrigation soon — can you open some bottles for me?",
 8: "She's all settled with me — anything you need before we bring her in?",
 9: "Our next patient is on his way back now — he's elderly and pretty thin.",
 10: "We'll be giving a lot of blood, and fast — I've called for more units.",
 11: "I've been tied up with the count — how's her temp looking?",
 12: "We'll be inducing in a few minutes, once the surgeon's here.",
 13: "Sounds like they'll have the abdomen open for a while yet.",
 14: "Before we start — what's our temp target for her today?",
 15: "Her temp's down to 33 on my monitor — how's the field looking?",
 16: "I'm charting for a second — let me know if anything changes on your end.",
 17: "He just came in from the OR — can you take a look at him with me?",
 18: "I just got back in the room — where are we with her temp?",
 19: "Her temp's reading 30 on my screen — what are you seeing down there?",
 20: "Her temp just read 38.5 — can you take a look at her with me?",
}
STOP = set("""a an the and or but so to of in on at for with is are was be been it its i i'm i've you your we we're we'll let's let me my her she she's he he's his him
this that there what how can could would should will just now now right up down out over all any some more much very do does did have has had got get
our us one ones yet while once before after if as from by about here back still""".split())
def cw(s): return {w for w in re.findall(r"[a-z0-9'.]+", s.lower()) if w not in STOP}
def r(a, b): return round(difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio(), 2)
mx = 0; nums = []
for i, st in enumerate(D['situations']):
    if i not in TAG: continue
    t = TAG[i]
    nums += re.findall(r'\d+(?:\.\d+)?', t)
    pool = []
    for j, s in enumerate(st['sentences']):
        pool.append((f'S{i}.{j}', s['en']))
        b = s.get('blank') or {}
        for o in b.get('options', []):
            if o['en'] != b.get('answer'):
                pool.append((f'BLANK{i}.{j}', s['en'].replace(b['answer'], o['en'], 1)))
    for k, l in enumerate(st['order']['lines']): pool.append((f'ORDER{k+1}', l['en']))
    for n in st['nuance']:
        if n['kind'] == 'slider':
            for k, o in enumerate(n['scale']):
                pool.append((f"SLIDER[{k}]{'*' if k == n['answerAt'] else ''}", o))
        if n['kind'] == 'swap':
            for o in n['options']:
                pool.append((f"SWAP{'*' if o == n['answer'] else ''}", o))
        if n['kind'] == 'context':
            for sc in n['scenes']: pool.append((f"CTX({'ok' if sc.get('ok') else 'BAD'})", sc['en']))
    sims = sorted(((r(t, e), k, e) for k, e in pool), reverse=True)[:3]
    mx = max(mx, sims[0][0])
    kp0 = st['sentences'][0]['en']; o1 = st['order']['lines'][0]['en']
    print(f'=== {i} {st["title"]}\n  TAG: {t}\n  top sim: {sims}')
    print(f'  ∩ X.0 {sorted(cw(t) & cw(kp0))} | ∩ order1 {sorted(cw(t) & cw(o1))}')
    print('  dKo(눈으로):', [d for s in st['sentences'] for d in s.get('distractorsKo', [])][:12])
print('\nmax sim', mx, '| tagline 속 수치', nums)
