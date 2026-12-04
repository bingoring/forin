# 검토 B 새 값 — 상황 3~5. c: 필드별 (분류, 원래 값의 문제). shape: 고친 뒤 오답 두 칸 모양
# (S 같은 틀·세부 / W 더 엄격한 범위 / P 앞 단계 / N 뒤 단계 / F 사실)
P = {
'3.2': {
  'd0': '성분을 알아낸 뒤 빼 둔 건 돌려놓을게요.',
  'c': {'d0': ('기타', "「빼 두러 바구니를 가져올게요」 — 부르는 쪽이 짚은 '~러'·'가져오기' 앞 단계 꼴. 성분을 확인한 뒤에야 돌려놓는 뒤 단계로")},
  'shape': 'NF'},
'3.4': {
  'd0': '라텍스 라벨이 붙은 건 전부 반납합시다.',
  'blank': ('swap', ['print', 'scan', 'swap', 'log']),
  'c': {'d0': ('정답둘', "「라텍스나 경고 라벨이 붙은 건 전부」 — 정답 범위에 '경고 라벨'을 덧붙인 말(덧붙임). 빼는 것은 그대로 두고 교체 → 반납으로 동사만 바꿈"),
        'blank': ('안전', "sort — 'sort out anything with a latex label'은 라텍스 물품을 골라낸다는 뜻이라 정답 둘. test — 'test out'은 써 본다는 뜻이라 넣어 읽으면 라텍스 물품을 써 보자는 말")},
  'shape': 'SP'},
'3.5': {
  'd1': '둘은 빼내고 다음 물품을 확인할게요.',
  'c': {'d1': ('안전', "「다음 카트를 확인할게요」 — 이 트레이의 남은 물품을 건너뛰고 다른 카트로 넘어감(확인 범위 좁히기). 빼는 개수만 바꾼 같은 틀로")},
  'shape': 'NS'},
'4.0': {
  'd0': '접촉 격리 안내 표지는 문에 붙여요.',
  'c': {'d0': ('정답둘', "「문과 벽에 붙여요」 — 정답 위치에 '벽'을 덧붙인 말(덧붙임). 들리는 자리(latex allergy)를 다른 표지로 바꾼 같은 틀(참인 말)로")},
  'shape': 'SS'},
'4.1': {
  'd1': '이건 복도를 지나는 누구에게든 알려 줘요.',
  'decoy': 'This delays',
  'c': {'d1': ('기타', '오답 둘 다 정답보다 김(18 → 21·20). 듣는 사람(들어오는 사람 → 복도를 지나는 사람)만 바꾼 같은 틀을 정답 길이 이하로'),
        'decoy': ('정답둘', "'from the hallway' — 3번 자리에 넣으면 'This alerts anyone coming in from the hallway'로 ko와 같은 문장")},
  'shape': 'SS'},
'4.2': {
  'blank': ('note', ['read', 'move', 'note', 'find']),
  'c': {'blank': ('안전', "hide·erase — 넣어 읽으면 'I'll also erase/hide it on the whiteboard'로 라텍스 경고를 지우거나 숨기는 말")},
  'shape': 'SF'},
'4.3': {
  'd0': '표지를 읽고 나서 손 소독을 해 주세요.',
  'c': {'d0': ('기타', "「표지를 읽을 수 있게 불을 켜 주세요」 — 부르는 쪽이 짚은 '~을 켜 주세요' 틀(4.3·14.0·14.3). 읽은 뒤에 할 일(뒤 단계)로")},
  'shape': 'NF'},
'4.4': {
  'd0': '문에 붙인 표지는 케이스 끝까지 둘게요.',
  'blank': ('putting', ['putting', 'printing', 'painting', 'reading']),
  'c': {'d0': ('기타', "「표지를 붙일 테이프를 챙길게요」 — 부르는 쪽이 짚은 '~할 도구를 챙기기' 앞 단계 꼴. 붙인 뒤의 일(뒤 단계)로"),
        'blank': ('안전', "pulling — 'I'm pulling the sign on the door'는 표지를 떼어 낸다는 뜻이라 넣어 읽으면 경고를 없애는 말")},
  'shape': 'NS'},
'5.2': {
  'blank': ('safe', ['safe', 'warm', 'calm', 'busy']),
  'c': {'blank': ('기타', "final·short·simple — 'an final/an short/an simple'로 관사 an 때문에 extra만 문법에 맞아 읽기만 해도 걸러짐(파일럿 2). 빈칸을 safe로 옮김")},
  'shape': 'SS'},
}

# 값은 그대로 두고 모양만 다시 단 문장(저작자 kinds와 다르게 본 것)
RETAG = {'5.0': ('SS', "오답 둘 다 '첫 순서가 되면 …가 줄어요' 틀에서 줄어드는 것만 바꾼 같은 틀 — 저작자 ff는 같은 모양으로 다시 셈")}

ORD = {
'4': {'lines': {2: {'en': "For anyone already inside, I'll note it on the whiteboard too.", 'ko': '이미 안에 있는 사람을 위해 화이트보드에도 적어 둘게요'},
                3: {'en': 'With both in place, no one should bring latex in by mistake.', 'ko': '둘 다 있으면 누구도 실수로 라텍스를 들이지 않아요', 'note': '목적', 'icon': 'shield'}},
      'why': '표지를 문에 붙이고, 그 표지가 들어오는 사람에게 알린다고 설명한 뒤, 이미 안에 있는 사람을 위해 화이트보드에도 적고, 둘 다 있으면 실수로 라텍스를 들이는 일이 없다고 정리해요.',
      'c': ('기타', "4줄 'Please read both before you come in'의 both에 방 안의 화이트보드(3줄 'for everyone inside')가 들어가 들어오기 전에는 읽을 수 없음. 3줄이 2줄의 '들어오는 사람'과 짝을 이루고 4줄이 둘을 가리키게")},
'5': {'lines': {2: {'en': 'With that dust down, being first means fewer latex particles in the air.', 'ko': '그 먼지가 가라앉아 있으니 첫 순서면 공기 중 라텍스 입자가 적어요'}},
      'why': '일정 규칙을 먼저 말하고, 그 이유로 먼지가 밤새 가라앉는다고 설명한 뒤, 그 먼지가 가라앉아 있어 첫 순서면 입자가 적다는 이점을 말하고, 협조에 감사해요.',
      'c': ('기타', "2↔3 교환('We schedule… So being first lowers latex particles in the air. That's because latex dust settles overnight.')이 자연스러움 — 3줄의 So가 1줄의 일정에도 이어짐. 3줄이 2줄의 먼지를 가리키게")},
}
