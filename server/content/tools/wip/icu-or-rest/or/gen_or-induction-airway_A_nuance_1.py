# or-induction-airway A 뉘앙스 데이터 생성 1/3 (상황 0~6) -> add_or-induction-airway_A_nuance_1.yaml
import yaml, sys
sys.path.insert(0, '.')
from _nu_helpers_or_induction_airway_A import slider, context, swap, dump

D = []

# 0 유도 전 모니터 부착 (환자)
D.append((0, [
 slider(['w-cuff', 'w-squeeze', 'w-arm'],
  "긴장한 환자가 팔에 감긴 커프가 아프냐고 묻는다. 어떻게 안내할까?",
  ["It's nothing at all, so there's no need to worry.",
   "It's a cuff on your arm, and it stays there for a while.",
   "It squeezes for a moment and then lets go again."], 2,
  "환자가 알고 싶은 건 무엇을 느끼느냐예요. 대수롭지 않다고만 하면 질문이 무시된 느낌이 들고, 팔에 있다고만 하면 정보가 없어요. 조였다가 풀리는 느낌을 미리 말해 주면 놀라지 않아요.",
  "잠깐 조였다가 다시 풀려요."),
 context(['w-cuff'], 'cuff', '커프', [
   ('환자에게 (안내)', 'me', "The cuff on your arm will squeeze now and then.", True, None),
   ('환자에게 (장비 설명)', 'me', "The NIBP cuff will auto-cycle at a preset interval.", False, "The cuff on your arm will squeeze a little every so often."),
   ('마취과 의사에게 (보고)', 'speech', "BP cuff is on and cycling.", True, None)],
  "뜻은 셋 다 팔에 감는 혈압 커프예요. 동료에게는 짧은 장비 용어가 맞지만, 환자에게는 이 말이 어떤 느낌인지 남지 않아요. 환자에게는 가끔 팔을 조인다고 쉬운 말로 알려요."),
 swap(['w-sticker', 'w-watch', 'w-heart'], '순회간호사 → 환자 · 스티커를 붙이며', 'me',
  "They're just stickers, you don't need to know.",
  ["They let us keep watching your heart and breathing.",
   "They're just stickers, you don't need to know.",
   "They're wired to a machine, and it's complicated."], 0,
  ["무엇을 지켜보는지 쉬운 말로 알려 줘서 불안을 줄인다.",
   "질문을 막는 말이라 환자가 더 불안해하고 다음 질문을 삼킨다.",
   "설명을 포기하는 말이라 환자가 이유를 알 수 없다."],
  "환자가 모니터를 붙이는 이유를 물으면 쉬운 말로 무엇을 지켜보는지 알려요. 알 필요 없다고 하면 불안이 커지고, 복잡하다고만 하면 설명을 포기한 거예요.",
  "심장과 호흡을 계속 지켜보려고 붙이는 거예요"),
]))

# 1 사전 산소화 보조 (환자)
D.append((1, [
 slider(['w-slow', 'w-deep', 'w-breathe'],
  "마스크를 쓴 환자가 긴장해서 숨을 얕고 급하게 쉰다. 호흡을 어떻게 이끌까?",
  ["Nice and slow through the mask — you're doing well.",
   "Deeper breaths now, you need to do more than that.",
   "Breathe deep and fast — you're not doing it right!"], 0,
  "사전 산소화는 환자가 편하게 협조해야 잘돼요. 천천히 깊게 쉬도록 격려하며 이끌고, 다그치면 긴장해서 숨이 더 흐트러져요. 산소 농도 같은 설정은 마취과가 정해요.",
  "마스크로 천천히 쉬세요 — 잘하고 계세요."),
 context(['w-oxygen'], 'oxygen', '산소', [
   ('환자에게 (안내)', 'me', "This oxygen helps keep you safe while you fall asleep.", True, None),
   ('마취과 의사에게 (보고)', 'speech', "Oxygen is flowing and the mask is on.", True, None),
   ('환자에게 (장비 설명)', 'me', "We're flushing nitrogen out of your lungs with high-flow oxygen.", False, "This oxygen fills your lungs, so you have extra while you fall asleep.")],
  "뜻은 셋 다 산소예요. 환자에게 질소를 뺀다는 식으로 말하면 알아듣기 어렵고 겁을 줘요. 왜 마스크로 산소를 주는지를 쉬운 말로 알려요."),
 swap(['w-stay', 'w-asleep'], '순회간호사 → 환자 · 마스크 호흡 중', 'me',
  "Nothing can go wrong, I promise you.",
  ["Nothing can go wrong, I promise you.",
   "We're right here watching you the whole time.",
   "Please stop asking and just breathe."], 1,
  ["지킬 수 없는 약속이에요. 마취에는 위험이 전혀 없다고 할 수 없어서 환자가 나중에 믿음을 잃는다.",
   "저희가 하는 일(곁에서 지켜봄)을 말해 안심시키고, 결과를 보장하지 않는다.",
   "환자의 불안을 외면하고 다그쳐 협조를 해친다."],
  "긴장한 환자에게는 결과를 장담하는 대신 우리가 하고 있는 일을 말해 안심시켜요. 모든 게 잘될 거라는 약속은 지킬 수 없고, 다그치면 협조가 깨져요.",
  "저희가 계속 곁에서 지켜보고 있어요"),
]))

# 2 삽관 기구 준비 (마취과)
D.append((2, [
 slider(['w-confirm', 'w-blade', 'w-size'],
  "삽관 직전이다. 마취과 의사에게 블레이드 규격을 어떻게 물을까?",
  ["Is the blade okay, or maybe something different?",
   "Which blade size would you like me to have ready?",
   "Tell me the blade size right now — I'm waiting."], 1,
  "삽관 규격은 마취과 의사가 정해요. 간호사는 어떤 것을 준비할지 정중하고 분명하게 묻고, 막연하게 물으면 답이 안 되며, 재촉하면 유도 직전에 분위기만 급해져요.",
  "어떤 블레이드 사이즈를 준비해 둘까요?"),
 context(['w-tube'], 'tube', '튜브', [
   ('환자에게 (잠들기 전)', 'me', "The ET tube goes past your vocal cords once you're under.", False, "We'll place a small breathing tube once you're asleep."),
   ('마취과 의사에게 (보고)', 'speech', "The tube and stylet are ready and checked.", True, None),
   ('물품 기록', 'board', "Tube checked and cuff tested before induction.", True, None)],
  "뜻은 셋 다 호흡용 튜브예요. 동료에게는 ET tube라고 간단히 말해도 되지만, 환자에게 성대 같은 말을 풀이 없이 하면 겁이 나요. 환자에게는 숨 쉬게 도와줄 작은 관이라고 알려요."),
 swap(['w-laryngoscope', 'w-tube', 'w-reach'], '순회간호사 → 마취과 의사 · 기구 준비 보고', 'speech',
  "Everything's probably fine over here.",
  ["Everything's probably fine over here.",
   "I'll grab whatever you end up needing.",
   "Laryngoscope, tube, and stylet are checked and within reach."], 2,
  ["아마 괜찮다는 말은 확인한 것이 없어서 믿고 유도에 들어갈 수 없다.",
   "필요한 순간에 가져오겠다는 말은 늦고, 지금 준비돼 있는지 알 수 없다.",
   "무엇을 확인했고 어디 있는지 구체적으로 말해 바로 쓸 수 있다."],
  "유도 직전에는 준비 상태를 확인한 대로 구체적으로 보고해요. 아마 괜찮다거나 나중에 가져오겠다는 말로는 마취과가 믿고 시작할 수 없어요.",
  "후두경, 튜브, 스타일렛을 확인했고 손 닿는 곳에 있어요"),
]))

# 3 흡인기 준비 (마취과)
D.append((3, [
 slider(['w-suction', 'w-test', 'w-ready'],
  "유도 직전, 흡인기가 준비됐는지 마취과 의사가 묻는다. 어떻게 답할까?",
  ["Suction is around here somewhere, I think.",
   "Suction is on, but I haven't tested it yet.",
   "Suction is on, tested, and right at my hand."], 2,
  "흡인기는 켜져 있다는 말만으로는 부족해요. 켜고, 작동을 확인하고, 손 닿는 곳에 둔 것까지 말해야 토해도 바로 써요.",
  "흡인기는 켜져 있고, 확인했고, 바로 제 손에 있어요."),
 context(['w-suction'], 'suction', '흡인', [
   ('마취과 의사에게 (보고)', 'speech', "Suction is on and ready before we induce.", True, None),
   ('장비 점검 기록', 'board', "Suction tested and working.", True, None),
   ('환자에게 (잠들기 전)', 'me', "We'll have suction on hand to evacuate gastric contents if you regurgitate.", False, "We keep a suction tube ready, just in case you feel sick.")],
  "뜻은 셋 다 흡인기예요. 동료에게는 짧게 말해도 되지만, 환자에게 위 내용물 역류를 설명하면 겁이 나요. 환자에게는 속이 불편할 때를 대비해 준비해 둔다고만 알려요."),
 swap(['w-yankauer', 'w-reach', 'w-throughout', 'w-induction'], '순회간호사 → 마취과 의사 · 유도 중 흡인기', 'speech',
  "He'll probably be fine, so I'll set the Yankauer aside.",
  ["I'll hand you the Yankauer only if you ask for it.",
   "The Yankauer stays within reach throughout induction.",
   "He'll probably be fine, so I'll set the Yankauer aside."], 1,
  ["요청할 때만 건네면 구토가 갑자기 올 때 늦는다.",
   "유도 내내 손 닿는 곳에 둬서 필요한 순간에 바로 쓸 수 있다.",
   "괜찮을 거라고 짐작해 치워 두면 토했을 때 대응할 수 없다."],
  "유도 중 구토는 갑자기 와요. 얀카우어를 내내 손 닿는 곳에 두면 필요한 순간에 바로 쓸 수 있어요. 요청할 때만 건네거나 치워 두면 늦어요.",
  "유도 내내 얀카우어를 손 닿는 곳에 둘게요"),
]))

# 4 유도 약물 확인 (마취과)
D.append((4, [
 slider(['w-readback', 'w-paralytic', 'w-dose'],
  "마취과 의사가 근이완제 용량을 불러 준다. 간호사가 어떻게 이중 확인할까?",
  ["Okay, I heard you, that sounds right to me.",
   "I'll read the drug and dose back, and you confirm it.",
   "I'll keep reading it back until we're both sure."], 1,
  "이중 확인은 상대가 말한 약과 용량을 되받아 읽고 맞는지 확인받는 거예요. 알겠다고만 하면 확인이 안 되고, 끝없이 되풀이하면 유도가 늦어져요. 약과 용량을 정하는 건 마취과예요.",
  "약과 용량을 복창해 드릴 테니 맞는지 확인해 주세요."),
 context(['w-dose'], 'dose', '용량', [
   ('환자에게 (잠들기 전)', 'me', "The paralytic dose is calculated by your ideal body weight.", False, "The medicine is measured carefully for you."),
   ('마취과 의사에게 (복창)', 'speech', "Let me read back the dose to you.", True, None),
   ('마취 기록', 'board', "Dose read back and verified before induction.", True, None)],
  "뜻은 셋 다 약의 양이에요. 동료와는 용량을 되받아 읽어 확인하지만, 환자에게 체중 기준 계산 같은 말을 하면 불안해져요. 환자에게는 정해진 양을 조심해서 쓴다고 알려요."),
 swap(['w-readback', 'w-paralytic', 'w-dose'], '순회간호사 → 마취과 의사 · 약 확인', 'speech',
  "I'm sure the dose is fine, so I'll skip the read-back.",
  ["I'm sure the dose is fine, so I'll skip the read-back.",
   "I'll just trust the label and nod along.",
   "Let me read the dose back so we both verify it."], 2,
  ["스스로 맞다고 믿고 복창을 건너뛰어 이중 확인이 사라진다.",
   "라벨만 믿고 고개만 끄덕이면 서로 확인한 기록이 없다.",
   "소리 내어 되받아 읽어 둘 다 같은 용량을 확인한다."],
  "이중 확인은 둘이 같은 말을 소리 내어 맞춰 보는 일이에요. 맞을 거라는 믿음으로 건너뛰지 않아요.",
  "용량을 복창해서 같이 확인해요"),
]))

# 5 삽관 후 위치 확인 (마취과)
D.append((5, [
 slider(['w-waveform', 'w-confirm', 'w-placement'],
  "삽관 직후 이산화탄소 파형이 모니터에 뜬다. 마취과 의사에게 무엇을 보고할까?",
  ["Something is showing on the monitor, but I'm not sure.",
   "The monitor looks the way it should, as far as I can tell.",
   "I see a waveform with each breath, and the chest rises evenly."], 2,
  "위치 확인은 파형, 가슴 오름, 호흡음을 함께 보는 일이에요. 막연하게 보인다고만 하면 정보가 없고, 호흡마다 파형이 있고 가슴이 고르게 오른다고 구체적으로 말해야 마취과가 판단해요. 위치를 확정하는 건 마취과예요.",
  "호흡마다 파형이 보이고 가슴이 고르게 올라와요."),
 context(['w-breathsound'], 'breath sounds', '호흡음', [
   ('마취과 의사에게 (보고)', 'speech', "Breath sounds are equal on both sides.", True, None),
   ('보호자에게 (수술 중 안내)', 'me', "Bilateral breath sounds were auscultated and are symmetric.", False, "We listened to his lungs, and the air is going in evenly."),
   ('마취 기록', 'board', "Breath sounds equal bilaterally after intubation.", True, None)],
  "뜻은 셋 다 양쪽 폐의 숨소리예요. 팀과 기록에는 짧은 임상어가 맞지만, 보호자에게 청진 용어를 쓰면 무슨 말인지 몰라 걱정만 커져요. 보호자에게는 폐 소리를 들어 봤다고 쉽게 말해요."),
 swap(['w-chest', 'w-rise', 'w-side'], '순회간호사 → 마취과 의사 · 삽관 직후', 'speech',
  "Looks fine to me, so you can tape it now.",
  ["I see the waveform and the chest rising evenly on both sides.",
   "Looks fine to me, so you can tape it now.",
   "Don't worry, it's definitely in the right place."], 0,
  ["본 것을 그대로 알려서 마취과가 판단하게 한다.",
   "간호사가 위치를 판단하고 고정을 지시하는 말이라 마취과의 몫을 넘는다.",
   "확신을 보증하는 말이라 확인 없이 넘어가게 만든다."],
  "삽관 위치를 판단하고 고정하는 시점을 정하는 것은 마취과 의사의 몫이에요. 간호사는 파형과 가슴 오름처럼 본 것을 알려요.",
  "파형이 보이고 가슴이 양쪽 다 고르게 올라와요"),
]))

# 6 RSI 윤상연골 압박 (마취과)
D.append((6, [
 slider(['w-cue', 'w-press', 'w-ready'],
  "RSI 유도 직전, 마취과 의사가 아직 신호를 주기 전이다. 윤상연골 압박을 언제 시작할까?",
  ["I'm ready, and I'll press only when you say go.",
   "I'll press as soon as I see you pick up the syringe.",
   "I'll start pressing early so we don't lose any time."], 0,
  "윤상연골 압박은 마취과 의사의 신호에 맞춰 시작해요. 미리 누르면 깨어 있는 환자가 불편하고 구역감을 느낄 수 있고, 신호를 앞질러 움직이면 팀의 순서가 흐트러져요.",
  "준비됐고, 말씀하시면 그때 누를게요."),
 context(['w-cricoid'], 'cricoid', '윤상연골', [
   ('마취과 의사에게 (준비 보고)', 'speech', "I'm ready for cricoid pressure on your cue.", True, None),
   ('마취 기록', 'board', "Cricoid pressure applied on cue and released on request.", True, None),
   ('환자에게 (압박 전)', 'me', "I'm going to press on your cricoid cartilage now.", False, "I'll press gently on your neck for a moment, as we do for this kind of induction.")],
  "뜻은 셋 다 윤상연골 압박이에요. 동료와 기록에는 용어가 맞지만, 환자에게 연골 이름을 말하면 낯설고 무서워요. 환자에게는 목을 잠깐 눌러 준다고 쉽게 알려요. 압박의 시작과 해제는 마취과 의사의 지시예요."),
 swap(['w-hold', 'w-steady', 'w-release'], '순회간호사 → 마취과 의사 · 압박 중', 'speech',
  "I'll let go whenever it looks safe to me.",
  ["I'll let go whenever it looks safe to me.",
   "I'll hold steady and let go only when you tell me.",
   "I'll press as hard as I can until the tube is taped."], 1,
  ["간호사가 안전하다고 보고 스스로 놓으면 마취과의 지시를 앞지른다.",
   "계속 유지하다가 놓으라는 말에만 놓아서 지시를 정확히 따른다.",
   "힘을 마음대로 더하는 것이라 지시와 다르고 환자에게 해로울 수 있다."],
  "윤상연골 압박은 효과에 논란이 있지만 지금도 쓰이는 처치예요. 간호사는 마취과 의사의 지시대로 누르고, 놓으라고 할 때 놓아요. 스스로 판단해 놓거나 힘을 더하지 않아요.",
  "계속 유지하다가 말씀하실 때만 놓을게요"),
]))

dump(D, 'add_or-induction-airway_A_nuance_1.yaml')
