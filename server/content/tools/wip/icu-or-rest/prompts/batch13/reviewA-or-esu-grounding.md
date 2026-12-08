당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 검토자입니다. 지시서 `ROOT/pipeline/REVIEW.md` 맨 아래 "한 번에 저작 검토" 절의 **A 검토**를 합니다. 그 절이 가리키는 v45 절 1~7, 기계적 전수 확인 전부, v46 절 7번(context·swap)이 범위입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch13-1e3ed5/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-esu-grounding
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `or-esu-grounding`과 `reviewA`를 넣고, 다른 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)과 대상 파일은 수정하지 말고, git 커밋도 하지 마세요.

## 대상과 비교 자료
- 대상: `or-esu-grounding.yaml`(A·B를 합친 파일, 검사 통과).
- 비교: `base-or-esu-grounding.yaml`, `changes-or-esu-grounding.yaml`, `in-or-esu-grounding.json`, 저작자 메모 `notes-or-esu-grounding-A.md`·`notes-or-esu-grounding-B.md`.
- 이 주제는 수술실(OR 2~6) 안에서 동료와 나누는 21상황(문장 126개)입니다(환자·보호자 상황 없음). 상대는 순회간호사(1·2·5·7·10·13·14·18), 신규 순회간호사(0), 선임 순회간호사(6·15·20), 소아 순회간호사(9), 스크럽테크(4·8·11·17), 생체의공 담당자(3·12), 마취과 의사(16·19)입니다. 0~14 예방(접지 패드 부위 고르기, 출력 설정 확인과 복창, 밀착 확인, 작동 전 점검과 접촉 경보, 활성 전극 holster, 연기 배출기, 금속 이식물, 소아용 패드, 고인 소독액과 알코올 소독제 말리기, 단극·양극, 접촉 경보 원인 찾기, 털 깎기와 피부 준비, 체위 변경 뒤 재확인), 15~20 위기(패드 자리 화상, 심박동기 간섭, 산소가 고인 채 연기 냄새, 수술 중 패드 고장, ICD 부적절 방전 위험, 패드 밖으로 번진 전기 손상)입니다. 상황마다 대화 상대(persona)는 정본 `ROOT/../nurse/topics/or.yaml`에서 `theme: or-esu-grounding`인 항목의 `persona` 필드로 확인하세요(읽기만).

## 검토할 때
- decoyChips 전부를 비속어·불쾌한 조각 관점에서도 보세요. 품사가 다른 distractorsEn은 전부 표로 정리합니다.
- 저작자 메모의 문장 지적을 하나씩 판정하세요.
- 이 주제에서 특히 볼 것: 출력 설정은 집도의가 정하고 간호사는 맞추고 복창한다는 것, 심박동기·ICD 관리(자석·재프로그래밍·치료 기능 정지)는 마취과와 장치 담당 팀의 결정, 산소 농도는 마취과의 몫, 화상 처치·협진은 의사의 결정이라는 역할 경계(why·notes·정답이 간호사가 이런 결정을 혼자 내리거나 의사에게 지시하는 것을 옳다고 가르치는 곳), **상대가 그 장면에서 할 수 있는 일인지**(스크럽한 테크는 비멸균인 패드·본체·케이블·피부를 만지지 않고, 비멸균인 순회간호사는 멸균 필드의 전극봉·holster·흡인구를 다루지 않음 — 학습자가 어느 쪽인지 상황마다 대 보기), 새로 쓴 수치(있으면 지적), context 어색한 장면이 무례·협박이 아니라 같은 말을 듣는 사람에게 맞지 않게 쓴 곳인지, slider 약 → 강 축.
- **사실 판정은 기억으로 하지 말고 원문과 대조하세요.** AORN 전기수술 안전 지침(원문이 유료면 공개 요약), ASA·HRS의 CIED 주술기 관리 권고(최신판), ASA 수술 화재 예방 권고, FDA·ECRI 등의 전기수술 화상 자료, 장비 제조사 사용 설명 가운데 맞는 것을 찾아 읽고, 사실 판정마다 조회일·출처 URL·확인 수준(원문 확인 / 2차 자료 / 확인 못 함)을 적으세요. 확인하지 못한 것을 사실 오류로 단정하지 마세요. 판별할 질문은 다음과 같습니다.
  - 9.0 「An adult pad on a child concentrates the current.」: 성인용 패드가 소아에게 문제가 되는 이유(접촉 면적·체중 범위)를 맞게 말하는가.
  - 7.1 「Metal can concentrate the current and burn tissue.」, 6.0 「Muscle conducts better and spreads the current.」, 0.2·6.2 수술 부위 가까이, 13.0 clip, 14.2 들뜬 패드는 눌러 붙이지 않고 교체.
  - 16·19: 단극 사용 시 심박동기·ICD 환자 관리(자석, 재프로그래밍, 외부 제세동 패드, 양극·짧은 출력)에서 누가 무엇을 정하는가. 16.1 「Switch to bipolar or use short bursts.」, 19.1 「We should suspend the ICD with a magnet or programming.」을 간호사가 마취과 의사에게 말하는 것.
  - 17: 산소가 고인 채 연기 냄새가 날 때 순서(소작 멈추기, 산소, 연료, 소화 준비)와 17.1 「Turn down the oxygen…」을 누가 하는가(상대 스크럽테크).
  - 15: 패드 자리 화상을 발견한 시점(15.0 「where the pad was seated」 = 뗀 뒤)과 15.1 「Stop cautery…」, 15.2 사진·상처 관리·사건 보고서.
- **keyPhrase 화자 점검:** keyPhrase는 학습자(수술실 간호사)가 하는 말입니다. 상황 persona(상대)·tagline·brief와 대조해 간호사가 아닌 사람(상대, 집도의, 마취과, 생체의공)이 할 말이 섞였는지 이 주제 keyPhrase 63문장 전부를 판정하세요. 저작 전에 본 후보는 1.0(집도의에게 묻는 말인데 상대가 순회간호사), 3.0~3.2·12.0~12.2(상대가 생체의공 담당자), 4.0·8.0(상대 스크럽테크 — 멸균 필드 일), 16.1·19.1(장치 관리 지시), 17.1(산소), 20.2(상대 선임 순회간호사에게 「Notify the surgeon」), keyPhrase 아닌 16.4(마취과 의사 앞에서 「anesthesia」), 8.5입니다.
- **tagline·persona 대조(DECISIONS 2026-12-03·2026-12-04, 묶음 11부터 검토 A 범위):** tagline은 대화 화면에서 상대 캐릭터의 첫 대사로 나오고(생성 시나리오의 steps가 비어 있음), 서버 롤플레이 프롬프트에도 들어갑니다. 21상황마다 persona(sub·personality·mood·speakingStyle)·tagline·brief·goals를 학습자의 첫 keyPhrase(X.0)·order 첫 줄과 나란히 놓고 다음을 판정하세요. **이 주제는 7상황(1·5·9·11·12·13·17)에서 비KP X.3이 tagline과 같은 문자열이고, 상대가 학습자와 같은 순회간호사 계열인 상황이 13개(0·1·2·5·6·7·9·10·13·14·15·18·20)입니다. 0은 상대가 신규 순회간호사(「배우려는 태도」)인데 tagline이 학습자에게 지시하고, 16은 상대 마취과 의사의 tagline이 「let's alert anesthesia now」로 자기 직군을 3인칭으로 부릅니다.**
  - (가) keyPhrase가 상대의 목소리다 → 학습자 역할을 뒤집는 seed 수정(persona.sub·tagline·brief·goals).
  - (나) tagline이 학습자 쪽의 말이다(학습자가 할 지시·보고·설명을 상대가 한다), 또는 persona가 학습자를 묘사한다 → tagline을 상대의 말로, 필요하면 persona 성격·기분·말투도. **persona의 speakingStyle이 학습자 몫(판단, 보고 내용)을 상대가 먼저 늘어놓게 하면 같은 결함입니다**(묶음 11 latex 16).
  - (다) tagline이 상대의 말이긴 하지만, 학습자가 이어서 묻거나 확인하거나 보고할 내용을 상대가 먼저 말한다 → tagline을 바꾼다(묶음 10의 sterile-field 0 「카트가 다 갖춰졌다」가 HIGH로 잡힌 꼴).
  - 상대가 학습자와 같은 직군인 상황은 묶음 11 surgical-fire·묶음 12 position-injury의 선택 A(persona.sub를 뉘앙스 카드에 적힌 청자로 바꾸고, tagline을 새 상대의 말로)와 선택 B(sub는 두고 tagline만)를 비교해 권고하세요.
  - **상대의 역할이 그 장면에서 할 수 있는 일인지** 보세요. 예: 이미 스크럽한 테크는 비멸균 부위를 만지지 않습니다(묶음 12 positioning tagline 12). 새 persona·tagline을 제안할 때도 같습니다.
  - 고친 tagline은 새 상대가 학습자에게 할 수 있는 말이고, 학습자의 첫 keyPhrase와 order 첫 줄로 자연스럽게 이어져야 합니다. 상대가 학습자에게 처치를 지시하는 위기 장면이면, 학습자의 첫 keyPhrase가 그 지시에 대한 응답·복창·보고로 읽히는지 봅니다. **새 tagline이 이미 지시하거나 말한 처치·물건을 그 상황의 오답(distractorsKo·빈칸·swap 오답)이 말하면 정답이 둘이 됩니다**(묶음 11 latex 15.4, 묶음 12 positioning 15.2). 제안 tagline마다 그 상황의 오답과 대조하고, 부딪히는 오답을 고칠 것에 넣으세요.
  - tagline과 같은 문자열인 문장(X.3)은 학습자의 말이면 그대로 둡니다. 그 문장이 상대가 할 말이면 keyPhrase가 아닌 문장의 고칠 것에 넣고 en·ko·chunks와 v46 필드를 새로 쓰라고 적습니다. tagline을 바꾸면 X.3이 더는 tagline과 같지 않아도 됩니다.
- keyPhrase 문장(`in-…json`의 keyPhrases)의 en은 고칠 대상이 아닙니다. '사용자 결정 필요'로 따로 보고합니다. ko만 고치는 것은 결정 11 범위라 고칠 것에 넣어도 됩니다. keyPhrase가 아닌 문장의 사실 오류나 지킬 수 없는 약속은 고칠 en·ko·chunks를 구체적으로 적고, 그 문장의 v46 필드도 새로 쓰라고 적으세요.
- **keyPhrase 결정 목록은 지난 오너 결정과 같은 기준으로 판정하세요.** 오너가 앞선 묶음에서 '추천대로' 받아들인 기준입니다.
  - 간호사가 의사나 마취과의 몫(진단, 처치 결정, 오더, 장치 관리, 산소 조절)을 하는 말은 집도의·마취과에게 연결하거나 요청하거나 오더에 따르는 꼴로 바꿨습니다(core-safety-or "ask anesthesia to lower the oxygen", or-latex-allergy 16.1·19.1 질문 꼴, or-surgical-fire 16.1·16.2·18.0·20.2 질문·요청 꼴, or-positioning 15.2 「Do you want me to grab some fluids?」·16.2 「can we lower the legs?」·17.2 질문 꼴).
  - 사실이 틀린 처치·규칙을 말하는 문장은 바꿨습니다(or-surgical-fire 16.1 식염수는 필드가 아니라 기도에, or-positioning 9.2 어깨 지지대 빼기, or-position-injury 1.0 비골두).
  - 위기에서 누구나 즉시 하는 말(알리기, 멈추기, 도움 요청)은 상대가 의사여도 유지했습니다(묶음 7 「Fire on the field—stop the oxygen.」 유지, 묶음 9 「Succinylcholine is drawn up and ready.」 — 상대가 요청한 약을 준비했다는 수동 보고). 요청 여부로 판정이 갈립니다(묶음 9 special-age 16.0은 요청 없이 맡아서 바꿈).
  - 절대 규칙처럼 읽히지만 사실이 아닌 말은 조건을 넣어 바꿨습니다(or-position-injury 0.0 「On arm boards,」).
  - 지킬 수 없는 약속, 시간 약속은 바꿨습니다.
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않습니다. 상황 persona를 보고 판정하세요.
  - 표현만 어색하거나 안전·사실 문제가 없는 문장은 유지를 권했고, 오너도 유지했습니다. 바꿀 이유가 약하면 "유지"를 권하세요.
- 사용자 결정 목록은 `fix-or-esu-grounding-A.md`에 **"## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)"** 절로 씁니다. 묶음 12의 `fix-or-positioning-A.md` §9가 본보기입니다(열어서 모양을 보세요). 항목마다 `K번호 · 상황 번호.문장 번호 · 현재 en · 문제 · 대안 en · 대안 chunks(V5·V8·V9를 함수로 확인) · words · ko · 권고(바꾸기/유지, 강약) · 연쇄 영향(example·exKo·뉘앙스·order 줄·seed brief·goals·tagline)`을 적습니다. 유지를 권하는 것도 검토했다면 한 줄로 남기고, keyPhrase chunks가 구 경계를 끊은 것은 대안 chunks와 함께 §9-3에 보고만 합니다. **유지를 권하는 항목에 「유지할 때 고칠 것」(why·slider·order 등)이 있으면 따로 적으세요**(묶음 9에서 교체 단계로 옮겨지지 않은 일이 있었습니다).
- seed 결정 목록은 §9 안에 **"### 9-1. keyPhrase 화자·tagline·persona 점검 — seed 결정"** 절로 씁니다. 묶음 12의 `fix-or-positioning-A.md` §9-1이 본보기입니다. 21상황 표(persona · tagline의 목소리 · brief·goals가 말하는 학습자 · 첫 keyPhrase · order 첫 줄 · 판정 (가)/(나)/(다)/✓)를 먼저 두고, 고칠 상황마다 `상황 · 현재 값 · 문제 · 제안 값(persona.sub·personality·speakingStyle·tagline·brief·goals 가운데 바꿀 것만, 영어 tagline은 실제 쓸 문장) · 권고 강약 · 부딪히는 오답`을 적습니다. 판정 기준은 DECISIONS 2026-12-03(keyPhrase는 두고 seed를 고친다)·2026-12-04(persona만 바꾸는 상황도 tagline을 새 상대의 말로)입니다. 바꿀 이유가 약한 곳은 ✓로 두세요. 제안 tagline은 학습자 문장과 order 줄에 대어 학습자의 판단·지시·보고를 먼저 말하지 않는지 스크립트로 확인하세요.

## 결과
- `fix-or-esu-grounding-A.md`로 저장하세요. 묶음 12의 `fix-or-positioning-A.md`와 같은 절 구성(§0 원문 대조 표, 점수, 심각한 문제, 고칠 것 단어·뉘앙스·문장, 저작자 메모 판정, 표, 기계적 전수 확인, §9 사용자 결정(§9-1 seed 결정, §9-3 chunks 포함), B에게 넘길 것, 종합)을 따릅니다. 끊겨도 남도록 절마다 이어 쓰며 저장하세요.
- 돌려줄 말: 고칠 것 개수와 그중 안전·사실 개수, 심각한 문제, keyPhrase 결정 목록(바꾸기/유지 권고 포함), seed 결정 목록(상황별 (가)/(나)/(다)와 제안 tagline), chunks 목록 개수를 한국어로 구조화해서.
