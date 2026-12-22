# 검토 B 새 값 — 상황 0~4. c: 필드별 (분류, 원래 값의 문제와 새 값의 근거). shape: 고친 뒤 오답 두 칸 모양
# (S 같은 틀·세부·참인 다른 결과·덜 안심되는 상태 / W 더 엄격·넓은 범위 / P 앞 단계 / N 뒤 단계 / F 사실 / G 일반론·조직 행동)
P = {
'0.0': {
  'd1': '침대 끝에 앉아 발을 받침대에 올려 보세요.',
  'blank': ('shrimp', ['shrimp', 'ladder', 'bridge', 'statue']),
  'c': {'d1': ('기타', "「등을 둥글게 말기 쉽게 침대 높이를 맞출게요」 — 오답에만 있는 「~게 + 준비 동작」 꼴(정답 2 / 오답 7). 같은 요청 꼴의 표지 없는 앞 단계(앉아서 발 받치기)로"),
        'blank': ('정답둘', "ball·turtle — 'curl like a ball'은 척추마취 체위에서 흔히 쓰는 말이고 turtle도 둥근 등껍질로 읽혀 장면에서 그대로 맞음. 등을 펴는 모양(ladder)·가만히(statue)로 — 같은 분야에서 틀린 말")},
  'shape': 'SP'},
'0.4': {
  'blank': ('move', ['speak', 'move', 'laugh', 'sleep']),
  'c': {'blank': ('정답둘', "cough — 'Try not to cough, but tell me if you need to'는 바늘이 들어가는 동안 실제로 하는 당부라 장면에서 그대로 맞음")},
  'shape': 'SS'},
'1.0': {
  'd0': '차가운 소독제로 팔을 닦고 있어요.',
  'c': {'d0': ('정답둘', "「차가운 소독제로 등을 닦기 시작해요」 — '닦고 있어요'와 뜻이 거의 같아 정답이 둘. 닦는 곳만 바꾼 세부(S)로")},
  'shape': 'SS'},
'2.0': {
  'blank': ('different', ['louder', 'heavier', 'wetter', 'different']),
  'c': {'blank': ('안전', "warmer·sharper — 'where the cold feels warmer as I move up'은 위로 갈수록 감각이 돌아오는 방향을 뒤집은 그럴듯한 지시(방향 뒤집기), 'feels sharper'는 감각이 돌아오는 곳을 가리키는 말로 장면에서 맞음(정답 둘). 차가운 느낌에 붙지 않는 말로")},
  'shape': 'SP'},
'2.2': {
  'd1': '그 레벨은 얼음으로 확인해요.',
  'blank': ('level', ['angle', 'rash', 'level', 'bruise']),
  'c': {'d1': ('정답둘', "「그 레벨이 수술에 맞는지 알아봐요」 — 검토 A가 2.2(간호사가 레벨을 판정함)를 고치면 판정을 미루는 이 오답이 오히려 역할에 맞는 말이 됨. 참인 사실문(얼음의 차가운 느낌으로 레벨을 봄)으로"),
        'blank': ('정답둘', "height·position — block height는 block level과 같은 말이고 'That position looks just right for your surgery'도 장면에서 맞는 말. 같은 의료 분야에서 그 자리에 틀린 명사로")},
  'shape': 'SF'},
'2.3': {
  'blank': ('sharp', ['loud', 'sharp', 'bright', 'wet']),
  'c': {'blank': ('안전', "dull — 'anything dull instead of cold'은 날카로운 통증(블록이 덜 된 신호) 대신 둔한 느낌을 알려 달라는, 바늘 검사 짝말(sharp↔dull)을 뒤집은 그럴듯한 지시. itchy도 함께 감각과 동떨어지지 않게 바꿈")},
  'shape': 'SF'},
'2.4': {
  'why': "We're checking both sides처럼 진행형으로 지금 하는 확인을 알려요. so 뒤에 목적을 붙이는 틀이지만, 양쪽을 비교하는 건 블록이 고르게 퍼졌는지 보려는 것이지 블록을 고르게 만드는 일은 아니라서 이 문장은 상황을 보고 써요.",
  'c': {'why': ('기타', "「so 뒤에 목적을 붙이면 왜 양쪽을 보는지 바로 이해돼요」 — 양쪽을 확인하면 블록이 고르게 된다는 잘못된 목적(en·ko 'so the block feels even')을 옳다고 단정함. 문형만 설명하고 목적이 틀렸다는 점을 밝힘(en·ko 수정은 검토 A 몫: 'to see if the block is even' 꼴 권고)")},
  'shape': 'SP'},
'3.3': {
  'blank': ('working', ['charging', 'working', 'resetting', 'breaking']),
  'c': {'blank': ('정답둘', "updating — 'the monitor is updating'은 수치를 새로 받는다는 참인 안심 말이라 장면에서 그대로 맞음. 반대 방향(breaking)으로")},
  'shape': 'SS'},
'4.2': {
  'blank': ('talking', ['rushing', 'pushing', 'talking', 'dragging']),
  'c': {'blank': ('기타', "singing·joking·whistling — 장면과 동떨어져 읽기만 해도 걸러짐(브리프 흔한 실수 2). 'talk you through'와 같은 자리의 같은 분야에서 틀린 말(재촉·끌고 가기)로")},
  'shape': 'SS'},
'4.4': {
  'blank': ('step', ['page', 'step', 'tool', 'light']),
  'c': {'blank': ('정답둘', "sound — 'I'll talk you through every sound'는 모니터 소리마다 설명해 주겠다는 말로 깨어 있는 수술 장면에서 맞음")},
  'shape': 'SS'},
}
ORD = {
'2': {'lines': {2: {'en': 'At that spot, does it feel the same on both sides?', 'ko': '그 자리에서 양쪽이 똑같이 느껴지시나요'},
                3: {'en': "That shows us if the block is even — tell me if anything feels sharp.", 'ko': '그걸로 마취가 고르게 퍼졌는지 알 수 있어요 — 날카로운 느낌이 들면 알려 주세요'}},
      'why': '무엇을 확인할지 알리고, 차가운 느낌이 달라지는 곳을 묻고, 그 자리에서 양쪽을 비교해 묻고, 그 비교로 마취가 고르게 퍼졌는지 안다고 설명하며 날카로운 느낌을 알려 달라고 하는 순서예요.',
      'c': ('기타', "4줄 「That's so the block feels even」(ko 「마취가 고르게 되게 하려는 거예요」)은 양쪽을 묻는 일이 블록을 고르게 만든다는 틀린 이유. 비교로 고르게 퍼졌는지 '안다'로 바로잡음. 3줄 「Can you feel it the same on both sides?」는 2줄과 바꿔도 자연스러워(it이 1줄의 마비를 가리킴) 「At that spot」으로 2줄에 묶음")},
'4': {'lines': {3: {'en': "While I do that, I'll stay right here with you.", 'ko': '그렇게 하는 동안 바로 곁에 있을게요'}},
      'why': '감정을 인정하고, 올 감각을 알리고, 그때그때 말씀드리겠다고 한 뒤, 그렇게 하는 동안 곁에 있겠다고 이어 가는 순서예요.',
      'c': ('기타', "3·4줄 교환(「I'll be right here for all of it」 → 「I'll talk you through each of those」)이 자연스러워 순서가 둘. 4줄을 3줄의 말하기를 가리키는 「While I do that」으로 묶음")},
}
