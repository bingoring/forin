# 검토 B 새 값 — 상황 0~2. c: 필드별 (분류, 원래 값의 문제). shape: 고친 뒤 오답 두 칸 모양
# (S 같은 틀·세부 / W 더 엄격한 범위 / P 앞 단계 / N 뒤 단계 / F 사실)
P = {
'0.1': {
  'd1': '고무장갑은 라텍스로 만든 것이 많아요.',
  'c': {'d1': ('기타', '오답 둘 다 정답보다 김(20 → 25·25, 오답 하나는 정답 길이 이하 규칙). 묻는 길만 바꾼 D1은 두고 D2를 장면 안의 참인 짧은 말로')},
  'shape': 'SF'},
'0.2': {
  'd0': '그건 확실히 해당돼요, 저희가 묻는 게 중요해요.',
  'blank': ('important', ['lucky', 'normal', 'important', 'rare']),
  'c': {'d0': ('기타', '오답 둘 다 정답보다 김(21 → 23·24). know → ask로 들리는 자리만 바꾼 같은 틀(20)로'),
        'blank': ('안전', "rarely·seldom — 넣어 읽으면 'That rarely counts'로 두드러기를 알레르기로 치지 않는다는 잘못된 안심. possibly는 조심스러운 간호사가 할 법한 말이라 정답 둘. 부사 자리는 어느 말이든 안심·유보가 되므로 빈칸을 important로 옮김")},
  'shape': 'SS'},
'0.3': {
  'd1': '땅콩을 먹은 뒤 두드러기는 진짜 알레르기 징후예요.',
  'c': {'d1': ('기타', "오답 둘 다 사실문. 판정 문장이지만 원인 자리(after touching latex)는 들리는 세부라 바꿔도 안심이 생기지 않음 — 원인만 바꾼 같은 틀(참인 말)로. '라텍스는 고무나무 수액…'은 문진 중 환자에게 할 말과 동떨어진 정의문")},
  'shape': 'FS'},
'0.4': {
  'd1': '차트 알레르기 항목은 맨 위에 올라와요.',
  'c': {'d1': ('기타', '두 오답 모두 정답보다 김(17 → 19·18). 같은 사실을 정답 길이 이하로')},
  'shape': 'SF'},
'1.0': {
  'd0': '이 층엔 라텍스 프리 물품만 비치합시다.',
  'blank': ('latex-free', ['single-use', 'boxed', 'latex-free', 'reusable']),
  'decoy': "Let's count",
  'c': {'d0': ('기타', '오답 둘 다 정답보다 김(17 → 19·20). 범위만 넓힌 같은 틀을 정답 길이로'),
        'blank': ('정답둘', "clean — 'stock only clean supplies'는 모든 수술방 기준이라 넣어 읽어도 장면에서 맞는 말"),
        'decoy': ('정답둘', "'of every kind' — 4번 자리에 넣으면 'Let's stock only latex-free supplies of every kind'로 ko와 거의 같은 문장(장소만 빠짐)")},
  'shape': 'WS'},
'1.1': {
  'd1': '이 방 장갑 상자가 전부 라텍스 프리인지 볼게요.',
  'blank': ('latex-free', ['opened', 'full', 'stacked', 'latex-free']),
  'c': {'d1': ('기타', '오답 둘 다 정답보다 김(21 → 22·24). 같은 확인을 정답 길이 이하로'),
        'blank': ('정답둘', "suture·syringe·gown — 라텍스 케이스에서는 'Every syringe box … needs to be latex-free'도 참인 요구라 넣어 읽으면 모두 맞는 말. 빈칸을 latex-free로 옮김")},
  'shape': 'WS'},
'1.2': {
  'd0': '시작하기 전에 방 전체를 다시 확인할게요.',
  'blank': ('cart', ['cart', 'lights', 'clock', 'thermostat']),
  'decoy': 'for the vendor',
  'c': {'d0': ('기타', "「확인할 사람을 정할게요」 — 부르는 쪽이 짚은 '사람을 정하' 틀(1.2·2.1·12.4·20.4)이고, 확인을 사람 정하기로 바꿔 확인이 빠짐. 확인 범위만 넓힌 같은 틀로"),
        'blank': ('정답둘', 'drawer·shelf·cabinet — 라텍스 프리 준비에서는 서랍·선반·수납장도 다시 볼 곳이라 넣어 읽으면 장면에서 맞는 말'),
        'decoy': ('정답둘', "'the tray' — 'I'll double-check the tray before we start'는 이 장면에서 실제로 하는 다른 확인")},
  'shape': 'WF'},
'1.4': {
  'd1': '라텍스 프리 방은 문에 표지를 붙여요.',
  'c': {'d1': ('정답둘', "「어젯밤에 라텍스 프리로 잡혔어요」 — 지금부터든 어젯밤부터든 이 케이스가 라텍스 프리라는 뜻은 같음(시점만 다른 말). 두 오답 모두 정답보다 김(17 → 18·20). 장면 안의 참인 짧은 말로")},
  'shape': 'SF'},
'2.0': {
  'd1': '이건 오늘 들어온 라텍스 프리 장갑이에요.',
  'c': {'d1': ('기타', '두 오답 모두 정답보다 김(19 → 21·20). 같은 말을 정답 길이 이하로')},
  'shape': 'SS'},
'2.1': {
  'd0': '이 층 장갑 상자가 전부 라텍스 프리인지 확인해 주세요.',
  'd1': '장갑 상자 옆면에 라텍스 프리 표시가 찍혀요.',
  'c': {'d0': ('기타', "「확인할 사람을 정할게요」 — '사람을 정하' 틀, 확인 요청이 사람 정하기로 바뀜. 길이도 27(정답 23)"),
        'd1': ('정답둘', "「두 번 확인해 주세요」 — 정답 요청에 '두 번'만 덧붙인 말(덧붙인 자리는 en에서 들리지 않음). 두 오답 모두 정답보다 김")},
  'shape': 'WF'},
'2.2': {
  'd0': '빼낸 라텍스 장갑은 따로 봉투에 모아 둘게요.',
  'd1': '라텍스 장갑은 방 안에서 전부 빼낼게요.',
  'blank': ('field', ['floor', 'wall', 'field', 'door']),
  'decoy': 'is nitrile',
  'c': {'d0': ('기타', "「빼내러 필드로 갈게요」 — 부르는 쪽이 짚은 '~러' 앞 단계 꼴. 뒤 단계(빼낸 것을 모아 두기)로"),
        'd1': ('정답둘', "「필드와 카트에서 전부」 — 정답에 '카트'를 덧붙인 말(덧붙임). 들리는 자리(field)를 더 넓은 범위로 바꾼 같은 틀로"),
        'blank': ('정답둘', "bed — 'pull any latex gloves off the bed'(수술대)도 이 장면에서 맞는 제거"),
        'decoy': ('정답둘', "'from the box' — 3번 자리에 넣으면 'I'll pull any latex gloves from the box'로 이 장면에서 실제로 하는 다른 제거(상자에서 빼기)")},
  'shape': 'NW'},
'2.3': {
  'd0': '니트릴은 합성 고무라서 라텍스 단백질이 없어요.',
  'blank': ('nitrile', ['colored', 'damp', 'loose', 'nitrile']),
  'c': {'d0': ('정답둘', "「한 명씩 확인해 줄래요?」 — 정답 요청에 '한 명씩'만 덧붙인 말. 두 오답 모두 정답보다 김(21 → 24·24)"),
        'blank': ('안전', "powdered — 넣어 읽으면 '장갑이 파우더 장갑인지 확인'이 되어 라텍스 분진을 퍼뜨리는 쪽(상황 12)을 맞는 확인으로 보임")},
  'shape': 'FS'},
'2.4': {
  'd0': '상자를 확인했는데 라텍스 프리 표시가 없어요.',
  'c': {'d0': ('기타', '오답 둘 다 정답보다 김(22 → 23·26). 덜 안심되는 같은 보고를 짧게')},
  'shape': 'SS'},
'2.5': {
  'd1': '이 카트 위 장갑은 이제 반이 니트릴이에요.',
  'blank': ('nitrile', ['wet', 'nitrile', 'sorted', 'expired']),
  'decoy': 'is in stock',
  'c': {'d1': ('기타', '오답 둘 다 정답보다 김(18 → 19·21). 덜 안심되는 보고를 정답 길이 이하로'),
        'blank': ('정답둘', "shelf·tray·table — 'Every glove on this tray is nitrile now'도 장면에서 맞는 보고(ko 없이 안 갈림). 빈칸을 nitrile로 옮김"),
        'decoy': ('안전', "'on this shelf' — 2번 자리에 넣으면 'Every glove on this shelf is nitrile now'로 확인한 곳(카트)을 바꾼 보고(판정 ①의 확인 대상 바꾸기)")},
  'shape': 'SS'},
}

ORD = {
'2': {'lines': {2: {'en': "Anything that fails that check, I'll pull off the field.", 'ko': '그 확인에서 걸리는 건 제가 필드에서 빼낼게요'},
                3: {'en': 'With the field clear, can everyone confirm their gloves are nitrile before we start?', 'ko': '필드가 정리됐으니 시작 전에 다들 장갑이 니트릴인지 확인해 줄래요?'}},
      'why': '재질을 먼저 알리고, 상자가 전부 같은 종류인지 확인해 달라고 한 뒤, 그 확인에서 걸리는 건 필드에서 빼고, 필드가 정리되면 다들 니트릴인지 확인해 달라고 해요.',
      'c': ('기타', "2↔3 교환('…latex-free gloves. I'll pull any latex gloves off the field that don't match. Make sure every glove box…')이 자연스러움 — 3줄의 'that don't match'가 1줄의 니트릴을 가리켜도 읽힘. 3줄이 2줄의 확인을, 4줄이 3줄의 제거를 가리키게")},
}
