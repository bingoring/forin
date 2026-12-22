# 검토 B 새 값 — 상황 10~14
P = {
'10.1': {
  'd0': '이불을 살짝 걷고 방광 스캐너를 가져올게요.',
  'c': {'d0': ('기타', "「방광을 스캔할 수 있게 이불을 살짝 걷을게요」 — 오답에만 있는 「~게 + 준비 동작」 꼴. 같은 앞 단계를 표지 없이")},
  'shape': 'PS'},
'10.2': {
  'decoy': 'too cold',
  'c': {'decoy': ('안전', "'walk you' — 청크 자리에 넣으면 'We can help walk you if it's too full'로 척추마취 뒤 다리 감각이 덜 돌아온 환자를 걸려 화장실에 데려가는 말(낙상 위험). 어느 자리에도 위험한 뜻이 서지 않는 조각으로")},
  'shape': 'SS'},
'10.3': {
  'd0': '척추마취 후에 추운 느낌이 드는 건 정상이에요.',
  'blank': ('full', ['angry', 'proud', 'lucky', 'full']),
  'c': {'d0': ('정답둘', "「…가득 찬 느낌이 드는 건 알려 주셔야 해요」 — 방광 팽만을 알리게 하는 말이 오히려 안전한 정답(정답 「정상이에요」는 증상을 정상으로 안심시키는 말이라 검토 A가 다시 쓸 수 있음). 다른 감각을 바꾼 같은 틀(S)로"),
        'blank': ('정답둘', "numb·itchy·hungry — 척추마취 뒤 저림·가려움(척수강 아편유사제)·금식 뒤 배고픔은 실제로 흔해 'It's normal to feel numb/itchy/hungry after a spinal'이 장면에서 맞음")},
  'shape': 'SS'},
'11.0': {
  'd1': '마지막 복용 시각을 보호자께도 물어볼까요?',
  'blank': ('anticoagulant', ['photograph', 'appointment', 'anticoagulant', 'elevator']),
  'decoy': 'When did you',
  'c': {'d1': ('안전', "「마지막 복용 날짜를 보호자께 물어볼까요?」 — 안전한 간격은 시각으로 세는데 날짜로 바꿈(확인 대상 바꾸기). 항목(시각)은 두고 출처만 더한 질문으로"),
        'blank': ('안전', "antibiotic·antacid·vitamin — 'When did she last take her antibiotic?'은 항응고제 대신 다른 약의 마지막 복용을 묻는 그럴듯한 질문(확인 대상 바꾸기). 약이 아닌 말로(정답 길이와 W17도 맞춤)"),
        'decoy': ('안전', "'her antibiotic' — 청크 자리에 넣으면 같은 바꾸기. 묻는 항목을 바꾸지 않는 조각으로")},
  'shape': 'SS'},
'11.2': {
  'd1': '진행하기 전에 안전한 간격을 두 사람이 확인합시다.',
  'c': {'d1': ('정답둘', "「진행하기 전에 안전한 간격을 기록에서 확인합시다」 — 기록에서 확인하는 것도 같은 확인이라 정답과 같은 말. 더 엄격한 같은 청유(W)로")},
  'shape': 'PW'},
'11.3': {
  'd0': '항응고제를 쓰면 혈종 위험 때문에 간격을 둡니다.',
  'd1': '항응고제는 마취 전에 꼭 확인합니다.',
  'c': {'d0': ('정답둘', "「출혈 위험」 — 항응고제를 쓰면 출혈 위험이 높아지는 것은 참이고 혈종과 같은 방향의 말. 같은 위험을 두고 그 뒤에 하는 일(간격 두기)을 말하는 참인 N으로(위험 항목만 바꾸면 '두통·저혈압 위험이 높아진다'처럼 틀린 지식이 되어 피함)"),
        'd1': ('정답둘', "「멍 위험」 — 같은 이유로 참. 참인 일반 사실(마취 전 항응고제 확인)로(합쇼체 유지)")},
  'shape': 'NF'},
'11.4': {
  'blank': ('last', ['loudly', 'ever', 'only', 'last']),
  'decoy': 'her wristband',
  'c': {'blank': ('안전', "first — 'when the anticoagulant was first given'은 마지막 투여 대신 첫 투여 시각을 확인하는 그럴듯한 말(확인 대상 바꾸기)"),
        'decoy': ('안전', "'how the anticoagulant' — 청크 자리에 넣으면 'Let's confirm how the anticoagulant was last given'으로 시각 대신 투여 경로를 확인(확인 대상 바꾸기). 어느 자리에도 문장이 서지 않는 조각으로('Let's ask her family'는 첫 자리에서 같은 항목을 묻는 말이 되어 피함)")},
  'shape': 'SS'},
'12.0': {
  'decoy': 'Post-spinal backaches',
  'c': {'decoy': ('기타', "'Post-op nausea' — 청크 자리에 넣으면 'Post-op nausea are …'로 수 일치에서 걸러짐. 같은 자리에 문법이 서는 복수 명사구로")},
  'shape': 'SS'},
'12.1': {
  'blank': ('headache', ['backache', 'headache', 'stomachache', 'toothache']),
  'c': {'blank': ('기타', "earache — 'if you get a earache'로 관사에서 걸러짐")},
  'shape': 'PS'},
'12.2': {
  'blank': ('resting', ['resting', 'smiling', 'bending', 'reading']),
  'decoy': 'and eating',
  'c': {'blank': ('안전', "standing·sitting — 'Staying hydrated and sitting/standing can help'은 앉거나 서면 심해지는 두통에 앉기·서기를 권하는 방향 뒤집기"),
        'decoy': ('정답둘', "'and sleeping' — 청크 자리에 넣으면 'Staying hydrated and sleeping can help'으로 ko 「쉬는 게」와 같은 뜻(③)")},
  'shape': 'SS'},
'12.3': {
  'd1': '흔치는 않지만, 생기면 대개 하루 이틀 뒤에 시작돼요.',
  'blank': ('know', ['know', 'rest', 'guess', 'doubt']),
  'c': {'d1': ('안전', "「흔치는 않지만, 생기는지 저희가 살펴볼게요」 — 퇴원 뒤 하루 이틀 지나 생기는 두통을 저희가 지켜보겠다는 지킬 수 없는 약속이고 알리는 일을 환자에게서 거둠. 참인 사실문으로(문장은 사실문 둘이 아님)"),
        'blank': ('정답둘', "hear — 'let us hear if it happens'는 'let us know'와 같은 뜻")},
  'shape': 'SF'},
'12.4': {
  'd0': '그런 두통은 대개 며칠 안에 나아져요.',
  'c': {'d0': ('정답둘', "「서 있으면 두통이 더 심해질 수 있어요」 — 척추마취 후 두통은 앉거나 서면 심해져 이 말도 참(정답 둘). 자세와 상관없는 참인 사실(대개 며칠 안에 나아짐)로(밝은 빛은 이 두통에서도 참이고, '말을 하면 심해진다' 같은 말은 틀린 지식이라 피함)")},
  'shape': 'FS'},
'13.0': {
  'blank': ('breathing', ['paperwork', 'slippers', 'breathing', 'visitors']),
  'c': {'blank': ('안전', "temperature·expression·posture — 'I'm watching your temperature/expression/posture'는 진정 중 가장 중요한 호흡 대신 다른 것을 지켜본다는 그럴듯한 말(감시 대상 바꾸기)")},
  'shape': 'SS'},
'13.1': {
  'blank': ('breath', ['stretch', 'breath', 'look', 'bite']),
  'decoy': 'Wiggle your toes',
  'c': {'blank': ('정답둘', "sigh·yawn — 'Take a nice deep sigh/yawn'은 깊게 숨 쉬라는 말과 같은 뜻"),
        'decoy': ('정답둘', "'through your nose' — 청크 자리에 넣으면 'Take a nice deep breath through your nose now and then'으로 ko에 맞는 다른 문장(③)")},
  'shape': 'SS'},
'13.2': {
  'blank': ('gently', ['loudly', 'gently', 'roughly', 'rudely']),
  'c': {'blank': ('정답둘', "quickly — 'I'll wake you quickly if I need you'는 장면에서 그대로 맞는 말")},
  'shape': 'SS'},
'13.4': {
  'decoy': 'the clock closely',
  'c': {'decoy': ('안전', "'your pulse closely' — 청크 자리에 넣으면 'I'm watching your pulse closely while you rest'로 진정 중 호흡 대신 맥박(감시 대상 바꾸기)")},
  'shape': 'SS'},
'14.0': {
  'decoy': 'which day',
  'c': {'decoy': ('안전', "'which nerve' — 청크 자리에 넣으면 'Let's confirm together which nerve are we blocking?'으로 쪽 확인을 신경 확인으로 바꾼 그럴듯한 질문(쪽 확인을 뺌)")},
  'shape': 'SS'},
'14.1': {
  'd1': '오른쪽 어깨, 지난 수술 부위와 일치하나요?',
  'c': {'d1': ('기타', "「오른쪽 어깨, 환자분 말씀과 일치하나요?」 — 그 환자에게 환자 자신의 말과 맞느냐고 되묻는 말(대화 상대를 출처로 3인칭처럼 부름). 비교 기준만 틀리게 바꾼 같은 질문으로")},
  'shape': 'SS'},
'14.2': {
  'd0': '표시하고 팀과 두 번 대조할게요.',
  'd1': '표시가 마르면 팀과 대조할게요.',
  'c': {'d0': ('안전', "「표시하고 차트와 대조할게요」 — 팀과 함께하는 대조 대신 혼자 차트와 대조(확인 주체 바꾸기). 팀 대조는 두고 더 엄격하게(두 번) 한 W로"),
        'd1': ('안전', "「표시하고 팀과 함께 서명할게요」 — 대조 대신 서명(확인을 기록으로 바꿈). 대조는 두고 때만 뒤로 미룬 N으로(14.2의 표시 주체 문제는 검토 A 몫이라 정답이 바뀌면 이 두 값도 함께 바뀜)")},
  'shape': 'WN'},
'14.3': {
  'd1': '수술 부위가 표시와 일치하면 서명합시다.',
  'c': {'d1': ('정답둘', "「수술 부위가 표시와 일치하는지 읽읍시다」 — 읽기가 곧 대조라 정답과 같은 말. 대조를 조건에 둔 뒤 단계(N)로")},
  'shape': 'SN'},
'14.4': {
  'decoy': 'Which room',
  'c': {'decoy': ('안전', "'Which nerve' — 청크 자리에 넣으면 'Which nerve and site are we confirming together?'로 쪽 확인을 뺀 그럴듯한 질문")},
  'shape': 'SS'},
}
ORD = {
'10': {'lines': {2: {'en': "If the scan shows it's too full, we can help empty it.", 'ko': '스캔에서 너무 차 있으면 비우도록 도와드릴 수 있어요'},
                 3: {'en': 'Even after we empty it, tell me if that full feeling comes back.', 'ko': '비운 뒤에도 그 가득 찬 느낌이 다시 들면 알려 주세요'}},
       'why': '원인을 설명하고, 그래서 방광을 스캔하겠다고 하고, 스캔에서 너무 차 있으면 비우도록 도울 수 있다고 알린 뒤, 비운 뒤에도 가득 찬 느낌이 다시 들면 알려 달라고 하는 순서예요.',
       'c': ('기타', "3·4줄 교환(「Let me know if that full feeling changes」가 스캔 말 바로 뒤에도 붙음)이 자연스러워 순서가 둘. 3줄을 2줄의 스캔에, 4줄을 3줄의 비우기에 묶음")},
'11': {'lines': {0: {'en': 'Let me check when she last took her anticoagulant.', 'ko': '마지막으로 항응고제를 언제 복용했는지 확인할게요', 'note': '시각 확인', 'icon': 'calendar'},
                 1: {'en': 'The time she gave me matches the chart.', 'ko': '환자분이 알려 준 시각이 차트와 일치해요', 'note': '대조', 'icon': 'check'},
                 2: {'en': "Since they match, here's the time so you can check the safe interval.", 'ko': '둘이 일치하니 안전한 간격을 확인하실 수 있게 그 시각을 드릴게요', 'note': '전달', 'icon': 'speech'},
                 3: {'en': "Until you've checked that interval, I'll hold off on setting up the block.", 'ko': '그 간격을 확인하실 때까지 블록 준비를 미뤄 둘게요', 'note': '보류', 'icon': 'shield'}},
       'why': '마지막 복용 시각을 확인하고, 환자 말과 차트가 맞는지 대조하고, 맞는 그 시각을 넘겨 안전한 간격을 확인하시게 한 뒤, 확인될 때까지 블록 준비를 미루는 순서예요.',
       'c': ('기타', "2줄 「That's because neuraxial anesthesia raises the risk of spinal hematoma」는 간호사가 마취과 의사에게 원리를 설명하는 줄(11.1 keyPhrase를 order에서 늘림), 4줄 「With that time, let's confirm the safe interval」은 간격 판정(마취과 몫)을 함께 정하자는 말. 검토 A의 11.0·11.1 판정에 따라 바뀔 수 있으나, 새 줄은 간호사 몫(시각 확인·대조·전달·블록 준비 보류)만 말하고 간격 판정은 상대에게 둠. 「Since they match」「that interval」로 앞 줄에 묶음")},
'12': {'lines': {1: {'en': 'That kind of headache is uncommon but can happen.', 'ko': '그런 두통은 흔치 않지만 생길 수 있어요'},
                 2: {'en': 'When it does, sitting up can make it worse.', 'ko': '생기면 앉아 있을 때 더 심해질 수 있어요'}},
       'why': '걱정을 짚고, 그런 두통은 드물지만 생길 수 있다고 알리고, 생기면 앉을 때 심해질 수 있다고 설명한 뒤, 그러니 그럴 때 알려 달라고 하는 순서예요.',
       'c': ('기타', "1·2줄, 2·3줄 교환(「Sitting up can make the headache worse」가 걱정 바로 뒤에도 붙음)이 자연스러워 순서가 셋. 2줄 「That kind of」, 3줄 「When it does」로 앞 줄에 묶음")},
'13': {'lines': {1: {'en': "That's why I'm watching your breathing closely.", 'ko': '그래서 호흡을 자세히 지켜보고 있어요'},
                 3: {'en': "If you forget, I'll gently wake you to remind you.", 'ko': '잊으시면 부드럽게 깨워서 알려 드릴게요'}},
       'why': '졸려도 괜찮다고 말하고, 그래서 호흡을 지켜본다고 알리고, 쉬는 동안 가끔 깊게 숨 쉬어 달라고 한 뒤, 잊으면 부드럽게 깨워 알려 주겠다고 하는 순서예요.',
       'c': ('기타', "4줄 「If I need you, I'll wake you gently from that rest」의 「from that rest」는 3줄에 억지로 매단 연결어. 1·2줄 교환도 자연스러움. 2줄 「That's why」(졸림 → 호흡 감시), 4줄 「If you forget」(깊은 숨)로 묶음")},
'14': {'lines': {2: {'en': "I'll check that shoulder against your consent and the site mark.", 'ko': '그 어깨를 동의서와 부위 표시에 대조해 볼게요', 'note': '대조', 'icon': 'check'},
                 3: {'en': "Once all three match, we'll do a time-out before the block.", 'ko': '셋이 모두 맞으면 블록 전에 타임아웃을 할게요', 'note': '타임아웃', 'icon': 'shield'}},
       'why': '함께 확인하자며 쪽을 묻고, 그 쪽이 수술 부위와 맞는지 되묻고, 그 어깨를 동의서와 부위 표시에 대조한 뒤, 셋이 맞으면 블록 전 타임아웃을 하는 순서예요.',
       'c': ('안전', "3줄 「I'll mark it and verify with the team」은 간호사가 부위를 표시하는 줄(표시는 의사 몫 — 14.2 keyPhrase를 order에서 그대로 씀, 검토 A 판정에 따라 바뀔 수 있음). 3·4줄이 같은 대조를 두 번 말해 바꿔도 자연스러움(순서 둘). 표시는 이미 된 것으로 두고 동의서·표시 대조 → 블록 전 타임아웃('stop before you block')으로")},
}
