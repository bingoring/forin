"""A 검토(or-positioning) 제안 tagline 점검 — 읽기 전용. 학습자 문장·order 줄·오답 보기와 겹치는지, 학습자의 판단·보고를 먼저 말하는지 본다."""
import sys, pathlib, yaml, json, difflib, re
HERE = pathlib.Path(__file__).resolve().parent
D = yaml.safe_load(open(HERE / 'or-positioning.yaml'))
IN = json.load(open(HERE / 'in-or-positioning.json'))
KP = {k for s in IN['situations'] for k in s['keyPhrases']}
TAG = [
 "He's on the table and anesthesia's all set — where do you want to start?",
 "Safety strap's here — where do you want it?",
 "I've put his arms out on the boards — how do they look to you?",
 "I've got a pillow here for his legs — where do you want it?",
 "He's all set to turn whenever you're ready.",
 "Induction's done and anesthesia's happy — okay to start prepping?",
 "We're about to go prone — what do you need set up on your end?",
 "Stirrups are up and locked — want me to start with his left leg?",
 "He's over on his side now — what do you need from me?",
 "The surgeon wants him steep head-down as soon as we're ready.",
 "Our next patient is much heavier than average — how do you want to set up?",
 "We're about ready to turn him — anything you need first?",
 "He's positioned — should I start draping?",
 "I'm adjusting his arm and neck — how do you want them?",
 "This one's turning into a long case — they're only about halfway done.",
 "He's turned — I'm just re-securing the tube. How's he looking?",
 "We've still got a couple of hours to go on this one.",
 "Something's off — can you get down and look at his face for me?",
 "I've got the foot end — ready to slide him over?",
 "Can you check his arms from your side? I can't see them under the drapes.",
 "I need him on his side so I can check his back.",
]
STOP = set("i i'm i've i'll he he's his him we we're we've we'll you you're your it it's the a an and or to of on in for at is are be do can want what how where now this that there here with from let's let me my our so if as just all any okay".split())
def content(s): return {w for w in re.findall(r"[a-z'-]+", s.lower()) if w not in STOP}
for i, (s, tag) in enumerate(zip(D['situations'], TAG)):
    cands = [(f'{i}.{j}', t['en']) for j, t in enumerate(s['sentences'])]
    cands += [(f'order{i}.{k}', l['en']) for k, l in enumerate(s['order']['lines'])]
    for n in s['nuance']:
        if n['kind'] == 'swap':
            cands += [(f'swap{i}-wrong', o) for o in n['options'] if o != n['answer']]
        if n['kind'] == 'slider':
            cands += [(f'slider{i}[{k}]', x) for k, x in enumerate(n['scale'])]
    best = max(cands, key=lambda c: difflib.SequenceMatcher(None, tag.lower(), c[1].lower()).ratio())
    r = difflib.SequenceMatcher(None, tag.lower(), best[1].lower()).ratio()
    kp0 = next(t['en'] for t in s['sentences'] if t['en'] in KP)
    o1 = s['order']['lines'][0]['en']
    print(f"{i}: {tag}\n    최대 유사 {r:.2f} {best[0]} {best[1]!r}\n    첫 KP와 겹치는 내용어 {sorted(content(tag) & content(kp0))} · order 첫 줄과 {sorted(content(tag) & content(o1))}")
