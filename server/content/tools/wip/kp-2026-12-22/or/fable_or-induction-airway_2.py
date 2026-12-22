# -*- coding: utf-8 -*-
"""독립 리뷰(REVIEW-fable-or-induction-airway-2.md, 상황 11~20) 반영. fable_or-induction-airway_1.py 다음에 돌린다(다시 돌려도 같음).
리뷰어 제안 그대로: 15.4 빈칸, 16.1②, 17.4①, 18.3 둘, 18.5②, order 14 줄 3·4와 why(MEDIUM), 15.4②, order 20 줄 4, order 13 줄 2, order 16 줄 3, order 17 줄 4, 18.5·20.4 decoy, 14.2①, 20.1·16.5·11.1 빈칸, context 18(LOW), 18.5 why, 20.4①(NIT)
메인 세션 값(→ Opus 재확인): 16.3①(리뷰어 값은 정답을 통째로 품고 「양이 많아요」만 더함), 18.4 빈칸 Hand → Fold(리뷰어의 Lend는 「Lend me a second」로 읽힘), context 18 why 끝 문장
그대로 둠: 14.3·17.3·19.1·12.3 빈칸(OR 일괄 정비), 12.3②(리뷰어도 대안 없음), 18.4②, 13.4 빈칸
"""
from _fable_lib import Doc
D = Doc('or-induction-airway')
D.blank('15.4', {'Second': 'failed', 'Third': 'healed', 'Fourth': 'clotted', 'Fifth': 'drained'})
D.dk('16.1', 1, '옆으로 돌리면 분비물이 입 밖으로 흘러요.', '고개를 옆으로 돌렸는데도 계속 고여요.')
D.dk('17.4', 0, '혈압이 낮아요 — 아나필락시스로 대응할게요.', '알겠습니다 — 아나필락시스라고 팀에 알릴게요.')
D.dk('18.3', 0, '꽉 밀착시키고 있어요 — 산소포화도가 내리면 말씀해 주세요.', '꽉 밀착시키고 있어요 — 기도 경련이 풀리면 손짓해 주세요.')
D.dk('18.3', 1, '백을 짜고 있어요 — 기도 경련이 풀리면 말씀해 주세요.', '꽉 밀착시켜도 새고 있어요 — 기도 경련이 풀리면 말씀해 주세요.')
D.dk('18.5', 1, '약이 듣기 시작하면 산소포화도와 호흡음을 지켜볼게요.', '약이 듣기 시작하면 산소포화도와 심박수가 바뀔 수 있어요.')
D.line(14, 3, "Besides that one, I've got a second size here just in case.", en="Besides that one, I've got two backup sizes here just in case.", ko='그것 말고도 만약을 대비해 예비 두 사이즈를 여기 뒀어요')
D.line(14, 4, "I'll have either one in your hand the moment you need it.", en="I'll have whichever one you call for in your hand right away.", ko='부르시는 것을 바로 손에 쥐어 드릴게요')
D.why(14, '만약을 대비한 한 사이즈를 더 알리고, 필요한 순간에 건넨다고 해요.', '만약을 대비한 예비 두 사이즈를 알리고, 부르는 것을 바로 건넨다고 해요.')
D.dk('15.4', 1, '두 번째 시도도 실패했어요 — 산소포화도가 떨어지고 있어요.', '두 번째 시도도 실패했어요 — 계획 B는 후두마스크인가요?')
D.line(20, 4, 'And the surgeon is here now, at the head of the bed.', en='The surgeon is here now, at the head of the bed by that kit.', ko='외과의가 지금 그 키트 옆, 침대 머리맡에 와 있어요')
D.line(13, 2, "With his mom there, I'll help you keep the mask gentle.", en="Either way, I'll help you keep the mask gentle on his face.", ko='어느 쪽이든 마스크를 부드럽게 대도록 도와드릴게요')
D.line(16, 3, "Once it's clear, I'm ready to help you secure the airway.", en="With both going, I'm ready to help you secure the airway once it's clear.", ko='둘 다 하고 있으니, 깨끗해지면 기도 고정을 도울 준비 됐어요')
D.line(17, 4, "Here's the epinephrine you asked for.", en="Out of those, here's the epinephrine you asked for.", ko='그중에서 요청하신 에피네프린 여기 있어요')
D.f('18.5', 'decoy', 'stay on the screen', 'and name band')
D.f('20.4', 'decoy', 'at the desk', 'at the ankle')
D.dk('14.2', 0, '윤활제는 삽입 직전에 발라 둬요.', '윤활제는 물에 녹는 젤로 골라 써요.')
D.blank('20.1', {'foot': 'cuff'})
D.blank('16.5', {'dry': 'stapled'})
D.blank('11.1', {'level': 'ear', 'above': 'knee', 'below': 'heel', 'behind': 'elbow'})
sc = D.nu(18, 'context')['scenes'][0]
D._set(sc, 'en', "So I'm going to try my best to keep the seal on the mask tight, but I'm honestly not sure it's working yet.",
       "So I'm going to try my best to keep the seal on the mask tight, and I'll keep holding it just as tight as I possibly can.", 'context 18')
D.nf(18, 'context', 'why', '뜻은 셋 다 마스크가 얼굴에 틈 없이 닿는 밀착이에요. 후두경련 중에는 마취과 의사에게 짧고 분명한 말이 필요해요. 망설이며 말을 늘이면 그 시간이 아까워요.',
     '뜻은 셋 다 마스크가 얼굴에 틈 없이 닿는 밀착이에요. 후두경련 중에는 마취과 의사에게 짧고 분명한 말이 필요해요. 새 정보 없이 말을 늘이면 그 시간이 아까워요.')
D.f('18.5', 'why', '회복을 장담하는 대신 I\'ll watch로 내가 지켜볼 것을 말하고, heart rate까지 넣어 약 뒤의 변화를 놓치지 않아요.',
    "I'll watch로 내가 지켜볼 것을 말하고, heart rate까지 넣어 약 뒤의 변화를 놓치지 않아요.")
D.dk('20.4', 0, '알겠습니다 — 외과적 기도요, 목 주변을 밝힐게요.', '알겠습니다 — 외과적 기도요, 목 주변을 비출게요.')
# 메인 세션 값
D.dk('16.3', 0, '기도로 넘어간 걸 빼내려고 지금 고개를 옆으로 돌리고 있어요.', '기도로 넘어간 게 많아서 흡인관이 자꾸 막혀요.')
D.blank('18.4', {'Hand': 'Fold'})
D.save()
