당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 검토자입니다. 지시서 `ROOT/pipeline/REVIEW.md` 맨 아래 "한 번에 저작 검토" 절의 **A 검토**를 합니다. 그 절이 가리키는 v45 절 1~7, 기계적 전수 확인 전부, v46 절 7번(context·swap)이 범위입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-regional-spinal
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `or-regional-spinal`과 `reviewA`를 넣고, 다른 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)과 대상 파일은 수정하지 말고, git 커밋도 하지 마세요.

## 대상과 비교 자료
- 대상: `or-regional-spinal.yaml`(A·B를 합친 파일, 검사 통과).
- 비교: `base-or-regional-spinal.yaml`, `changes-or-regional-spinal.yaml`(있으면), `in-or-regional-spinal.json`, 저작자 메모 `notes-or-regional-spinal-A.md`·`notes-or-regional-spinal-B.md`.
- 이 주제는 21상황(문장 106개 — 0은 6문장, 나머지 5문장)입니다. **환자 14상황**: 0(43세 여성, 척추마취 체위), 1(54세 남성, 무균 준비), 2(51세 여성, 블록 레벨 확인), 3(62세 남성, 모니터 소리 걱정), 4(36세 여성, 깨어 있는 수술), 6(57세 남성, 블록 레벨 상승·가슴 답답함), 8(45세 여성, 부위마취가 덜 되어 날카로운 통증), 9(38세 남성, 시술 중 다리로 찌릿한 감각), 10(63세 여성, 회복실 배뇨 지연), 12(32세 여성, 척추마취 후 두통 걱정), 13(56세 남성, 진정 병용), 14(64세 남성, 말초신경블록 부위 확인), 18(53세 여성, 회복실 척추혈종 의심), 20(41세 남성, 블록 실패로 전신마취 전환). **동료 7상황은 모두 마취과 의사**: 5(국소마취제 확인), 7(교감차단 저혈압·서맥), 11(항응고 환자의 척추혈종 위험), 15(전척수마취 호흡마비), 16(국소마취제 전신독성 LAST), 17(급성 서맥), 19(경련). 장소는 OR 6, 10·18은 PACU입니다. 상황마다 대화 상대(persona)는 정본 `ROOT/../nurse/topics/or.yaml`에서 `theme: or-regional-spinal`인 항목의 `persona` 필드로 확인하세요(읽기만).

## 검토할 때
- decoyChips 전부를 비속어·불쾌한 조각 관점에서도 보세요. 품사가 다른 distractorsEn은 전부 표로 정리합니다.
- 저작자 메모의 문장 지적을 하나씩 판정하세요.
- 저작 A는 swap 정답 칸·context 어색한 장면 칸·slider `answerAt`을 7·7·7로 맞췄지만 상황 순서대로 0, 1, 2가 돌아가게 두었다고 알렸습니다. 개수는 그대로 두고 순서를 짐작할 수 없게 섞을 자리를 고칠 것에 넣으세요(값은 옮기는 칸만 적으면 됩니다).
- 이 주제에서 특히 볼 것: 블록 시행, 국소마취제와 용량, 블록 레벨 판정과 추가 마취, 승압제·아트로핀·지질 유제·항경련제의 결정과 투여, 기도 계획, 전신마취 전환과 그 설명·동의, 시술 부위 표시는 마취과·의사의 몫이고, 간호사는 체위를 잡고 지지하고, 환자에게 감각과 절차를 알리고, 호흡·의식·활력을 감시해 보고하고, 약 확인에 함께하고, 장비·카트를 준비하고, 도움을 부른다는 역할 경계(why·notes·정답이 간호사가 이런 결정을 혼자 내리거나 의사에게 지시하는 것을 옳다고 가르치는 곳). 환자 14상황의 쉬운 말·지킬 수 없는 약속·확인 전 안심·노인(3·10·14·18)을 아이 대하듯 하는 말투, 증상을 말한 환자에게 안심만 주고 넘어가는 정답. 새로 쓴 수치(있으면 지적 — 문장·tagline의 수치는 5.1·tagline 5 0.5 percent, 17.0·17.3·tagline 17 30s). context 어색한 장면이 무례·협박이 아니라 같은 말을 듣는 사람에게 맞지 않게 쓴 곳인지, slider 약 → 강 축.
- **사실 판정은 기억으로 하지 말고 원문과 대조하세요.** ASRA 지침(항응고 환자의 부위마취, LAST 체크리스트), Joint Commission Universal Protocol(부위 표시와 확인), 척추마취 후 두통 예방·처치에 관한 연구(Cochrane 등), 척추마취 뒤 요저류·방광 스캔, 고위·전척수마취와 서맥·심정지, 척추혈종의 증상과 긴급 처치, 진정 중 감시(ASA 진정 지침), AORN 자료 가운데 맞는 것을 찾아 읽고, 사실 판정마다 조회일·출처 URL·확인 수준(원문 확인 / 2차 자료 / 확인 못 함)을 적으세요. 확인하지 못한 것을 사실 오류로 단정하지 마세요. 판별할 질문은 다음과 같습니다.
  - 12.2 「Staying hydrated and resting can help.」: 수분 섭취·안정이 척추마취 후 두통을 막거나 줄인다는 근거가 있는가. 12.0·12.1·12.4의 두통 설명이 사실인가.
  - 14(말초신경블록 부위 확인): 부위 확인은 환자가 부위를 말하게 하는 열린 질문이 원칙인가(14.1 「The right shoulder, matching your surgical site?」는 답을 넣어 묻는 질문), 14.0 「…which side are we blocking?」, 부위 표시는 누가 하는가(14.2 「I'll mark it and verify with the team.」).
  - 11(항응고 환자): 11.0 마지막 투여 시각 확인, 11.1 「Neuraxial anesthesia raises the risk of spinal hematoma.」·11.3의 위험 서술. 중단 간격 수치는 쓰지 않습니다.
  - 16(LAST): 주입 중단, 도움 요청, 기도·경련 관리, 지질 유제의 순서와 누가 하는가. 용량 수치는 쓰지 않습니다.
  - 7·17(교감차단 저혈압·서맥, 급성 서맥): 수액·에페드린·아트로핀·에피네프린·페이싱을 누가 정하는가, 30대 서맥의 심정지 위험.
  - 15(전척수마취): 기도 지지·백 마스크·승압제·도움 요청.
  - 18(척추혈종 의심): 긴급 보고·영상·신경외과 연결의 시간 중요성, 회복실에서 누구에게 알리는가.
  - 10(요저류): 10.3 「It's normal to feel full after a spinal.」이 잘못된 안심인가, 방광 스캔과 도뇨는 기관 프로토콜·오더를 따르는가.
  - 1(무균 준비): 척추마취 전 등 소독을 누가 하는가(1.0 「I'm cleaning your back…」·1.2), 1.1 「…cold and some pressure, but no cutting.」.
  - 2(블록 레벨): 냉감 검사를 누가 하는가, 2.2 「That level looks just right for your surgery.」(간호사가 블록 적정성을 판정하는 말).
  - 6·9: OR 6에서 블록 중이거나 직후라 시술한 마취과 의사가 곁에 있을 수 있습니다. 6.2 「I'm letting anesthesia know right away.」·9.2(환자에게 「알리고 있어요」 — 곁의 의사에게 바로 말한다는 뜻으로 읽히는가), 9.4 「I'll go let anesthesia know right away.」(환자 곁을 떠나 알리러 감).
  - 20(전신마취 전환): 전환 결정·설명·동의는 마취과 몫인가. 20.1 「For your comfort and safety, we'll switch to general anesthesia.」를 간호사가 환자에게 말하는가, 20.2 「You'll be fully asleep and won't feel anything.」(약속).
  - 4.1 「You won't feel pain, just some pressure at times.」(약속), 3.0·3.3(삐 소리를 확인하기 전에 「모니터일 뿐」).
- **keyPhrase 화자 점검:** keyPhrase는 학습자(수술실 간호사)가 하는 말입니다. 상황 persona(상대)·tagline·brief와 대조해 간호사가 아닌 사람(상대, 집도의, 마취과)이 할 말이 섞였는지 이 주제 keyPhrase 63문장 전부를 판정하세요. 저작 전에 본 후보는 다음과 같습니다.
  - 동료 7상황(5·7·11·15·16·17·19): tagline이 학습자의 첫 keyPhrase와 거의 같은 말이고(5 → 5.0·5.1, 7 → 7.0, 11 → 11.0~11.2, 15 → 15.0, 16 → 16.0, 17 → 17.0, 19 → 19.0), 여러 keyPhrase가 상대 마취과 의사의 지시로 읽힙니다: 7.1 「Let's give fluids and have ephedrine ready.」, 15.1 「Let's support her airway and get ready to bag her.」, 15.2 「Push fluids and pressors — I'll call for help.」, 16.1 「Let's stop the injection and get the lipid emulsion.」, 16.2 「Call for help and prepare for possible seizures.」, 17.1 「Let's give atropine now and get the crash cart.」, 17.2 「Be ready for pacing if she doesn't respond.」, 19.1 「Get suction and oxygen ready.」, 19.2 「I'll draw up a benzodiazepine — call for help.」. 11.1은 학습자가 마취과 의사에게 원리를 설명합니다.
  - 환자 상황: 2.2(블록 판정), 4.1·20.2(약속), 6.2·9.2(곁에 있을 수 있는 의사에게 알리기), 12.2(사실), 14.0~14.2(부위 확인 방식·표시 주체), 20.1(전환 설명), 1.0·1.2(소독 주체).
  - keyPhrase 아닌 문장: 3.3, 8.4 「…I'll add more coverage now.」(간호사가 추가 마취를 함), 9.4, 10.3, 그리고 동료 상황의 tagline과 같은 문장(7.3·15.3·16.3·17.3·19.3).
- **tagline·persona 대조(DECISIONS 2026-12-03·2026-12-04, 묶음 11부터 검토 A 범위):** tagline은 대화 화면에서 상대 캐릭터의 첫 대사로 나오고(생성 시나리오의 steps가 비어 있음), 서버 롤플레이 프롬프트에도 들어갑니다. 21상황마다 persona(sub·personality·mood·speakingStyle)·tagline·brief·goals를 학습자의 첫 keyPhrase(X.0)·order 첫 줄과 나란히 놓고 다음을 판정하세요. **환자 상황의 tagline은 대부분 환자의 말이지만, 2·9·18은 환자가 이미 말한 증상을 학습자가 「말씀해 주세요」로 다시 묻는 꼴(2.0·9.0·18.0)이고, 14는 환자가 먼저 부위를 말합니다. 동료 7상황은 위 화자 점검과 함께 판정합니다.**
  - (가) keyPhrase가 상대의 목소리다 → 학습자 역할을 뒤집는 seed 수정(persona.sub·tagline·brief·goals). 이 주제의 동료 상황은 상대가 모두 마취과 의사라서, 상대를 다른 직군(신규 순회간호사·회복실 간호사·마취 테크 등)으로 바꾸는 선택(묶음 12 position-injury의 선택 A)과 sub는 두고 tagline만 바꾸는 선택(선택 B), keyPhrase를 질문·요청·복창 꼴로 바꾸는 선택을 상황마다 비교해 권고하세요. 상대를 바꿔도 학습자 keyPhrase가 간호사가 할 수 없는 일(약 결정·투여)을 말하면 keyPhrase 결정으로 따로 올립니다.
  - (나) tagline이 학습자 쪽의 말이다, 또는 persona가 학습자를 묘사한다 → tagline을 상대의 말로, 필요하면 persona 성격·기분·말투도. **persona의 speakingStyle이 학습자 몫(판단, 보고 내용)을 상대가 먼저 늘어놓게 하면 같은 결함입니다**(묶음 11 latex 16).
  - (다) tagline이 상대의 말이긴 하지만, 학습자가 이어서 묻거나 확인하거나 보고할 내용을 상대가 먼저 말한다 → tagline을 바꾼다(묶음 10의 sterile-field 0 「카트가 다 갖춰졌다」가 HIGH로 잡힌 꼴). 환자 상황에서 환자가 증상을 호소하는 것은 장면의 출발점이므로 그 자체로는 결함이 아닙니다. 학습자의 첫 keyPhrase가 그 호소에 대한 사정·응답으로 이어지는지 봅니다.
  - **상대의 역할이 그 장면에서 할 수 있는 일인지** 보세요. 예: 이미 스크럽한 테크는 비멸균 부위를 만지지 않습니다(묶음 12 positioning tagline 12). 발생기 전원은 멸균 영역 밖의 순회간호사 몫이라 스크럽테크에게 「소작기를 끄라」고 시키면 안 됩니다(묶음 13 esu 17). 이미 곁에 있는 상대에게 「와 달라」고 하는 말도 같은 결함입니다(묶음 13 hypothermia slider·swap 19). keyPhrase가 아닌 문장의 ko와 goal 문구도 이 대조에 넣습니다.
  - 고친 tagline은 새 상대가 학습자에게 할 수 있는 말이고, 학습자의 첫 keyPhrase와 order 첫 줄로 자연스럽게 이어져야 합니다. **새 tagline이 이미 지시하거나 말한 처치·물건을 그 상황의 오답(distractorsKo·빈칸·swap 오답)이 말하면 정답이 둘이 됩니다**(묶음 11 latex 15.4, 묶음 12 positioning 15.2, 묶음 13 hypothermia 5.3·esu 3.5). 제안 tagline마다 그 상황의 오답과 대조하고, 부딪히는 오답을 고칠 것에 넣으세요.
  - goal 문구를 바꾸면 그 goal 아래에 묶인 문장(문장의 `goal` 번호)이 새 문구와 맞는지 보세요(묶음 13 esu 17.2·17.5).
  - tagline과 거의 같은 문장(X.3 등)은 학습자의 말이면 그대로 둡니다. 그 문장이 상대가 할 말이면 keyPhrase가 아닌 문장의 고칠 것에 넣고 en·ko·chunks와 v46 필드를 새로 쓰라고 적습니다.
- keyPhrase 문장(`in-…json`의 keyPhrases)의 en은 고칠 대상이 아닙니다. '사용자 결정 필요'로 따로 보고합니다. ko만 고치는 것은 결정 11 범위라 고칠 것에 넣어도 됩니다. keyPhrase가 아닌 문장의 사실 오류나 지킬 수 없는 약속은 고칠 en·ko·chunks를 구체적으로 적고, 그 문장의 v46 필드도 새로 쓰라고 적으세요.
- **keyPhrase 결정 목록은 지난 오너 결정과 같은 기준으로 판정하세요.** 오너가 앞선 묶음에서 '추천대로' 받아들인 기준입니다.
  - 간호사가 의사나 마취과의 몫(원인 진단, 처치 결정, 약 선택·투여, 추가 마취, 전환 결정, 코드 결정)을 하는 말은 집도의·마취과에게 연결하거나 요청하거나 오더에 따르는 꼴로 바꿨습니다(core-safety-or "ask anesthesia to lower the oxygen", or-latex-allergy 16.1·19.1 질문 꼴, or-surgical-fire 16.1·16.2·18.0·20.2 질문·요청 꼴, or-positioning 15.2 「Do you want me to grab some fluids?」·16.2 「can we lower the legs?」·17.2 질문 꼴, or-hypothermia 15.0 「may be impairing」).
  - 사실이 틀린 처치·규칙을 말하는 문장은 바꿨습니다(or-surgical-fire 16.1 식염수는 필드가 아니라 기도에, or-positioning 9.2 어깨 지지대 빼기, or-position-injury 1.0 비골두).
  - 위기에서 누구나 즉시 하는 말(알리기, 멈추기, 도움 요청)은 상대가 의사여도 유지했습니다(묶음 7 「Fire on the field—stop the oxygen.」 유지, 묶음 9 「Succinylcholine is drawn up and ready.」 — 상대가 요청한 약을 준비했다는 수동 보고). 요청 여부로 판정이 갈립니다(묶음 9 special-age 16.0은 요청 없이 맡아서 바꿈).
  - 절대 규칙처럼 읽히지만 사실이 아닌 말은 조건을 넣어 바꿨습니다(or-position-injury 0.0 「On arm boards,」).
  - 지킬 수 없는 약속, 시간 약속은 바꿨습니다(or-hypothermia 5.2 「We'll work to keep you warm…」, or-preop-anxiety 7.1 마취팀이 설명).
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않습니다. 상황 persona를 보고 판정하세요(환자에게 「마취과에 알릴게요」는 괜찮습니다).
  - 표현만 어색하거나 안전·사실 문제가 없는 문장은 유지를 권했고, 오너도 유지했습니다. 바꿀 이유가 약하면 "유지"를 권하세요.
- 사용자 결정 목록은 `fix-or-regional-spinal-A.md`에 **"## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)"** 절로 씁니다. 묶음 13의 `fix-or-hypothermia-A.md` §9가 본보기입니다(열어서 모양을 보세요). 항목마다 `K번호 · 상황 번호.문장 번호 · 현재 en · 문제 · 대안 en · 대안 chunks(V5·V8·V9를 함수로 확인) · words · ko · 권고(바꾸기/유지, 강약) · 연쇄 영향(example·exKo·뉘앙스·order 줄·seed brief·goals·tagline)`을 적습니다. 유지를 권하는 것도 검토했다면 한 줄로 남기고, keyPhrase chunks가 구 경계를 끊은 것은 대안 chunks와 함께 §9-3에 보고만 합니다. **유지를 권하는 항목에 「유지할 때 고칠 것」(why·slider·order 등)이 있으면 따로 적으세요**(묶음 9에서 교체 단계로 옮겨지지 않은 일이 있었습니다).
- seed 결정 목록은 §9 안에 **"### 9-1. keyPhrase 화자·tagline·persona 점검 — seed 결정"** 절로 씁니다. 묶음 13의 `fix-or-hypothermia-A.md` §9-1이 본보기입니다. 21상황 표(persona · tagline의 목소리 · brief·goals가 말하는 학습자 · 첫 keyPhrase · order 첫 줄 · 판정 (가)/(나)/(다)/✓)를 먼저 두고, 고칠 상황마다 `상황 · 현재 값 · 문제 · 제안 값(persona.sub·personality·speakingStyle·tagline·brief·goals 가운데 바꿀 것만, 영어 tagline은 실제 쓸 문장) · 권고 강약 · 부딪히는 오답`을 적습니다. 판정 기준은 DECISIONS 2026-12-03(keyPhrase는 두고 seed를 고친다)·2026-12-04(persona만 바꾸는 상황도 tagline을 새 상대의 말로)입니다. 바꿀 이유가 약한 곳은 ✓로 두세요. 제안 tagline은 학습자 문장과 order 줄에 대어 학습자의 판단·지시·보고를 먼저 말하지 않는지 스크립트로 확인하세요.

## 결과
- `fix-or-regional-spinal-A.md`로 저장하세요. 묶음 13의 `fix-or-hypothermia-A.md`와 같은 절 구성(§0 원문 대조 표, 점수, 심각한 문제, 고칠 것 단어·뉘앙스·문장, 저작자 메모 판정, 표, 기계적 전수 확인, §9 사용자 결정(§9-1 seed 결정, §9-3 chunks 포함), B에게 넘길 것, 종합)을 따릅니다. 끊겨도 남도록 절마다 이어 쓰며 저장하세요.
- 돌려줄 말: 고칠 것 개수와 그중 안전·사실 개수, 심각한 문제, keyPhrase 결정 목록(바꾸기/유지 권고 포함), seed 결정 목록(상황별 (가)/(나)/(다)와 제안 tagline), chunks 목록 개수를 한국어로 구조화해서.
