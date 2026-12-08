당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 검토자입니다. 지시서 `ROOT/pipeline/REVIEW.md` 맨 아래 "한 번에 저작 검토" 절의 **A 검토**를 합니다. 그 절이 가리키는 v45 절 1~7, 기계적 전수 확인 전부, v46 절 7번(context·swap)이 범위입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch13-1e3ed5/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-hypothermia
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `or-hypothermia`과 `reviewA`를 넣고, 다른 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)과 대상 파일은 수정하지 말고, git 커밋도 하지 마세요.

## 대상과 비교 자료
- 대상: `or-hypothermia.yaml`(A·B를 합친 파일, 검사 통과).
- 비교: `base-or-hypothermia.yaml`, `changes-or-hypothermia.yaml`, `in-or-hypothermia.json`, 저작자 메모 `notes-or-hypothermia-A.md`·`notes-or-hypothermia-B.md`.
- 이 주제는 21상황(문장 112개 — 0~5·9는 6문장, 나머지 5문장)입니다. **환자 1상황**(5, 수술 전 대기실 PRE-OP 1의 65세 여성, 추위를 타고 떨며 불편을 호소함)과 동료 20상황이고, 상대는 순회간호사(0·1·2·3·6·9·11·13·14·20), 스크럽테크(4·7), 소아 간호사(8), 마취과 의사(10·12·15·16·18·19), 회복실 간호사(17, PACU 1)입니다. 0~14 예방(중심 체온 지속 감시와 하강 추세, 강제공기 가온 담요, 수액 가온기, 실내 온도, 노출 최소화, 입실 전 기저 체온, 장시간 수술, 세척액 가온, 소아·노인, 대량 수혈 시 혈액 가온, 하강 추세 보고와 가온 강화, 유도 직후 열 재분포와 사전 가온, 개복 열손실, 목표 체온), 15~20 위기(저체온 응고장애와 출혈, 체온 저하와 부정맥, 회복실의 심한 떨림과 산소 요구 급증, 최대 가온에도 계속 떨어지는 체온, 심한 저체온과 서맥, 가온 뒤 체온이 높이 오름)입니다. 상황마다 대화 상대(persona)는 정본 `ROOT/../nurse/topics/or.yaml`에서 `theme: or-hypothermia`인 항목의 `persona` 필드로 확인하세요(읽기만).

## 검토할 때
- decoyChips 전부를 비속어·불쾌한 조각 관점에서도 보세요. 품사가 다른 distractorsEn은 전부 표로 정리합니다.
- 저작자 메모의 문장 지적을 하나씩 판정하세요.
- 이 주제에서 특히 볼 것: 가온 장비의 적용·조절은 간호사가 제조사 사용 설명과 기관 정책대로 하고(강제공기 가온기는 담요 없이 호스로 바로 불지 않음), 떨림 약·혈액제제·상급 재가온·원인 감별·코드 지휘는 마취과·의사의 결정이라는 역할 경계(why·notes·정답이 간호사가 이런 결정을 혼자 내리거나 의사에게 지시하는 것을 옳다고 가르치는 곳), 환자 상황 5의 쉬운 말·지킬 수 없는 약속·잘못된 안심·노인을 아이 대하듯 하는 말투, 새로 쓴 수치(있으면 지적 — 문장·tagline의 수치는 3.4 a couple degrees·6.2 fifteen minutes·11.0 35.4·11.2 ten minutes·14.0·14.3 36 degrees·tagline 15 33·19 30·20 38.5), context 어색한 장면이 무례·협박이 아니라 같은 말을 듣는 사람에게 맞지 않게 쓴 곳인지, slider 약 → 강 축.
- **사실 판정은 기억으로 하지 말고 원문과 대조하세요.** AORN 수술 중 저체온 예방 지침(원문이 유료면 공개 요약), ASPAN 주술기 정상체온 지침, NICE CG65(Hypothermia: prevention and management in adults having surgery), 강제공기 가온 장비에 관한 FDA·제조사 자료, 저체온과 응고·부정맥·떨림, 수술 중 고체온 감별(악성 고열 — MHAUS)에 관한 학술 자료 가운데 맞는 것을 찾아 읽고, 사실 판정마다 조회일·출처 URL·확인 수준(원문 확인 / 2차 자료 / 확인 못 함)을 적으세요. 확인하지 못한 것을 사실 오류로 단정하지 마세요. 판별할 질문은 다음과 같습니다.
  - 20(가온 뒤 체온 38.5): 마취 중 체온이 오를 때 가온만 줄이면 되는가, 마취과에 바로 알리고 다른 원인(악성 고열 등)을 감별해야 하는가. 20.0~20.2 keyPhrase와 tagline이 이 판단을 어떻게 가르치는가. 같은 부서에 or-malignant-hyperthermia 주제가 이미 있습니다(정본에서 읽기만).
  - 14.0 「Our target is to keep her above 36 degrees.」·14.3·tagline 14: 정상체온 목표의 표현(이상·초과), 단위(섭씨)가 학습자에게 분명한가.
  - 6.2 「every fifteen minutes」, 11.2 「ten minutes」: 지속 감시와 기록·재평가 간격이 지침과 맞는가, 지침에 없는 간격이면 기관 정책으로 돌릴 것인가.
  - 12: 유도 직후 열 재분포와 사전 가온(12.0·12.1), 12.2 「before we go under」.
  - 13.2 「I'll keep the forced-air warmer maximized.」, 1.2 「appropriate temperature」: 강제공기 가온기 설정.
  - 17: 떨림과 산소 요구, 떨림 약(처방 필요), 17.2 「Increase his oxygen…」를 상대 회복실 간호사에게 지시하는 것.
  - 19.2 「Handle her gently — cold hearts are irritable.」: 심한 저체온에서 거친 움직임과 부정맥의 관계, 상대(「단호히 지시한다」 마취과 의사)가 할 말인가.
- **keyPhrase 화자 점검:** keyPhrase는 학습자(수술실 간호사)가 하는 말입니다. 상황 persona(상대)·tagline·brief와 대조해 간호사가 아닌 사람(상대, 집도의, 마취과)이 할 말이 섞였는지 이 주제 keyPhrase 63문장 전부를 판정하세요. 저작 전에 본 후보는 0.0(지속 중심 체온 감시를 누가 맡는지), 5.2(지킬 수 없는 약속), 12.0~12.2(상대 마취과 의사가 하는 원리 설명과 겹침), 15.0·16.0(원인 단정), 15.1·16.1·18.2·19.1(마취과 의사에게 처치 방향), 19.2(상대가 할 말), 17.1(약은 처방 필요)·17.2(상대에게 산소 지시), 20.0~20.2(과가온으로만 다룸, 마취과 알림 없음), keyPhrase 아닌 5.3(재기 전에 「정상」)·9.2(9.1과 거의 같은 말)·17.4·20.3입니다.
- **tagline·persona 대조(DECISIONS 2026-12-03·2026-12-04, 묶음 11부터 검토 A 범위):** tagline은 대화 화면에서 상대 캐릭터의 첫 대사로 나오고(생성 시나리오의 steps가 비어 있음), 서버 롤플레이 프롬프트에도 들어갑니다. 21상황마다 persona(sub·personality·mood·speakingStyle)·tagline·brief·goals를 학습자의 첫 keyPhrase(X.0)·order 첫 줄과 나란히 놓고 다음을 판정하세요. **이 주제는 거의 모든 상황에서 tagline이 학습자의 keyPhrase를 먼저 말합니다(예: 6의 tagline 뒷부분은 6.4와 같은 말, 11은 상대 순회간호사가 학습자의 보고 11.0 「35.4」를 먼저 말함, 20은 상대가 학습자의 20.0·20.1을 먼저 말함). 상대가 학습자와 같은 순회간호사인 상황이 10개(0·1·2·3·6·9·11·13·14·20)이고, 마취과 의사가 상대인 6상황(10·12·15·16·18·19)은 학습자가 원인·처치를 말하고 tagline도 같은 내용입니다. 5는 환자 상황이라 tagline이 환자의 말인지만 봅니다. persona.sub가 영어 표기(「Circulating RN / Female」)인 것은 다른 OR 주제에도 있어 결함으로 보지 않습니다.**
  - (가) keyPhrase가 상대의 목소리다 → 학습자 역할을 뒤집는 seed 수정(persona.sub·tagline·brief·goals).
  - (나) tagline이 학습자 쪽의 말이다(학습자가 할 지시·보고·설명을 상대가 한다), 또는 persona가 학습자를 묘사한다 → tagline을 상대의 말로, 필요하면 persona 성격·기분·말투도. **persona의 speakingStyle이 학습자 몫(판단, 보고 내용)을 상대가 먼저 늘어놓게 하면 같은 결함입니다**(묶음 11 latex 16).
  - (다) tagline이 상대의 말이긴 하지만, 학습자가 이어서 묻거나 확인하거나 보고할 내용을 상대가 먼저 말한다 → tagline을 바꾼다(묶음 10의 sterile-field 0 「카트가 다 갖춰졌다」가 HIGH로 잡힌 꼴).
  - 상대가 학습자와 같은 직군인 상황은 묶음 11 surgical-fire·묶음 12 position-injury의 선택 A(persona.sub를 뉘앙스 카드에 적힌 청자로 바꾸고, tagline을 새 상대의 말로)와 선택 B(sub는 두고 tagline만)를 비교해 권고하세요.
  - **상대의 역할이 그 장면에서 할 수 있는 일인지** 보세요. 예: 이미 스크럽한 테크는 비멸균 부위를 만지지 않습니다(묶음 12 positioning tagline 12). 스크럽테크가 상대인 4·7에서 담요·세척액 가온 캐비닛을 누가 다루는지도 보세요. 새 persona·tagline을 제안할 때도 같습니다.
  - 고친 tagline은 새 상대가 학습자에게 할 수 있는 말이고, 학습자의 첫 keyPhrase와 order 첫 줄로 자연스럽게 이어져야 합니다. 상대가 학습자에게 처치를 지시하는 위기 장면이면, 학습자의 첫 keyPhrase가 그 지시에 대한 응답·복창·보고로 읽히는지 봅니다. **새 tagline이 이미 지시하거나 말한 처치·물건을 그 상황의 오답(distractorsKo·빈칸·swap 오답)이 말하면 정답이 둘이 됩니다**(묶음 11 latex 15.4, 묶음 12 positioning 15.2). 제안 tagline마다 그 상황의 오답과 대조하고, 부딪히는 오답을 고칠 것에 넣으세요.
  - tagline과 같은 문자열인 문장(X.3)은 학습자의 말이면 그대로 둡니다. 그 문장이 상대가 할 말이면 keyPhrase가 아닌 문장의 고칠 것에 넣고 en·ko·chunks와 v46 필드를 새로 쓰라고 적습니다. tagline을 바꾸면 X.3이 더는 tagline과 같지 않아도 됩니다.
- keyPhrase 문장(`in-…json`의 keyPhrases)의 en은 고칠 대상이 아닙니다. '사용자 결정 필요'로 따로 보고합니다. ko만 고치는 것은 결정 11 범위라 고칠 것에 넣어도 됩니다. keyPhrase가 아닌 문장의 사실 오류나 지킬 수 없는 약속은 고칠 en·ko·chunks를 구체적으로 적고, 그 문장의 v46 필드도 새로 쓰라고 적으세요.
- **keyPhrase 결정 목록은 지난 오너 결정과 같은 기준으로 판정하세요.** 오너가 앞선 묶음에서 '추천대로' 받아들인 기준입니다.
  - 간호사가 의사나 마취과의 몫(원인 진단, 처치 결정, 약·혈액제제, 상급 재가온, 코드 결정)을 하는 말은 집도의·마취과에게 연결하거나 요청하거나 오더에 따르는 꼴로 바꿨습니다(core-safety-or "ask anesthesia to lower the oxygen", or-latex-allergy 16.1·19.1 질문 꼴, or-surgical-fire 16.1·16.2·18.0·20.2 질문·요청 꼴, or-positioning 15.2 「Do you want me to grab some fluids?」·16.2 「can we lower the legs?」·17.2 질문 꼴).
  - 사실이 틀린 처치·규칙을 말하는 문장은 바꿨습니다(or-surgical-fire 16.1 식염수는 필드가 아니라 기도에, or-positioning 9.2 어깨 지지대 빼기, or-position-injury 1.0 비골두).
  - 위기에서 누구나 즉시 하는 말(알리기, 멈추기, 도움 요청)은 상대가 의사여도 유지했습니다(묶음 7 「Fire on the field—stop the oxygen.」 유지, 묶음 9 「Succinylcholine is drawn up and ready.」 — 상대가 요청한 약을 준비했다는 수동 보고). 요청 여부로 판정이 갈립니다(묶음 9 special-age 16.0은 요청 없이 맡아서 바꿈).
  - 절대 규칙처럼 읽히지만 사실이 아닌 말은 조건을 넣어 바꿨습니다(or-position-injury 0.0 「On arm boards,」).
  - 지킬 수 없는 약속, 시간 약속은 바꿨습니다.
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않습니다. 상황 persona를 보고 판정하세요.
  - 표현만 어색하거나 안전·사실 문제가 없는 문장은 유지를 권했고, 오너도 유지했습니다. 바꿀 이유가 약하면 "유지"를 권하세요.
- 사용자 결정 목록은 `fix-or-hypothermia-A.md`에 **"## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)"** 절로 씁니다. 묶음 12의 `fix-or-positioning-A.md` §9가 본보기입니다(열어서 모양을 보세요). 항목마다 `K번호 · 상황 번호.문장 번호 · 현재 en · 문제 · 대안 en · 대안 chunks(V5·V8·V9를 함수로 확인) · words · ko · 권고(바꾸기/유지, 강약) · 연쇄 영향(example·exKo·뉘앙스·order 줄·seed brief·goals·tagline)`을 적습니다. 유지를 권하는 것도 검토했다면 한 줄로 남기고, keyPhrase chunks가 구 경계를 끊은 것은 대안 chunks와 함께 §9-3에 보고만 합니다. **유지를 권하는 항목에 「유지할 때 고칠 것」(why·slider·order 등)이 있으면 따로 적으세요**(묶음 9에서 교체 단계로 옮겨지지 않은 일이 있었습니다).
- seed 결정 목록은 §9 안에 **"### 9-1. keyPhrase 화자·tagline·persona 점검 — seed 결정"** 절로 씁니다. 묶음 12의 `fix-or-positioning-A.md` §9-1이 본보기입니다. 21상황 표(persona · tagline의 목소리 · brief·goals가 말하는 학습자 · 첫 keyPhrase · order 첫 줄 · 판정 (가)/(나)/(다)/✓)를 먼저 두고, 고칠 상황마다 `상황 · 현재 값 · 문제 · 제안 값(persona.sub·personality·speakingStyle·tagline·brief·goals 가운데 바꿀 것만, 영어 tagline은 실제 쓸 문장) · 권고 강약 · 부딪히는 오답`을 적습니다. 판정 기준은 DECISIONS 2026-12-03(keyPhrase는 두고 seed를 고친다)·2026-12-04(persona만 바꾸는 상황도 tagline을 새 상대의 말로)입니다. 바꿀 이유가 약한 곳은 ✓로 두세요. 제안 tagline은 학습자 문장과 order 줄에 대어 학습자의 판단·지시·보고를 먼저 말하지 않는지 스크립트로 확인하세요.

## 결과
- `fix-or-hypothermia-A.md`로 저장하세요. 묶음 12의 `fix-or-positioning-A.md`와 같은 절 구성(§0 원문 대조 표, 점수, 심각한 문제, 고칠 것 단어·뉘앙스·문장, 저작자 메모 판정, 표, 기계적 전수 확인, §9 사용자 결정(§9-1 seed 결정, §9-3 chunks 포함), B에게 넘길 것, 종합)을 따릅니다. 끊겨도 남도록 절마다 이어 쓰며 저장하세요.
- 돌려줄 말: 고칠 것 개수와 그중 안전·사실 개수, 심각한 문제, keyPhrase 결정 목록(바꾸기/유지 권고 포함), seed 결정 목록(상황별 (가)/(나)/(다)와 제안 tagline), chunks 목록 개수를 한국어로 구조화해서.
