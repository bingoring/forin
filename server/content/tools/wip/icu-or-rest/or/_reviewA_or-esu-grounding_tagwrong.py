"""A 검토(or-esu-grounding) — 제안 tagline을 같은 상황 문장·order 줄·뉘앙스 보기와 대조. 읽기 전용."""
import yaml, pathlib, difflib, re
HERE = pathlib.Path(__file__).resolve().parent
D = yaml.safe_load(open(HERE / 'or-esu-grounding.yaml'))
TAG = {
0: "I've got the grounding pad — where should I put it?",
1: "I'm ready to start — is the cautery set up?",
2: "Pad's on — what should we check before we start?",
3: "You called about the ESU tone sounding off?",
4: "He's done with the pencil for now — I'll just set it down on the drapes.",
5: "The surgeon's about to start cauterizing — anything left before we go?",
6: "Let's put the pad right over his hip bone — it's closest to the site.",
7: "I've got the pad ready — where do you want it on her?",
8: "The surgeon's going to be on the cautery for a while with this one.",
9: "I'm about to get a grounding pad for her — anything I should know?",
10: "Prep's on — what's next before we drape?",
11: "I've got the monopolar pencil set up like usual — anything else?",
12: "Got your page about a pad alarm — what's the unit doing?",
13: "There's a lot of hair where the pad goes — how do you want to handle it?",
14: "He's turned and secured — what do you want to do next?",
15: "I pulled the old pad off so we can put a new one on — can you take a look?",
16: "Induction went smoothly — anything you need before they start?",
17: "Something smells off over here — is that the pencil?",
18: "The surgeon says the cautery isn't working — should I turn the power up?",
19: "She's under and stable — what do you need from me before the surgeon starts?",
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

# 2차: 각 상황 오답(문장 distractorsKo·blank 오답·decoy·swap 오답)을 제안 tagline 옆에 나란히 출력 — 눈으로 대조
def wrongs(i, s):
    out = []
    for j, se in enumerate(s['sentences']):
        b = se.get('blank') or {}
        opts = [o['en'] for o in b.get('options', []) if o['en'] != b.get('answer')]
        out.append(f"  {i}.{j} dKo={se.get('distractorsKo')} blank={b.get('answer')}x{opts} decoy={se.get('decoy')}")
    for n in s['nuance']:
        k = n.get('kind') or n.get('type')
        if k == 'swap':
            for o in n.get('options') or []:
                en = o['en'] if isinstance(o, dict) else o
                if isinstance(o, dict) and not o.get('correct', o.get('answer')):
                    out.append(f"  swap 오답? {en}")
    return out
print('\n## 2차: 제안 tagline과 그 상황 오답 나란히')
for i, s in enumerate(D['situations']):
    print(f"=== {i} TAG: {TAG[i]}")
    for line in wrongs(i, s):
        print(line)

