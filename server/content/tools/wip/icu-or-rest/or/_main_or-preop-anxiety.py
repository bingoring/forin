"""메인 세션 손질 — or-preop-anxiety 수정 결과 가운데 검토 B를 거치지 않은 새 v46 값 세 곳(2026-11-30).

fix_or-preop-anxiety.py 다음에 돌린다(그 스크립트를 다시 돌리면 이것도 다시 돌린다).
    python3 _main_or-preop-anxiety.py
- 7.3 decoy·오답1: 약사로 부를 사람을 바꿈(호출 대상 바꾸기, B가 17.2 decoy에서 안전으로 잡은 것과 같은 실패)
- 0.4 오답2: 곁에 있는 사람만 아내로 바꿈(행동하는 사람만 바꾸기) → 지킬 수 없는 시점(수술 끝날 때까지)으로
- 18.3 오답1: 원인 단정을 덜어 같은 모양을 쓸 수 있게 됨(2026-11-24 결정) → tingle만 바꾼 같은 틀
"""
import io, yaml

P = 'or-preop-anxiety.yaml'
doc = yaml.safe_load(io.open(P, encoding='utf-8'))


def sent(si, i, en):
    s = doc['situations'][si]['sentences'][i]
    assert s['en'] == en, (si, i, s['en'])
    return s


s = sent(7, 3, "I can ask the anesthesia team to come talk with you about it.")
assert s['decoy'] in ('the pharmacist', 'about the schedule'), s['decoy']
s['decoy'] = 'about the schedule'
assert s['distractorsKo'][0] in ('약사가 와서 그 이야기를 직접 해 드리도록 부탁할 수 있어요.',
                                 '마취팀이 전화로 그 이야기를 직접 해 드리도록 부탁할 수 있어요.')
s['distractorsKo'][0] = '마취팀이 전화로 그 이야기를 직접 해 드리도록 부탁할 수 있어요.'

s = sent(0, 4, "I'll be right here with you until we go back.")
assert s['distractorsKo'][1] in ('들어가기 전까지 아내분이 바로 옆에 계실 거예요.', '수술 끝날 때까지 제가 바로 옆에 있을게요.')
s['distractorsKo'][1] = '수술 끝날 때까지 제가 바로 옆에 있을게요.'

s = sent(18, 3, "Breathing fast can make your fingers tingle.")
assert s['distractorsKo'][0] in ('지금은 저와 눈을 맞춰 보는 게 좋아요.', '숨을 빠르게 쉬면 손가락이 차가울 수 있어요.')
s['distractorsKo'][0] = '숨을 빠르게 쉬면 손가락이 차가울 수 있어요.'

with io.open(P, 'w', encoding='utf-8') as f:
    yaml.safe_dump(doc, f, allow_unicode=True, sort_keys=False, width=10000)
print('ok')
