# or-induction-airway A 뉘앙스 데이터 생성 2/3 (상황 7~13)
import sys
sys.path.insert(0, '.')
from _nu_helpers_or_induction_airway_A import slider, context, swap, dump

D = []

# 7 흡인 위험 환자 유도 (마취과)
D.append((7, [
 slider(['w-suction', 'w-ready', 'w-backup'],
  "위가 찬 환자의 유도 직전이다. 마취과 의사에게 준비 상태를 어떻게 알릴까?",
  ["Suction is on, and it's ready if you need it.",
   "Suction is on, and the backup tube is within reach.",
   "Suction, backup tube, and cricoid are all set on your cue."], 2,
  "위가 찬 환자는 유도 중 토할 위험이 있어요. 흡인기, 예비 튜브, 윤상연골 압박 준비를 한꺼번에 알려야 마취과가 안심하고 시작해요. 하나만 말하면 나머지가 준비됐는지 다시 물어야 해요.",
  "흡인기, 예비 튜브, 윤상연골 압박까지 신호만 주시면 돼요."),
 context(['w-ready'], 'ready', '준비된', [
   ('마취과 의사에게 (보고)', 'speech', "Suction is on and ready.", True, None),
   ('환자에게 (잠들기 전)', 'me', "We're rapid-sequence ready, with suction primed for emesis.", False, "We have everything ready in case your stomach acts up."),
   ('인계 기록', 'board', "Suction and backup tube ready at the head of the bed.", True, None)],
  "뜻은 셋 다 준비가 끝났다는 거예요. 동료와 기록에는 짧게 말해도 되지만, 환자에게 신속 유도나 구토 같은 말을 풀이 없이 쓰면 겁이 나요. 환자에게는 속이 불편할 때를 대비했다고 쉽게 알려요."),
 swap(['w-start'], '순회간호사 → 마취과 의사 · 유도 시작 전', 'speech',
  "We'll all just figure it out as we go.",
  ["Let's agree on who does what before we start.",
   "We'll all just figure it out as we go.",
   "I'll cover my part, and the rest will sort itself out."], 0,
  ["시작 전에 역할을 맞춰 두어 빠른 유도에서 손이 겹치거나 비지 않는다.",
   "가면서 정하자는 말이라 중요한 순간에 역할이 헷갈린다.",
   "알아서 되겠지라는 말이라 빈 역할이 생겨도 알 수 없다."],
  "위가 찬 환자의 유도는 순서가 빨라서 역할을 미리 나눠야 해요. 가면서 정하자거나 알아서 되겠지라고 하면 중요한 순간에 손이 겹치거나 비어요. 역할의 최종 조율은 마취과가 해요.",
  "시작하기 전에 누가 무엇을 할지 정해요"),
]))

# 8 마스크 환기 보조 (마취과)
D.append((8, [
 slider(['w-seal', 'w-mask', 'w-help'],
  "마취과 의사가 마스크 환기가 잘 안 된다고 말한다. 간호사가 도울 방법을 어떻게 말할까?",
  ["Let me know if you ever want a hand.",
   "I'll hold both hands on the mask while you bag.",
   "Step aside and I'll bag him for you myself."], 1,
  "마스크 밀착을 양손으로 돕는 건 간호사가 할 수 있는 일이에요. 막연히 도울 수 있다고만 하면 지금 필요한 도움이 안 되고, 환기를 대신 맡겠다고 하면 마취과의 일을 가로채요.",
  "백으로 환기하시는 동안 제가 양손으로 마스크를 잡을게요."),
 context(['w-mask'], 'mask', '마스크', [
   ('마취과 의사에게 (환기가 어려운 순간)', 'speech', "A mask is a device placed over the nose and mouth, and a seal keeps the gas from leaking.", False, "Both hands on the mask — sealing now."),
   ('마취과 의사에게 (보고)', 'speech', "I've got a two-handed seal on the mask.", True, None),
   ('마취 기록', 'board', "Difficult mask ventilation; two-person technique used.", True, None)],
  "뜻은 셋 다 마스크예요. 환기가 어려운 순간에는 마취과 의사에게 짧고 분명한 말이 필요해요. 마스크가 무엇인지 풀어 설명하면 그 시간이 아까워요."),
 swap(['w-jawthrust', 'w-airway', 'w-open'], '순회간호사 → 마취과 의사 · 환기가 어려울 때', 'speech',
  "Maybe it's just the mask. Not my area, though.",
  ["Maybe it's just the mask. Not my area, though.",
   "I'll swap the mask for another one on my own.",
   "Do you want me to hold a jaw thrust while you bag?"], 2,
  ["내 일이 아니라고 선을 긋고 돕지 않는다.",
   "마취과의 판단 없이 장비를 마음대로 바꿔 환기를 끊을 수 있다.",
   "할 수 있는 도움을 구체적으로 묻고 마취과의 지시를 기다린다."],
  "턱을 들어 기도를 여는 일은 간호사가 도울 수 있지만, 할지 말지는 마취과가 정해요. 해도 되는지 구체적으로 물으면 지금 필요한 도움이 바로 이어져요.",
  "백으로 환기하시는 동안 제가 턱을 들어 드릴까요?"),
]))

# 9 삽관 재시도 준비 (마취과)
D.append((9, [
 slider(['w-attempt', 'w-video', 'w-laryngoscope'],
  "첫 삽관 시도가 실패했다. 다음 장비를 어떻게 건넬까?",
  ["Here's the video laryngoscope for your next attempt.",
   "You should use the video laryngoscope this time.",
   "I'm putting the video laryngoscope in your hand — use it."], 0,
  "재시도에 쓸 장비는 마취과가 고르니 간호사는 건네면서 준비됐다고 알려요. 이번엔 이걸 쓰라고 권하거나 손에 쥐여 주며 재촉하면 판단을 대신하는 거예요.",
  "다음 시도에 쓰실 비디오 후두경이에요."),
 context(['w-attempt'], 'attempt', '시도', [
   ('마취과 의사에게 (준비 보고)', 'speech', "I've got a new blade ready for the next attempt.", True, None),
   ('마취 기록', 'board', "First intubation attempt unsuccessful; second attempt with video laryngoscope.", True, None),
   ('보호자에게 (설명)', 'me', "The first intubation attempt was unsuccessful due to an anterior larynx.", False, "The breathing tube didn't go in on the first try, so we changed our approach.")],
  "뜻은 셋 다 한 번의 삽관 시도예요. 동료와 기록에는 정확히 적지만, 보호자에게 전방 후두 같은 말을 쓰면 알아듣지 못하고 불안해해요. 보호자에게는 첫 번에 안 들어가서 방법을 바꿨다고 쉽게 알려요."),
 swap(['w-blade', 'w-ready', 'w-video'], '순회간호사 → 마취과 의사 · 재시도 전', 'speech',
  "Just try again right away — you can do it.",
  ["Just try again right away — you can do it.",
   "The next blade and the video scope are ready when you are.",
   "I've decided we should skip the video scope this time."], 1,
  ["준비도 안 된 채 서두르라고 재촉하는 말이라 도움이 안 된다.",
   "다음에 쓸 장비가 준비됐다고 알리고 시작은 마취과에 맡긴다.",
   "간호사가 장비 선택을 정해 버려 마취과의 판단을 가로챈다."],
  "재시도는 마취과 의사가 정해요. 간호사는 다음에 쓸 장비를 준비하고 준비됐다고 알려요. 서두르라고 재촉하거나 장비를 임의로 빼면 판단을 가로채는 거예요.",
  "다음 블레이드와 비디오 후두경이 준비됐어요, 준비되시면 말씀하세요"),
]))

# 10 유도 중 저혈압 대응 (마취과)
D.append((10, [
 slider(['w-cycle', 'w-bloodpressure', 'w-recheck'],
  "유도 직후 혈압이 떨어졌다. 간호사가 측정값을 어떻게 알릴까?",
  ["I'll keep an eye on the pressure myself.",
   "I'll tell you if the pressure changes much.",
   "I'll call out every reading as the cuff cycles."], 2,
  "혈압이 떨어질 때 대응은 마취과가 정해요. 간호사는 측정값이 나올 때마다 소리 내어 알려야 팀이 같은 숫자를 보고 판단해요. 혼자 지켜보거나 많이 변할 때만 말하면 중요한 변화가 늦게 전해져요.",
  "커프가 돌 때마다 측정값을 불러 드릴게요."),
 context(['w-bloodpressure'], 'blood pressure', '혈압', [
   ('마취과 의사에게 (보고)', 'speech', "His blood pressure dropped right after induction.", True, None),
   ('보호자에게 (설명)', 'me', "His blood pressure nadired post-induction and required vasopressor support.", False, "His blood pressure dipped after the anesthesia medicine, and the team treated it right away."),
   ('마취 기록', 'board', "Blood pressure dropped after induction; fluids given.", True, None)],
  "뜻은 셋 다 혈압이에요. 동료와 기록에는 정확한 임상어가 맞지만, 보호자에게 승압제 같은 말을 쓰면 겁만 줘요. 보호자에게는 혈압이 잠깐 떨어졌고 바로 처치했다고 쉽게 알려요."),
 swap(['w-drop', 'w-pressure', 'w-recheck'], '순회간호사 → 마취과 의사 · 저혈압 보고', 'speech',
  "His pressure is a bit low, I guess, maybe.",
  ["His pressure is dropping — I'll recheck and call out each reading.",
   "His pressure is a bit low, I guess, maybe.",
   "His pressure is low, so I'm starting the vasopressor."], 0,
  ["떨어지고 있다는 사실과 할 확인을 분명히 말한다.",
   "얼버무리는 말이라 얼마나 급한지 전해지지 않는다.",
   "승압제를 스스로 시작한다는 말이라 마취과의 결정을 앞지른다."],
  "저혈압을 알릴 때는 떨어지고 있다는 사실과 하려는 확인을 분명히 말해요. 얼버무리면 심각도가 안 전해지고, 승압제를 직접 시작한다고 하면 마취과의 결정을 앞질러요.",
  "혈압이 떨어지고 있어요 — 다시 재서 수치를 불러 드릴게요"),
]))

# 11 기도 확보 자세 보조 (CRNA)
D.append((11, [
 slider(['w-raise', 'w-pad', 'w-adjust'],
  "CRNA가 머리를 조금 더 높여 달라고 한다. 패드를 어떻게 올릴까?",
  ["Tell me when, and I'll raise it a little at a time.",
   "I'll raise it a good bit so we're sure to be high enough.",
   "I'll raise it as far as it goes in one move."], 0,
  "자세는 CRNA가 귀와 흉골절흔의 높이를 보고 판단해요. 간호사는 말씀하시는 대로 조금씩 올리며 확인받아요. 한 번에 많이 올리면 정렬이 지나쳐 다시 내려야 하고 목 정렬도 틀어질 수 있어요.",
  "말씀하시면 조금씩 올릴게요."),
 context(['w-neck'], 'neck', '목', [
   ('보호자에게 (설명)', 'me', "His neck was held in neutral cervical alignment during positioning.", False, "We supported his neck carefully so it stayed comfortable and safe."),
   ('CRNA에게 (자세 보조)', 'speech', "I've got both hands supporting his neck.", True, None),
   ('자세 기록', 'board', "Neck supported during positioning.", True, None)],
  "뜻은 셋 다 환자의 목을 받쳐 준다는 거예요. CRNA와 기록에는 짧게 말해도 되지만, 보호자에게 경추 정렬 같은 말을 쓰면 알아듣기 어려워요. 보호자에게는 목을 조심스럽게 받쳤다고 쉽게 알려요."),
 swap(['w-level', 'w-ear', 'w-pad'], '순회간호사 → CRNA · 자세 잡는 중', 'speech',
  "I'll just crank the head up until it looks right.",
  ["I'll just crank the head up until it looks right.",
   "I'll move the pad now and tell you afterward.",
   "Tell me when his ear lines up, and I'll hold the pad there."], 2,
  ["스스로 맞다고 보고 계속 올리면 CRNA가 원하는 높이를 넘길 수 있다.",
   "먼저 움직이고 나중에 말하면 CRNA가 맞춘 자세가 흐트러질 수 있다.",
   "CRNA가 맞다고 할 때까지 조정하고 그 자리를 지킨다."],
  "자세가 맞는지는 CRNA가 보고 판단해요. 간호사는 맞다고 말해 줄 때까지 조정하고 그 자리를 지켜요. 알아서 먼저 움직이고 나중에 말하면 맞춘 자세가 흐트러질 수 있어요.",
  "귀가 맞으면 말씀해 주세요, 패드를 그 자리에 둘게요"),
]))

# 12 튜브 고정·커프 확인 (CRNA)
D.append((12, [
 slider(['w-tape', 'w-secure', 'w-drape'],
  "튜브를 테이프로 고정했고 소독포를 덮기 전이다. CRNA에게 어떻게 알릴까?",
  ["I think the tape is on, but I haven't looked closely.",
   "The tape is on, so it should hold for the whole case.",
   "Tape is holding well — I'm ready to drape when you are."], 2,
  "소독포를 덮으면 튜브와 테이프를 다시 보기 어려워요. 덮기 전에 직접 본 고정 상태를 알리고 덮는 시점은 CRNA에게 맞춰요. 자세히 안 봤다고 하거나 끝까지 괜찮을 거라고 보장하면 믿고 덮을 수 없어요.",
  "테이프가 잘 붙어 있어요 — 말씀하시면 소독포를 덮을게요."),
 context(['w-tape'], 'tape', '테이프', [
   ('CRNA에게 (보고)', 'speech', "The tape is on and the tube is secure.", True, None),
   ('보호자에게 (설명)', 'me', "The ETT is secured with adhesive tape at the corner of the mouth.", False, "His breathing tube is held in place with tape so it stays steady."),
   ('마취 기록', 'board', "Tube secured with tape before draping.", True, None)],
  "뜻은 셋 다 튜브를 고정한 테이프예요. 동료와 기록에는 짧게 말해도 되지만, 보호자에게 ETT나 구각 같은 말을 쓰면 알아듣기 어려워요. 보호자에게는 튜브가 움직이지 않게 테이프로 붙였다고 쉽게 알려요."),
 swap(['w-cuff', 'w-pressure', 'w-check'], '순회간호사 → CRNA · 커프 확인', 'speech',
  "The cuff is fine, I'm sure, so no need to look.",
  ["The cuff is fine, I'm sure, so no need to look.",
   "I'll let a little air out of the cuff myself to be safe.",
   "I'll check the cuff pressure again and tell you the reading."], 2,
  ["확인 없이 괜찮다고 단정해 커프 압력이 범위를 벗어나도 모른다.",
   "공기를 빼거나 더하는 판단은 CRNA·마취과의 몫인데 혼자 조정한다.",
   "다시 재고 수치를 알려서 CRNA가 판단하게 한다."],
  "커프 압력은 기관 점막을 지키려고 허용 범위 안에 두어야 해요. 간호사는 기관 정책에 따라 다시 재고 수치를 알리며, 공기를 빼거나 더하는 판단은 CRNA와 마취과의 몫이에요.",
  "커프 압력을 다시 확인하고 수치를 알려 드릴게요"),
]))

# 13 소아 유도 보조 (마취과)
D.append((13, [
 slider(['w-gentle', 'w-mask', 'w-calm'],
  "겁먹은 아이의 얼굴에 마스크를 대야 한다. 마취과 의사가 흡입 유도를 시작한다. 어떻게 잡을까?",
  ["I'll hold the mask gently on his face and keep him calm.",
   "I'll hold the mask firmly so he can't turn his head away.",
   "I'll pin his head so he can't pull the mask off."], 0,
  "소아 흡입 유도에서는 마스크를 부드럽게 대고 아이를 안심시켜요. 세게 눌러 못 움직이게 하거나 머리를 붙잡으면 아이가 더 무서워하고 버티게 돼요. 유도 방법은 마취과가 정해요.",
  "마스크를 아이 얼굴에 부드럽게 대고 차분하게 해 줄게요."),
 context(['w-balloon'], 'balloon', '풍선', [
   ('마취 기록', 'board', "Balloon distraction used during mask induction.", True, None),
   ('마취과 의사에게 (보고)', 'speech', "He's blowing up the balloon on the mask nicely.", True, None),
   ('아이에게', 'me', "Please inflate the balloon with a maximal expiratory effort.", False, "Can you blow up this balloon for me? Nice and big!")],
  "뜻은 셋 다 마스크에 달린 풍선을 불게 한다는 거예요. 기록과 동료에게는 그대로 말해도 되지만, 아이에게 최대 호기 노력 같은 말을 쓰면 알아듣지 못해요. 아이에게는 풍선을 크게 불어 보자고 놀이처럼 말해요."),
 swap(['w-blow', 'w-balloon', 'w-mask'], '순회간호사 → 아이 · 마스크를 씌울 때', 'me',
  "Hold still or I'll have to hold you down.",
  ["Let's see how big you can blow this balloon up.",
   "Hold still or I'll have to hold you down.",
   "This is only air, so it won't be scary at all."], 0,
  ["놀이처럼 안내해 아이가 스스로 따라오게 한다.",
   "겁을 주는 말이라 아이가 더 무서워하고 버틴다.",
   "무섭지 않을 거라고 단정하고, 마스크로 나오는 것도 공기가 아니라 사실과 다르다."],
  "아이에게는 겁을 주거나 억지로 막지 않고 놀이처럼 안내하면 협조가 쉬워요. 그냥 공기라는 말은 사실과 다르고, 무섭지 않다고 단정하면 아이가 무서워할 때 믿음을 잃어요.",
  "이 풍선을 얼마나 크게 불 수 있는지 볼까?"),
]))

dump(D, 'add_or-induction-airway_A_nuance_2.yaml')
