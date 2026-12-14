"""A 검토(or-induction-airway) 제안 tagline ↔ 같은 상황 오답 대조 — 읽기 전용.
제안 tagline의 내용어와 겹치는 오답(빈칸 오답·swap 오답·slider 오답·dKo)을 표시해 정답이 둘이 되는지 눈으로 본다."""
import re, sys, pathlib, yaml
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D = yaml.safe_load(open(HERE / 'or-induction-airway.yaml'))
T = {
 0: "What are all these stickers for? Is something wrong with my heart?",
 1: "Do I really need this mask? It feels like I can't get enough air.",
 2: "Let's get the blade, tube, and stylet ready before we put him to sleep.",
 10: "Watch his pressure after induction — if it drops, open the fluids and have phenylephrine ready.",
 18: "He's laryngospasming — a hundred percent oxygen, positive pressure, jaw thrust, and draw up succinylcholine.",
 20: "We can't intubate or ventilate — open the cricothyrotomy kit and get the surgeon here now.",
}
STOP = set("the a an and or to of for in on at is are be it i you he his him we me my this that with now let's what all do really can't get like feels if before after".split())
def cw(s): return {V.stem(w) for w in V.tokenize(s.lower()) if w not in STOP and len(w) > 2}
for i, tg in T.items():
    s = D['situations'][i]; k = cw(tg)
    print(f'=== {i} {tg}')
    for j, t in enumerate(s['sentences']):
        b = t['blank']
        wrong = [o['en'] for o in b['options'] if o['en'] != b['answer']]
        filled = [t['en'].replace(b['answer'], w, 1) for w in wrong]
        for f in filled:
            hit = cw(f) & k - cw(t['en'])
            if hit: print(f'  {i}.{j} 빈칸오답 {f!r} 겹침 {hit}')
        print(f'  {i}.{j} 정답 {t["en"]!r} | dKo {t["distractorsKo"]}')
    for n in s['nuance']:
        if n['kind'] == 'swap':
            for o in n['options']:
                if o != n['answer']: print(f'  swap오답 {o!r} 겹침 {cw(o) & k}')
        if n['kind'] == 'slider':
            for x, o in enumerate(n['scale']):
                if x != n['answerAt']: print(f'  slider오답 {o!r} 겹침 {cw(o) & k}')
    o = s['order']; print('  order:', ' | '.join(l['en'] for l in o['lines']))
