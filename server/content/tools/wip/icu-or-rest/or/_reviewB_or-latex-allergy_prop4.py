# 검토 B 새 값 — 상황 9~11. c: 필드별 (분류, 원래 값의 문제). shape: 고친 뒤 오답 두 칸 모양
# (S 같은 틀·세부 / W 더 엄격한 범위 / P 앞 단계 / N 뒤 단계 / F 사실)
P = {
'9.0': {
  'd1': '이건 방 안 모두를 위한 격리 케이스예요.',
  'decoy': 'a teaching case',
  'c': {'d1': ('정답둘', "「첫 번째 라텍스 프리 케이스예요」 — 정답에 '첫 번째'만 덧붙인 말(덧붙임). 두 오답 모두 정답보다 김(20 → 22·23)"),
        'decoy': ('안전', "'for the day shift' — 3번 자리에 넣으면 'This is a latex-free case for the day shift in the room'으로 라텍스 프리 대상을 낮 근무조로 좁힘")},
  'shape': 'WS'},
'9.1': {
  'd1': '장갑과 물품은 늘 입구 옆 선반에 둬요.',
  'c': {'d1': ('기타', "두 오답 모두 정답보다 김(19 → 21·21). '놓여요'는 오답에만 5번 나오는 어미 — 같은 사실을 짧게, 다른 어미로")},
  'shape': 'PF'},
'9.2': {
  'd1': '라텍스는 고무로 된 작은 부품에도 쓰여요.',
  'blank': ('latex', ['latex', 'nitrile', 'cotton', 'vinyl']),
  'c': {'d1': ('안전', "「발견한 건 보통 입구 바구니에 담아 둬요」 — 근거 없는 절차이고, 말하는 대신 조용히 담아 두는 쪽으로 읽혀 보고가 빠짐"),
        'blank': ('정답둘', "carry — 'Speak up if you carry anything with latex'(라텍스 물품을 갖고 있으면 말하라)도 이 장면에서 맞는 요청. order도 비슷. 빈칸을 latex로 옮김")},
  'shape': 'PF'},
'9.3': {
  'decoy': 'to sign this',
  'c': {'decoy': ('기타', "'in the hallway' — 'Before we bring in the hallway everyone…'처럼 어느 청크 자리에 넣어도 문장이 안 됨(모양으로 걸러짐)")},
  'shape': 'SS'},
'9.4': {
  'd1': '이건 엄격한 라텍스 프리 케이스니 전부 확인했는지 알려 주세요.',
  'blank': ('strict', ['small', 'short', 'strict', 'late']),
  'decoy': 'wait outside',
  'c': {'d1': ('기타', "오답 둘 다 사실문. 요청은 그대로 두고 전달 방식(다시 확인 → 확인했는지 알려 주기)만 바꾸면 확인이 줄지 않음 — 같은 모양 가능. '문 앞에서 기다려요'는 장면과 맞지 않는 말"),
        'blank': ('기타', "early — 'a early'로 관사 때문에 문법에서 걸러짐(파일럿 2)"),
        'decoy': ('기타', "'so please label everything' — 'so please' 청크와 겹쳐 어느 자리에 넣어도 'so please so please…'처럼 문장이 안 됨(모양으로 걸러짐)")},
  'shape': 'FS'},
'10.1': {
  'd1': '라텍스 프리 약병을 쓰기 전에 마개를 닦읍시다.',
  'blank': ('vial', ['tray', 'vial', 'bag', 'glove']),
  'decoy': "Let's warm",
  'c': {'d1': ('기타', '두 오답 모두 정답보다 김(20 → 21·21). 같은 앞 단계를 정답 길이 이하로'),
        'blank': ('정답둘', "syringe — 라텍스 프리 주사기도 실제로 쓰는 대안이고, 주사기 밀대도 stopper라 'use a latex-free syringe or remove the stopper'가 말이 됨"),
        'decoy': ('기타', "'and warm it up' — 어느 청크 자리에 넣어도 'or remove and warm it up'처럼 문장이 안 됨(모양으로 걸러짐)")},
  'shape': 'SP'},
'10.2': {
  'd0': '약장 안의 약물마다 다시 확인할게요.',
  'c': {'d0': ('기타', "「약물마다 다시 확인하러 서랍을 열게요」 — 부르는 쪽이 짚은 '~러'·'서랍을 열' 앞 단계 꼴. 확인 범위만 넓힌 같은 틀로")},
  'shape': 'WF'},
'10.3': {
  'd0': '그 약병을 조심하세요 — 유리 입구가 깨져 있어요.',
  'decoy': 'is cracked',
  'c': {'d0': ('기타', "오답 둘 다 사실문. 경고 문장이지만 '조심하세요'는 두고 이유만 다른 위험으로 바꾸면 그 약병을 쓰지 않게 될 뿐이라 안심이 생기지 않음 — 같은 모양 가능. '어제 새로 들어와 아직 안 썼어요'는 그 순간 할 말과 동떨어짐"),
        'decoy': ('안전', "'the plastic cap' — 3번 자리에 넣으면 'Watch that vial — the plastic cap has latex'로 라텍스가 마개가 아니라 플라스틱 뚜껑에 있다고 읽혀, 뚜껑만 벗기고 고무마개를 꽂게 할 수 있음")},
  'shape': 'SF'},
'10.4': {
  'decoy': 'for the record',
  'c': {'decoy': ('정답둘', "'for this patient' — 4번 자리에 넣으면 'We need a latex-free vial for this patient'로 장면에서 맞는 같은 뜻의 문장")},
  'shape': 'FF'},
'10.5': {
  'd0': '주사기로 뽑기 전에 마개를 제거할게요.',
  'd1': '마개를 뗀 약병은 따로 모아 둘게요.',
  'blank': ('stopper', ['bracelet', 'stopper', 'tape', 'clamp']),
  'c': {'d0': ('안전', "「마개를 확인할게요」 — 마개 제거를 확인으로 바꿔 라텍스 마개를 그대로 꽂게 됨(제거를 확인으로 바꾸기)"),
        'd1': ('안전', "「마개를 닦을게요」 — 마개 제거를 닦기로 바꿔 라텍스 마개를 그대로 꽂게 됨"),
        'blank': ('안전', "label — 'I'll remove the label before I spike the bag'는 수액 라벨을 떼는 말이라 넣어 읽으면 이름 없는 수액이 됨")},
  'shape': 'SN'},
'11.0': {
  'd0': '이 지혈대는 라텍스예요 — 공급실로 돌려보내세요.',
  'blank': ('silicone', ['steel', 'paper', 'silicone', 'wool']),
  'decoy': 'is too short',
  'c': {'d0': ('기타', "「실리콘으로 교체할 새 지혈대를 챙겨 주세요」 — 부르는 쪽이 짚은 '~할 도구를 챙기기' 앞 단계 꼴(관형절). 라텍스라는 앞 절은 두고 지시만 다른 안전한 처리로"),
        'blank': ('정답둘', "cloth — 천 지혈대도 라텍스 프리 대안으로 쓰여 'swap it for cloth'도 맞을 수 있음"),
        'decoy': ('안전', "'for the next case' — 4번 자리에 넣으면 'swap it for the next case'로 교체를 다음 케이스로 미루는 말")},
  'shape': 'SS'},
'11.1': {
  'd0': '수액 세트 전체도 확인해 주세요.',
  'd1': '일부 주입 포트는 고무 격막으로 만들어요.',
  'c': {'d0': ('기타', "「포트도 확인할 라벨을 읽어 주세요」 — 관형절 앞 단계 꼴이고 뜻이 꼬임(라벨로 포트를 확인). 확인 범위만 넓힌 같은 틀로"),
        'd1': ('기타', "「주입 포트는 약을 넣는 입구예요」 — 동료 간호사에게 할 말이 아닌 정의문. 포트를 봐야 하는 참인 이유로")},
  'shape': 'WF'},
'11.2': {
  'd0': '검증한 부속품은 카트 위쪽에 올려 둘게요.',
  'blank': ('latex-free', ['latex-free', 'packed', 'charged', 'clean']),
  'c': {'d0': ('정답둘', "「각 부속품과 포장이」 — 정답 범위에 '포장'을 덧붙인 말(덧붙임). 두 오답 모두 정답보다 김(18 → 21·20)"),
        'blank': ('정답둘', "monitor·pillow — 라텍스 케이스에서는 모니터 줄·베개도 라텍스 여부를 보는 물품이라 'verify each pillow is latex-free'도 맞는 말. 빈칸을 latex-free로 옮김")},
  'shape': 'NP'},
'11.3': {
  'decoy': 'a tear',
  'c': {'decoy': ('기타', "'— a few are new' — 대시로 시작해 어느 자리에 넣어도 대시가 겹치거나 문장이 깨짐(모양으로 걸러짐). 2번 자리에 넣으면 튜브 포트가 확인에서 빠지기도 함")},
  'shape': 'SS'},
'11.4': {
  'blank': ('use', ['toss', 'label', 'use', 'wrap']),
  'c': {'blank': ('안전', "sterile·marked·spare — 넣어 읽으면 'This port is sterile/spare, so we're good to use it'로 라텍스 확인 없이 써도 된다는 판정")},
  'shape': 'SS'},
'11.5': {
  'd0': '케이스를 시작하기 전에 부속품을 절반 검증했어요.',
  'c': {'d0': ('기타', '두 오답 모두 정답보다 김(22 → 23·24). 덜 안심되는 같은 보고를 정답 길이로')},
  'shape': 'SS'},
}

ORD = {
'9': {'lines': {2: {'en': 'With that in mind, please check your gloves and supplies before entering.', 'ko': '그걸 염두에 두고 들어오기 전에 장갑과 물품을 확인해 주세요'}},
      'why': '환자가 오기 전에 주의를 모으고, 라텍스 프리 케이스라고 알린 뒤, 그걸 염두에 두고 장갑과 물품을 확인해 달라고 하고, 그 안에서 라텍스를 발견하면 바로 말해 달라고 해요.',
      'c': ('기타', "2↔3 교환('…everyone needs to hear this. Please check your gloves and supplies before entering. This is a latex-free case for everyone in the room.')이 이유를 뒤에 붙인 말로 자연스러움. 3줄이 2줄의 공지를 가리키게")},
}
