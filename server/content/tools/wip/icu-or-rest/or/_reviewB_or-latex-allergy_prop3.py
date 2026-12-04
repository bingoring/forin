# 검토 B 새 값 — 상황 6~8. c: 필드별 (분류, 원래 값의 문제). shape: 고친 뒤 오답 두 칸 모양
# (S 같은 틀·세부 / W 더 엄격한 범위 / P 앞 단계 / N 뒤 단계 / F 사실)
P = {
'6.0': {
  'd0': '키위와 밤은 라텍스와 교차반응할 수 있어요.',
  'c': {'d0': ('기타', "오답 둘 다 사실문. 설명문이라 예시 음식을 바꿔도 끌어낼 정보가 바뀌지 않음(질문이 아님) — 들리는 자리(banana and avocado)만 다른 교차반응 식품으로 바꾼 같은 틀(참인 말)로. '껍질을 벗겨 먹는 과일'은 장면과 동떨어진 설명")},
  'shape': 'SF'},
'6.2': {
  'decoy': 'gauge your pain',
  'c': {'decoy': ('기타', "'your pain' — 'This helps us your pain risk'처럼 어느 청크 자리에도 맞지 않음(모양으로 걸러짐). 'gauge your latex allergy' 자리와 같은 모양으로")},
  'shape': 'SS'},
'6.3': {
  'd1': '이런 반응은 보통 먹은 직후에 나타나요.',
  'c': {'d1': ('기타', "「보호자가 아세요?」 — 42세 환자에게 보호자를 묻는 어색한 말이고, 두 오답 모두 정답보다 김(17 → 21·19). 장면 안의 참인 짧은 말로")},
  'shape': 'SF'},
'6.4': {
  'd0': '이 음식들에 반응하면 라텍스 알레르기 기록이 남아요.',
  'blank': ('foods', ['foods', 'drinks', 'soaps', 'plants']),
  'c': {'d0': ('기타', '오답 둘 다 정답보다 김(24 → 26·27). 같은 틀을 정답 길이로'),
        'blank': ('안전', "ends·fixes·hides — 넣어 읽으면 '이 음식에 반응하면 라텍스 알레르기 위험이 끝나요/해결돼요'라는 잘못된 안심. 동사 자리는 어느 말이든 위험을 낮추는 쪽이 되므로 빈칸을 foods로 옮김")},
  'shape': 'SS'},
'6.5': {
  'd1': '이 식품력은 의사도 함께 봐요.',
  'c': {'d1': ('기타', '오답 둘 다 정답보다 김(14 → 15·15). 같은 사실을 짧게')},
  'shape': 'PF'},
'7.1': {
  'd1': '실리콘 대체품은 창고에 요청했어요.',
  'c': {'d1': ('기타', "「대체품을 준비하러 창고에 다녀올게요」 — 부르는 쪽이 짚은 '~러' 앞 단계 꼴. 덜 안심되는 상태 보고(아직 창고에 있음)로")},
  'shape': 'SS'},
'7.2': {
  'd0': '오늘 쓸 물품이 전부 라텍스 프리인지 확인할게요.',
  'blank': ('latex-free', ['latex-free', 'wrapped', 'open', 'dry']),
  'c': {'d0': ('정답둘', "「필드와 카트 위 물품이」 — 정답 범위에 '카트'를 덧붙인 말(덧붙임). 들리는 자리(on the field)를 더 넓은 범위로 바꾼 같은 틀로"),
        'blank': ('기타', "count·move·wipe — 'Let me count every item on the field is latex-free'처럼 뒤의 that절과 맞지 않아 문법으로 걸러짐(파일럿 2). that절을 받는 동사는 '확인 없이 단정'이 되므로 빈칸을 latex-free로 옮김")},
  'shape': 'WF'},
'7.3': {
  'd1': '이 포장의 카테터는 짧아서 교체할게요.',
  'decoy': 'is expired,',
  'c': {'d1': ('기타', '오답 둘 다 정답보다 김(19 → 22·21). 이유만 바꾼 같은 틀을 짧게'),
        'decoy': ('정답둘', "'in this tray' — 2번 자리에 넣으면 'The catheter in this tray is latex, so I'm swapping it'로 같은 카테터를 가리키는 ko와 같은 문장")},
  'shape': 'SS'},
'7.4': {
  'd1': '배액관 대체용 라텍스 프리 제품을 요청했어요.',
  'c': {'d1': ('정답둘', "「한 개만 찾았어요」 — 배액관 하나를 대신할 제품을 하나 찾은 것은 정답과 같은 보고(수량 덧붙이기). 두 오답 모두 정답보다 김. 덜 안심되는 보고(아직 요청 단계)로")},
  'shape': 'SS'},
'7.5': {
  'decoy': 'but not ready',
  'c': {'decoy': ('기타', "'and ready for pickup' — 'and ready' 청크와 겹쳐 어느 자리에 넣어도 'and ready and ready for pickup'처럼 문장이 안 됨(모양으로 걸러짐)")},
  'shape': 'SS'},
'8.0': {
  'd1': '지난번 반응은 이번 수술 계획에 꼭 반영해요.',
  'blank': ('exactly', ['exactly', 'slowly', 'loudly', 'gently']),
  'c': {'d1': ('안전', "「지난번 일은 이미 모두 차트에 올라왔어요」 — 따라 하면 이미 차트에 있으니 말하지 않아도 된다는 뜻이 되어 병력 문진을 건너뜀"),
        'blank': ('정답둘', "week·month·year — 환자가 '지난번 입원'이라고만 해서 언제였는지 모름. 'what happened last year'도 장면에서 맞을 수 있음. 빈칸을 exactly로 옮김")},
  'shape': 'SF'},
'8.1': {
  'd1': '그 반응엔 에피네프린을 써요.',
  'decoy': 'to the ER',
  'c': {'d1': ('기타', "「응급 치료가 필요하다 하셨나요?」 — 전해 들은 말투만 다른 오답(말투로 걸러짐, 실패 5번). 두 오답 모두 정답보다 김(13 → 15·16)"),
        'decoy': ('정답둘', "'for that visit' — 3번 자리에 넣으면 'Did you need any emergency treatment for that visit?'로 ko(그때)와 같은 문장")},
  'shape': 'SF'},
'8.2': {
  'd0': '목에 오는 반응은 심각해요 — 팀 전체에 알릴게요.',
  'c': {'d0': ('기타', "오답 둘 다 사실문. 앞 절(심각해요)은 그대로 두고 뒤 약속만 바꾸면 안심이 생기지 않음 — 같은 모양 가능. '목은 숨과 음식이 지나가는 통로'는 불안한 환자에게 할 말과 동떨어진 정의문")},
  'shape': 'SF'},
'8.3': {
  'd0': '목이 따가운 느낌이었다면 그건 심각한 징후예요.',
  'blank': ('tight', ['sore', 'warm', 'dry', 'tight']),
  'decoy': 'felt dry,',
  'c': {'d0': ('기타', "「그건 보호자에게 꼭 알려요」 — 51세 환자에게 보호자를 끌어온 말이고 '그건 … 알려요'로 문장이 꼬임. 들리는 증상(tight)만 바꾼 같은 틀로"),
        'blank': ('정답둘', "itchy — 알레르기 반응에서 목이 가려운 것도 심각한 징후라 'Your throat felt itchy, and that's a serious sign'도 맞는 말"),
        'decoy': ('기타', "'and it's noted' — 'and that's' 자리에 넣으면 'and it's noted a serious sign'처럼 어느 자리에도 맞지 않음(모양으로 걸러짐)")},
  'shape': 'SS'},
'8.4': {
  'd0': '반응이 시작된 직후 목 진찰 결과지가 있나요?',
  'd1': '목 진찰은 보통 설압자와 불빛으로 해요.',
  'c': {'d0': ('기타', "「진찰받았다고 들으셨나요?」 — 전해 들은 말투만 다른 오답(실패 5번). 길이 23(정답 19)"),
        'd1': ('정답둘', "「진찰받은 적 있나요?」 — '진찰받으셨나요'와 같은 질문(정답 둘). 두 오답 모두 정답보다 김")},
  'shape': 'SF'},
'8.5': {
  'd0': '이번에는 문에 라텍스 경고 표지가 붙어요.',
  'decoy': 'extra photos',
  'c': {'d0': ('기타', "「지난번과 다른 수술방을 쓸 거예요」 — 근거 없는 약속이고 방을 바꾸는 것은 라텍스 대책이 아님(불안한 환자에게 잘못된 기대). 장면 안의 참인 말로. 사실 둘 유지는 타당(감시를 바꾸면 실패, '주의'를 구체 행동으로 바꾸면 정답 둘)"),
        'decoy': ('기타', "'and ask you often' — 'and watch you' 자리에 넣으면 'and ask you often closely this time'처럼 어느 자리에도 맞지 않음(모양으로 걸러짐)")},
  'shape': 'FF'},
}

ORD = {
'8': {'lines': {2: {'en': 'Either way, a tight throat like yours is a serious sign.', 'ko': '어느 쪽이든, 목이 조였다면 그건 심각한 징후예요'}},
      'why': '지난번 일을 묻고, 응급 치료가 필요했는지 묻고, 어느 쪽이든 목 조임은 심각한 징후라고 알리고, 그래서 이번에는 더 주의하겠다고 약속해요.',
      'c': ('기타', "2↔3 교환('…what happened last time. Your throat felt tight, and that's a serious sign. Did you need any emergency treatment for that?')이 자연스러움 — 2줄의 'for that'이 목 조임을 가리켜도 읽힘. 3줄이 2줄의 예·아니오 답을 받게")},
'6': {'lines': {2: {'en': 'To help you remember, do kiwi or chestnuts ever bother your mouth?', 'ko': '떠올리기 쉽게 여쭤보면, 키위나 밤이 입을 불편하게 한 적 있나요?'}},
      'why': '교차반응을 설명하고, 다른 음식을 열린 질문으로 묻고, 떠올리기 쉽게 키위·밤을 예로 다시 묻고, 들은 내용을 차트에 기록한다고 알려요.',
      'c': ('기타', "2↔3 교환('Banana and avocado can cross-react… For example, do kiwi or chestnuts…? Tell me about any other foods…')이 자연스러움 — 'For example'이 1줄의 교차반응 식품에도 이어짐. 3줄이 2줄의 열린 질문(떠올리기)을 가리키게")},
}
