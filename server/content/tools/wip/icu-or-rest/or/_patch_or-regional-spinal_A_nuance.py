import yaml, glob
FILES = ['add_or-regional-spinal_A_nuance_%d.yaml' % i for i in (1, 2, 3)]
data = {}
for f in FILES:
    data[f] = yaml.safe_load(open(f, encoding='utf-8'))
title_file = {t: f for f in FILES for t in data[f]}
order = []
for f in FILES: order += list(data[f])

def item(k, kind):
    return [n for n in data[title_file[order[k]]][order[k]] if n['kind'] == kind][0]

# ---- swap 새로 쓰기: (옵션 목록, 정답 index, before[1] index, notes 목록(옵션 순서))
SW = {
0: (["I've got you — lean into my arms.", "Don't move! You must not move now!", "You'll be fine, it's an easy position."], 0, 1,
    ["몸을 받쳐 주고 있다고 알려 환자가 기대어 안정되게 한다. 간호사가 체위에서 하는 지지다.", "명령을 되풀이하면 겁먹은 환자가 더 굳는다. 어떻게 지지하는지는 말해 주지 않는다.", "결과 장담뿐이라 무엇을 해야 하는지, 누가 받쳐 주는지 알려 주지 않는다."]),
1: (["It's nothing to worry about, it's just a quick little wipe.", "It's a cold antiseptic, so feeling the cold is expected.", "It's just a quick spray, so it'll be over in no time."], 1, 0,
    ["환자가 물은 것에 답하지 않고 별것 아니라고만 해서 무시당하는 느낌이 든다.", "무엇이고 차가운 게 정상이라는 사실을 함께 말해 준다.", "무엇인지 말하지 않고, 끝나는 시간까지 장담해 틀리면 신뢰를 잃는다."]),
2: (["You're all set — that's exactly where it should be.", "Your dermatomes appear symmetric to cold on both of your sides.", "Thank you — I'll tell the anesthesiologist what you feel."], 2, 0,
    ["간호사가 레벨을 판정한 것처럼 들리고, 틀렸을 때 환자가 잘못 안심한다.", "환자에게 전문어를 써서 알아듣지 못하고, 이것 역시 판정이다.", "환자가 말한 감각을 마취과 의사에게 전하겠다고 해서 레벨 판정을 대신하지 않는다."]),
3: (["Let me check your numbers — I'll tell you what I see.", "It's just the machine being noisy, so just ignore it.", "That's the alarm going off, so something must be wrong."], 0, 1,
    ["먼저 확인하고 본 것을 말해 주겠다고 해서 불안을 줄이고 경보도 놓치지 않는다.", "확인도 전에 소리를 무시하라고 하면 진짜 경보를 놓칠 수 있다.", "확인하기 전에 이상이 있다고 단정해 불안만 키운다."]),
4: (["Try not to be so nervous — it's really not that hard at all.", "It's normal to feel nervous — I'll talk you through it.", "You won't feel a single thing, I promise you that."], 1, 0,
    ["긴장하지 말라는 말은 감정을 무시하고, 쉽다는 말은 근거가 없다.", "긴장을 인정하고 계속 말씀드리겠다는, 간호사가 지킬 수 있는 약속을 한다.", "느낄 것을 장담하는 말이라 눌림이 오면 신뢰가 깨진다."]),
5: (["Great, I trust it's right, so let's get started.", "I'll check the expiration date later, after you draw it up.", "Let's read the label together before we draw it up."], 2, 1,
    ["확인 없이 믿고 넘어가면 이중 확인이 없어진다.", "유효기간은 약을 준비하기 전에 확인해야 해서 순서가 틀리다.", "약을 준비하기 전에 라벨을 함께 읽어 이중 확인의 순서를 지킨다."]),
6: (["I'm checking your breathing and telling the anesthesiologist now.", "That's perfectly normal after a spinal, so don't worry about it.", "Try to relax now, and I'll come back to check on you in a minute."], 0, 1,
    ["환자 곁에서 호흡을 살피며 바로 마취과 의사에게 알린다.", "확인하기 전에 정상이라고 안심시키면 레벨 상승 신호를 놓친다.", "증상을 말한 환자 곁을 떠나고 시간을 약속한다."]),
7: (["We should go ahead and give her some ephedrine.", "Fluids and ephedrine are ready if you want them.", "I'll give her ephedrine now so you don't have to."], 1, 0,
    ["약을 쓰자는 말은 투약 결정을 간호사가 내리는 것처럼 들린다.", "준비 상태를 알리고 쓸지는 마취과 의사가 정하게 둔다.", "지시 없이 승압제를 직접 투여하겠다는 말이라 마취과의 결정을 건너뛴다."]),
8: (["It's probably just pressure, so it's most likely nothing.", "The numbing will kick in soon, so just wait a little bit.", "Thank you — I'll let the anesthesiologist know right now."], 2, 0,
    ["통증을 사정하기 전에 압력일 거라고 단정하면 날카로운 통증을 놓친다.", "마취가 곧 들 거라고 시간을 약속하고 환자를 기다리게 한다.", "말해 준 것에 감사하고 마취과 의사에게 바로 알리겠다고 한다. 간호사의 몫이다."]),
9: (["Stay as still as you can — I'm telling the anesthesiologist.", "That's a totally normal feeling with a spinal, so relax.", "Hold on, I'll go off and find the anesthesiologist for you."], 0, 1,
    ["환자 곁에서 자세를 유지하게 하며 마취과 의사에게 바로 알린다.", "확인하기 전에 정상이라고 안심시키면 신경 자극 신호를 놓친다.", "이상 감각을 말한 환자 곁을 떠나고, 마취과 의사는 바로 곁에 있을 수 있다."]),
10: (["It's just the spinal wearing off, so it'll go away soon.", "Let me scan your bladder to see how full it is.", "You're going to need a catheter right away, I think."], 1, 0,
    ["확인 전에 원인을 단정하고 곧 낫는다고 장담한다.", "원인을 단정하지 않고 스캔으로 먼저 확인한다.", "도뇨는 스캔 결과와 기관 프로토콜, 의사 지시에 따라 정해서 간호사가 먼저 단정하지 않는다."]),
11: (["She's fine, her last dose was a good while ago, I believe.", "The hematoma risk is high, so I don't think we can proceed.", "Her last anticoagulant dose is charted — want me to read it?"], 2, 0,
    ["얼마나 오래전인지 구체적이지 않고, 안전하다는 판단을 간호사가 내린다.", "진행 여부는 마취과 의사가 정하는데 간호사가 중단을 선언하는 말이다.", "기록된 마지막 투여를 알리고 읽어 주겠다고 한다. 판단은 마취과 의사에게 남긴다."]),
12: (["A headache is uncommon, but tell us if you get one.", "You definitely won't get a headache after a spinal.", "Headaches only happen to people who don't drink much."], 0, 1,
    ["드물다는 사실과 생기면 알려 달라는 행동을 함께 전한다. 지킬 수 없는 약속이 없다.", "결과를 장담하는 말이라 두통이 오면 신뢰가 깨진다.", "근거 없이 원인을 단정해 환자 탓으로 들린다."]),
13: (["Go ahead and sleep, I'm stepping away for a minute.", "It's okay to be sleepy — I'm watching your breathing.", "Don't fall asleep now, you really have to stay awake."], 1, 0,
    ["진정 중인 환자의 호흡을 지켜보지 않고 곁을 떠난다.", "졸린 건 괜찮다고 하면서 호흡을 지켜보고 있다고 알려 안심시킨다.", "진정 중인 환자에게 깨어 있으라고 다그쳐 불안하게 만든다."]),
14: (["Yes, that's right, so there's no need to check it again.", "Surgical site laterality is verified per Universal Protocol.", "Thanks — let's check it together against the chart and mark."], 2, 0,
    ["환자 말만 믿고 확인을 건너뛰어 부위 오류를 막지 못한다.", "환자에게 전문어를 써서 알아듣지 못하고, 환자 참여도 없다.", "환자가 말한 부위를 차트와 표시와 함께 대조하겠다고 알린다."]),
15: (["I'm calling for help and getting suction and the bag ready.", "Let's push the pressors and start bagging her right now.", "I'll step out for a moment to go and find her family now."], 0, 1,
    ["도움을 부르고 장비를 준비하는 간호사의 역할이다. 처치 결정은 마취과 의사에게 남는다.", "승압제 투여와 환기 시작은 마취과 의사가 정하는데 간호사가 하자고 정하는 말이다.", "위기 순간에 현장을 떠나 도움이 필요한 일을 비운다."]),
16: (["I think she's just anxious, so let's keep going.", "I'll get the lipid emulsion and call for help.", "Let's stop the injection and give the lipid emulsion."], 1, 0,
    ["초기 징후를 불안으로 돌려 위험 신호를 놓친다.", "지질 유제를 가져오고 도움을 부르는 간호사의 몫이다. 쓸지는 마취과 의사가 정한다.", "주입 중단과 지질 유제 투여는 마취과 의사가 결정하는데 간호사가 하자고 정하는 말이다."]),
17: (["I'm sure her rate will come back up on its own in a little while.", "Let's give atropine now and get ready to start pacing.", "Her rate is still dropping — I'm bringing the crash cart."], 2, 0,
    ["확인되지 않은 낙관으로 위기를 줄여 말한다.", "아트로핀과 페이싱은 마취과 의사가 정하는데 간호사가 하자고 정하는 말이다.", "본 것을 분명히 말하고 응급 카트를 가져오는 간호사의 몫이다."]),
18: (["I'm checking your legs and calling anesthesia right now.", "That's probably just the spinal wearing off, nothing serious.", "Try to rest now, and I'll check on you again in the morning."], 0, 1,
    ["다리 상태를 사정하며 바로 마취과에 알린다. 환자 곁에서 하는 일이다.", "확인하기 전에 마취가 풀리는 중이라고 단정해 척추혈종 신호를 놓친다.", "악화되는 증상을 말한 환자를 쉬게 하고 확인을 미뤄 위험하다."]),
19: (["I'll step back for now and wait until it stops on its own.", "I'm protecting his head and I'm calling for help now.", "Hold him down firmly so that he can't move at all."], 1, 0,
    ["경련 중인 환자 곁을 떠나 보호와 도움 요청을 놓친다.", "머리를 보호하고 도움을 부르는, 경련 중 간호사가 하는 일이다.", "경련 중에 몸을 눌러 붙잡으면 다칠 수 있어 하지 않는다."]),
20: (["Yes, you'll be completely asleep, and you won't feel a single thing.", "I can't discuss that with you, because it isn't part of my job here.", "I hear you — the anesthesiologist will explain, and I'm right here."], 2, 0,
    ["전환 결정과 결과 장담을 간호사가 하는 말이라 지킬 수 없는 약속이 된다.", "질문을 거부해 환자가 무시당한다고 느끼고 마취과 의사와의 연결도 끊긴다.", "걱정을 들었다고 하고 설명은 마취과 의사가 한다고 연결하며 곁에 있다고 알린다."]),
}
KO = {
 2: "고마워요, 느끼시는 걸 마취과 의사에게 알릴게요",
 14: "고마워요, 차트와 표시를 함께 대조해 봐요",
 20: "걱정되시죠, 마취과 의사가 설명해 드릴 거고 저는 바로 곁에 있어요",
}
for k, (opts, ans, bf, notes) in SW.items():
    sw = item(k, 'swap')
    sw['options'] = opts
    sw['answer'] = opts[ans]
    sw['before'] = ['', opts[bf], '']
    sw['notes'] = dict(zip(opts, notes))
    if k in KO: sw['ko'] = KO[k]

# ---- context 장면 글 수정: (상황, 장면 index) → (en, fix 또는 None)
CX = {
 (2, 2): "She says the cold feels even on both sides, and she's comfortable right now.",
 (3, 1): ("The monitor is alarming on parameters outside set thresholds.", None),
 (5, 0): ("Let me explain what we confirm and why it matters, okay?", None),
 (6, 1): ("Describe your inspiratory breath effort and thoracic restriction.", None),
 (7, 0): "I have fluids and ephedrine ready if you want them, and I'm right here.",
 (7, 1): "Fluids and ephedrine kept ready at the bedside for the anesthesia team.",
 (8, 0): ("Rate your pain on the visual analog scale and its nociceptive quality.", None),
 (9, 1): ("Any paresthesia or radicular pain in the lower leg?", None),
 (10, 0): "Let me check your bladder with a quick scan, and I'll tell you what I see.",
 (10, 2): ("We'll quantify bladder volume by ultrasound to rule out retention.", None),
 (11, 0): ("Your anticoagulant half-life affects neuraxial hematoma risk.", None),
 (12, 1): ("Post-dural puncture headache is rare; please report any.", None),
 (12, 2): "She's worried about getting a headache after the spinal, doctor.",
 (13, 2): ("Sedation-related somnolence noted; patient sleepy, LOC reduced.", None),
 (14, 0): ("Universal Protocol requires verifying the operative site laterality.", None),
 (14, 1): "The surgical site matches the mark and the signed consent form on the chart.",
 (14, 2): "Surgical site verified with the patient, the consent, and the mark.",
 (15, 0): "I'm calling for help right now — what else do you need from me?",
 (15, 1): ("Doctor, it might perhaps be helpful if some help were called, if needed.", None),
 (15, 2): "Help called when the block rose too high; airway support is in progress now.",
 (16, 2): ("Lipid is a kind of fat, doctor — it goes in the vein for this, okay?", None),
 (17, 0): ("Doctor, the rate may be trending slightly down, if you agree.", None),
 (17, 1): "Her rate keeps dropping — I'm getting the crash cart right now.",
 (17, 2): "Heart rate dropped; anesthesia at the bedside, crash cart brought.",
 (18, 1): ("Lower extremity motor weakness with ascending sensory level noted.", None),
 (19, 0): "I have suction and oxygen at the bedside, ready to use.",
 (19, 1): "Seizure noted; suction and oxygen set up at the bedside, airway protected.",
 (19, 2): ("Suction, the machine that pulls fluid from the mouth, is here, okay?", None),
 (20, 0): ("Neuraxial block failure requires conversion to general endotracheal anesthesia.", None),
}
for (k, i), v in CX.items():
    sc = item(k, 'context')['scenes'][i]
    if isinstance(v, tuple):
        sc['en'] = v[0]
    else:
        sc['en'] = v

# ---- slider 수정
s0 = item(0, 'slider'); s0['scale'][1] = "Just breathe, and try to relax your shoulders."
s3 = item(3, 'slider'); s3['scale'][0] = "Ignore that beeping — it's nothing at all."; s3['scale'][1] = "That's just the monitor doing its job, nothing more."
s8 = item(8, 'slider'); s8['scale'][2] = "I'll just add more numbing myself right now."
s12 = item(12, 'slider'); s12['scale'][0] = "You definitely won't get a headache, I promise."
s15 = item(15, 'slider'); s15['scale'][1] = "I'll keep watching and wait until you tell me what to do."
s15.pop('example', None); s15.pop('exKo', None)
s16 = item(16, 'slider')
s16['scale'] = ["She says her ears are ringing and she's twitching.", "Her ears are ringing, so we should stop the injection now.", "Stop the injection now and give her the lipid emulsion."]
s16['why'] = "본 징후를 본 대로 정확히 보고하는 게 간호사의 첫 역할이고, 걱정되면 독성이 의심된다는 말도 함께 해요. 주입을 멈출지, 지질 유제를 쓸지 정하는 건 마취과예요. 간호사는 이어서 도움을 부르고 지질 유제를 가져와요(기관 정책)."
s20 = item(20, 'slider'); s20['scale'][0] = "It's already decided, so there's nothing to discuss."

for f in FILES:
    with open(f, 'w', encoding='utf-8') as fh:
        yaml.dump(data[f], fh, allow_unicode=True, sort_keys=False, width=1000)
print('patched')
