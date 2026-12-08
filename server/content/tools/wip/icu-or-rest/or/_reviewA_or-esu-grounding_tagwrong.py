"""A 검토(or-esu-grounding) — 제안 tagline을 같은 상황 문장·order 줄·뉘앙스 보기와 대조. 읽기 전용."""
import yaml, pathlib, difflib, re
HERE = pathlib.Path(__file__).resolve().parent
D = yaml.safe_load(open(HERE / 'or-esu-grounding.yaml'))
TAG = {
0: "I've got the grounding pad — where should I put it?",
1: "I'm ready to start — is the cautery set up?",
2: "Pad's on — looks good from here, right?",
3: "You said the ESU tone sounded off? I can check it before your incision.",
4: "He's done with the pencil for now — I'll just set it down on the drapes.",
5: "The surgeon's about to start cauterizing — anything left before we go?",
6: "Let's put the pad right over his hip bone — it's closest to the site.",
7: "I've got the pad — I'll put it on her thigh like usual, okay?",
8: "The surgeon's going to be on the cautery for a while with this one.",
9: "I grabbed a pad from the usual bin — want me to put it on her?",
10: "Prep's on — ready for me to start draping?",
11: "I've got the monopolar pencil and pad set up like usual — anything else?",
12: "Got your page about a pad alarm — what's the unit doing?",
13: "There's a lot of hair where the pad goes — want me to grab a razor?",
14: "Okay, he's turned and secured — let's get the drapes back up.",
15: "The pad alarm keeps flickering — can you peel back the corner and look?",
16: "He's asleep and stable — you can tell the surgeon we're ready.",
17: "Something smells off over here — is that the pencil?",
18: "The surgeon says the cautery isn't working — should I turn the power up?",
19: "She's asleep — the surgeon wants to start with cautery right away.",
20: "The pad's off — can you check her skin there before we move her?",
}
TAG_B1 = "The surgeon's gowned and at the table — want to grab his settings?"
STOP = set("the a an to of and or is it i i'm you your we we're let's so for on in at be this that with he she her his him there's can should want me my up off from just like what where".split())
def content(s):
    return {w for w in re.findall(r"[a-z']+", s.lower()) if w not in STOP and len(w) > 2}
mx = (0, None, None)
for i, s in enumerate(D['situations']):
    t = TAG[i]
    texts = [(f'{i}.{j}', se['en']) for j, se in enumerate(s['sentences'])]
    order = s.get('order') or {}
    for k, ln in enumerate(order.get('lines') or order.get('sentences') or []):
        texts.append((f'order{k+1}', ln['en'] if isinstance(ln, dict) else ln))
    for n in s['nuance']:
        k = n.get('kind') or n.get('type')
        if k == 'slider':
            for a, o in enumerate(n['scale']): texts.append((f'slider[{a}]{"*" if a == n["answerAt"] else ""}', o))
        if k == 'swap':
            for a, o in enumerate(n.get('options') or []):
                en = o['en'] if isinstance(o, dict) else o
                texts.append((f'swap[{a}]', en))
    sims = sorted(((round(difflib.SequenceMatcher(None, t.lower(), x.lower()).ratio(), 2), key, x) for key, x in texts), reverse=True)[:2]
    first = s['sentences'][0]['en']
    ov = content(t) & content(first)
    print(f"=== {i} TAG: {t}\n   최대 유사 {sims}\n   첫 KP와 겹치는 내용어 {sorted(ov)}")
    if sims and sims[0][0] > mx[0]: mx = (sims[0][0], i, sims[0])
print('\n최대 유사도', mx)
print('1(선택 B) TAG:', TAG_B1)
