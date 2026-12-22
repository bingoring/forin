# 검토 B 새 값 — 상황 17~20
CR='위기(15~20)에서 정답 행동을 준비 단계로 바꾼 앞 단계(P) 오답 — 지시문 실패 목록 「위기에서 도움·카트·키트를 늦추거나 준비·확인으로 바꾸는 말」'
P = {
'17.0': {
  'd0': '혈압 때문에 약제를 즉시 끊을게요.',
  'why': 'Stopping과 immediately로 의심되는 약제를 지체 없이 멈춘다는 뜻이에요. 중단할 약제는 마취과가 정해요.',
  'c': {'d0': ('안전', "「약제 중단하기 전에 라벨 읽어요」 — %s(중단 전 확인). 정답 행동(즉시 중단)을 남긴 참인 다른 이유(S, 같은 약속 꼴)로" % CR),
        'why': ('기타', "끝의 「약 중단은 마취과 판단이라 notes에 적음」은 저작 메모가 남은 것. 메모를 빼고 유보")},
  'shape': 'SF'},
'17.2': {
  'd0': '도움과 카트를 불렀는데 답이 없어요.',
  'decoy': 'with a smile',
  'c': {'d0': ('안전', "「도움 부를 번호를 누르고 있어요」 — %s. 부르기는 그대로 둔 덜 안심되는 상태(S)로" % CR),
        'decoy': ('안전', "'for the report' — 1번 자리 'I'm calling for the report and the crash cart'는 위기에서 도움 대신 보고서를 부르는 말(기록으로 바꾸기). 어느 자리에서도 ko에 맞지 않는 해 없는 조각으로")},
  'shape': 'SF'},
'17.3': {
  'd1': '약물 직후 맥박도 빨라졌어요.',
  'blank': ('drugs', ['music', 'drugs', 'tests', 'scan']),
  'decoy': 'The monitor beeped',
  'c': {'d1': ('안전', "「약물 직전 혈압이 급격히 떨어졌어요」 — 약물 뒤를 앞으로 뒤집음(10.3과 같은 갈래, 지시문 실패 목록 「순서·방향 뒤집기」). 덜 안심되는 보고(S)로"),
        'blank': ('안전', "fluids — 'crashed right after the fluids'는 혈압이 떨어진 원인을 수액으로 돌리는 그럴듯한 보고(10.3 incision과 같은 갈래). 뜻이 서지 않는 말로"),
        'decoy': ('안전', "'right before' — 1번 자리 'His pressure crashed right before the drugs'는 직후↔직전 뒤집기. 0번 자리의 해 없는 조각으로")},
  'shape': 'SS'},
'17.4': {
  'd1': '아나필락시스는 혈압을 낮춰요.',
  'c': {'d1': ('기타', "「…낮출 수 있어요」 — W19 「수」·「있어」 칸. 같은 참인 사실을 다른 어미로(위기라 사실문 둘은 둠)")},
  'shape': 'FF'},
'17.5': {
  'why': 'now로 지금 들어간다는 시점을 알려요. 에피네프린을 줄지와 용량은 마취과가 정해요.',
  'c': {'why': ('기타', "끝의 「에피네프린 투여는 마취과 판단이라 notes에 적음」은 저작 메모가 남은 것(keyPhrase 쟁점 — 검토 A 판정). 메모를 빼고 유보")}},
'18.0': {
  'd0': '꽉 밀착시켜도 가슴이 오르지 않아요.',
  'c': {'d0': ('안전', "「꽉 밀착시켜서 양압을 가하려고 백을 잡아요」 — %s. 「~려고」. 밀착은 그대로 둔 덜 안심되는 상태(S)로" % CR)},
  'shape': 'SF'},
'18.1': {
  'blank': ('ready', ['shaken', 'ready', 'painted', 'flushed']),
  'why': 'drawn up and ready로 주사기에 뽑아 두었고 바로 쓸 수 있다는 것을 알려요. 줄지는 마취과가 정해요.',
  'c': {'blank': ('안전', "diluted — 'drawn up and diluted'는 석시닐콜린을 희석해 뒀다는 그럴듯한 준비 보고라 농도·용량 오류로 이어질 수 있음. 뜻이 서지 않는 말로"),
        'why': ('기타', "끝의 「석시닐콜린 준비 문장은 오너 결정으로 유지, 누가 준비하는지는 notes에 적음」은 저작 메모가 학습자용 해설에 남은 것(keyPhrase 쟁점 — 검토 A 판정). 메모를 빼고 유보")}},
'18.2': {
  'why': 'to one hundred percent로 올리는 목표 농도를 분명히 해요. 산소 농도는 마취과가 정해요.',
  'c': {'why': ('기타', "끝의 「산소 농도는 마취과 판단이라 notes에 적음」은 저작 메모가 남은 것(keyPhrase 쟁점 — 검토 A 판정). 메모를 빼고 유보")}},
'18.3': {
  'd0': '공기가 새서 꽉 밀착시키고 있어요.',
  'c': {'d0': ('안전', "「경련이 와서 꽉 밀착시키기 전에 마스크를 잡아요」 — %s. W19 「마스」 칸. 정답 행동(밀착)을 남긴 참인 다른 이유(S)로" % CR)},
  'shape': 'SF'},
'18.4': {
  'd0': '석시닐콜린은 후두경련을 빨리 풀어요.',
  'why': 'Give me a second로 곧이라는 짧은 시간을 알려요. 줄지와 용량은 마취과가 정해요.',
  'c': {'d0': ('안전', "「석시닐콜린이 들어가게 라인을 열게요」 — %s. 참인 사실(F)로(위기라 사실문 둘 허용)" % CR),
        'why': ('기타', "끝의 「석시닐콜린 투여는 마취과 판단이라 notes에 적음」은 저작 메모가 남은 것. 메모를 빼고 유보")},
  'shape': 'FF'},
'18.5': {
  'd0': '이게 듣기 시작해도 산소포화도는 천천히 돌아와요.',
  'why': 'once this hits로 약이 듣기 시작하는 때를 조건으로 밝히고, should로 확실한 약속이 아니라 기대라는 말투예요.',
  'c': {'d0': ('기타', "「…늦게 돌아올 수 있어요」 — W19 「수」·「있어」 칸. 같은 덜 안심되는 예상을 다른 어미로"),
        'why': ('기타', "끝의 「결과 예측 문장이라 notes에 적음」은 저작 메모가 남은 것. 메모를 빼고 should의 말투를 설명")},
  'shape': 'SS'},
'19.0': {
  'd0': '100퍼센트 산소로 환기해도 산소포화도가 낮아요.',
  'd1': '백 환기는 손으로 백을 짜서 숨을 넣어요.',
  'c': {'d0': ('안전', "「100퍼센트 산소로 환기하려고 백을 연결해요」 — %s. 「~려고」. 환기는 그대로 둔 덜 안심되는 상태(S)로 — 숫자는 그대로" % CR),
        'd1': ('기타', "W19 「마스」 칸 — 같은 참인 사실을 다른 말로")},
  'shape': 'SF'},
'19.1': {
  'blank': ('tube', ['menu', 'song', 'weather', 'tube']),
  'decoy': 'the weather,',
  'c': {'blank': ('안전', "tray·tape·cart — 'Checking the seal, the tape, and breath sounds'는 점검할 곳(튜브)을 다른 물건으로 바꾼 그럴듯한 점검(확인 대상 바꾸기). 뜻이 서지 않는 말로"),
        'decoy': ('안전', "'the tape,' — 1번 자리 'Checking the seal, the tape, and breath sounds'가 빈칸 tape와 같은 확인 대상 바꾸기. 뜻이 서지 않는 조각으로")}},
'19.2': {
  'blank': ('quickly', ['quickly', 'slowly', 'loudly', 'politely']),
  'd0': '회복과 상관없이 바로 도움을 부를게요.',
  'why': "if he doesn't come up quickly로 도움을 부를 조건을 밝혀요.",
  'c': {'blank': ('정답둘', "fully·easily — 'if he doesn't come up fully/easily'도 도움을 부를 조건으로 장면에서 맞음. 뜻이 서지 않는 부사로"),
        'd0': ('안전', "「빨리 회복 안 되면 부를 번호 볼게요」 — %s. 더 엄격한 약속(W, 조건 없이 바로 부르기)으로" % CR),
        'why': ('기타', "끝의 「조건을 붙인 호출은 notes에 적음」은 저작 메모가 남은 것(위기에서 호출에 조건을 붙인 keyPhrase — 검토 A 판정). 메모를 뺌")},
  'shape': 'WS'},
'19.3': {
  'd0': '산소가 떨어지고 있는데 혈압도 떨어져요.',
  'd1': '산소가 떨어지는 이유는 여러 가지예요.',
  'c': {'d0': ('정답둘', "「산소가 빠르게 떨어지고 있는데 …」 — tagline('dropping fast')에서 빠르게 떨어지는 장면이라 정답에 '빠르게'만 더한 말은 맞는 번역으로 읽힘. 덜 안심되는 상태(S)로"),
        'd1': ('기타', "「…여러 가지일 수 있어요」 — W19 「수」·「있어」 칸. 같은 참인 사실을 다른 어미로")},
  'shape': 'SF'},
'19.4': {
  'd1': '경보가 울리니 회로를 확인해요.',
  'decoy': "so let's paint",
  'c': {'d1': ('안전', "「회로를 확인할 연결부를 잡아요」 — %s. 정답 행동(회로 확인)을 남긴 참인 다른 이유(S)로 — 「다 괜찮아 보이니」가 검토 A에서 바뀌어도 맞음" % CR),
        'decoy': ('안전', "'so let's chart' — 1번 자리 'so let's chart the circuit'은 위기에서 점검을 기록으로 바꾸는 말. 뜻이 서지 않는 조각으로")},
  'shape': 'SS'},
'19.5': {
  'd0': '다시 떨어지고 있어요 — 산소포화도가 나빠졌어요.',
  'c': {'d0': ('정답둘', "「…산소포화도가 조금 나아졌어요」 — 'sats look better'는 '조금 나아졌어요'로도 맞게 옮겨져 정답이 둘. 덜 안심되는 상태 보고(S)로")},
  'shape': 'SS'},
'20.0': {
  'd1': '윤상갑상막절개술은 목 앞쪽을 절개해요.',
  'blank': ('ready', ['ready', 'painted', 'cleaned', 'dated']),
  'c': {'d1': ('기타', "「…키트에는 작은 튜브가 있어요」 — W19 「있어」·「튜브」 칸. 같은 장면의 참인 사실(F)로"),
        'blank': ('안전', "counted — 'open and counted'는 위기에서 키트를 '세어 뒀다'는 확인 보고로 바꾸는 말(지시문 실패 목록). 뜻이 서지 않는 말로")},
  'shape': 'SF'},
'20.1': {
  'blank': ('head', ['foot', 'head', 'price', 'corner']),
  'c': {'blank': ('정답둘', "side — 목 앞을 절개하는 외과의는 실제로 침대 옆에 서므로 'at the side of the bed'가 장면에서 맞음. 뜻이 서지 않는 price로")}},
'20.2': {
  'd0': '환기가 안 돼서 도움을 부르고 있어요.',
  'decoy': 'the lights',
  'c': {'decoy': ('안전', "'the day shift' — 2번 자리 'I'm calling for all the day shift'가 위기에서 동원할 도움을 주간 근무자로 좁히는 말로 읽힘(호출 대상 바꾸기). 뜻이 서지 않는 조각으로"),
        'd0': ('안전', "「도움을 전부 부를 번호를 눌러요」 — %s. 부르기는 그대로 둔 참인 다른 이유(S)로" % CR)},
  'shape': 'SF'},
'20.4': {
  'decoy': 'Doctor,',
  'why': 'Everyone으로 팀 전체를 부르고 this is로 지금 상황을 선언해요. 외과적 기도로 넘어갈지는 마취과가 정해요.',
  'c': {'decoy': ('정답둘', "'Team,' — 0번 자리 'Team, this is a surgical airway now'는 ko 「여러분」에 그대로 맞음. 한 사람을 부르는 말로"),
        'why': ('기타', "끝의 「기도 계획 선언은 마취과 판단이라 notes에 적음」은 저작 메모가 남은 것(keyPhrase 쟁점 — 검토 A 판정). 메모를 빼고 유보")}},
'20.5': {
  'd1': '키트를 열어 외과의께 드렸어요.',
  'c': {'d1': ('안전', "「키트를 열려고 쟁반에 올려 뒀어요」 — %s. 「~려고」. 정답 행동(열어 두기)을 남긴 뒤 단계(N, 건네기)로 — '외과의가 쓰게 열어 뒀어요'는 tagline(외과의를 위해 키트를 열어 둠)과 겹쳐 정답 둘이 되어 피함" % CR)},
  'shape': 'FN'},
}
ORD = {
'17': {'lines': {0: {'en': 'His pressure crashed right after the drugs.', 'ko': '약물 직후 혈압이 급격히 떨어졌어요', 'note': '상황', 'icon': 'chartup'},
                 1: {'en': "So I'm calling for help and the crash cart.", 'ko': '그래서 도움과 응급 카트를 부르고 있어요'},
                 2: {'en': 'Until they arrive, epinephrine and fluids are ready to go.', 'ko': '올 때까지 에피네프린과 수액은 바로 갈 준비 됐어요'}},
       'why': '약물 직후 혈압이 떨어졌다고 알리고, 그래서 도움과 카트를 부르고, 올 때까지 에피네프린과 수액을 준비해 둔 뒤, 에피네프린이 들어간다고 알려요.',
       'c': ('기타', "1↔2와 2↔3 교환이 자연스러움(세 줄 모두 단독으로 섬). 1줄 'This looks like anaphylaxis to me'는 간호사가 진단을 말하는 줄(역할 경계). 1줄을 상황 보고(17.3)로, 2줄을 'So'로, 3줄을 'Until they arrive'로 묶음. 4줄(17.5 keyPhrase)은 검토 A 판정에 따라 바뀔 수 있음")},
'18': {'lines': {1: {'en': "With the seal tight, I'm adding a jaw thrust as you asked.", 'ko': '꽉 밀착한 채 지시하신 대로 턱 들기를 더할게요', 'note': '턱 들기', 'icon': 'handshake2'},
                 2: {'en': "If the jaw thrust isn't enough, succinylcholine is drawn up and ready.", 'ko': '턱 들기로 부족하면 석시닐콜린은 준비됐고 뽑아 뒀어요'}},
       'why': '경련 때문에 꽉 밀착한다고 알리고, 밀착한 채 지시대로 턱 들기를 더하고, 그걸로 부족할 때를 대비해 석시닐콜린을 준비했다고 한 뒤, 곧 들어간다고 알려요.',
       'c': ('안전', "2줄 'With the seal tight, I'm increasing oxygen to one hundred percent'는 간호사가 산소 설정을 바꾸는 말(지시문이 짚은 역할 경계). tagline의 지시(턱 들기)를 따르는 말로. 2↔3 교환('In case that's not enough'가 1줄 뒤에도 섬)이 자연스러워 3줄을 2줄의 턱 들기에 묶음. 3줄(18.1)·4줄(18.4) keyPhrase 문장은 검토 A 판정에 따라 바뀔 수 있음")},
'20': {'lines': {1: {'en': "So I'm calling for all available help.", 'ko': '그래서 동원 가능한 도움을 전부 부르고 있어요'},
                 2: {'en': 'While they come, the cricothyrotomy kit is open and ready.', 'ko': '오는 동안 윤상갑상막절개술 키트가 열려 있고 준비됐어요'},
                 3: {'en': 'And the surgeon is here now, at the head of the bed.', 'ko': '그리고 외과의가 지금 침대 머리맡에 와 있어요'}},
       'why': '삽관도 환기도 안 된다고 알리고, 그래서 도움을 전부 부르고, 오는 동안 키트를 열어 두고, 외과의가 머리맡에 왔다고 알려요.',
       'c': ('기타', "4줄 'With the kit open, the surgeon is at the head of the bed now'는 키트와 외과의 위치를 억지로 묶은 말(지시문). 1↔2·2↔3 교환('For that'이 1줄에도 걸림)도 자연스러움. 2줄 'So', 3줄 'While they come', 4줄 'here now'로 사슬을 만듦")},
}
