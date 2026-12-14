당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 검토자입니다. 지시서 `ROOT/pipeline/REVIEW.md` 맨 아래 "한 번에 저작 검토" 절의 **A 검토**를 합니다. 그 절이 가리키는 v45 절 1~7, 기계적 전수 확인 전부, v46 절 7번(context·swap)이 범위입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-induction-airway
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `or-induction-airway`와 `reviewA`를 넣고, 다른 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)과 대상 파일은 수정하지 말고, git 커밋도 하지 마세요.

## 대상과 비교 자료
- 대상: `or-induction-airway.yaml`(A·B를 합친 파일, 검사 통과).
- 비교: `base-or-induction-airway.yaml`, `changes-or-induction-airway.yaml`(있으면), `in-or-induction-airway.json`, 저작자 메모 `notes-or-induction-airway-A.md`·`notes-or-induction-airway-B.md`.
- 이 주제는 21상황(문장 126개 — 모두 6문장)입니다. **환자 2상황**(0 유도 전 모니터 부착 — 55세 여성, 1 사전 산소화 — 62세 남성)과 동료 19상황(마취과 의사 2~10·13~20, CRNA 11·12)입니다. 장소는 0~5가 OR 1, 6~20이 OR 2입니다. 일상(0~5·11·12)은 모니터 부착, 사전 산소화, 삽관 기구·흡인기 준비, 유도 약물 이중 확인, 삽관 후 위치 확인, 기도 확보 자세, 튜브 고정·커프 확인이고, 긴급(6~10·13·14)은 RSI 윤상연골 압박, 위가 찬 환자 유도, 마스크 환기 보조, 삽관 재시도, 유도 중 저혈압, 소아 흡입 유도, 후두마스크 대안이고, 위기(15~20)는 삽관 실패와 저산소, 흡인 발생, 유도 중 아나필락시스, 후두경련, 산소포화도 급강하, 외과적 기도 준비입니다. 상황마다 대화 상대(persona)는 정본 `ROOT/../nurse/topics/or.yaml`에서 `theme: or-induction-airway`인 항목의 `persona` 필드로 확인하세요(읽기만). 같은 부서의 정본 주제 or-difficult-airway·or-malignant-hyperthermia(이미 합침)와 내용이 부딪히는지도 읽어서 보세요(읽기만).

## 검토할 때
- decoyChips 전부를 비속어·불쾌한 조각 관점에서도 보세요. 품사가 다른 distractorsEn은 전부 표로 정리합니다.
- 저작자 메모의 문장 지적을 하나씩 판정하세요.
- 이 주제에서 특히 볼 것: 유도 약물·근이완제·승압제·에피네프린의 선택·용량·투여, 기도 계획(삽관·후두마스크·외과적 기도로의 전환), 튜브 깊이 판단, 산소 농도와 환기 설정, 원인 진단, 위기 지휘는 마취과·의사의 결정이고, 간호사는 장비·흡인기·카트를 준비해 확인하고, 약을 함께 복창하고, 지시에 따라 윤상연골 압박·턱 들기·마스크 밀착 보조·자세 잡기를 하고, 도움과 외과의를 부른다는 역할 경계(why·notes·정답이 간호사가 이런 결정을 혼자 내리거나 의사에게 지시하는 것을 옳다고 가르치는 곳), 환자 상황 0·1의 쉬운 말·지킬 수 없는 약속·잘못된 안심, 새로 쓴 수치(있으면 지적 — 문장·tagline의 수치는 12.0·12.3·tagline 12 twenty-two·10.2 every minute·18.2·19.0·tagline 19 one hundred percent), context 어색한 장면이 무례·협박이 아니라 같은 말을 듣는 사람에게 맞지 않게 쓴 곳인지, slider 약 → 강 축.
- **사실 판정은 기억으로 하지 말고 원문과 대조하세요.** ASA 어려운 기도 지침(2022 Practice Guidelines for Management of the Difficult Airway), Difficult Airway Society(DAS) 지침, APSF·AORN 자료, 윤상연골 압박에 관한 연구(IRIS 무작위 시험 등), RSI 중 마스크 환기에 관한 연구(PreVent 시험 등), 후두경련 처치, 유도 중 아나필락시스(NAP6 등), 약 라벨(DailyMed), 미국 수술실에서 마취 약물을 누가 준비하는지에 관한 자료 가운데 맞는 것을 찾아 읽고, 사실 판정마다 조회일·출처 URL·확인 수준(원문 확인 / 2차 자료 / 확인 못 함)을 적으세요. 확인하지 못한 것을 사실 오류로 단정하지 마세요. 판별할 질문은 다음과 같습니다.
  - 6·7 윤상연골 압박: 지금의 근거 수준, 누가 적용하는가, why가 효과를 단정하지 않는가.
  - 7.3 「He's not empty, so we skip the mask and go straight to the tube.」: 위가 찬 환자의 RSI에서 마스크 환기를 건너뛴다는 말이 지금 관행과 맞는가, 학습자가 마취과 의사에게 계획을 설명하는 꼴인가.
  - 4.0 「Propofol is drawn up and labeled.」, 10.1 「Phenylephrine is drawn up and ready.」: 미국 수술실에서 유도 약물·승압제를 순회간호사가 준비하는가. 같은 꼴의 18.1 「Succinylcholine is drawn up and ready.」은 **오너 결정으로 유지**합니다(README 묶음 9 — 상대 마취과 의사가 바로 앞에서 요청한 약을 준비했다는 수동 보고, or-emergency-open 「Uterotonics are drawn up and ready…」 유지와 같은 꼴). 4.0·10.1은 이 기준(상대가 그 약을 요청했는가)으로 일관되게 판정하세요.
  - 18(후두경련): 양압 환기·턱 들기를 누가 하는가. 18.0 「Applying positive pressure with a tight seal.」은 상대가 tagline에서 양압 환기를 직접 요청하는 장면이라 묶음 9 special-age 16.0(요청 없이 맡음 → 바꿈)과 조건이 다릅니다. 요청 여부로 따로 판정하세요. 18.2 「Increasing oxygen to one hundred percent.」(마취기 산소 설정), 18.4 「Give me a second and the succinylcholine will be in.」(간호사가 근이완제를 넣는 말), 18.5 「Sats should come back up once this hits.」(결과 예측).
  - 17(유도 중 아나필락시스): 17.0 「Stopping the suspected agent immediately.」 — 의심 약을 누가 멈추는가(마취과가 준 약인지, 간호사가 건 항생제 수액인지), 17.5 「Epinephrine is going in now.」 — 누가 투여하는가, 17.4 「This looks like anaphylaxis to me.」.
  - 19.2 「Calling for help if he doesn't come up quickly.」: 산소포화도가 빠르게 떨어지는 장면에서 도움 요청에 조건을 붙이는 것이 ASA·DAS의 「일찍 도움을 부른다」와 맞는가.
  - 20(삽관·환기 모두 실패): 외과적 기도를 누가 하는가, 20.4 「Everyone, this is a surgical airway now.」를 간호사가 선언하는가, 20.1 「The surgeon is at the head of the bed now.」.
  - 12: 튜브 깊이 「twenty-two」와 12.3 「Twenty-two at the lip looks right for him.」(간호사가 깊이를 판단하는 말), 12.1 커프 압력 「safe range」(why에 수치를 쓰지 않았는지).
  - 13.4 「It's okay for his mom to stay right beside him.」: 소아 유도 중 보호자 동석은 기관 정책·마취과 판단인가.
- **keyPhrase 화자 점검:** keyPhrase는 학습자(수술실 간호사)가 하는 말입니다. 상황 persona(상대)·tagline·brief와 대조해 간호사가 아닌 사람(상대, 집도의, 마취과)이 할 말이 섞였는지 이 주제 keyPhrase 63문장 전부를 판정하세요. 저작 전에 본 후보는 4.0·10.1(약 준비), 17.0(약 중단)·18.2(산소 설정)·18.0(요청 여부), 5.2·8.2·9.2·15.1(마취과 의사에게 처치 방향), 19.2(조건부 호출), 20.1·15.2(외과의), 12.0(튜브 고정을 누가 하는지)이고, keyPhrase 아닌 문장은 10.4 「I may need a vasopressor if this doesn't come up.」(상대의 말 — tagline 10 그대로), 15.4·20.4(계획 선언), 17.5·18.4(투여), 12.3(깊이 판단), 7.3, 13.4, 1.3·1.4·18.5·9.5(약속·결과 예측), 4.3·4.5·5.3·5.4·19.4(어색한 문장)입니다.
- **tagline·persona 대조(DECISIONS 2026-12-03·2026-12-04, 묶음 11부터 검토 A 범위):** tagline은 대화 화면에서 상대 캐릭터의 첫 대사로 나오고(생성 시나리오의 steps가 비어 있음), 서버 롤플레이 프롬프트에도 들어갑니다. 21상황마다 persona(sub·personality·mood·speakingStyle)·tagline·brief·goals를 학습자의 첫 keyPhrase(X.0)·order 첫 줄과 나란히 놓고 다음을 판정하세요. **이 주제에서 저작 전에 본 것: 0·1은 상대가 환자인데 tagline이 학습자(간호사)가 환자에게 하는 말입니다. 2의 tagline 뒷부분 「what size ET tube do you want for him?」은 마취과 의사가 간호사에게 튜브 크기를 고르라고 묻는 꼴이라 학습자의 2.1 「Which tube size and blade would you like?」와 방향이 뒤집혀 있습니다. 8·10·15·16·17·19·20의 tagline은 학습자 문장(8.3·10.3·10.4·15.3·16.3·17.3·17.4·19.3·20.3)과 거의 같은 말입니다. CRNA(11·12)도 마취 제공자이므로 그 앞에서 「anesthesia」를 3인칭으로 부르면 결함입니다.**
  - (가) keyPhrase가 상대의 목소리다 → 학습자 역할을 뒤집는 seed 수정(persona.sub·tagline·brief·goals).
  - (나) tagline이 학습자 쪽의 말이다(학습자가 할 지시·보고·설명을 상대가 한다), 또는 persona가 학습자를 묘사한다 → tagline을 상대의 말로, 필요하면 persona 성격·기분·말투도. **persona의 speakingStyle이 학습자 몫(판단, 보고 내용)을 상대가 먼저 늘어놓게 하면 같은 결함입니다**(묶음 11 latex 16).
  - (다) tagline이 상대의 말이긴 하지만, 학습자가 이어서 묻거나 확인하거나 보고할 내용을 상대가 먼저 말한다 → tagline을 바꾼다(묶음 10의 sterile-field 0 「카트가 다 갖춰졌다」가 HIGH로 잡힌 꼴).
  - 환자 상황(0·1)의 새 tagline은 그 환자가 실제로 할 말(긴장한 환자의 질문·걱정)이어야 하고, 학습자의 첫 keyPhrase가 그 말에 대한 설명으로 이어져야 합니다.
  - **상대의 역할이 그 장면에서 할 수 있는 일인지** 보세요. 예: 이미 스크럽한 테크는 비멸균 부위를 만지지 않습니다(묶음 12 positioning tagline 12). 발생기 전원은 멸균 영역 밖의 순회간호사 몫이라 스크럽테크에게 「소작기를 끄라」고 시키면 안 됩니다(묶음 13 esu 17). 이미 곁에 있는 상대에게 「와 달라」고 하는 말도 같은 결함입니다(묶음 13 hypothermia slider·swap 19). 이 주제에서는 마취과 의사가 이미 기도를 잡고 있는 위기 장면(15~20)에서 학습자가 「도움을 부를게요」라고 할 때 누구를 부르는지, 외과의가 이미 머리맡에 있는지(20)를 보세요. keyPhrase가 아닌 문장의 ko와 goal 문구도 이 대조에 넣습니다.
  - 고친 tagline은 새 상대가 학습자에게 할 수 있는 말이고, 학습자의 첫 keyPhrase와 order 첫 줄로 자연스럽게 이어져야 합니다. 상대가 학습자에게 처치를 지시하는 위기 장면이면, 학습자의 첫 keyPhrase가 그 지시에 대한 응답·복창·보고로 읽히는지 봅니다. **새 tagline이 이미 지시하거나 말한 처치·물건을 그 상황의 오답(distractorsKo·빈칸·swap 오답)이 말하면 정답이 둘이 됩니다**(묶음 11 latex 15.4, 묶음 12 positioning 15.2, 묶음 13 hypothermia 5.3·esu 3.5). 제안 tagline마다 그 상황의 오답과 대조하고, 부딪히는 오답을 고칠 것에 넣으세요.
  - goal 문구를 바꾸면 그 goal 아래에 묶인 문장(문장의 `goal` 번호)이 새 문구와 맞는지 보세요(묶음 13 esu 17.2·17.5).
  - tagline과 거의 같은 문장(X.3 등)은 학습자의 말이면 그대로 둡니다. 그 문장이 상대가 할 말이면 keyPhrase가 아닌 문장의 고칠 것에 넣고 en·ko·chunks와 v46 필드를 새로 쓰라고 적습니다.
- keyPhrase 문장(`in-…json`의 keyPhrases)의 en은 고칠 대상이 아닙니다. '사용자 결정 필요'로 따로 보고합니다. ko만 고치는 것은 결정 11 범위라 고칠 것에 넣어도 됩니다. keyPhrase가 아닌 문장의 사실 오류나 지킬 수 없는 약속은 고칠 en·ko·chunks를 구체적으로 적고, 그 문장의 v46 필드도 새로 쓰라고 적으세요.
- **keyPhrase 결정 목록은 지난 오너 결정과 같은 기준으로 판정하세요.** 오너가 앞선 묶음에서 '추천대로' 받아들인 기준입니다.
  - 간호사가 의사나 마취과의 몫(원인 진단, 처치 결정, 약 선택·투여, 기도 계획, 코드 결정)을 하는 말은 집도의·마취과에게 연결하거나 요청하거나 오더에 따르는 꼴로 바꿨습니다(core-safety-or "ask anesthesia to lower the oxygen", or-latex-allergy 16.1·19.1 질문 꼴, or-surgical-fire 16.1·16.2·18.0·20.2 질문·요청 꼴, or-positioning 15.2 「Do you want me to grab some fluids?」·16.2 「can we lower the legs?」·17.2 질문 꼴, or-hypothermia 15.0 「may be impairing」).
  - 사실이 틀린 처치·규칙을 말하는 문장은 바꿨습니다(or-surgical-fire 16.1 식염수는 필드가 아니라 기도에, or-positioning 9.2 어깨 지지대 빼기, or-position-injury 1.0 비골두).
  - 위기에서 누구나 즉시 하는 말(알리기, 멈추기, 도움 요청)은 상대가 의사여도 유지했습니다(묶음 7 「Fire on the field—stop the oxygen.」 유지, 묶음 9 「Succinylcholine is drawn up and ready.」 — 상대가 요청한 약을 준비했다는 수동 보고). 요청 여부로 판정이 갈립니다(묶음 9 special-age 16.0은 요청 없이 맡아서 바꿈).
  - 절대 규칙처럼 읽히지만 사실이 아닌 말은 조건을 넣어 바꿨습니다(or-position-injury 0.0 「On arm boards,」).
  - 지킬 수 없는 약속, 시간 약속은 바꿨습니다(or-hypothermia 5.2 「We'll work to keep you warm…」).
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않습니다. 상황 persona를 보고 판정하세요.
  - 표현만 어색하거나 안전·사실 문제가 없는 문장은 유지를 권했고, 오너도 유지했습니다. 바꿀 이유가 약하면 "유지"를 권하세요.
- **18.1 chunks:** 정본 chunks는 `["Succinylcholine is", "drawn up", "and ready", "."]`이고, 묶음 9 결정은 `["Succinylcholine", "is drawn up", "and ready", "."]`입니다. §9-3에 이 결정을 적용할 chunks로 적고(새로 결정할 것이 아님), 같은 꼴의 4.0·10.1 chunks도 같은 자르기로 맞출지 함께 권하세요.
- 사용자 결정 목록은 `fix-or-induction-airway-A.md`에 **"## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)"** 절로 씁니다. 묶음 13의 `fix-or-hypothermia-A.md` §9가 본보기입니다(열어서 모양을 보세요). 항목마다 `K번호 · 상황 번호.문장 번호 · 현재 en · 문제 · 대안 en · 대안 chunks(V5·V8·V9를 함수로 확인) · words · ko · 권고(바꾸기/유지, 강약) · 연쇄 영향(example·exKo·뉘앙스·order 줄·seed brief·goals·tagline)`을 적습니다. 유지를 권하는 것도 검토했다면 한 줄로 남기고, keyPhrase chunks가 구 경계를 끊은 것은 대안 chunks와 함께 §9-3에 보고만 합니다. **유지를 권하는 항목에 「유지할 때 고칠 것」(why·slider·order 등)이 있으면 따로 적으세요**(묶음 9에서 교체 단계로 옮겨지지 않은 일이 있었습니다).
- seed 결정 목록은 §9 안에 **"### 9-1. keyPhrase 화자·tagline·persona 점검 — seed 결정"** 절로 씁니다. 묶음 13의 `fix-or-hypothermia-A.md` §9-1이 본보기입니다. 21상황 표(persona · tagline의 목소리 · brief·goals가 말하는 학습자 · 첫 keyPhrase · order 첫 줄 · 판정 (가)/(나)/(다)/✓)를 먼저 두고, 고칠 상황마다 `상황 · 현재 값 · 문제 · 제안 값(persona.sub·personality·speakingStyle·tagline·brief·goals 가운데 바꿀 것만, 영어 tagline은 실제 쓸 문장) · 권고 강약 · 부딪히는 오답`을 적습니다. 판정 기준은 DECISIONS 2026-12-03(keyPhrase는 두고 seed를 고친다)·2026-12-04(persona만 바꾸는 상황도 tagline을 새 상대의 말로)입니다. 바꿀 이유가 약한 곳은 ✓로 두세요. 제안 tagline은 학습자 문장과 order 줄에 대어 학습자의 판단·지시·보고를 먼저 말하지 않는지 스크립트로 확인하세요.

## 결과
- `fix-or-induction-airway-A.md`로 저장하세요. 묶음 13의 `fix-or-hypothermia-A.md`와 같은 절 구성(§0 원문 대조 표, 점수, 심각한 문제, 고칠 것 단어·뉘앙스·문장, 저작자 메모 판정, 표, 기계적 전수 확인, §9 사용자 결정(§9-1 seed 결정, §9-3 chunks 포함), B에게 넘길 것, 종합)을 따릅니다. 끊겨도 남도록 절마다 이어 쓰며 저장하세요.
- 돌려줄 말: 고칠 것 개수와 그중 안전·사실 개수, 심각한 문제, keyPhrase 결정 목록(바꾸기/유지 권고 포함), seed 결정 목록(상황별 (가)/(나)/(다)와 제안 tagline), chunks 목록 개수를 한국어로 구조화해서.
