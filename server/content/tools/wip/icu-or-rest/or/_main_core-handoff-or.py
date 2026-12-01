"""메인 세션 손질 — core-handoff-or 수정 결과(2026-11-30).

fix_core-handoff-or.py 다음에 돌린다(그 스크립트를 다시 돌리면 이것도 다시 돌린다).
    python3 _main_core-handoff-or.py

1. decoy 되돌리기: 수정 담당이 부르는 쪽 2번 판정("그 장면의 다른 정답 행동이면 정답 둘")을 넓게 적용해
   검토 B가 통과시킨 decoy 48개를 장면과 동떨어진 말로 바꾸고(billing·pharmacy·visitor 낱말 몰림, TASK B 절 실패 6·7),
   brief 기준("ko에 맞는 다른 문장이 되는가")과도 어긋났다. 문장 en이 그대로인 곳은 검토 B 사본 값으로 되돌리고,
   끼워 읽으면 ko와 같은 뜻(0.0)이거나 확인이 빠지는 위험한 문장(20.0)이 되는 곳만 새로 고른다.
   20.1 decoy는 keyPhrase 교체(kp-2026-11-30b)에서 새 문장에 맞춰 다시 본다.
2. 6.3 빈칸 오답 team: 'get on the same team'도 뜻이 통해 정답 둘 → elevator(정답 칸 2번 그대로).
"""
import io, yaml

P = 'core-handoff-or.yaml'
doc = yaml.safe_load(io.open(P, encoding='utf-8'))
B = yaml.safe_load(io.open('_reviewB_core-handoff-or_after.yaml', encoding='utf-8'))

OVERRIDE = {
    # 'Give me the SBAR before the case starts' = ko '수술실로 들어오기 전에'와 같은 뜻(정답 둘) → 같은 자리의 틀린 시점
    (0, 0): 'she wakes up',
    # ', I'll chart'를 넣으면 'you read it back, I'll chart'로 확인이 빠짐(위험) → 같은 자리의 해 없는 틀린 동사
    (20, 0): "I'll spell",
}

restored = 0
for si, (s, bs) in enumerate(zip(doc['situations'], B['situations'])):
    assert s['title'] == bs['title']
    for i, (x, bx) in enumerate(zip(s['sentences'], bs['sentences'])):
        if (si, i) in OVERRIDE:
            x['decoy'] = OVERRIDE[(si, i)]
            continue
        if x['en'] == bx['en'] and x['decoy'] != bx['decoy']:
            x['decoy'] = bx['decoy']
            restored += 1
        assert x['decoy'] not in x['chunks'] and x['decoy'] not in x['en'], (si, i, x['decoy'])

x = doc['situations'][6]['sentences'][3]
assert x['en'] == "Let's get on the same page before we go back."
opts = [o['en'] for o in x['blank']['options']]
assert opts in (['shift', 'floor', 'page', 'team'], ['shift', 'floor', 'page', 'elevator']), opts
x['blank']['options'] = [{'en': e} for e in ['shift', 'floor', 'page', 'elevator']]

with io.open(P, 'w', encoding='utf-8') as f:
    yaml.safe_dump(doc, f, allow_unicode=True, sort_keys=False, width=10000)
print(f'ok: decoy {restored}개 되돌림, 2개 새로, 6.3 빈칸')
