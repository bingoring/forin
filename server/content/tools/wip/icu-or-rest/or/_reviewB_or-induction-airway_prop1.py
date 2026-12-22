# 검토 B 새 값 — 상황 0~4. c: 필드별 (분류, 원래 값의 문제와 새 값의 근거). shape: 고친 뒤 오답 두 칸 모양
P = {
'0.3': {
  'blank': ('oxygen', ['temperature', 'sugar', 'pressure', 'oxygen']),
  'icon': 'monitor',
  'c': {'blank': ('정답둘', "pulse — 손가락 클립(맥박산소측정기)은 맥박도 재므로 'to check your pulse'가 장면에서 그대로 맞음. 클립으로 재지 않는 temperature로"),
        'icon': ('기타', "`pill`(약)은 맥박산소측정기 클립과 동떨어짐. 산소 수치가 뜨는 `monitor`로")}},
'0.5': {
  'decoy': 'the room ready',
  'c': {'decoy': ('정답둘', "'for a bit' — 1번 자리 'Just relax for a bit while I get everything connected'가 ko(제가 다 연결하는 동안 긴장을 풀고 계세요)에 그대로 맞음. 3번 자리에만 들어가 뜻이 갈리는 조각으로('while I get the room ready', 해 없음)")}},
'1.0': {
  'd1': '마스크는 코와 입을 함께 덮어요.',
  'c': {'d1': ('기타', "W19 「있어」(23) 칸 — 「~있어요」 틀이 오답에만 몰림. 같은 뜻을 다른 어미로")},
  'shape': 'SF'},
'1.1': {
  'd0': '산소를 채우기 전에 마스크를 얼굴에 맞춰요.',
  'icon': 'bulb',
  'c': {'icon': ('기타', "lab — 산소를 채우는 이유 설명에 실험 기구. 아이콘이 뜻과 동떨어짐(지시문 「아이콘이 뜻과 동떨어진 곳」). 다른 이유 설명 문장(11.3)과 같은 bulb로"),
        'd0': ('기타', "오답 둘 다 사실문(지시문 목록). 정답 말(산소를 채우)을 종속절에 남긴 바로 앞 단계(마스크 맞추기, P)로 — 「~기 전에」는 정답 ko에도 있는 표지라 몰리지 않음. 오답2(침대 머리 올리기)는 둠")},
  'shape': 'PF'},
'1.2': {
  'd1': '숨을 아주 잘 쉬고 계세요 — 이제 눈을 감고 계세요.',
  'c': {'d1': ('정답둘', "「…— 눈을 감고 안정적으로 계속하세요」 — 정답 지시(안정적으로 계속)를 그대로 품고 하나를 더한 말이라 정답 둘. 'keep it steady' 자리만 해 없는 다른 요청으로")},
  'shape': 'SS'},
'1.4': {
  'd0': '집에 가시면 다 끝나 있을 거예요.',
  'd1': '깨어나시면 회복실에 계실 거예요.',
  'blank': ('wake up', ['go home', 'sit up', 'wake up', 'lie down']),
  'c': {'d0': ('기타', "오답 둘 다 사실문(지시문 목록). 같은 틀에서 들리는 자리('wake up')만 바꾼 말(S) — 'go home'과 갈리고 해가 없음"),
        'd1': ('기타', "「깨어나시면 목이 마를 수 있어요」 — W19 「수」(11)·「있어」(23) 칸. 참인 사실은 두되 정답과 같은 「~ㄹ 거예요」 어미로(원래 오답1의 회복실 사실)"),
        'blank': ('정답둘', "get up — 'When you get up'은 '깨어나면'으로도 읽혀 장면에서 맞음. 그 자리에서 뜻이 서지 않는 lie down으로")},
  'shape': 'SF'},
'1.5': {
  'd1': '잠드실 때까지 이불을 덮어 드릴게요.',
  'c': {'d1': ('정답둘', "「…바로 여기서 손을 잡아 드릴게요」 — '바로 여기서'로 곁을 지키는 정답 뜻을 품은 채 하나를 더한 말. W19 「잡아」(6) 칸이기도 함. 곁을 지킨다는 말이 없는 해 없는 다른 약속으로")},
  'shape': 'SS'},
'2.0': {
  'blank': ('laryngoscope', ['laryngoscope', 'consent', 'wristband', 'schedule']),
  'decoy': 'are purple',
  'c': {'decoy': ('안전', "'on the cart' — 3번 자리 'The laryngoscope and tube are ready on the cart'가 자연스럽게 읽히고 'checked'(점검)가 빠진 보고가 됨(장비 확인을 빼는 말). 2번 자리에 들어가 'checked'를 남기는 해 없는 조각으로"),
        'blank': ('안전', "stethoscope·ventilator·monitor — 'The ventilator and tube are ready and checked'처럼 후두경 대신 다른 장비를 점검했다고 보고하는 말(장비 확인을 빼는 말·확인 대상 바꾸기). 그 자리에서 뜻이 서지 않는 OR 말로")}},
'2.2': {
  'blank': ('backup', ['consent', 'billing', 'backup', 'schedule']),
  'c': {'blank': ('안전', "gauze·forceps·tubing — 'Stylet and tubing are within reach'처럼 나열 항목(예비 기구)을 옆 물품으로 바꿈. 뜻이 서지 않는 말로")}},
'2.4': {
  'blank': ('size', ['size', 'brand', 'color', 'price']),
  'c': {'blank': ('정답둘', "shape — 블레이드 모양(곡형·직형)은 실제로 확인하는 것이라 'confirm the blade shape'가 장면에서 맞음. 확인할 이유가 없는 price로")}},
'2.5': {
  'decoy': 'twice',
  'c': {'decoy': ('안전', "'for the next case' — 3번 자리 'Everything's laid out in case you need it for the next case'가 이번 유도 준비를 다음 케이스로 돌리는 말로 자연스럽게 읽힘(3.2와 같은 갈래). 같은 자리의 해 없는 조각으로")}},
'3.0': {
  'blank': ('tested', ['billed', 'scheduled', 'tested', 'recycled']),
  'd1': '흡인기는 관이 길게 이어졌어요.',
  'shape': 'SF',
  'decoy': 'brand new',
  'c': {'decoy': ('안전', "'and charged' — 2번 자리 'Suction is on and charged'가 시험(tested)이 빠진 보고로 자연스럽게 읽힘(빈칸 3.0과 같은 갈래). 1번 자리에만 들어가 'and tested'를 남기는 조각으로('Suction is brand new and tested')"),
        'd1': ('기타', "W19 「있어」·「연결」 칸 — 같은 뜻을 다른 말로"),
        'blank': ('안전', "labeled·covered·drained — 'Suction is on and covered'처럼 시험(tested)을 다른 손질로 바꿔 흡인기 시험이 빠진 보고가 됨. 뜻이 서지 않는 말로")}},
'3.1': {
  'd1': '얀카우어는 바로 옆에 포장째 있어요.',
  'c': {'d1': ('기타', "오답 둘 다 사실문(지시문 목록)이고 W19 「거예」·「한」 칸. 확인 대상(얀카우어·바로 곁)은 그대로 두고 덜 안심되는 상태(아직 포장째, S)로 — 손에서 멀리 두는 말이 아니고, 들으면 '포장'이 없어 갈림")},
  'shape': 'FS'},
'3.2': {
  'blank': ('throughout', ['throughout', 'beneath', 'despite', 'against']),
  'decoy': 'a secret',
  'c': {'blank': ('안전', "before·after — 'keep it ready after induction'은 유도 중 흡인기가 준비되지 않는 말(유도 전↔뒤 뒤집기), before도 유도 동안을 뺌. 시점이 아닌 뜻 없는 전치사로"),
        'decoy': ('안전', "'for the next case' — 2번 자리 'I'll keep it ready for the next case'는 이번 유도에 쓰지 않는 말(흡인기 준비 미루기). 1번 자리에 들어가 흡인기를 옮기거나 끄는 뜻이 되지 않는 해 없는 조각으로 — 'I'll keep it a secret'은 ko(유도 내내 준비)와 갈림")}},
'3.3': {
  'd1': '환자 입실 전에 흡인기는 항상 확인해요.',
  'decoy': 'the music',
  'c': {'decoy': ('안전', "'at shift change' — 2번 자리 'I always test suction at shift change'가 유도 전 확인을 교대 시간으로 미루는 말로 자연스럽게 읽힘(장비 확인 미루기). 1번 자리의 해 없는 조각으로"),
        'd1': ('기타', "오답 둘 다 사실문(지시문 목록)이고 W19 「연결」 칸. 확인 대상(흡인기)·횟수(항상)는 두고 시점만 같은 유도 전의 앞 시점으로(S) — 유도 전 시험이 빠지지 않아 안전, 'before we induce'와 들려 갈림")},
  'shape': 'FS'},
'3.4': {
  'd1': '토하시면 흡인한 뒤 병을 바로 비울게요.',
  'c': {'d1': ('안전', "「토하시면 손에 쥘 수 있게 호스를 풀어 둘게요」 — 토하는 그 순간 흡인기를 쥐는 대신 준비(호스 풀기)를 하는 말(흡인기를 손에서 멀리 두는 말). 흡인을 남긴 뒤 단계(N)로")},
  'shape': 'FN'},
'4.0': {
  'blank': ('labeled', ['labeled', 'mailed', 'framed', 'painted']),
  'd0': '프로포폴은 준비됐지만 라벨은 아직이에요.',
  'd1': '프로포폴은 주사기에 뽑아 뒀어요.',
  'shape': 'SF',
  'decoy': 'white',
  'c': {'decoy': ('안전', "'in a vial' — 2번 자리 'Propofol is drawn up in a vial'로 라벨(labeled)이 빠진 보고가 됨(빈칸 4.0과 같은 갈래). 1번 자리에 들어가 'and labeled'를 남기는 조각으로(프로포폴이 흰색인 것은 사실이라 해 없음)"),
        'd0': ('기타', "W19 「안」 칸(「안 붙였어요」) — 같은 덜 안심되는 상태를 다른 말로"),
        'd1': ('기타', "W19 「있어」(23) 칸 — 「~있어요」 틀이 오답에만 몰림. 같은 뜻을 다른 어미로"),
        'blank': ('안전', "capped·shaken·warmed — 'drawn up and capped'처럼 라벨 자리를 다른 손질로 바꿔 약 라벨 확인이 빠진 보고가 됨. 뜻이 서지 않는 말로")}},
'4.1': {
  'blank': ('read back', ['write down', 'read back', 'sign off', 'mail']),
  'decoy': 'the lunch order',
  'c': {'decoy': ('안전', "'the allergy list' — 2번 자리 'Let me read back the allergy list to you'가 근이완제 용량 대신 다른 것을 복창하는 말로 자연스럽게 읽힘(확인 대상 바꾸기). 뜻이 서지 않는 조각으로"),
        'blank': ('안전', "hand over — 'Let me hand over the paralytic dose to you'는 복창 없이 근이완제를 건네는 말(약 확인을 빼는 말). 뜻이 서지 않는 mail로")}},
'4.2': {
  'blank': ('induction', ['travel', 'home', 'induction', 'holiday']),
  'd1': '유도 약물은 전부 한 트레이에 놓였어요.',
  'shape': 'SF',
  'c': {'d1': ('기타', "W19 「있어」(23) 칸 — 「~있어요」 틀이 오답에만 몰림. 같은 뜻을 다른 어미로"),
        'blank': ('안전', "pain·allergy — 'All pain meds are checked and ready'는 유도 약물 대신 다른 약 묶음을 확인했다는 보고(확인 대상 바꾸기). 유도 직전에 뜻이 서지 않는 말로(home은 둠)")}},
'4.4': {
  'd1': '지금부터는 수술실 문을 닫아 둬요.',
  'c': {'d1': ('기타', "W19 「안」 칸(「방 안 문」) — 같은 세부를 다른 말로")},
  'shape': 'SS'},
'4.3': {
  'icon': 'pill',
  'c': {'icon': ('기타', "faceWorried — 약이 들어가면 곧 잠든다는 예고에 걱정 얼굴. 아이콘이 뜻과 동떨어짐(지시문 「아이콘이 뜻과 동떨어진 곳」). 약이 들어가는 말이라 pill로")}},
'4.5': {
  'd0': '마취되면 환자분 눈은 테이프로 덮을게요.',
  'c': {'d0': ('기타', "「…눈은 덮을 거예요」 — W19 「거예」(8) 칸. 같은 옆 일(눈 보호)을 정답과 같은 약속 어미로")},
  'shape': 'SS'},
}
ORD = {
'0': {'lines': {1: {'en': "With those on, I'm putting a clip on your finger to check your oxygen.", 'ko': '스티커를 붙였으니 산소 농도를 확인하려고 손가락에 클립을 끼울게요', 'icon': 'monitor'},
                2: {'en': "It'll feel like a little squeeze, and then we're all set.", 'ko': '클립이 살짝 조이는 느낌이 들고 나면 다 준비된 거예요', 'icon': 'faceWorried'},
                3: {'en': 'Until then, just relax for me while I get everything connected.', 'ko': '그때까지 제가 다 연결하는 동안 긴장을 풀고 계세요'}},
      'why': '스티커로 무엇을 지켜보는지 먼저 알리고, 그것을 붙인 뒤 손가락 클립을 끼우며 조이는 느낌을 미리 안내하고, 다 될 때까지 긴장을 풀게 해요.',
      'c': ('기타', "1↔2(클립을 먼저 말해도 자연스러움)와 3↔4(긴장 풀기 뒤에 조이는 느낌 안내도 자연스러움) 교환이 됨. 2줄은 'those'(스티커)로, 3줄은 'It'(클립)으로, 4줄은 'Until then'(다 될 때까지)으로 앞 줄에 묶음. 아이콘: 클립 줄 `pill`→`monitor`, 조이는 느낌 줄 `stetho`→`faceWorried`(지시문이 짚은 곳)")},
'1': {'lines': {1: {'icon': 'bulb'}, 3: {'en': "As you drift off, I'll stay right here with you.", 'ko': '잠드시는 동안 바로 여기 옆에 있을게요'}},
      'why': '호흡을 지시하고, 그것이 산소를 채운다는 이유를 알리고, 곧 졸릴 거라고 안내한 뒤, 잠드는 동안 곁에 있겠다고 안심시켜요.',
      'c': ('기타', "3↔4 교환('I'll stay right here with you through all of that.' 뒤에 'You'll start to feel sleepy…')이 자연스러움 — 'through all of that'이 1·2줄도 가리킴. 4줄을 졸림 안내 뒤에만 오는 'As you drift off'로. 2줄 icon lab은 문장 1.1과 같이 bulb로")},
'2': {'lines': {1: {'en': 'Which size and blade would you like for that tube?', 'ko': '그 튜브는 사이즈와 블레이드를 어떤 걸로 하시겠어요?'},
                3: {'en': "With that done, everything's laid out in case you need it fast.", 'ko': '그걸 마쳤으니 빨리 필요할 때를 대비해 다 펼쳐 놓았어요'}},
      'why': '점검된 기구를 보고한 뒤 그 튜브의 크기를 묻고, 고른 크기에 맞춰 스타일렛을 넣고, 그렇게 마친 뒤 다 펼쳐 놓았다고 알려요.',
      'c': ('기타', "1↔2(크기를 먼저 묻고 준비 보고)와 3↔4(펼쳐 놓았다는 말 뒤에 스타일렛) 교환이 자연스러움. 2줄은 'that tube'로 1줄에, 4줄은 'With that done'으로 3줄에 묶음")},
'3': {'lines': {1: {'en': "This one's on and tested.", 'ko': '이 흡인기는 켜져 있고 확인했어요'},
                2: {'en': 'With that done, the Yankauer is right here within reach.', 'ko': '그걸 마쳤으니 얀카우어는 바로 손 닿는 곳에 있어요', 'note': '위치', 'icon': 'pushpin'}},
      'why': '유도 전에 늘 시험한다고 알리고, 이 흡인기가 켜져 있고 확인됐다고 한 뒤, 얀카우어가 손 닿는 곳에 있다고 알려서, 토하면 바로 쓰겠다고 해요.',
      'c': ('기타', "2↔3 교환(유도 내내 준비 → 켜져 있고 확인)과 3↔4 교환(토하면 바로 쓰겠다 → 유도 내내 준비)이 자연스러움 — 3·4줄이 서로 기대지 않는 두 다짐. 2줄 'This one'(습관 뒤의 이 흡인기), 3줄 'With that done'(시험 뒤의 얀카우어), 4줄 'it'(얀카우어)으로 사슬을 만듦. 유도 내내 준비(3.2)는 문장 카드에 그대로 남음")},
'4': {'lines': {3: {'icon': 'pill'}, 1: {'en': "After that one, let me read back the paralytic dose from its label.", 'ko': '그다음 근이완제 라벨에서 용량을 복창해 드릴게요'}},
      'c': ('기타', "1↔2 교환이 자연스러움 — 'from its label'은 근이완제 자기 라벨이라 프로포폴 줄 없이도 섬. 'After that one'(프로포폴 다음)으로 1줄에 묶음. 4줄 icon faceWorried는 문장 4.3과 같이 pill로")},
}
