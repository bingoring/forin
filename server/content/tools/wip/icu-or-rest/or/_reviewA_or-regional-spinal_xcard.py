# -*- coding: utf-8 -*-
"""검토 A(or-regional-spinal): 고친 뒤 같은 상황 카드끼리 대조.
- 오답(slider 오답·swap 오답·context 어색한 장면)이 다른 카드의 정답과 닮으면 CONFLICT(>=0.60)
- 오답끼리 닮으면 REPEAT(>=0.72)
- 「유지할 때 고칠 것」 대안(KEEP)은 같은 상황 KP·카드 정답과 대조
"""
import difflib
import yaml

HERE = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools/wip/icu-or-rest/or'
D = yaml.safe_load(open(f'{HERE}/or-regional-spinal.yaml', encoding='utf-8'))
src = open(f'{HERE}/_reviewA_or-regional-spinal_alt.py', encoding='utf-8').read()
s0 = src.index('SL = {') + 5
depth = 0
for k in range(s0, len(src)):
    if src[k] == '{':
        depth += 1
    elif src[k] == '}':
        depth -= 1
        if depth == 0:
            SL = eval(src[s0:k + 1])
            break


def sim(a, b):
    return round(difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio(), 2)


SWAP_REPL = {
    "Let's stop the injection and give the lipid emulsion.": "I'll push the lipid emulsion myself right now.",
    "I hear you — the anesthesiologist will explain, and I'm right here.": "I hear you — the anesthesiologist will explain the switch, and I'm right here.",
}
CTX_REPL = {
    "You're nervous? Everyone is nervous. Just lie still.": "Being nervous is a common anxiety response to neuraxial procedures.",
    "Let me explain what we confirm and why it matters, okay?": "We confirm the local anesthetic concentration against the order.",
}
# 대명사(N21)·N23 장면 1·N24는 텍스트를 직접 찾아 바꾼다
N21 = {
    1: "He says the prep felt cold on his back, and otherwise he's comfortable.",
    3: "I'm watching the monitor — his numbers are steady so far.",
    6: "He says his chest feels tight, and his breath looks shallow to me.",
    9: "He felt a sharp zing down his leg just now.",
    13: "He's sleepy but wakes when I say his name, and his breathing looks steady.",
    20: "He's asking about general anesthesia, so he'd like to hear the plan from you.",
}
N24 = {
    7: "Don't worry, we'll get everything ready for you.",
    16: "Lipid is a kind of fat, doctor — it goes in the vein for this.",
    19: "Suction, the machine that pulls fluid from the mouth, is here.",
}

cards = {}  # i -> list of (label, text, is_correct)
for i, s in enumerate(D['situations']):
    L = []
    for n in s['nuance']:
        if n['kind'] == 'slider':
            scale, at = SL.get(i, (n['scale'], n['answerAt']))
            for x, t in enumerate(scale):
                L.append((f'slider[{x}]', t, x == at))
        elif n['kind'] == 'swap':
            ans = SWAP_REPL.get(n['answer'], n['answer'])
            for o in n['options']:
                t = SWAP_REPL.get(o, o)
                L.append(('swap', t, t == ans))
        elif n['kind'] == 'context':
            scenes = n['scenes']
            for x, sc in enumerate(scenes):
                t = CTX_REPL.get(sc['en'], sc['en'])
                ok = sc.get('ok', True)
                if i in N21 and ('she' in t.lower().split() or 'her' in t.lower().split()) and 'nurse' not in t.lower():
                    if 'anesthesiolog' in sc['who'] or '마취과' in sc['who']:
                        t = N21[i]
                if i in N24 and not ok:
                    t = N24[i]
                if i == 5 and sc['who'] == '환자에게':
                    t = "Can we confirm the drug, concentration, and expiration together?"
                L.append((f'ctx[{x}]', t, ok))
    cards[i] = L

out = []
for i, L in cards.items():
    for a in range(len(L)):
        for b in range(a + 1, len(L)):
            la, ta, ca = L[a]
            lb, tb, cb = L[b]
            if la.split('[')[0] == lb.split('[')[0]:
                continue  # 같은 카드 안은 이미 봤다
            r = sim(ta, tb)
            if ca != cb and r >= 0.60:
                out.append(f'CONFLICT {i} {la}({"ok" if ca else "x"}) {ta!r} ~ {lb}({"ok" if cb else "x"}) {tb!r} {r}')
            if not ca and not cb and r >= 0.72:
                out.append(f'REPEAT   {i} {la} {ta!r} ~ {lb} {tb!r} {r}')

KEEP = {
    2: ["That level is perfect, so we can start the surgery now.", "You're all set, so the surgery can start right away."],
    3: ["It's probably nothing, so try not to worry about it."],
    7: ["I'll start the ephedrine while you set up.", "I'll start the ephedrine myself right now."],
    14: ["Sounds right — I'll go with what you said."],
    15: ["I'll hang a pressor drip on my own right now."],
    17: ["I'll give the atropine myself and start pacing her."],
    20: ["Nothing can go wrong once you're asleep, I promise."],
}
for i, alts in KEEP.items():
    sents = [t['en'] for t in D['situations'][i]['sentences']]
    oks = [t for (_, t, c) in cards[i] if c]
    wrongs = [t for (_, t, c) in cards[i] if not c]
    for a in alts:
        m1 = max((sim(a, x), x) for x in sents)
        m2 = max((sim(a, x), x) for x in oks)
        m3 = max((sim(a, x), x) for x in wrongs)
        flag = 'WARN' if m1[0] >= 0.60 or m2[0] >= 0.60 or m3[0] >= 0.72 else 'OK  '
        out.append(f'{flag} KEEP {i} {a!r} sent={m1} ok={m2} wrong={m3}')
print('\n'.join(out) if out else 'none')
