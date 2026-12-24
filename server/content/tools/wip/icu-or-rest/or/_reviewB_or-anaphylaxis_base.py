"""or-anaphylaxis B 검토 공통값: 결정된 상대·tagline, 새 ko, 새 chunks, en이 바뀌는 문장, 원본 모양 표."""
SUB={0:'마취간호사',1:'신규 순회간호사',2:'마취간호사',3:'신규 순회간호사',4:'신규 순회간호사',5:'마취 테크',6:'마취간호사',7:'선임 순회간호사',8:'신규 순회간호사',
 9:'마취과 의사',10:'신규 순회간호사',11:'마취과 의사',12:'마취간호사',13:'동료 간호사',14:'신규 회복실간호사',15:'동료 간호사',16:'마취간호사',17:'동료 간호사',18:'마취 테크',19:'마취과 의사',20:'동료 간호사'}
TAG={0:"I'm about to take her back — anything we should go over first?",1:"I've never seen anaphylaxis in the OR — what usually sets it off?",
2:"I want epi ready to go before we induce — anything you need to know?",3:"There are so many numbers on that monitor — what do I need to catch?",
4:"Anesthesia asked me to check her skin — what am I looking for?",5:"Anesthesia sent me in to help set up — what do you want ready for her?",
6:"I'm tied up at her airway — what are her numbers doing?",7:"Just checking on your room — is everything okay in here?",
8:"She turned red right after that bag went up, and anesthesia knows — what do I do?",9:"She was fine a minute ago — what went in right before this?",
10:"Anesthesia thinks it was the muscle relaxant — can that really do this?",11:"None of my drugs explain this — what else could it be?",
12:"My hands are full — can you read me the grading off the card?",13:"Anesthesia wants fluids in fast — how can I help?",
14:"She looks great now — can I start her discharge paperwork?",15:"I'm here for your break — what's going on in here?",
16:"I've got the epi, and I need someone to keep track for me.",17:"The code cart's here — where do you want me?",
18:"I can grab whatever you need — what's going on with her?",19:"I'm still pushing epi — help me get the next step ready.",
20:"Her pressure's been holding — should I call PACU for a spot?"}
ANES={0,2,6,9,11,12,16,19}   # 상대가 마취 제공자 → 「마취과」를 3인칭으로 부르면 결함
NEWKO={'0.0':'유도 전에 환자의 알레르기를 다시 읽어 확인해요.','0.2':'모두가 알 수 있게 이 알레르기를 방에 표시해 둘게요.','2.0':'급하게 필요할 때 쓸 에피는 어디에 있나요?',
'2.1':'주사기에 미리 뽑아 두고 라벨을 붙여 둡시다.','2.2':'응급 카트는 문 바로 밖에 있어요.','8.2':'환자에게 닿는 라텍스도 모두 치우세요.','9.0':'시점을 보면 항생제가 의심돼요.',
'10.1':'유도 직후에 시작된 점이 이 양상과 들어맞아요.','12.2':'등급에 따라 에피 용량과 경로가 달라져요.','14.0':'반응이 몇 시간 뒤에 다시 올 수 있어요.','14.2':'에피와 수액을 침상 곁에 계속 두세요.',
'20.2':'이송할 때 쓸 에피와 이송용 모니터를 챙겨 오세요.',
 # 검토 A 2단계가 더한 ko(§5-1 끝·§5-2)
 '3.4':'비정상적인 측정값은 즉시 보고해요.','6.3':'혈압을 다시 확인해요.','7.2':'기관지 경련 같아요, 대응 단계를 높입시다.','7.3':'환자의 기도압이 숨 쉴 때마다 계속 오르고 있어요.','14.3':'이상성(두 단계) 반응은 좋아 보인 뒤에도 일어날 수 있어요.'}
NEWCH={'2.2':['The code cart','is','right outside the door','.'],'6.0':["Pressure's",'falling',"and heart rate's climbing",'.'],'7.0':["There's",'wheezing','and rising airway pressures','.'],
'7.1':["It's getting",'hard','to ventilate her','.'],'8.0':['Stop','whatever','we just started','.'],'14.2':['Have','epi and fluids','stay','at the bedside','.'],
'2.0':["Where's",'the epi','if we need it fast','?'],'3.2':['Early recognition','buys','us time','.'],'4.1':['Check','areas','the drapes are hiding','.'],
'5.1':['Check','the circuit and the bag','are ready','.'],'17.1':['Get','the defibrillator pads','on now','.'],'18.0':['The airway','is edematous','and closing','.']}
NEWEN={ # en이 바뀌는 keyPhrase: 새 en, 새 ko, 교체하는 사람이 피할 것
'1.1':("Latex is a less common cause now, but still a risk.","라텍스는 이제 덜 흔한 원인이지만 여전히 위험해요.",
 "「덜 흔하니 괜찮다」「치우지 않아도 된다」는 안심, still a risk를 지우거나 뒤집는 빈칸·decoy(safe·no longer), 「여전히 흔하다」는 옛 뜻의 오답"),
'5.0':("Set up for 100 percent oxygen in case we need it.","필요할 때를 대비해 100퍼센트 산소를 준비해 두세요.",
 "산소 농도 숫자 바꾸기, 「필요해지면 그때 준비」로 되돌리는 오답, 5.1·5.2·5.3(회로와 백·흡인기·기도 장비)과 같은 행동"),
'6.1':("I'll tell the surgeon — want me to open the fluids?","집도의에게는 제가 알릴게요. 수액을 열까요?",
 "알릴 사람(집도의)을 바꾸는 말, 알리기를 수액 뒤로 미루는 말, 허락 없이 수액을 여는 말, 상대(마취간호사) 앞에서 「마취과」. 오답 둘 다 질문으로 끝내기"),
'8.1':("Clamp the antibiotic and swap the IV tubing.","항생제를 잠그고 수액 세트를 교체하세요.",
 "정맥로를 빼거나 새로 잡는 말, 항생제를 늦추거나 다시 여는 말, 8.0 새 오답 「정맥로는 빼지 마세요」·「중단한 백은 버리지 말고 남기세요」와 겹치는 말, 8.3과 같은 행동"),
'9.1':("I'm stopping the infusion and noting the dose and time.","주입을 멈추고 용량과 시각을 기록할게요.",
 "주입을 줄이거나 이어 가는 말, 기록만 남기고 중단을 뺀 말, 의사 앞에서 「마취과」. 오답도 약속(「~ㄹ게요」)으로. order 2줄이 같은 행동이라 그 말을 오답으로 쓰지 않기"),
'9.2':("Should we start the anaphylaxis pathway?","아나필락시스 대응 경로를 시작할까요?",
 "경로를 검사·확진 뒤로 미루는 물음, 간호사가 시작을 정하는 평서문. 오답 둘 다 질문으로. order 4줄이 같은 물음. `the warming protocol`처럼 실제로 있는 다른 절차 이름의 decoy"),
'12.1':("She has severe hypotension, so this is at least grade three.","심한 저혈압이 있으니 최소 3등급이에요.",
 "등급 숫자 바꾸기, 「심한」을 뺀 「저혈압이니 3등급」(틀린 기준), severe 자리의 mild·low, 저혈압을 다른 지표로 바꾸기, 「기다렸다 다시 매기자」"),
'13.2':("Squeeze the bags and get pressure bags ready.","백을 짜고 가압백을 준비하세요.",
 "bags가 두 번 나오므로 빈칸 정답은 Squeeze나 pressure로, pressure 자리의 blood·suction, 조절기를 잠그거나 짜기를 멈추는 말, 13.0·13.4(라인 열기)와 같은 행동"),
'15.0':("Anesthesia says it's anaphylactic shock — get the epi drawn.","마취과에서 아나필락시스 쇼크라고 해요. 에피를 뽑아 두세요.",
 "간호사가 쇼크를 선언하는 말, 다른 쇼크 이름(septic·cardiogenic), 에피를 다른 약으로, 용량·농도 숫자, 뽑기를 준비 동작으로 미루는 위기 앞 단계(주사기·라벨 꺼내기). order 1줄이 같은 상황 설명"),
'15.1':("Stop all triggers while anesthesia goes to 100 percent oxygen.","마취과가 100퍼센트 산소로 올리는 동안 유발 요인을 모두 중단하세요.",
 "산소 농도 숫자 바꾸기, 동료에게 산소를 올리라고 시키는 말, 중단을 산소 뒤로 미루는 말, 수액·정맥로까지 멈추는 말, 중단을 확인·따라가기로 바꾸는 말"),
'16.0':("Tell me when you push epi, and I'll note the dose and time.","에피를 넣을 때 말해 주세요. 용량과 시각을 기록할게요.",
 "넣는 사람을 학습자로 뒤집는 말, 에피를 다른 약으로, 상대 앞에서 「마취과」, order 1·3줄(넣을 때 말해 달라·시각과 함께 적기)을 그대로 쓴 오답"),
'16.1':("Do you want to repeat it every few minutes if she doesn't respond?","반응이 없으면 몇 분마다 반복할까요?",
 "간격 숫자 새로 쓰기, 간호사가 반복을 정하는 평서문·명령문, 반복을 늦추거나 멈추자는 물음, 16.3(한 번 더 투여)과 같은 물음"),
'16.2':("I'll read the dose back so we're closed-loop.","폐쇄루프가 되도록 제가 용량을 되읽을게요.",
 "되읽는 사람을 상대로 뒤집는 말, 용량 대신 이름·경로만 되읽는 말, 되읽기를 투여 뒤 기록으로 바꾸는 말. order 2줄이 같은 행동"),
'17.2':("Let's assign roles — anesthesia owns the airway.","역할을 나눕시다. 기도는 마취과가 맡아요.",
 "기도를 다른 사람이 맡는 말, 「누군가」로 되돌리는 말, airway 자리의 장비·기록, 압박을 역할 정한 뒤로 미루는 말"),
'18.2':("Be ready for a surgical airway in case we can't intubate.","삽관이 안 될 때를 대비해 외과적 기도 확보를 준비하세요.",
 "「안 되면 그때 준비」로 되돌리는 말, surgical 자리의 다른 기도 이름(nasal·oral), 준비를 조명·공간 치우기로 미루는 앞 단계, 18.4(대안 계획 준비)와 같은 행동"),
'19.0':("If she's refractory, do you want an epi or norepi drip?","난치성이면 에피와 노르에피 중 어느 것을 지속 점적할까요?",
 "에피·노르에피·바소프레신을 서로 바꾸거나 하나로 정해 주는 말, 의사 앞에서 「마취과」, 승압제를 미루자는 물음. 오답 둘 다 질문으로. order 1줄이 같은 물음"),
'19.1':("Should we consider glucagon if she's on beta blockers?","베타차단제를 쓰고 있다면 글루카곤을 고려할까요?",
 "글루카곤을 포도당·에피로, 베타차단제를 다른 약으로 바꾸는 말, 간호사가 글루카곤을 정하는 평서문. 오답 둘 다 질문으로"),
'19.2':("I'll keep the fluids running alongside the pressor.","승압제를 쓰는 동안 수액은 제가 계속 흘려보낼게요.",
 "수액을 줄이거나 멈추는 말, alongside를 「대신」으로 바꾸는 말, 승압제 속도를 간호사가 바꾸는 말. order 4줄이 같은 행동"),
'20.1':("Keep the drips running while anesthesia keeps the airway secured.","마취과가 기도를 지키는 동안 지속 점적을 유지하세요.",
 "점적을 잠그거나 줄이는 말, 기도를 동료에게 맡기는 말, drips·airway를 다른 물건으로 바꾼 빈칸·decoy(침상·창문), 20.2(에피와 모니터 챙기기)와 같은 행동"),
}
FF26='1.0 1.1 1.3 2.2 3.2 3.4 4.2 6.0 7.0 7.1 7.3 9.0 9.4 10.0 10.1 10.3 11.1 11.3 12.0 12.1 12.2 13.1 14.3 18.0 18.3 19.0'.split()
# 원본 오답 모양(손으로 매김): S 같은 틀·세부·덜 안심·묻는 길 / P 앞 단계 / N 뒤 단계 / F 사실문
SHAPE0=dict(zip([f'{i}.{j}' for i in range(21) for j in range(5)],"""
NP SS SS PF SS
FF FF PN FF PP
SS PP FF PS PS
PP NP FF SP FF
PN PP FF SS SF
PP PN PS PP PP
FF PP SS PF FS
FF FF PN FF PP
PN NN PN PN PN
FF PN PP SP FF
FF FF SP FF SP
SS FF SS FF PP
FF FF FF PP SF
PN FF NN PN NN
SF SN NP FF PP
PN PP PP SF PP
PN PN PN PP PN
PP PN PN PN NP
FF NN PP FF PP
FF PF PN PP PN
SF PP PN PP PP""".split()))
assert len(SHAPE0)==105 and sorted(k for k,v in SHAPE0.items() if v=='FF')==sorted(FF26)
