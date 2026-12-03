# 검토 B 새 값 — 상황 15~20. 형식은 prop1과 같다. 19는 응급 장면이라 ①(더 보수적인 쪽)을 쓰지 않는다.
P = {
'15.0': {
  'd0': '멸균 필드에 큰 물기가 번졌어요.',
  'd1': '깨진 필드 위 물품은 오염으로 봐요.',
  'decoy': 'a fire drill',
  'c': {'d0': ('기타', "'규칙은 끝날 때까지 지켜야 해요' — 상황 선언과 동떨어진 일반 사실문. 같은 크기의 다른 사건(물기 번짐)으로(break가 들려야 고름)"),
        'd1': ('기타', "'팀 전원이 방 안에서 대기해요' — 동떨어진 사실문. 같은 사건(필드 붕괴)에 관한 참인 말로"),
        'decoy': ('안전', "'a new tray' — 조립하면 'We have a new tray in the sterile field'로 붕괴 선언이 평범한 보고로 바뀜(잘못된 안심)")},
  'shape': 'SF'},
'15.1': {
  'd1': '케이스를 멈추세요 — 오염된 범위를 확인해야 해요.',
  'decoy': 'and re-paint',
  'c': {'d1': ('안전', "'집도의 선생님은 손을 내린 채 기다리고 계세요' — 손을 허리 아래로 내린 무균 위반을 평범한 상태로 말해 넘김. 멈춤은 남긴 바로 앞 단계(오염 범위 확인)로"),
        'decoy': ('안전', "'and re-count' — 조립하면 '…we need to re-drape and re-count'로 재가운이 빠짐")},
  'shape': 'FP'},
'15.2': {
  'blank': ('re-established', ['re-scheduled', 're-established', 're-assigned', 're-labeled']),
  'c': {'blank': ('정답둘', 're-arranged·re-organized·re-positioned — 정리·배치만 다시 한 상태라 넣어 읽으면 멸균 확립 전에 돌아오게 되는 멈춤 조건이고, re-established와 뜻이 가까워 갈리지 않음. 뜻이 분명히 다른 낱말로')},
  'shape': 'FF'},
'15.3': {
  'd0': '멈추는 동안에도 마취는 유지됩니다.',
  'blank': ('break', ['delay', 'rush', 'break', 'change']),
  'decoy': 'so we smile',
  'c': {'d0': ('기타', '오답 둘 다 정답보다 김 — 같은 사실을 짧게(즉시 중단 문장이라 같은 틀은 멈춤을 다른 일로 바꾸게 되어 사실문 둘 유지)'),
        'blank': ('안전', "plan·rest·count right now — 넣어 읽으면 큰 붕괴에 멈추는 대신 계획·휴식·카운트를 하라는 지시. 빈칸을 break로 옮김(어느 선택지로 읽어도 '멈춘다'는 그대로)"),
        'decoy': ('안전', "'so we note' — 조립하면 'This is a major break, so we note right now'로 멈춤이 기록으로 바뀜")},
  'shape': 'FF'},
'15.4': {
  'blank': ('lead', ['bill', 'mop', 'print', 'lead']),
  'c': {'blank': ('정답둘', 'watch·record·time the re-gowning — 순회간호사가 재가운을 지켜보거나 기록·시간 재는 것도 이 장면에서 맞는 말. 뜻이 안 맞는 동사로')},
  'shape': 'SS'},
'16.0': {
  'd0': '화학적 지표의 색을 지금 확인하는 중이에요.',
  'decoy': 'The door sign',
  'c': {'d0': ('기타', "'세트는 멸균실에서 올라왔어요' — 판독 보고와 동떨어진 사실문. 바로 앞 단계(판독 중)로"),
        'decoy': ('안전', "'The humidity gauge' — 조립하면 'The humidity gauge failed to change color'로 판독 대상(화학적 지표)이 바뀌는 그럴듯한 보고")},
  'shape': 'PF'},
'16.1': {
  'd1': '같이 돌린 것도 멸균이 아니에요.',
  'blank': ('considered', ['stored', 'considered', 'measured', 'wrapped']),
  'c': {'d1': ('안전', "'겉싸개는 닫힌 채 그대로예요' — 지표 실패 트레이를 「겉은 멀쩡하니 쓸 수 있다」로 읽히는 잘못된 안심. 범위를 넓힌 보수적인 같은 틀(①)로"),
        'blank': ('정답둘', "counted sterile — 'count as'(~으로 치다)로 읽혀 considered와 뜻이 같음. 뜻이 다른 stored로")},
  'shape': 'FS'},
'16.2': {
  'd0': '사용을 멈추고 이 트레이는 따로 두세요.',
  'd1': '사용을 멈추고 처리실에 바로 연락하세요.',
  'c': {'d0': ('정답둘', "'검증된 키트를' — 세트와 키트는 이 장면에서 같은 물건이라 정답과 뜻이 같음. 멈춘 뒤 하는 다른 일(트레이 따로 두기)로"),
        'd1': ('정답둘', "'세트를 서랍에서 꺼내세요' — 들리지 않는 장소만 덧붙여 정답과 같음. 멈춘 뒤 하는 다른 일(처리실 연락)로")},
  'shape': 'SN'},
'16.3': {
  'd1': '외부 지표는 겉에, 내부 지표는 트레이 안에 있어요.',
  'c': {'d1': ('기타', "'자재는 처리실에서 한꺼번에 만들어져요' — 동떨어진 사실문. 같은 물건(지표)의 참인 말로(확인 지시 문장이라 같은 틀은 확인 대상·시점을 바꾸게 되어 사실문 둘 유지)")},
  'shape': 'FF'},
'16.4': {
  'd0': '다음 케이스 전에 이 세트를 처리실로 보낼게요.',
  'd1': '검증된 세트가 남았는지 확인할게요.',
  'c': {'d0': ('정답둘', "'다음 환자 전에' — 다음 환자와 다음 케이스는 같은 시점이라 정답과 뜻이 같음. 같은 시점에 하는 다른 일(실패 세트 보내기)로"),
        'd1': ('정답둘', "'검증된 키트를' — 세트·키트가 같은 물건. 바로 앞 단계(있는지 보기)로")},
  'shape': 'NP'},
'17.0': {
  'd0': '이걸 즉시멸균 증기로 소독해 본 적 있어요?',
  'd1': '이걸 지금 처리실로 보내도 될까요?',
  'c': {'d0': ('정답둘', "'이 세트를' — this one이 세트일 수 있어 정답과 뜻이 갈리지 않음. 묻는 내용(해 본 적)만 바꾼 같은 틀로"),
        'd1': ('정답둘', "'소독할 수 있는지 볼까요?' — 가능한지 묻는 말과 뜻이 같음. 다른 경로(처리실로 보내기)를 묻는 질문으로")},
  'shape': 'SS'},
'17.2': {
  'd0': '안 되면 예비 세트를 지금 가져옵시다.',
  'd1': '예비 세트도 지표를 봅시다.',
  'c': {'d0': ('기타', "'예비 세트를 지금 세 개' — 수량 덧붙이기 틀. 바로 앞 단계(가져오기)로(open이 들려야 고름)"),
        'd1': ('정답둘', "'예비 키트를' — 세트·키트가 같은 물건. 연 뒤의 단계(지표 확인)로")},
  'shape': 'PN'},
'17.3': {
  'd0': '순간멸균은 이 기구에는 쓰지 않아요.',
  'c': {'d0': ('기타', "'처리실은 정해진 순서대로 돌려요' — 우선순위 문장과 동떨어진 사실문. 더 보수적인 같은 틀(①: 쓰지 않음)로")},
  'shape': 'SF'},
'17.4': {
  'd0': '지표를 미리 볼 수 있게 예비 세트를 찾읍시다.',
  'd1': '예비 세트가 어디 있는지 재고표를 봅시다.',
  'c': {'d0': ('정답둘', "'팀이 기다리지 않게' — 케이스가 늦어지지 않게와 같은 목적을 풀어 쓴 말. 목적만 뜻이 분명히 다른 것(지표 미리 보기)으로 바꾼 같은 틀로"),
        'd1': ('정답둘', "'예비 키트를' — 세트·키트가 같은 물건. 바로 앞 단계(재고표 보기)로")},
  'shape': 'SP'},
'18.0': {
  'd0': '실습생이 필드를 오염시켰어요.',
  'c': {'d0': ('기타', '오답 둘 다 정답보다 길고 둘 다 사실문. 누가 했는지만 바꾼 같은 크기의 오염 알림으로')},
  'shape': 'SF'},
'18.2': {
  'd0': '영향을 받은 구역의 범위를 눈으로 짚어 볼게요.',
  'decoy': 'and re-paint',
  'c': {'d0': ('기타', "'평가하려고 조명을 맞출게요' — ~려고가 오답에만 나옴. ~려고 없는 바로 앞 단계로"),
        'decoy': ('안전', "'and re-count' — 조립하면 'We'll assess and re-count the affected area'로 재드레이프가 빠짐")},
  'shape': 'PF'},
'18.3': {
  'd1': '나가시기 전에 닿은 곳을 알려 주세요.',
  'c': {'d1': ('정답둘', "'문 밖으로 나가 주세요' — step out과 하는 일이 같음. 바로 앞 단계(닿은 곳 알려 주기)로")},
  'shape': 'SP'},
'18.4': {
  'd1': '참관자가 지나간 쪽을 모두 다시 드레이프할게요.',
  'decoy': 'the music touched',
  'c': {'d1': ('기타', "'새 드레이프는 가장자리부터 펼치게 돼요' — 근거가 불분명한 사실문. 범위를 넓힌 보수적인 같은 틀(①)로"),
        'decoy': ('안전', "'the nurse cleaned' — 조립하면 'We'll re-drape the zone the nurse cleaned'로 다시 덮을 구역이 바뀜(참관자가 닿은 구역이 남음)")},
  'shape': 'FS'},
'19.0': {
  'd1': '응급 상황에서도 개인정보는 지켜요.',
  'blank': ('asepsis', ['budgets', 'schedules', 'supplies', 'asepsis']),
  'decoy': 'the elevators',
  'c': {'d1': ('기타', "'호출이 울리면 팀원들이 모여들어요' — 원칙 문장과 동떨어진 사실문. 지킬 것만 바꾼 같은 틀(지연을 부르지 않음, asepsis가 들려야 고름)로"),
        'blank': ('정답둘', 'privacy·comfort·dignity — 응급에서도 지키는 참인 말이라 넣어 읽으면 맞는 문장. 뜻이 안 맞는 말로'),
        'decoy': ('안전', "'Before the case,' — 조립하면 'Before the case, we protect asepsis'로 응급 중 무균을 빼는 좁은 원칙(응급 장면)")},
  'shape': 'FS'},
'19.1': {
  'd1': '이 필드를 깔끔하게 정돈할 잠깐만 주세요.',
  'blank': ('keep', ['keep', 'wash', 'call', 'find']),
  'c': {'d1': ('기타', "'저는 조금 전부터 이 스탠드를 정돈하는 중이에요' — 오답 둘 다 정답보다 김. 목적만 바꾼 같은 틀(sterile이 들려야 고름)로"),
        'blank': ('정답둘', 'make this field sterile — 필드를 멸균으로 만들 잠깐을 달라는 말로 읽혀 keep과 가까움. wash로')},
  'shape': 'SS'},
'19.2': {
  'd0': '지금 서두르면 나중에 재수술 위험이 있어요.',
  'd1': '상처 부위 감염은 며칠 늦게 나타날 수 있어요.',
  'c': {'d0': ('기타', "'서두를 때는 말도 동작도 빨라지기 쉬워요' — 위험 설명과 동떨어진 일반 사실문. 위험만 바꾼 같은 틀로"),
        'd1': ('기타', "'~나타나기도 해요' — '~기도 해요'는 오답에만 나오는 어미. 같은 사실을 해요체로")},
  'shape': 'SF'},
'19.3': {
  'd1': '빨리 진행 중인 거 알지만, 거즈만 주세요.',
  'c': {'d1': ('정답둘', "'다들 급한 거 알지만, 잠깐만 주세요' — 정답과 뜻이 같음. 부탁하는 것만 바꾼 해 없는 세부로")},
  'shape': 'SS'},
'19.4': {
  'd0': '느리지만 멸균된 시작이 결국 수술을 더 빨리 끝내요.',
  'c': {'d0': ('기타', "'타임아웃은 시작 직전에 팀 전체가 모여서 진행해요' — 비교 판정과 동떨어진 사실문. 결론만 바꾼 같은 틀(멸균 쪽이 낫다는 방향은 그대로)로")},
  'shape': 'SF'},
'20.0': {
  'decoy': 'a wall clock',
  'c': {'decoy': ('안전', "'to wash up' — 조립하면 '…and I have to wash up'으로 기록 의무가 빠짐")},
  'shape': 'FF'},
'20.1': {
  'd0': '환자 안전이 일정을 지키는 것보다 우선이에요.',
  'c': {'d0': ('기타', "'환자분 곁에는 마취과 선생님이 계세요' — 우선순위 문장과 동떨어진 사실문. 견주는 것만 바꾼 같은 틀로")},
  'shape': 'SF'},
'20.2': {
  'd1': '우리는 그걸 보고하고 위험을 팀과 함께 관리해요.',
  'blank': ('report', ['repeat', 'replace', 'report', 'rehearse']),
  'c': {'d1': ('기타', "'마취팀이 호흡과 맥박을 계속 살펴봐 줘요' — 은폐 압력 장면과 동떨어진 사실문. 관리 방식만 바꾼 같은 틀로(transparently가 들려야 고름; '기록하고'는 20.4 정답과 겹쳐 피함)"),
        'blank': ('안전', 'rewrite it — 넣어 읽으면 기록을 고쳐 쓴다는 은폐 동조로 읽힘. 해 없는 rehearse로')},
  'shape': 'FS'},
'20.3': {
  'd1': '그 붕괴 얘기를 들었으니 뭔가 말해야 해요.',
  'c': {'d1': ('기타', "'다른 팀원도 그 순간을 봤을지 몰라요' — 알리기 의무 문장 자리에 책임을 남에게 미루는 말로 읽힐 수 있는 사실문. 근거만 바꾼 같은 틀로(saw가 들려야 고름)")},
  'shape': 'FS'},
}

ORD = {
'15': {'lines': {
      1: {'en': 'So hold the case — we need to re-drape and re-gown.', 'ko': '그러니 케이스를 멈추세요, 재드레이프와 재가운이 필요해요'},
      2: {'en': 'While we re-drape, everyone step back from the field.', 'ko': '다시 드레이프하는 동안 모두 필드에서 물러서세요'},
      3: {'en': "Once you've stepped back, I'll lead the re-gowning.", 'ko': '다들 물러서면 제가 재가운을 이끌게요'},
    },
  'why': '큰 붕괴를 선언하고, 그래서 케이스를 멈추게 한 뒤, 다시 드레이프하는 동안 모두 물러서게 하고, 물러서면 재가운을 이끌어요.',
  'c': ('기타', "2↔3 교환('…major break. Everyone step back… Hold the case — we need to re-drape…')이 자연스러움. 2·3·4줄이 앞 줄을 받게")},
'16': {'lines': {
      1: {'en': "So this tray can't be considered sterile.", 'ko': '그러니 이 트레이는 멸균으로 볼 수 없어요'},
      2: {'en': "Since it isn't sterile, stop using it and pull a verified set.", 'ko': '멸균이 아니니 사용을 멈추고 검증된 세트를 꺼내세요'},
      3: {'en': "Once it's swapped out, I'll report the failure to sterile processing.", 'ko': '세트를 바꾸고 나면 실패를 멸균 처리 부서에 보고할게요'},
    },
  'why': '지표가 실패했다고 알리고, 그래서 멸균으로 볼 수 없다고 판정한 뒤, 멸균이 아니니 사용을 멈추고 검증된 세트로 바꾸고, 바꾼 뒤 보고해요.',
  'c': ('기타', "1↔2 교환('This tray can't be considered sterile. The chemical indicator failed…')이 결론 뒤 근거로 자연스럽고 3↔4도 자연스러움. 줄마다 앞 줄을 받게")},
'17': {'lines': {
      0: {'en': 'Is there a backup set we can open right now?', 'ko': '지금 열 수 있는 예비 세트가 있어요?', 'icon': 'redo'},
      1: {'en': "That's our first choice over immediate-use steam.", 'ko': '즉시멸균 증기보다 그게 첫 선택이에요', 'note': '우선', 'icon': 'lab'},
      2: {'en': "If there isn't one, we'll check whether immediate-use steam is allowed.", 'ko': '없으면 즉시멸균 증기를 써도 되는지 확인할게요', 'icon': 'lab'},
      3: {'en': "If it is, we'll document why we had to use it.", 'ko': '된다면 왜 써야 했는지 기록할게요'},
    },
  'why': '예비 세트가 있는지 먼저 묻고, 그게 즉시멸균보다 첫 선택이라고 밝힌 뒤, 없을 때만 즉시멸균이 되는지 확인하고, 쓰게 되면 이유를 기록해요.',
  'c': ('안전', "즉시멸균을 먼저 묻고 예비 세트를 뒤에 두어 17.3(첫 선택이 아님)·AORN(대안이 없을 때만 IUSS)과 순서가 어긋나고, 2↔3 교환('Can we IUSS…? If not, let's open a backup set now. How fast…?')이 오히려 자연스러움. 예비 세트 먼저, 줄마다 앞 줄을 받게")},
'18': {'lines': {
      2: {'en': "Once you're out, we'll assess and re-drape the affected area.", 'ko': '나가시면 영향을 받은 구역을 평가하고 다시 드레이프할게요'},
      3: {'en': 'With that area re-draped, we can continue — thank you.', 'ko': '그 구역을 다시 덮었으니 계속할 수 있어요, 고마워요'},
    },
  'why': '오염을 알리고, 구역 밖으로 물러서 달라고 한 뒤, 나가면 영향 범위를 평가해 다시 덮고, 다시 덮었으니 계속한다며 고마움을 전해요.',
  'c': ('기타', "3↔4 교환('…step back… Thank you — we'll take it from here. We'll assess and re-drape…')이 자연스러움. 3줄이 2줄의 퇴장을, 4줄이 3줄의 재드레이프를 받게")},
'19': {'lines': {
      1: {'en': 'I need it because even in an emergency, we protect asepsis.', 'ko': '응급 상황에서도 무균 원칙을 지키니까 그 시간이 필요해요'},
      2: {'en': 'The rule holds because rushing now risks a serious infection later.', 'ko': '지금 서두르면 나중에 심각한 감염 위험이 있어서 그 원칙을 지켜요'},
    },
  'why': '급한 상황을 인정하며 시간을 요청하고, 그 시간이 응급이어도 무균을 지키기 위해서라고 밝히고, 그 원칙의 이유(서두름의 위험)를 설명한 뒤, 준비되면 진행해요.',
  'c': ('기타', "1↔2('Even in an emergency, we protect asepsis. I know we're moving fast…')와 2↔3 교환('…give me one second. That's because rushing now…')이 모두 자연스러움. 2줄이 1줄의 시간을, 3줄이 2줄의 원칙을 받게")},
'20': {'lines': {
      1: {'en': 'Covering it up would put the patient at risk.', 'ko': '그걸 덮으면 환자가 위험해져요'},
      2: {'en': "Instead, I'll document it and report it.", 'ko': '대신 그걸 기록하고 보고할게요'},
      3: {'en': 'That way, we manage the risk transparently.', 'ko': '그래야 위험을 투명하게 관리할 수 있어요'},
    },
  'why': '본 것을 말해야 한다고 밝히고, 덮으면 환자가 위험하다고 근거를 댄 뒤, 대신 기록하고 보고하며, 그래야 투명하게 관리된다고 말해요.',
  'c': ('기타', "2↔3('…say something. That's why I have to document… Patient safety comes before covering this up.')과 3↔4 교환이 자연스러움. 2·3·4줄이 앞 줄(그걸·대신·그래야)을 받게")},
}
