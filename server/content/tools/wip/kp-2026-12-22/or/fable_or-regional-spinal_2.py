# -*- coding: utf-8 -*-
"""독립 리뷰(REVIEW-fable-or-regional-spinal-2.md, 상황 11~20) 반영. fable_or-regional-spinal_1.py 다음에 돌린다(다시 돌려도 같음).
선(F-14): 브리프 「정답 행위에 하나를 더한 말은 정답 둘」을 따른다(묶음 12·13 재확인과 같은 선). 정답을 통째로 품고 하나를 더한 오답은 새로 쓰고, 리뷰어 제안 가운데 같은 꼴도 받지 않는다.
리뷰어 제안 그대로: 15.4①, 12.1①, 20.2①, order 15·16·17 줄 2(`So`), order 18 줄 2(MEDIUM), 18.0②, 12.2②·decoy, 12.3②, 12.4①, 19.1 decoy, slider 18 cue, w-twitch ko(LOW), 16.4 why(NIT)
메인 세션 값(→ Opus 재확인):
  리뷰어 값이 「하나를 더한 말」이라 다르게 씀: 14.2①, 15.2①, 16.2①, 19.3①, 11.4②, 19.1①, 18.4①
  F-14 목록에서 다시 씀: 11.2②, 15.1①, 16.1①, 16.4①, 17.1①, 17.2①, 19.0①
  slider 18·swap 18·order 18 why의 표현 맞춤
그대로 둠: 18.0①(알릴 조건을 넓힌 말이고 행동을 더하지 않음), 15.4②(두 손으로), 12.2①, 16.2②, 19.2①, 분야 밖 빈칸(OR 일괄 정비), order 19 줄 2, w-prepare(NIT)
오너 확인: 15.0·20.0·17.2 en, 12.2 en 수분, 19.2 ko, 상황 12 skills
"""
import os
import yaml
from _fable_lib import Doc, HERE
D = Doc('or-regional-spinal')
D.dk('15.4', 0, '승압제를 넣는 동안 기도를 지지합시다.', '수액을 연결하는 동안 기도를 지지합시다.')
D.dk('12.1', 0, '앉으면 더 심해지는 두통이 있는지 물어볼게요.', '서면 더 심해지는 두통이 생기면 알려 주세요.')
D.dk('20.2', 0, '완전히 잠드시고, 팀이 곁에서 호흡을 지켜볼 거예요.', '곧 잠드시고, 팀이 곁에서 자세히 지켜볼 거예요.')
D.line(15, 2, "I'm calling for help right now.", en="So I'm calling for help right now.", ko='그래서 지금 바로 도움을 요청하고 있어요')
D.line(16, 2, "Let's stop the injection and call for help.", en="So let's stop the injection and call for help.", ko='그래서 주입을 멈추고 도움을 요청합시다')
D.line(17, 2, "I'll grab the atropine and the crash cart.", en="So I'll grab the atropine and the crash cart.", ko='그래서 아트로핀과 응급 카트를 가져올게요')
D.line(18, 2, "That tells me this needs quick attention — I'm calling anesthesia now.", en="Either way, this needs quick attention — I'm calling anesthesia now.", ko='어느 쪽이든 빠른 조치가 필요해요 — 지금 마취과에 알리고 있어요')
D.why(18, '그 결과로 급하다며 바로 알리고', '답이 어느 쪽이든 급하다며 바로 알리고')
D.dk('18.0', 1, '힘 빠짐은 척수 신경 쪽 문제와 관련돼요.', '힘 빠짐이 심해지거나 퍼지면 손짓해 주세요.')
D.dk('12.2', 1, '두통이 생기면 누워 계시고 물을 손 닿는 곳에 두세요.', '두통이 생기면 누워 있고 물을 손 닿는 곳에 두는 게 좋아요.')
D.f('12.2', 'decoy', 'and staying warm', 'and staying awake')
D.dk('12.3', 1, '흔치는 않지만, 생기면 대개 하루 이틀 뒤에 시작돼요.', '흔치는 않지만, 생기면 대개 며칠 안에 시작돼요.')
D.dk('12.4', 0, '그런 두통은 대개 며칠 안에 나아져요.', '그런 두통은 대개 한두 주 안에 나아져요.')
D.f('19.1', 'decoy', 'suction and gently', 'suction and labels')
D.f('16.4', 'why', "Let's stop and prepare에서 stop과 prepare를 and로 이어 순서를 말해요. 주입을 멈추자는 말과 지질 유제를 가져오는 일은 누구나 할 수 있고, 쓸지는 마취과가 정해요.",
    "Let's stop and prepare에서 stop과 prepare를 and로 이어 순서를 말해요. 지질 유제를 준비해 두는 일은 간호사가 할 수 있고, 쓸지는 마취과가 정해요.")
D.nf(18, 'slider', 'cue', 'Patient (PACU): "The numbness in my legs is getting worse and my back is really hurting now."',
     'Patient (PACU), a few minutes later: "Now the numbness in my legs is getting worse too, and my back hurts even more."')
for k in ('slider', 'swap'):
    n = D.nu(18, k); old, new = '다리 감각이 나빠지', '다리 힘과 감각이 나빠지'
    if new not in n['why']:
        assert n['why'].count(old) == 1; n['why'] = n['why'].replace(old, new); D.n += 1
D.word('w-twitch', ko=('씰룩거리다', '떨리다'))
# 메인 세션 값
D.dk('14.2', 0, '표시를 확인하고 동의서와 함께 대조할게요.', '팀과 함께 대조할 동의서를 가져올게요.')
D.dk('15.2', 0, '도움을 요청할게요 — 수액과 기도 카트를 가져올게요.', '도움을 불렀어요 — 수액과 승압제가 아직 안 왔어요.')
D.dk('16.2', 0, '도움을 요청할게요 — 심정지 가능성에도 대비합시다.', '도움을 요청할게요 — 경련이 시작되면 알려 주세요.')
D.dk('19.3', 0, '경련하는 동안 바로 곁을 지키고 있어요.', '경련하는 동안 머리가 자꾸 부딪혀요.')
D.dk('11.4', 1, '항응고제 마지막 투여 시각을 함께 찾읍시다.', '항응고제 마지막 투여 시각을 소리 내어 읽읍시다.')
D.dk('19.1', 0, '흡인기와 백 마스크를 준비할게요.', '흡인기는 되는데 산소가 안 나와요.')
D.dk('18.4', 0, '빠른 확인이 필요해요 — 지금 마취과에 알리고 있어요.', '새로 생긴 증상이에요 — 지금 마취과에 알리고 있어요.')
D.dk('11.2', 1, '진행하기 전에 안전한 간격을 두 사람이 확인합시다.', '안전한 간격을 확인할 지침을 펴 봅시다.')
D.dk('15.1', 0, '기도를 지지하고 백 마스크에 산소를 연결합시다.', '기도를 지지해도 가슴이 안 올라와요.')
D.dk('16.1', 0, '주입을 멈추고 지질 유제와 산소를 가져옵시다.', '주입을 멈추고 지질 유제 키트를 엽시다.')
D.dk('16.4', 0, '지금 멈추고 지질 유제와 흡인기를 준비합시다.', '지금 멈추고 지질 유제 라벨을 읽읍시다.')
D.dk('17.1', 0, '지금 바로 아트로핀과 응급 카트, 패드를 가져올게요.', '아트로핀은 여기 있는데 응급 카트가 없어요.')
D.dk('17.2', 0, '아트로핀이 듣지 않으면 페이싱과 CPR을 준비할게요.', '아트로핀이 듣지 않으면 맥이 더 느려질 수 있어요.')
D.dk('19.0', 0, '경련이 왔어요 — 머리와 기도를 지키고 시간을 잽시다.', '경련이 안 멈춰요 — 머리와 기도를 보호합시다.')
D.save()
C = os.path.join(HERE, 'changes-or-regional-spinal.yaml')
E = {'kind': 'word', 'id': 'w-twitch', 'fields': ['ko'], 'why': '독립 리뷰(2026-12-22, 묶음 14): 예문과 16.0·order 16의 ko가 모두 「떨림」인데 카드만 「씰룩거리다」였음'}
if not any(c['kind'] == 'word' and c['id'] == 'w-twitch' and c['fields'] == ['ko'] for c in yaml.safe_load(open(C, encoding='utf-8'))['changes']):
    # kp_common.append_changes는 교체 단계 꼬리를 떼고 다시 쓰므로 쓰지 않는다
    with open(C, 'a', encoding='utf-8') as f:
        f.write(yaml.safe_dump([E], allow_unicode=True, sort_keys=False, width=10000))
