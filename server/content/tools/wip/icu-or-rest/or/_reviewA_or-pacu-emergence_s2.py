"""A 검토 2단계(or-pacu-emergence) — 제안 값을 메모리 사본에 적용하고 검사기 함수로 확인. 대상 파일은 읽기만 한다."""
import sys, copy, pathlib, re, collections, difflib, yaml
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
import verify_lesson_content as V
SRC = yaml.safe_load(open(HERE / 'or-pacu-emergence.yaml'))
# ── keyPhrase: 요청서 권고 값 (en, ko, chunks, words)
KP = {
 '2.2': ("Let me make sure your breathing is fine.", "호흡이 괜찮은지 제가 확인해 볼게요.", ["Let me make sure","your breathing","is fine","."], ['w-breathe','w-fine']),
 '6.2': ("I'll have naloxone ready in case it worsens.", "악화될 수 있으니 날록손을 준비해 둘게요.", ["I'll have naloxone","ready","in case it worsens","."], ['w-naloxone','w-ready','w-worsen']),
 '8.2': ("I can ask the doctor about medication to help it settle.", "가라앉게 도와줄 약이 있는지 의사 선생님께 여쭤볼게요.", ["I can ask","the doctor","about medication","to help it settle","."], ['w-medication','w-help','w-settle']),
 '9.2': ("Get an oral airway ready in case he needs it.", "필요할 수 있으니 구강 기도기를 준비해 주세요.", ["Get","an oral airway","ready","in case he needs it","."], ['w-oral','w-airway','w-ready','w-need']),
 '11.2': ("I'll notify anesthesia now in case it doesn't improve.", "나아지지 않을 수 있으니 지금 마취과에 알릴게요.", ["I'll notify anesthesia","now","in case","it doesn't improve","."], ['w-notify','w-anesthesia','w-improve']),
 '16.0': ("I think she's in laryngospasm — apply positive pressure now.", "후두경련 같아요 — 지금 양압을 걸어 주세요.", ["I think","she's in laryngospasm","— apply positive pressure","now","."], ['w-laryngospasm','w-apply','w-positive']),
 '18.0': ("He's stopped breathing after the opioids — bag him now.", "마약성 진통제를 맞은 뒤 숨이 멈췄어요 — 지금 백을 짜 주세요.", ["He's stopped breathing","after the opioids","— bag him","now","."], ['w-breathe','w-opioid','w-bag']),
 '18.1': ("Call the code team and give naloxone per protocol.", "코드팀을 부르고, 프로토콜에 따라 날록손을 주세요.", ["Call","the code team","and give naloxone","per protocol","."], ['w-give','w-naloxone','w-call','w-code','w-team']),
 '20.1': ("Call the code, get help, and start fluids now.", "코드를 부르고, 도움을 요청하고, 지금 수액을 시작하세요.", ["Call the code",", get help",", and start fluids","now","."], ['w-fluid','w-call','w-code','w-help']),
}
KPCH = {
 '1.2': ["Let's reposition","his head","to keep it open","."], '2.1': ["Take","slow, deep breaths","for me","."],
 '4.2': ["Let me know","if it gets worse","and","I'll help","."], '5.0': ["Your surgery","is all done","and","it went well","."],
 '5.1': ["You're in","the recovery room","— it's Thursday afternoon","."], '7.1': ["This","may be","residual neuromuscular blockade","."],
 '8.1': ["The shivering","is common","as you wake up","."], '9.0': ["I hear snoring","— his airway","is partially obstructed","."],
 '14.2': ["I'll keep","stimulating her","and watching closely","."], '15.2': ["Let's","check for","a reversible cause","."],
 '16.2': ["Perform","a jaw thrust","and get","the airway open","."],
}
# ── 비keyPhrase: (심각도, en, ko, chunks, words, goal, why, 까닭)
NK = {
 '2.4': ('MEDIUM', "Let me know if you still feel short of breath.", "그래도 숨이 차면 알려 주세요.", ["Let me know","if you","still feel","short of breath","."], ['w-feel','w-breathe'], 2,
   "산소를 드린 뒤에도 답답함이 남으면 말해 달라는 뜻이에요. \"still\"이 앞의 호소를 들었다는 표시가 돼요.", "환자가 이미 숨이 안 쉬어진다고 호소했는데, 숨이 차면 말하라고 한다"),
 '5.3': ('MEDIUM', "Feeling confused can happen after surgery — I'll keep checking on you.", "수술 뒤에는 혼란스러울 수 있어요 — 제가 계속 살펴볼게요.", ["Feeling confused","can happen","after surgery","— I'll keep checking on you","."], ['w-feel','w-confused','w-surgery','w-keep','w-check'], 2,
   "흔히 있는 일이라고 하되 정상이라고 단정하지 않고, 계속 살펴보겠다고 말해요.", "74세 환자의 혼란을 확인 없이 「정상」이라고 한다"),
 '6.3': ('HIGH', "Let's open his airway and reassess his breathing.", "기도를 열어 주고 호흡을 다시 사정합시다.", ["Let's open","his airway","and reassess","his breathing","."], ['w-airway','w-breathe'], 1,
   "느린 숨은 기다려 보지 않고 기도부터 열어 준 뒤 바로 다시 봐요.", "[안전] 호흡수가 8인데 잠시 두고 본다. 새 문장의 기도 열기는 지금 order 6의 3줄(턱 들기)에 이미 있는 처치다. 숨이 멈춘 환자에게는 기도를 여는 것이 먼저다(F3). 숨은 쉬지만 느린 환자에게 맞춘 근거는 따로 확인하지 못했다"),
 '6.4': ('HIGH', "Call anesthesia now — his rate is down to eight.", "지금 마취과를 불러 주세요 — 호흡수가 분당 8회까지 떨어졌어요.", ["Call anesthesia","now","— his rate","is down to eight","."], ['w-call','w-anesthesia','w-rate'], 2,
   "이미 낮은 호흡수는 더 떨어지기를 기다리지 않고 지금 불러요. 부르는 까닭을 한마디로 붙여요.", "[안전] 이미 8인데 8 아래로 떨어지면 부르라고 한다"),
 '7.3': ('MEDIUM', "I asked her to squeeze my hand and lift her head.", "제 손을 쥐고 머리를 들어 보시라고 했어요.", ["I asked her","to squeeze my hand","and lift","her head","."], ['w-squeeze','w-lift'], 1,
   "무엇을 해 보게 했는지 말하면, 기록하는 동료가 근력을 어떻게 확인했는지 바로 알아요.", "상대가 동료인데 환자에게 하는 말이다"),
 '8.3': ('MEDIUM', "I know it's uncomfortable, but we're working on the shivering.", "불편하신 거 알아요, 떨림이 덜하도록 돕고 있어요.", ["I know","it's uncomfortable",", but we're working","on the shivering","."], ['w-shiver'], 2,
   "불편을 먼저 인정하고, 지나갈 거라는 예측 대신 지금 하고 있는 일을 말해요.", "체온을 재기 전에 지나갈 것이라고 예측한다"),
 '9.4': ('HIGH', "Let's call for help while we clear the obstruction.", "폐쇄를 풀면서 도움을 요청합시다.", ["Let's call","for help","while we clear","the obstruction","."], ['w-call','w-help','w-obstruction'], 2,
   "\"while\"로 부르는 일과 기도를 여는 일을 함께 해요. 풀리는지 보고 나서 부르면 늦어요.", "[안전] 도움 요청을 「풀리지 않으면」으로 미룬다(F5)"),
 '10.4': ('MEDIUM', "Let's recheck the reading and let anesthesia know now.", "수치를 다시 확인하고 지금 마취과에 알립시다.", ["Let's recheck","the reading","and let anesthesia know","now","."], ['w-recheck','w-anesthesia'], 1,
   "다시 재는 동안에도 알리는 일은 미루지 않아요.", "[안전] 90까지 떨어졌는데 다섯 문장 어디에도 알리는 말이 없다"),
 '11.3': ('LOW', "His pressure has been trending low since I last checked.", "지난번 확인한 뒤로 혈압이 계속 낮아지고 있어요.", ["His pressure","has been","trending low","since I last checked","."], ['w-pressure','w-low','w-check'], 1,
   "\"since I last checked\"로 언제부터 낮아졌는지 알려요. 한 번의 값이 아니라 흐름이에요.", "한 시간 동안 낮았는데 이제야 알린다는 말로도 들린다"),
 '12.3': ('LOW', "Her Aldrete score meets discharge criteria now.", "이제 Aldrete 점수가 퇴실 기준을 충족해요.", ["Her Aldrete score","meets","discharge criteria","now","."], ['w-aldrete','w-score','w-meet','w-discharge','w-criteria'], 2,
   "점수가 지금 기준에 닿았다는 사실만 말해요. 퇴실 결정은 따로예요.", "점수는 몇 분 사이에 바뀌므로 `today`가 어색하고, 새 tagline 뒤에서 12.1(아직 채워야 한다)과 부딪힌다. chunks도 `meets discharge / criteria today`로 끊겼다"),
 '13.3': ('MEDIUM', "I know you're scared — let me check your oxygen.", "무서우신 거 알아요 — 산소 수치부터 볼게요.", ["I know","you're scared","— let me check","your oxygen","."], ['w-scared','w-check','w-oxygen'], 1,
   "흥분은 산소가 모자라서 올 수도 있어요. 두려움을 알아준 뒤 산소부터 확인해요.", "원인을 보지 않고 안전하다고만 되풀이한다(13.0과 겹침)"),
 '13.4': ('MEDIUM', "Breathe slowly, and tell me if anything hurts.", "천천히 숨 쉬면서, 아픈 데가 있으면 말해 주세요.", ["Breathe slowly",", and tell me","if anything hurts","."], ['w-breathe','w-slow','w-hurt'], 2,
   "통증도 흥분의 원인일 수 있어요. 함께 숨을 고르면서 짧게 물어요.", "13.2와 거의 같은 말이고, 통증을 묻는 말이 상황에 없다"),
 '14.4': ('HIGH', "I'll update anesthesia now — she's not waking up.", "지금 마취과에 알릴게요 — 깨어나지 않고 있어요.", ["I'll update","anesthesia","now","— she's not waking up","."], ['w-update','w-anesthesia','w-wake'], 2,
   "더 지켜보다 알리지 않고 지금 알려요. 본 것을 뒤에 한마디로 붙여요.", "[안전] 이미 예상보다 늦은데 「곧 깨지 않으면」으로 미룬다"),
 '15.3': ('MEDIUM', "She's still not breathing — I'll keep bagging her.", "아직 숨을 안 쉬어요 — 제가 계속 백을 짤게요.", ["She's still not breathing","— I'll keep","bagging her","."], ['w-breathe','w-keep','w-bag'], 1,
   "환자 상태와 내가 맡은 일을 말하면, 동료는 나머지 일을 맡으면 된다는 걸 알아요.", "15.0에서 학습자가 백을 짜기 시작했는데 상대에게 「시작하라」고 한다"),
 '15.4': ('MEDIUM', "Can you call anesthesia and bring the code cart?", "마취과를 부르고 응급 카트를 가져와 주시겠어요?", ["Can you call","anesthesia","and bring","the code cart","?"], ['w-call','w-anesthesia','w-bring','w-cart','w-code'], 2,
   "앞에 있는 사람에게 바로 부탁하면 누가 할지 분명해요. 여럿이면 이름을 불러요.", "달려온 동료가 한 명인데 `Someone`으로 부르고, 이름을 불러 맡기라는 swap과 반대로 가르친다"),
 '16.3': ('MEDIUM', "She's not moving any air — let's apply positive pressure.", "공기가 전혀 안 통해요 — 양압을 걸어 봅시다.", ["She's not moving","any air","— let's apply","positive pressure","."], ['w-apply','w-positive'], 1,
   "공기가 안 통한다는 것을 먼저 말하고, 마스크를 든 동료와 함께 할 일을 말해요.", "새 tagline에서 백과 마스크를 든 사람은 상대인데 `I can't move air`라고 한다"),
 '18.4': ('MEDIUM', "Keep bagging him while we give the ordered naloxone.", "처방된 날록손을 주는 동안 계속 백을 짜 주세요.", ["Keep bagging him","while","we give","the ordered naloxone","."], ['w-keep','w-bag','w-give','w-naloxone'], 2,
   "약을 주는 동안에도 환기를 멈추지 않아요. 날록손은 처방된 것을 줘요.", "[범위] 날록손의 근거(처방·프로토콜)가 없고, 환기보다 약을 먼저 말한다(F2·F3)"),
 '20.4': ('MEDIUM', "Let's call for backup and start the ordered fluids.", "지원을 요청하고 처방된 수액을 시작합시다.", ["Let's call","for backup","and start","the ordered fluids","."], ['w-start','w-fluid','w-call','w-backup'], 2,
   "부르기를 먼저 말해요. 수액은 처방된 것을 시작해요.", "수액을 호출보다 먼저 말하고 처방 근거가 없다(새 20.1과 순서가 반대)"),
}
# ── ko만 / words만
KPKO = {'1.2': "기도가 계속 열려 있게 머리 자세를 바꿔 봅시다.", '3.2': "변화가 있으면 바로 알릴게요.", '6.0': "호흡수가 떨어지고 있어요 — 지금 분당 8회예요.",
 '7.2': "마취과에 알리고 면밀히 관찰합시다.", '15.1': "마취과를 부르고 기도 카트를 가져오세요.", '16.1': "마취과를 부르고 투약을 준비하세요.", '17.2': "마취과를 부르고 삽관 키트를 준비하세요.",
 '19.2': "마취과를 부르고 바로 상급자에게도 알리세요.", '20.0': "혈압이 급격히 떨어졌어요 — 순환 허탈이 오고 있어요."}
KO = {'1.3': "양쪽 호흡음이 같아요.", '19.4': "지금 상급자에게도 알리고 지원을 요청합시다."}
WORDS_ONLY = {'18.3': ['w-respiratory','w-arrest','w-call','w-code'], '6.0': ['w-respiratory','w-rate','w-drop'], '20.1': ['w-start','w-fluid','w-call','w-code','w-help']}
REMOVE = ['w-eight']
# ── 단어 카드: id -> {필드: 새 값}
WC = {
 'w-check': {'decoyChips': ['cheek']},
 'w-oral': {'distractorsEn': ['nasal','renal'], 'distractorsKo': ['코의','신장의']},
 'w-rate': {'ko': '횟수'},
 'w-take': {'ko': '(숨을) 들이쉬다', 'cue': 'a deep breath 앞에 붙는 동사', 'distractorsKo': ['(자리를) 만들다','(말을) 건네다']},
 'w-flag': {'ko': '짚어 알리다', 'cue': '달라진 것이 보이면 묻어 두지 않고 바로 말하겠다고 할 때', 'distractorsEn': ['chart','mute'], 'distractorsKo': ['기록하다','소리를 끄다'], 'exKo': '변화가 있으면 바로 알릴게요.'},
 'w-update': {'ko': '경과를 알리다'},
 'w-escalate': {'ko': '상급자에게 알리다', 'distractorsKo': ['어림잡아 계산하다','밖으로 대피시키다'], 'cue': '더 높은 사람을 불러 도움을 넓힐 때'},
 'w-collapse': {'ko': '순환 허탈이 오다', 'cue': '피가 제대로 돌지 못해 몸이 더 버티지 못하다'},
 'w-anesthesia': {'ko': '마취(과)'},
 'w-vital': {'en': 'vitals', 'ipa': '/ˈvaɪtlz/', 'chips': [['vi','tals']], 'decoyChips': ['tles']},
 'w-discharge': {'distractorsEn': ['discomfort','disposal'], 'distractorsKo': ['불편감','폐기']},
 'w-improve': {'cue': '상태가 전보다 좋은 쪽으로 갈 때'},
 'w-start': {'cue': '아직 하지 않던 처치에 들어갈 때'},
 'w-sugar': {'cue': 'glucose를 짧고 쉽게 부르는 말'},
 'w-strength': {'cue': '손을 쥐거나 머리를 들 때 근육이 내는 정도'},
 'w-shiver': {'cue': '추울 때 몸이 저절로 덜덜거리는 것'},
 'w-open': {'cue': '감긴 눈꺼풀을 올려 보라고 부탁할 때'},
 'w-medication': {'cue': '의사가 정해 준 대로 시간 맞춰 환자에게 주는 것'},
 'w-over': {'cue': '더 할 것이 남지 않고 마무리된'},
 'w-keep': {'cue': '하던 일이나 상태가 끊기지 않게 할 때'},
 'w-equal': {'ko': '서로 같은'},
 'w-apply': {'ko': '(압력을) 걸다', 'cue': '마스크로 공기를 밀어 넣는 힘을 실어 줄 때'},
 'w-wear-off': {'chips': [['wear'],['off']]},
 'w-pain': {'distractorsKo': ['가려움','근육 경련']},
 'w-confirm': {'cue': '맞는 것 같아도 한 번 더 짚어 틀림없게 할 때'},
 'w-bring': {'cue': '담요나 카트를 들고 이쪽으로 올 때'},
 'w-call': {'cue': '전화나 호출 버튼으로 사람을 오게 할 때'},
 'w-remind': {'cue': '잊어버린 환자에게 몇 번이고 일러 줄 때'},
 'w-bagmask': {'ipa': '/bæɡ mæsk/'},
}
# ── 뉘앙스: (상황, kind) -> {필드: 새 값}
NU = {
 (7,'swap'): {'words': ['w-lift']},
 (9,'swap'): {'who': '신규 간호사에게 · 기도 열기', 'why': '급할 때는 신규에게도 동작 이름(jaw thrust)으로 정확하게 부탁해요.'},
 (12,'swap'): {'who': '신규 간호사에게 · 퇴실 전 평가'},
 (16,'swap'): {'who': '마스크를 잡은 동료에게 · 할 일 알리기', 'why': '급할 때는 지금 무엇을 하는지 소리 내어 분명하게 말해요.',
               'notes': {"I'll see what I can do": '무엇을 하겠다는 것인지 알 수 없어요.', "I'm calling anesthesia now": '누가 부르는지 분명해서 동료는 마스크에만 집중할 수 있어요.', 'Should I maybe call someone': '급한 순간에 되묻는 말이라 호출이 늦어져요.'}},
 (17,'swap'): {'who': '도착한 마취과 의사에게 · 삽관 준비'},
 (18,'swap'): {'words': ['w-breathe']},
}
SCENE = {(9,1): {'who': '도우러 온 동료에게'}, (15,0): {'fix': "She's not breathing — call anesthesia!"}, (20,0): {'who': '도우러 온 동료에게'}}
# ── why만 고치는 문장(en 유지 또는 요청서의 새 en)
WHY = {
 '0.0': "장소를 먼저, 수술 소식을 뒤에 둬요. \"went well\"은 인계에서 문제가 없었다고 들었을 때 하는 말이에요.",
 '2.2': "숨이 안 쉬어진다는 말에는 괜찮다고 하기 전에 먼저 확인하겠다고 답해요.",
 '3.0': "간격을 정해 말해야 팀이 같은 박자로 봐요. 5분은 막 도착했을 때의 예이고, 그 뒤는 기관 기준을 따라요.",
 '3.2': "\"flag\"는 표시만 남기는 게 아니라 짚어서 알린다는 말이에요. \"right away\"로 모아 두지 않겠다고 약속해요.",
 '4.1': "오심 약이 이미 처방돼 있을 때 하는 말이에요. 처방과 앞서 준 약을 먼저 확인해요.",
 '5.0': "\"all done\"을 먼저 말하면 끝났는지부터 궁금한 환자에게 바로 답이 돼요. \"went well\"은 인계에서 들은 대로 말해요.",
 '5.1': "장소와 요일을 함께 말하면 흐릿한 시간 감각을 잡아 줘요. 요일과 시간은 그날에 맞춰 바꿔 말해요.",
 '6.2': "\"in case\"는 나빠지기 전에 갖춰 둔다는 말이에요. 쓸지와 용량은 오더나 프로토콜을 따르고, 마취과는 지금 불러요.",
 '7.1': "\"may be\"는 진단을 단정하지 않고 가능성을 전하는 말이에요. 확인과 처치는 마취과가 정해요.",
 '8.2': "떨림에 약을 쓸지는 오더를 따르는 일이라, 환자에게는 여쭤보겠다고 말해요.",
 '9.2': "필요해지기 전에 손 닿는 곳에 두자는 말이에요. 구역반사가 있으면 넣지 않으니 반사부터 확인해요.",
 '10.2': "\"the trend\"는 한 번의 값보다 방향을 보라는 말이에요. 계속 내려가면 지켜보기만 하지 않고 바로 알려요.",
 '11.2': "낮은 심박수와 혈압은 나아지는지 보고 나서가 아니라 지금 알려요.",
 '12.2': "다섯 항목 가운데 셋이에요. 의식과 산소포화도까지 매겨야 점수가 완성돼요.",
 '14.1': "\"or other causes\"로 가능성을 열어 둬요. 남은 마취제는 투약 기록을 보고 마취과에 물어요.",
 '16.0': "\"I think\"로 짐작임을 밝히고 할 일을 바로 말해요. 꼭 맞는 마스크로 산소를 주며 압을 걸고, 세게 짜지는 않아요.",
 '16.1': "약과 용량은 마취과가 정해요. \"prep for\"는 오면 바로 줄 수 있게 물품을 갖춰 두라는 말이에요.",
 '17.0': "기도를 못 지키는 것과 산소 저하를 함께 말하면, 왜 마취과를 불러야 하는지 바로 전해져요.",
 '18.0': "본 것(\"stopped breathing\")을 먼저 말하고, 언제부터인지를 뒤에 붙여요.",
 '18.1': "호출을 먼저 말해 약 때문에 도움이 늦어지지 않게 해요. 날록손은 오더나 프로토콜에 따라 줘요.",
 '18.2': "\"until he responds\"로 멈추는 때를 정해 둬요. 여기서는 스스로 충분히 숨 쉬는 것을 말해요.",
 '19.1': "흔한 원인 셋이에요. 산소부터 확인하고, 남은 약은 투약 기록을 보고 마취과에 물어요.",
 '20.1': "부르기가 먼저예요. \"call the code\"는 병원 응급팀을 부르는 말이고, 수액은 오더나 프로토콜을 따라요.",
}
# ── order: 상황 -> (심각도, why 또는 None, {줄: (en, ko, note)})
ORDER = {
 1: ('LOW', None, {0: ("While you do that, I'll listen to both sides of his chest.", "그동안 제가 양쪽 가슴을 들어 볼게요", None), 2: ("To keep it that way, let's set his head in a neutral position.", "그대로 유지되게 머리를 바로 둡시다", None)}),
 3: ('MEDIUM', None, {0: ("Every five minutes for now — I'll set the monitor to that.", "우선 5분마다요, 모니터를 그렇게 맞출게요", None)}),
 4: ('LOW', "토할 수 있어 자세 제한이 없으면 먼저 옆으로 눕히고, 위치와 점수를 물은 뒤 약을 알아봐요.", {}),
 5: ('LOW', None, {3: ("So whenever you lose track of where you are, just ask me.", "그러니 어디인지 헷갈리면 언제든 물어보세요", None)}),
 6: ('MEDIUM', None, {0: ("His breathing is slow and shallow — I'm calling anesthesia right now.", "숨이 느리고 얕아요, 지금 마취과를 부를게요", None)}),
 7: ('MEDIUM', "물은 것에 답하며 바로 알리고, 호흡을 본 뒤 힘이 돌아오는지 이어서 지켜봐요.", {0: ("Yes, and it's weak — I'm notifying anesthesia right now.", "네, 힘이 약해요, 지금 마취과에 알릴게요", None)}),
 9: ('MEDIUM', None, {0: ("No — he's snoring, so I'm calling for help and doing a jaw thrust.", "아니요, 코를 골아요, 도움을 부르고 턱을 밀어 올릴게요", None), 2: ("Even with that air moving, I'll keep an oral airway handy.", "공기가 통해도 구강 기도기를 곁에 둘게요", None)}),
 10: ('MEDIUM', None, {0: ("Yes — her sat's dropping, so I'm raising her oxygen and calling anesthesia.", "네, 산소포화도가 떨어져서 산소를 올리고 마취과를 부를게요", None)}),
 11: ('MEDIUM', "바로 알리고 원인을 살핀 뒤, 다시 잰 활력과 함께 도착한 마취과에 넘겨요.", {0: ("His heart rate and pressure are low — I'm calling anesthesia now.", "심박수와 혈압이 낮아요, 지금 마취과를 부를게요", None)}),
 12: ('HIGH', None, {0: ("Not yet — let's score her Aldrete together first.", "아직요, 먼저 함께 Aldrete 점수를 매겨요", None)}),
 13: ('MEDIUM', "어디인지 먼저 알리고 산소부터 확인해요. 그다음 숨을 함께 고르며 아픈 곳을 물어요.", {
      1: ("While you wake up from that, this finger clip checks your oxygen.", "깨어나시는 동안 손가락 집게로 산소를 볼게요", "산소"),
      2: ("With that clip on, try one slow breath with me.", "집게를 끼운 채 저와 천천히 숨 쉬어요", "호흡"),
      3: ("As you breathe like that, point to anywhere that hurts.", "그렇게 숨 쉬면서 아픈 곳을 짚어 주세요", "통증")}),
 14: ('MEDIUM', "바로 알리고 깨워 보면서, 호흡을 먼저 본 뒤 혈당을 확인해 전해요.", {0: ("Not yet — I'm letting anesthesia know right now.", "아직요, 지금 마취과에 알릴게요", None)}),
 15: ('HIGH', "혼자 숨을 넣으며 호출과 카트를 맡기고, 도구를 갖춘 뒤 환기가 되는지 함께 봐요.", {
      0: ("She's not breathing — I'm bagging her now.", "숨을 안 쉬어요, 지금 제가 백을 짤게요", "환기"),
      1: ("While I bag her, call anesthesia and get the airway cart.", "제가 백을 짜는 동안 마취과를 부르고 기도 카트를 가져와 주세요", "호출"),
      2: ("From that cart, hand me suction and an oral airway.", "그 카트에서 흡인기와 구강 기도기를 건네주세요", "준비"),
      3: ("With those ready, watch her chest rise and saturation with me.", "갖춰지면 가슴 움직임과 산소포화도를 함께 봐 주세요", "확인")}),
 16: ('LOW', None, {0: ("I think it's laryngospasm — I'm calling for help, keep that mask sealed.", "후두경련 같아요, 도움을 부를 테니 마스크를 밀착해 주세요", None)}),
 17: ('HIGH', "무슨 일인지 먼저 알리고 호출과 장비를 맡긴 뒤, 그동안 환기하고 도착한 마취과에 전해요.", {
      0: ("Her sats keep dropping, and she can't protect her airway.", "산소포화도가 계속 떨어지고 기도를 못 지켜요", "상황"),
      1: ("Call anesthesia about that, then get the intubation kit.", "그 일로 마취과를 부르고, 삽관 키트를 가져와 주세요", "호출"),
      2: ("While you get it, I'll keep ventilating her with the bag-mask.", "가져오시는 동안 제가 백마스크 환기를 이어 갈게요", "환기"),
      3: ("When anesthesia arrives, I'll report her saturation and what we've done.", "마취과가 오면 산소포화도와 한 일을 알릴게요", "보고")}),
 18: ('MEDIUM', None, {
      0: ("He's not breathing — bag him while I call the code.", "숨을 안 쉬어요, 제가 코드를 부르는 동안 백을 짜 주세요", None),
      1: ("With the code called, I'll get the ordered naloxone.", "코드를 불렀으니 처방된 날록손을 가져올게요", "약"),
      2: ("Once that's given, keep ventilating until he breathes well.", "약이 들어가면 잘 숨쉴 때까지 환기를 이어 가 주세요", None),
      3: ("After he does, we'll watch for that sedation coming back.", "숨을 쉬면 진정이 다시 오는지 지켜봐요", None)}),
 19: ('MEDIUM', None, {0: ("He's still unresponsive — I'm calling anesthesia and holding his airway.", "아직 반응이 없어요, 마취과를 부르고 기도를 지킬게요", None)}),
 20: ('MEDIUM', None, {0: ("Don't silence it — his pressure crashed, so call the code.", "끄지 마세요, 혈압이 급락했으니 코드를 불러 주세요", None)}),
}
TAG = {1:"He just got here from the OR — I'm hooking up his monitor.",3:"She's settled in — how often do you want vitals on her?",6:"That last dose of pain medicine really helped — how's he looking now?",7:"I'm about to chart on her — did you get to check her strength?",9:"He's finally sleeping soundly — should I just let him rest?",10:"I've got a minute — do you need a hand with her?",11:"You keep looking at his monitor — is something going on?",12:"She says she feels great — can I send her up to the floor now?",14:"I'm back from my break — is she awake yet?",15:"I heard her alarm — what do you need?",16:"I've got the bag and mask on her, but something's wrong — what is it?",17:"I saw you wave me over — what's happening with her?",18:"I gave him his pain medicine a few minutes ago, and now he won't wake up!",19:"I just came on shift — how's he doing?",20:"His monitor won't stop alarming — should I silence it?"}

def build():
    d = copy.deepcopy(SRC); S = d['situations']
    q = lambda k: S[int(k.split('.')[0])]['sentences'][int(k.split('.')[1])]
    for k,(en,ko,ch,ws) in KP.items(): q(k).update(en=en, chunks=ch, words=ws); ko and q(k).update(ko=ko)
    for k,ch in KPCH.items(): q(k)['chunks'] = ch
    for k,(sev,en,ko,ch,ws,g,why,r) in NK.items(): q(k).update(en=en, ko=ko, chunks=ch, words=ws, goal=g, why=why)
    for k,ko in {**KPKO, **KO}.items(): q(k)['ko'] = ko
    for k,ws in WORDS_ONLY.items(): q(k)['words'] = ws
    for k,w in WHY.items(): q(k)['why'] = w
    d['words'] = [w for w in d['words'] if w['id'] not in REMOVE]
    for w in d['words']: w.update(WC.get(w['id'], {}))
    for (i,kind),v in NU.items():
        for n in S[i]['nuance']:
            if n['kind'] == kind: n.update(v)
    for (i,j),v in SCENE.items():
        for n in S[i]['nuance']:
            if n['kind'] == 'context': n['scenes'][j].update(v)
    for i,(sev,why,ls) in ORDER.items():
        o = S[i]['order']; why and o.update(why=why)
        for j,(en,ko,note) in ls.items(): o['lines'][j].update(en=en, ko=ko); note and o['lines'][j].update(note=note)
    return d

if __name__ == '__main__':
    d = build(); W = {w['id']: w for w in d['words']}; fail = 0
    def bad(*a):
        global fail; fail += 1; print('FAIL', *a)
    for i,s in enumerate(d['situations']):
        used = {x for q in s['sentences'] for x in q['words']}
        if len(used) < 8: bad('V3', i, len(used))
        for j,q in enumerate(s['sentences']):
            if not V.assembles_to(q['chunks'], q['en']): bad('V5', i, j)
            if V.meaningful_chunks(q['chunks']) < V.min_chunks_for(q['en']): bad('V8', i, j, q['chunks'])
            if V.dangling_chunks(q['chunks']): bad('V9', i, j, q['chunks'])
            for x in q['words']:
                if x not in W or not V.word_appears(q['en'], W[x]['en']): bad('words', i, j, x)
            miss = [x for x in W if x not in q['words'] and V.word_appears(q['en'], W[x]['en'])]
            if miss and f'{i}.{j}' in {**KP, **NK}: print('  태그 안 한 은행 단어', f'{i}.{j}', miss)
        for r in V.check_nuance(s['nuance'], used, True): bad('nuance', i, r)
        for r in V.check_order(s['order']): bad('order', i, r)
        for l in s['order']['lines']:
            n = len([t for t in l['en'].split() if any(c.isalnum() for c in t)])
            if n > 15: bad('order>15', i, n, l['en'])
        g = {q['goal'] for q in s['sentences']}
        if g != {1,2}: bad('goal', i, g)
    for w in d['words']:
        for r in V.check_word_v45(w): (print('  읽어 볼 경고', r) if r[0] == 'W13' else bad('word', r))
        if _k := [x for x in re.findall(r'[가-힣]{2,}', w['ko']) if x[:2] in w['cue']]: print('  cue에 ko가 보임', w['id'], w['ko'], '|', w['cue'])
    c = collections.defaultdict(list)
    for w in d['words']: c[w['ko']].append(w['id'])
    print('같은 ko', [v for v in c.values() if len(v) > 1])
    used = collections.defaultdict(list)
    for i,s in enumerate(d['situations']):
        for j,q in enumerate(s['sentences']):
            for x in q['words']: used[x].append(f'{i}.{j}')
    print('쓰임 0', [x for x in W if x not in used])
    ens = {q['en']: (f'{i}.{j}', q) for i,s in enumerate(d['situations']) for j,q in enumerate(s['sentences'])}
    old = {q['en']: f'{i}.{j}' for i,s in enumerate(SRC['situations']) for j,q in enumerate(s['sentences'])}
    print('## 예문이 옛 en인 카드 → 새 예문 자리')
    for w in d['words']:
        if w['example'] not in ens: print(' ', w['id'], old.get(w['example']), '→ 쓰임', used[w['id']])
    print('## 예문 en은 같고 exKo가 새 ko와 다른 카드')
    for w in d['words']:
        if w['example'] in ens and w['exKo'] != ens[w['example']][1]['ko']: print(' ', w['id'], ens[w['example']][0], w['exKo'], '|', ens[w['example']][1]['ko'])
    print('## 마취팀이 남은 자리')
    for i,s in enumerate(d['situations']):
        for j,q in enumerate(s['sentences']):
            for f in ('ko','why'):
                if '마취팀' in q[f]: print('  문장', f'{i}.{j}', f, q[f])
            for o in q['distractorsKo']:
                if '마취팀' in o or '코드 카트' in o: print('  distractorsKo', f'{i}.{j}', o)
        for n in s['nuance']:
            if '마취팀' in str(n): print('  뉘앙스', i, n['kind'])
        for l in s['order']['lines']:
            if '마취팀' in l['ko']: print('  order', i, l['ko'])
    print('## 새 tagline과 닮은 정답·오답(0.5 이상)')
    sim = lambda a,b: round(difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio(), 2)
    for i,t in TAG.items():
        s = d['situations'][i]; L = [(q['en'], 'X') for q in s['sentences']] + [(l['en'], 'order') for l in s['order']['lines']]
        for n in s['nuance']:
            if n['kind'] == 'swap': L += [(n['before'][0]+o+n['before'][2], 'swap') for o in n['options']]
            if n['kind'] == 'slider': L += [(e, 'slider') for e in n['scale']]
            if n['kind'] == 'context': L += [(z['en'], 'ctx') for z in n['scenes']]
        m = max((sim(t, e), k, e) for e,k in L)
        if m[0] >= .45: print(' ', i, m)
    print('## 같은 상황에서 서로 닮은 새 줄(0.72 이상)')
    for i,s in enumerate(d['situations']):
        L = [(f'{i}.{j}', q['en']) for j,q in enumerate(s['sentences'])] + [(f'{i} order{j}', l['en']) for j,l in enumerate(s['order']['lines'])]
        for a in range(len(L)):
            for b in range(a+1, len(L)):
                if (r := sim(L[a][1], L[b][1])) >= .72: print(' ', r, L[a], L[b])
    print('## 교체 뒤 다시 써야 하는 v46 필드(검사기 지적)')
    for i,s in enumerate(d['situations']):
        for j,q in enumerate(s['sentences']):
            for r in V.check_sentence_v46(j, q): print('  ', f'{i}.{j}', r)
    print('FAIL', fail)
