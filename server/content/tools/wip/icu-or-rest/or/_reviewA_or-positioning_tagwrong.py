"""A 검토(or-positioning) — 제안 tagline과 같은 상황 오답(distractorsKo·blank·swap·slider 오답) 나란히 보기. 읽기 전용."""
import yaml, pathlib, json
HERE = pathlib.Path(__file__).resolve().parent
D = yaml.safe_load(open(HERE / 'or-positioning.yaml'))
TAG = {
0: "He's on the table and anesthesia's all set — where do you want to start?",
1: "Safety strap's here — where do you want it?",
2: "I've put his arms out on the boards — how do they look to you?",
3: "I've got a pillow here for his legs — where do you want it?",
4: "He's all set to turn whenever you're ready.",
5: "Induction's done and anesthesia's happy — okay to start prepping?",
6: "We're about to go prone — what do you need set up on your end?",
7: "Stirrups are up and locked — want me to start with his left leg?",
8: "He's over on his side now — what do you need from me?",
9: "The surgeon wants him steep head-down as soon as we're ready.",
10: "Our next patient is much heavier than average — how do you want to set up?",
11: "We're about ready to turn him — anything you need first?",
12: "He's positioned — should I start draping?",
13: "I'm adjusting his arm and neck — how do you want them?",
14: "This one's turning into a long case — they're only about halfway done.",
15: "He's turned — I'm just re-securing the tube. How's he looking?",
16: "We've still got a couple of hours to go on this one.",
17: "Something's off — can you get down and look at his face for me?",
18: "I've got the foot end — ready to slide him over?",
19: "Can you check his arms from your side? I can't see them under the drapes.",
20: "I need him on his side so I can check his back.",
}
for i, s in enumerate(D['situations']):
    print(f"=== {i} TAG: {TAG[i]}")
    for j, se in enumerate(s['sentences']):
        b = se.get('blank') or {}
        opts = b.get('options') if isinstance(b, dict) else None
        print(f"  {i}.{j} dKo {se.get('distractorsKo')}  blank {json.dumps(b, ensure_ascii=False)[:160]}")
    for n in s['nuance']:
        k = n.get('kind') or n.get('type')
        if k == 'swap':
            print('  swap', json.dumps({x: n.get(x) for x in ('options','answer','answerAt','before')}, ensure_ascii=False)[:400])
        if k == 'slider':
            print('  slider', n.get('scale'), n.get('answerAt'))
