# 검토 B 새 값 — 상황 10~14
W19='W19 「있어」(23) 칸 — 「~있어요」 틀이 오답에만 몰림. 같은 뜻을 다른 어미로'
P = {
'10.0': {
  'decoy': 'The door is',
  'c': {'decoy': ('정답둘', "'Fluids are hanging' — 0번 자리 'Fluids are hanging wide open now'가 수액이 활짝 열려 들어간다는 ko에 거의 그대로 맞음. 뜻이 갈리는 해 없는 조각으로")}},
'10.1': {
  'd0': '페닐레프린은 준비됐지만 아직 바이알이에요.',
  'blank': ('ready', ['folded', 'ready', 'boxed', 'warmed']),
  'why': 'drawn up and ready로 뽑아 두었다는 것과 쓸 수 있다는 것을 함께 알려요. 쓸지와 언제 쓸지는 마취과가 정해요.',
  'c': {'d0': ('기타', "「…안 뽑았어요」 — W19 「안」 칸. 같은 덜 안심되는 상태(아직 바이알, S)를 다른 말로"),
        'blank': ('정답둘', "labeled·capped — 'drawn up and labeled/capped'는 장면에서 그대로 맞는 준비 보고. 뜻이 서지 않거나 덜 준비된 말로"),
        'why': ('기타', "끝의 「누가 준비하는지는 notes에 적음」은 저작 메모가 학습자용 해설에 남은 것(keyPhrase 쟁점 — 검토 A 판정). 메모를 빼고 쓰는 결정은 마취과라고 유보")},
  'shape': 'SF'},
'10.2': {
  'd1': '혈압을 매분 재게 기계 설정을 바꿔요.',
  'c': {'d1': ('기타', "오답 둘 다 사실문(지시문 목록). 'every minute'은 그대로 두고 정답 말(재다)을 종속절에 남긴 바로 앞 단계(P) — 숫자만 바꾸지 않음")},
  'shape': 'FP'},
'10.3': {
  'd1': '유도 직후 맥박도 떨어졌어요.',
  'blank': ('induction', ['billing', 'discharge', 'extubation', 'induction']),
  'decoy': 'The room went quiet',
  'c': {'d1': ('안전', "「유도 직전 혈압이 떨어졌어요」 — 유도 뒤를 유도 전으로 뒤집음(지시문 실패 목록). 덜 안심되는 보고(S)로"),
        'blank': ('안전', "incision·transfer — 'dropped right after incision/transfer'는 혈압이 떨어진 때를 장면에서 그럴듯한 다른 때로 바꾼 보고. 뜻이 서지 않는 말로"),
        'decoy': ('안전', "'just before' — 1번 자리 'His pressure dropped just before induction'은 유도 전↔뒤 뒤집기(지시문 실패 목록 「순서·방향 뒤집기」). 0번 자리에 들어가 뜻이 갈리는 해 없는 조각으로")},
  'shape': 'SS'},
'10.4': {
  'blank': ('vasopressor', ['vasopressor', 'wheelchair', 'newspaper', 'screwdriver']),
  'why': 'may need와 if this doesn\'t come up으로 필요할 가능성만 말해 단정하지 않아요. 승압제를 쓸지는 마취과가 정해요.',
  'c': {'blank': ('안전', "diuretic·sedative — 'I may need a diuretic/sedative'는 저혈압에 혈압을 더 떨어뜨리는 약을 말함(약 바꾸기). 약이 아닌 말로"),
        'why': ('기타', "끝의 「…마취과의 몫이라 notes에 적음」은 저작 메모가 남은 것(10.4는 상대의 말 — 검토 A 판정). 메모를 빼고 유보")}},
'10.5': {
  'blank': ('recheck', ['borrow', 'recheck', 'print', 'relax']),
  'c': {'blank': ('안전', "reduce — 'give a fluid bolus and reduce the pressure'는 저혈압에 혈압을 낮추는 방향 뒤집기. record도 'record the pressure'가 장면에서 맞는 말이라 함께 바꿈. 해 없는 print·borrow로")}},
'11.0': {
  'd0': '머리 옆에 패드를 받쳐 드릴게요.',
  'c': {'d0': ('정답둘', "「…패드를 한 장 더 받쳐 드릴게요」 — 머리 밑에 패드를 받치는 정답 행동에 하나를 더한 말. W19 「한」·「더」 칸. 들리는 자리('under')만 바꾼 말(S)로")},
  'shape': 'SF'},
'11.1': {
  'd0': '귀가 이제 흉골절흔보다 낮아요.',
  'd1': '귀가 이제 흉골절흔보다 높아요.',
  'decoy': 'is nearly',
  'c': {'d0': ('기타', "W19 「더」 칸(「더 낮은 위치예요」). 같은 덜 안심되는 보고를 다른 어미로"),
        'd1': ('기타', "W19 「더」 칸. 같은 보고를 다른 어미로"),
        'decoy': ('정답둘', "'is still' — 1번 자리 'His ear is still level with the sternal notch'는 같은 높이라는 ko에 맞음. 덜 안심되는 조각('nearly')으로")},
  'shape': 'SS'},
'11.3': {
  'd1': '자세를 잘 잡으면 기도가 더 잘 열려요.',
  'c': {'d1': ('기타', "오답 둘 다 사실문(지시문 목록). 정답과 같은 틀의 다른 참인 결과(S) — 'easier to see'와 들려 갈림")},
  'shape': 'FS'},
'11.4': {
  'blank': ('neck', ['ankle', 'knee', 'neck', 'elbow']),
  'c': {'blank': ('정답둘', "head·chin·back — 'supporting his head/chin'은 자세 잡기 장면에서 그대로 맞는 말. 이 장면에서 받칠 일이 없는 부위로")}},
'11.5': {
  'd1': '말씀만 하시면 패드를 빼 드릴게요.',
  'c': {'d1': ('기타', "「…패드를 하나 더 얹을게요」 — W19 「더」 칸. 같은 틀에서 동사만(빼기, S)")},
  'shape': 'SS'},
'12.0': {
  'decoy': 'Marking the chart',
  'c': {'decoy': ('안전', "'at the teeth' — 2번 자리 'Securing the tube at twenty-two at the teeth'는 깊이 기준(입술 → 치아)을 바꿔 ko에도 맞고 깊이를 1~2cm 틀리게 함. 0번 자리에 들어가 뜻이 갈리는 조각으로")}},
'12.1': {
  'blank': ('Cuff', ['Water', 'Cuff', 'Budget', 'Chest']),
  'decoy': 'is above',
  'c': {'blank': ('안전', "Circuit·Airway — 'Airway pressure is within the safe range'는 커프 압력 대신 다른 압력을 보고(확인 대상 바꾸기). 뜻이 서지 않는 말로"),
        'decoy': ('정답둘', "'the printed range' — 2번 자리 'within the printed range'는 게이지에 표시된 안전 범위라는 같은 뜻. 1번 자리에 들어가 'Cuff pressure is above the safe range'로 ko와 반대인 덜 안심되는 조각으로(다른 압력으로 바꾸는 조각은 확인 대상 바꾸기라 피함)")}},
'12.2': {
  'd0': '환자를 옮기기 전에 테이프가 잘 붙었는지 확인할게요.',
  'blank': ('draping', ['extubating', 'billing', 'draping', 'suturing']),
  'decoy': 'Let me show you',
  'c': {'d0': ('기타', "오답 둘 다 사실문(지시문 목록)이고 정답은 약속인데 두 오답 모두 상태라 문형 단서. W19 「튜브」·「안」·「보여」 칸. 확인 대상(테이프)은 두고 앞의 때만 소독포보다 앞선 때(옮기기 전)로 바꾼 같은 틀(S)"),
        'blank': ('정답둘', "turning·moving·lifting — 'confirm it's taped well before moving'은 장면에서 그대로 맞음. 그 자리에서 뜻이 서지 않는 때로"),
        'decoy': ('안전', "'after the count' — 2번 자리 'confirm it's taped well after the count'는 확인을 수술 끝으로 미룸. 0번 자리의 해 없는 조각으로")},
  'shape': 'SF'},
'12.3': {
  'why': 'looks right는 눈으로 본 판단이라 단정하지 않는 말투예요. 튜브 깊이는 마취과가 정해요.',
  'c': {'why': ('기타', "끝의 「…마취과의 몫이라 notes에 적음」은 저작 메모가 남은 것(keyPhrase 쟁점 — 검토 A 판정). 메모를 빼고 유보")}},
'12.4': {
  'd1': '커프 압력을 한 번 더 알려 드릴게요.',
  'blank': ('cuff', ['cuff', 'water', 'cap', 'tire']),
  'c': {'d1': ('기타', "오답 둘 다 사실문(지시문 목록)이고 정답 약속·오답 상태라 문형 단서. W19 「튜브」 칸. 확인 대상(커프 압력)·횟수는 두고 전달 방식 동사만 바꾼 같은 약속 꼴(S)"),
        'blank': ('안전', "tube·line — 'check the line pressure one more time'은 커프 압력 대신 다른 압력을 다시 보는 말(확인 대상 바꾸기). 뜻이 서지 않는 말로")},
  'shape': 'FS'},
'12.5': {
  'd0': '테이프 고정됐어요 — 소독포 덮을 준비 거의 됐어요.',
  'blank': ('secure', ['white', 'secure', 'cheap', 'striped']),
  'c': {'d0': ('기타', "「…준비 중이에요」 — W19 「중이」 칸. 같은 덜 안심되는 상태를 다른 말로"),
        'blank': ('안전', "loose·torn·wet — 'Tape's loose — we're ready to drape'는 테이프가 풀렸는데 덮어도 된다는 말(확인하지 않은 안심). 고정 상태와 상관없는 형용사로")},
  'shape': 'SS'},
'13.0': {
  'd0': '마스크 향을 고르고 아이를 차분하게 해 줄게요.',
  'c': {'d0': ('기타', "「마스크를 단단히 잡고…」 — gently를 반대말(단단히)로 뒤집음(⑤). 정답 행동 바로 앞 단계(향 고르기, P)로")},
  'shape': 'PS'},
'13.2': {
  'd0': '잠드는 동안 호흡이 얕아져요.',
  'c': {'d0': ('기타', "오답 둘 다 사실문(지시문 목록)이고 W19 「수」 칸. 지켜보는 대상(호흡)은 두고 덜 안심되는 보고(S)로 — 'Watching'과 들려 갈림")},
  'shape': 'SF'},
'13.4': {
  'why': 'It\'s okay for로 허용한다는 말투이고 right beside him으로 바로 곁이라는 자리를 알려요. 보호자가 함께할지는 마취과와 기관 방침이 정해요.',
  'c': {'why': ('기타', "끝의 「…마취과의 몫이라 notes에 적음」은 저작 메모가 남은 것(keyPhrase 쟁점 — 검토 A 판정). 메모를 빼고 유보")}},
'13.5': {
  'icon': 'check',
  'decoy': 'with a cough',
  'c': {'icon': ('기타', "faceWorried — 편안하게 잠든다는 안심되는 보고에 걱정 얼굴. 아이콘이 뜻과 동떨어짐(지시문 「아이콘이 뜻과 동떨어진 곳」). 상태가 좋다는 보고라 check로"),
        'decoy': ('정답둘', "'slow and steady' — 1번 자리 'He's drifting off slow and steady now'가 편안하게 잠든다는 ko에 맞음. 덜 안심되는 조각으로")}},
'13.1': {
  'blank': ('pediatric', ['musical', 'wooden', 'paper', 'pediatric']),
  'c': {'blank': ('정답둘', "sterile·clean·plastic — 'Ready with the sterile/clean/plastic tube and blade'는 장면에서 그대로 맞는 준비 보고. 뜻이 서지 않는 말로")}},
'14.0': {
  'blank': ('checked', ['checked', 'priced', 'framed', 'boxed']),
  'c': {'blank': ('안전', "cleaned·opened·sealed — 'ready and opened'처럼 확인 자리를 다른 손질로 바꿔 후두마스크 확인이 빠진 보고. 뜻이 서지 않는 말로")}},
'14.1': {
  'd0': '커프는 확인했고 윤활제는 아직이에요.',
  'd1': '윤활제는 커프 뒷면에 발라요.',
  'decoy': 'and blue',
  'c': {'decoy': ('안전', "'wrapped' — 1번 자리 'Cuff is wrapped and lubricated'로 커프 시험(tested)이 빠진 보고가 됨(빈칸 14.0과 같은 갈래). 2번 자리에 들어가 'tested'를 남기는 조각으로"),
        'd0': ('기타', "「…윤활제는 안 발랐어요」 — W19 「안」 칸. 같은 덜 안심되는 상태를 다른 말로"),
        'd1': ('기타', "「윤활제는 후두마스크 뒷면에 발라요」 — W19 「후두」 칸. 같은 참인 사실을 다른 말로")},
  'shape': 'SF'},
'14.2': {
  'd0': '윤활제는 삽입 직전에 발라 둬요.',
  'd1': '필요한 순간에 바로 쓰시게 포장을 열어 둘게요.',
  'c': {'d0': ('기타', "W19 「후두」 칸. 같은 참인 사실을 다른 말로"),
        'd1': ('기타', "오답 둘 다 사실문(지시문 목록)이고 정답 약속·오답 상태라 문형 단서. W19 「후두」·「한」·「있어」 칸. 지금 하는 바로 앞 단계(포장 열기, P, 약속 꼴)로 — 그 순간 늦추지 않음")},
  'shape': 'FP'},
'14.4': {
  'd1': '만약을 대비해 두 사이즈를 서랍에 뒀어요.',
  'c': {'d1': ('기타', "W19 「후두」·「있어」 칸. 같은 틀에서 장소('here')만 바꾼 말(S)")},
  'shape': 'SS'},
'14.5': {
  'd0': '부르는 순간 바로 옆 서랍 안에 있을 거예요.',
  'd1': '부르시기 전에 포장을 미리 뜯어 둘게요.',
  'c': {'d0': ('안전', "「부르는 순간 바로 포장을 뜯을 거예요」 — 부르는 그 순간에야 포장을 뜯는 말이라 후두마스크가 늦어짐. 같은 틀에서 장소만 바꾼 말(S)로"),
        'd1': ('기타', "「후두마스크 포장은 한 손으로도 뜯을 수 있어요」 — W19 「후두」·「한」·「수」·「있어」 칸. 지금 하는 앞 단계(P)로")},
  'shape': 'SP'},
}
ORD = {
'10': {'lines': {1: {'en': "Since then, I'm cycling the blood pressure every minute.", 'ko': '그때부터 혈압을 매분 주기적으로 재고 있어요'},
                 2: {'en': 'Between readings, fluids are running wide open as you ordered.', 'ko': '측정 사이사이 지시하신 대로 수액이 전속력으로 들어가고 있어요'},
                 3: {'en': "If those don't bring it up, phenylephrine is drawn up and ready.", 'ko': '수액으로 안 오르면 쓰시도록 페닐레프린은 준비됐고 뽑아 뒀어요'}},
       'why': '혈압이 떨어진 것을 알리고, 그때부터 매분 재면서, 지시대로 수액이 들어가고 있다고 하고, 수액으로 오르지 않을 때를 대비해 페닐레프린을 준비했다고 알려요.',
       'c': ('안전', "3줄 'Based on those readings, fluids are running wide open now'는 간호사가 수치를 보고 수액 속도를 정한 말(지시문). 4줄 'I may need a vasopressor…'는 승압제가 필요한지를 간호사가 판단하는 말(tagline에서는 마취과 의사의 말). 3줄은 'as you ordered'로 지시에 따른다고, 4줄은 준비만 알리는 말(10.1 keyPhrase)로. 2줄 'Since then'·3줄 'Between readings'·4줄 'those'(수액)로 사슬을 만듦")},
'11': {'lines': {2: {'en': 'Lined up like that, the airway should be easier to see.', 'ko': '그렇게 맞춰지면 기도가 더 잘 보일 거예요'},
                 3: {'en': "If it's still hard to see, tell me and I'll adjust the pad again.", 'ko': '그래도 잘 안 보이면 말씀해 주세요, 패드를 다시 조정할게요'}},
       'why': '패드를 받친다고 알리고, 귀와 흉골절흔이 맞춰졌다고 보고하고, 그렇게 맞추면 기도가 더 잘 보인다고 한 뒤, 그래도 안 보이면 말해 달라며 다시 조정하겠다고 해요.',
       'c': ('기타', "2↔3('That makes the airway easier to see'가 패드 줄 뒤에도 섬)과 3↔4 교환이 자연스러움. 3줄은 귀·흉골절흔 줄에 묶인 'Lined up like that'으로, 4줄은 3줄의 '보인다'에 묶인 'If it's still hard to see'로(판단은 CRNA가 말하게)")},
'12': {'lines': {0: {'en': 'Twenty-two at the lip, just like you said.', 'ko': '말씀하신 대로 입술 기준 22예요'},
                 2: {'en': 'With it secured, the cuff pressure reads within the safe range.', 'ko': '고정했으니 커프 압력은 안전한 범위 안이에요'}},
       'why': 'CRNA가 정한 깊이를 확인하고, 그 깊이에서 고정한 뒤 커프 압력을 알리고, 소독포를 덮기 전에 테이프를 확인해요.',
       'c': ('안전', "1줄 'Twenty-two at the lip looks right for him.' → 2줄 'So I'm securing…'은 간호사가 깊이를 판단해 고정하는 사슬(튜브 깊이는 마취과 몫, 12.3 keyPhrase — 검토 A 판정). 1줄을 CRNA가 정한 깊이를 확인하는 말로. 2↔3 교환('So I'm securing'이 커프 줄 뒤에도 섬)도 자연스러워 3줄을 'With it secured'로 묶음")},
'13': {'lines': {3: {'icon': 'check'}, 1: {'en': "With his mom there, I'll help you keep the mask gentle.", 'ko': '엄마가 있으니 마스크를 부드럽게 대도록 도와드릴게요'}},
       'why': '엄마가 곁에 있어도 된다고 알리고, 마스크를 부드럽게 대도록 돕고, 풍선을 불게 해 달래며, 편안하게 잠든다고 알려요.',
       'c': ('기타', "2줄 'I'll hold the mask gently…'는 흡입 유도 마스크를 간호사가 잡는 말로 읽힘(tagline은 마취과 의사가 잡고 간호사가 돕는 장면 — 지시문이 짚은 곳). 돕는 말로. 1줄(13.4 keyPhrase, 보호자 동석)은 검토 A 판정에 따라 바뀔 수 있음. 4줄 icon faceWorried는 문장 13.5와 같이 check로")},
}
