# or-induction-airway A 뉘앙스 데이터 생성 3/3 (상황 14~20)
import sys
sys.path.insert(0, '.')
from _nu_helpers_or_induction_airway_A import slider, context, swap, dump

D = []

# 14 후두마스크 대안 준비 (마취과)
D.append((14, [
 slider(['w-size', 'w-lma', 'w-incase'],
  "삽관이 안 될 때를 대비해 후두마스크를 준비해 달라는 말을 들었다. 어떻게 알릴까?",
  ["I'll go find an LMA once you say you need one.",
   "The LMA size you asked for is ready and checked.",
   "I've opened every LMA on the cart just in case."], 1,
  "후두마스크는 마취과가 정한 규격을 준비해 확인해 두면 돼요. 필요하다고 한 뒤에 찾으면 늦고, 카트에 있는 것을 전부 열어 두면 낭비돼요.",
  "말씀하신 사이즈의 후두마스크를 준비해서 확인했어요."),
 context(['w-backup'], 'backup', '예비', [
   ('환자에게 (잠들기 전)', 'me', "We have a supraglottic backup device on standby.", False, "We have another breathing option ready, just so we're prepared."),
   ('마취과 의사에게 (보고)', 'speech', "The LMA is here as a backup, within reach.", True, None),
   ('마취 기록', 'board', "LMA prepared as backup airway.", True, None)],
  "뜻은 셋 다 예비 기구예요. 동료와 기록에는 짧게 말해도 되지만, 환자에게 성문 위 기구 같은 말을 쓰면 알아듣기 어렵고 걱정이 돼요. 환자에게는 만약을 위한 다른 방법도 준비해 뒀다고 쉽게 말해요."),
 swap(['w-lubricate', 'w-test', 'w-moment'], '순회간호사 → 마취과 의사 · 후두마스크 건네기', 'speech',
  "I'll look for it once you tell me the tube failed.",
  ["I'll look for it once you tell me the tube failed.",
   "It's tested, lubricated, and in my hand when you ask.",
   "I'll decide the size myself and open it when I like."], 1,
  ["튜브가 안 들어간 뒤에 찾기 시작하면 그동안 환자의 산소가 떨어진다.",
   "확인과 윤활까지 끝내 두어 필요한 순간 바로 건넬 수 있다.",
   "규격과 사용 시점은 마취과가 정하는데 간호사가 혼자 정한다."],
  "후두마스크는 확인하고 윤활까지 해 둬야 필요할 때 바로 건넬 수 있어요. 튜브가 안 들어간 뒤에 찾기 시작하면 환자는 그동안 산소가 떨어져요. 규격과 사용 결정은 마취과가 해요.",
  "확인했고 윤활제도 발라 뒀어요, 말씀하시면 바로 건네 드릴게요"),
]))

# 15 삽관 실패 저산소 (마취과)
D.append((15, [
 slider(['w-call', 'w-help', 'w-cart'],
  "삽관이 실패하고 산소포화도가 떨어지는 위기다. 도움과 카트를 어떻게 부를까?",
  ["Does anyone have a spare moment to help us in here?",
   "I need some help in here whenever someone is free.",
   "I need the difficult airway cart and extra hands in here now."], 2,
  "위기에서는 필요한 것과 급함을 짧고 분명하게 불러요. 머뭇거리는 말로는 사람이 오지 않고, 한가할 때 오라는 말로는 무엇이 급한지 전해지지 않아요.",
  "어려운 기도 카트와 일손이 지금 필요해요."),
 context(['w-help'], 'help', '도움', [
   ('마취과 의사에게 (위기)', 'speech', "I'm calling for help and the difficult airway cart.", True, None),
   ('마취 기록', 'board', "Help called; difficult airway cart brought into the room.", True, None),
   ('마취과 의사에게 (위기)', 'speech', "If it's convenient, I was wondering whether I might call for some help.", False, "Calling for help now.")],
  "뜻은 셋 다 도움을 청한다는 거예요. 위기에서 동료에게 공손하게 에둘러 말하면 시간이 새요. 지금 부른다고 짧고 분명하게 말해요."),
 swap(['w-surgeon', 'w-alert', 'w-possible'], '순회간호사 → 마취과 의사 · 외과의 알림', 'speech',
  "Nothing's decided yet, so I won't bother the surgeon.",
  ["Nothing's decided yet, so I won't bother the surgeon.",
   "I told the surgeon to start cutting right away.",
   "I've let the surgeon know a surgical airway may be needed."], 2,
  ["결정이 나지 않았다며 미루면 필요할 때 외과의가 준비할 시간이 없다.",
   "시작을 지시하는 말이라 마취과의 결정을 넘는다.",
   "가능성을 미리 알려 외과의가 준비하게 하고 결정은 마취과에 남긴다."],
  "외과적 기도 가능성은 미리 외과의에게 알려야 준비할 시간이 생겨요. 결정되지 않았다며 미루면 필요할 때 늦고, 시작하라고 지시하면 마취과의 결정을 넘어요. 알리는 것까지가 간호사의 몫이에요.",
  "외과적 기도가 필요할 수 있다고 외과의에게 알렸어요"),
]))

# 16 흡인 발생 대응 (마취과)
D.append((16, [
 slider(['w-suction', 'w-deep', 'w-airway'],
  "유도 중 환자가 토해서 기도로 넘어갔다. 마취과 의사가 흡인을 요청한다. 간호사는 어떻게 답할까?",
  ["I'm suctioning now and I'll tell you what comes up.",
   "I'm suctioning and I'll turn him onto his side myself.",
   "I'm suctioning and treating his lungs at the same time."], 0,
  "위기에서도 무엇을 하는지와 보이는 것을 짧게 알려야 팀이 같은 그림을 봐요. 체위 변경이나 폐 치료까지 스스로 맡겠다고 하면 마취과의 판단을 넘어요.",
  "지금 흡인하고 있고, 올라오는 것을 알려 드릴게요."),
 context(['w-suction'], 'suction', '흡인', [
   ('보호자에게 (설명)', 'me', "Oropharyngeal suctioning was performed after emesis with aspiration.", False, "We cleared his airway right away, and we're watching his breathing closely."),
   ('마취과 의사에게 (위기)', 'speech', "Suctioning the airway deeply right now.", True, None),
   ('마취 기록', 'board', "Airway suctioned after emesis.", True, None)],
  "뜻은 셋 다 기도 흡인이에요. 동료와 기록에는 짧은 임상어가 맞지만, 보호자에게 구인두 흡인 같은 말을 쓰면 알아듣기 어렵고 겁이 나요. 보호자에게는 기도를 바로 비웠고 호흡을 지켜본다고 쉽게 알려요."),
 swap(['w-turn', 'w-side', 'w-clear'], '순회간호사 → 마취과 의사 · 흡인 중', 'speech',
  "Don't worry, it's probably nothing serious.",
  ["I'm suctioning now — tell me when you want him turned.",
   "Don't worry, it's probably nothing serious.",
   "I'll turn him onto his side and start treating the lungs myself."], 0,
  ["하는 일을 알리고 돌려 눕히는 시점은 마취과의 지시를 기다린다.",
   "별일 아니라고 안심시키는 말이라 위기 상황을 축소한다.",
   "체위 변경과 폐 치료를 혼자 정하는 말이라 마취과의 몫을 넘는다."],
  "흡인이 일어났을 때 간호사는 흡인하면서 무엇을 할지 마취과의 지시를 기다려요. 별일 아니라며 줄여 말하면 위기가 가볍게 들리고, 직접 눕혀 치료를 시작하면 판단을 넘어요.",
  "지금 흡인하고 있어요 — 돌려 눕히실 때 말씀해 주세요"),
]))

# 17 유도 중 아나필락시스 (마취과)
D.append((17, [
 slider(['w-epinephrine', 'w-ready', 'w-cart'],
  "마취과 의사가 아나필락시스를 의심한다. 간호사가 에피네프린 준비를 어떻게 알릴까?",
  ["I'll look for epinephrine if you ask for it.",
   "Epinephrine and fluids are at your side, ready for you.",
   "I'm giving the epinephrine now, since he's crashing."], 1,
  "에피네프린 투여는 마취과가 결정하고 해요. 간호사는 약과 수액을 바로 쓸 수 있게 옆에 두고 말로 알려요. 요청을 기다렸다가 찾으면 늦고, 알아서 주입하면 월권이에요.",
  "에피네프린과 수액이 옆에 준비돼 있어요."),
 context(['w-anaphylaxis'], 'anaphylaxis', '아나필락시스', [
   ('마취과 의사에게 (위기)', 'speech', "Could this be anaphylaxis? I have epinephrine and fluids ready.", True, None),
   ('보호자에게 (설명)', 'me', "He had anaphylaxis with hemodynamic collapse after induction.", False, "He had a severe allergic reaction after the medicine, and the team is treating it."),
   ('마취 기록', 'board', "Anaphylaxis suspected after induction; epinephrine given by anesthesia.", True, None)],
  "뜻은 셋 다 아나필락시스예요. 동료와 기록에는 이 말이 정확하지만, 보호자에게 혈역학 허탈 같은 말을 붙이면 알아듣지 못해요. 보호자에게는 약 때문에 심한 알레르기 반응이 있었다고 쉽게 알려요."),
 swap(['w-stop', 'w-epinephrine'], '순회간호사 → 마취과 의사 · 아나필락시스 의심 시', 'speech',
  "It's probably just a rash, so let's wait and watch.",
  ["I'm stopping the drug myself and giving epinephrine now.",
   "I'll bring epinephrine and fluids now — tell me what to stop.",
   "It's probably just a rash, so let's wait and watch."], 1,
  ["약을 끊고 주입하는 일을 혼자 정하는 말이라 마취과의 결정을 넘는다.",
   "약과 수액을 가져오고, 무엇을 멈출지는 마취과에 묻는다.",
   "단순 발진이라며 지켜보자는 말이라 처치가 늦어진다."],
  "아나필락시스가 의심될 때 원인 약을 멈추고 에피네프린을 쓰는 결정은 마취과가 해요. 간호사는 약과 수액을 가져오고 무엇을 멈출지 묻고 기다려요. 단순 발진이라며 미루면 늦고, 스스로 약을 끊고 주입하면 월권이에요.",
  "에피네프린과 수액을 가져올게요 — 멈출 것을 말씀해 주세요"),
]))

# 18 후두경련 발생 (마취과)
D.append((18, [
 slider(['w-spasm', 'w-seal', 'w-airway'],
  "후두경련으로 환기가 안 된다. 마취과 의사에게 무엇을 어떻게 보고할까?",
  ["The bag is stiff and I hear no air moving.",
   "This is laryngospasm, I'm sure of it.",
   "This is laryngospasm, so give him succinylcholine now."], 0,
  "후두경련인지 판단하고 약을 정하는 건 마취과의 몫이에요. 간호사는 백이 뻣뻣하고 공기 소리가 안 난다는 식으로 본 것을 알려요. 진단을 단정하거나 약까지 말하면 월권이에요.",
  "백이 뻣뻣하고 공기가 움직이는 소리가 안 들려요."),
 context(['w-seal'], 'seal', '밀착', [
   ('마취과 의사에게 (위기)', 'speech', "A seal is when the mask edge touches the face with no leaks so gas can't escape.", False, "Tight seal — positive pressure on."),
   ('마취과 의사에게 (보고)', 'speech', "I'm keeping a tight seal on the mask.", True, None),
   ('마취 기록', 'board', "Mask seal maintained during positive pressure.", True, None)],
  "뜻은 셋 다 마스크가 얼굴에 틈 없이 닿는 밀착이에요. 후두경련 중에는 마취과 의사에게 짧고 분명한 말이 필요해요. 밀착이 무엇인지 풀어 설명하면 그 시간이 아까워요."),
 swap(['w-succinylcholine', 'w-tight', 'w-seal'], '순회간호사 → 마취과 의사 · 후두경련', 'speech',
  "Maybe wait it out; spasms usually pass by themselves.",
  ["I'm drawing up succinylcholine and I'll give it myself.",
   "Maybe wait it out; spasms usually pass by themselves.",
   "I'll keep the seal tight while you give the succinylcholine."], 2,
  ["약을 직접 주겠다는 말이라 투여는 마취과의 몫인데 넘어선다.",
   "기다려 보자는 말이라 산소가 떨어지는 동안 처치가 늦어진다.",
   "마스크 밀착으로 손을 보태고 약은 마취과가 주도록 둔다."],
  "후두경련의 약 선택과 투여는 마취과 의사의 결정이에요. 간호사는 마스크 밀착처럼 손을 보태는 일을 하며 약이 들어가는 동안 곁에서 지켜요. 지나가길 기다리자고 하면 산소가 떨어지고, 직접 약을 주겠다고 하면 월권이에요.",
  "석시닐콜린을 주시는 동안 제가 마스크를 꽉 밀착하고 있을게요"),
]))

# 19 산소포화도 급강하 (마취과)
D.append((19, [
 slider(['w-circuit', 'w-check', 'w-breathsound'],
  "산소포화도가 급하게 떨어진다. 마취과 의사가 원인을 찾는 동안 간호사는 무엇을 알릴까?",
  ["Everything is probably fine with the circuit, I think.",
   "I'm checking the circuit and I'll tell you what I find.",
   "I found it — the circuit is the problem, so swap it now."], 1,
  "원인을 진단하는 건 마취과의 몫이에요. 간호사는 회로 연결처럼 확인할 수 있는 곳을 살피고 본 것을 알려요. 괜찮을 거라고 가정하면 놓치고, 원인을 단정해 교체를 지시하면 월권이에요.",
  "회로를 확인하고 찾은 것을 말씀드릴게요."),
 context(['w-circuit'], 'circuit', '회로', [
   ('마취과 의사에게 (위기)', 'speech', "I'm checking the circuit for a disconnect.", True, None),
   ('마취 기록', 'board', "Circuit checked; no disconnect found.", True, None),
   ('보호자에게 (설명)', 'me', "Breathing circuit integrity was verified to rule out a disconnect.", False, "We checked all the breathing connections to make sure nothing came loose.")],
  "뜻은 셋 다 호흡 회로 점검이에요. 동료와 기록에는 짧은 말이 맞지만, 보호자에게 회로 무결성 같은 말을 쓰면 무슨 일인지 몰라 불안해요. 보호자에게는 연결이 풀리지 않았는지 확인했다고 쉽게 알려요."),
 swap(['w-call', 'w-help', 'w-drop'], '순회간호사 → 마취과 의사 · 포화도가 떨어질 때', 'speech',
  "I'll finish this note first, then see what's wrong.",
  ["I'll finish this note first, then see what's wrong.",
   "Calling for help now, and I'll check the probe and the circuit.",
   "He needs a stronger drug — I'll go get one."], 1,
  ["기록을 먼저 끝내겠다는 말이라 급한 순간에 확인과 도움이 늦어진다.",
   "도움을 바로 부르고 확인할 수 있는 곳을 살핀다.",
   "약이 필요하다고 판단하고 가져오는 일은 마취과의 몫이다."],
  "산소포화도가 급하게 떨어질 때는 도움을 바로 부르고 프로브와 회로처럼 확인할 수 있는 곳을 살펴요. 기록을 먼저 끝내면 늦고, 약이 필요하다고 판단해 움직이면 마취과의 몫을 넘어요.",
  "도움을 지금 부르고 있고, 프로브와 회로를 확인할게요"),
]))

# 20 외과적 기도 준비 (마취과)
D.append((20, [
 slider(['w-cricothyrotomy', 'w-kit', 'w-ready'],
  "삽관도 환기도 안 되는 상황이다. 외과적 기도 키트를 어떻게 알릴까?",
  ["I'll look for the kit if we end up needing it.",
   "The cricothyrotomy kit is open on the tray and ready for you.",
   "I'll start the cricothyrotomy myself while you keep trying."], 1,
  "외과적 기도는 마취과나 외과의가 결정하고 시행해요. 간호사는 키트를 열어 손 닿는 곳에 두고 알려요. 필요할 때 찾으면 늦고, 직접 시작하면 월권이에요.",
  "윤상갑상막절개술 키트가 쟁반 위에 열려 있고 준비됐어요."),
 context(['w-kit'], 'kit', '키트', [
   ('마취과 의사에게 (보고)', 'speech', "The cricothyrotomy kit is open and ready.", True, None),
   ('마취과 의사에게 (위기)', 'speech', "A kit is a package of the instruments we would need to make the emergency airway.", False, "Kit's open on the tray and ready."),
   ('마취 기록', 'board', "Emergency airway kit opened and placed at the head of the bed.", True, None)],
  "뜻은 셋 다 열어 둔 외과적 기도 키트예요. 기록에는 정확히 적고, 위기 순간 동료에게는 짧고 분명하게 말해요. 키트가 무엇인지 풀어 설명하면 그 시간이 아까워요."),
 swap(['w-kit', 'w-tray', 'w-surgeon', 'w-open'], '순회간호사 → 외과의 · 도착했을 때', 'speech',
  "Sorry, I'm still looking for the kit. Give me a bit.",
  ["The kit is open on the tray, right where you can reach it.",
   "Sorry, I'm still looking for the kit. Give me a bit.",
   "I'll wait here until someone tells me what to do."], 0,
  ["키트가 열려 있고 어디 있는지 바로 알려서 외과의가 곧바로 쓴다.",
   "아직 찾는 중이라는 말이라 결정적인 순간에 도구가 없다.",
   "지시만 기다리며 서 있는 말이라 준비된 것이 없다."],
  "외과의가 도착했을 때는 키트가 이미 열려 있고 어디 있는지 분명히 알려야 해요. 아직 찾는 중이라거나 지시만 기다리고 서 있으면 결정적인 순간에 도구가 없어요.",
  "키트는 쟁반 위에 열려 있고 바로 손 닿는 곳에 있어요"),
]))

dump(D, 'add_or-induction-airway_A_nuance_3.yaml')
