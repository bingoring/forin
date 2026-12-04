당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 검토자입니다. 지시서 `ROOT/pipeline/REVIEW.md` 맨 아래 "한 번에 저작 검토" 절의 **A 검토**를 합니다. 그 절이 가리키는 v45 절 1~7, 기계적 전수 확인 전부, v46 절 7번(context·swap)이 범위입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-surgical-fire
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `or-surgical-fire`와 `reviewA`를 넣고, 다른 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)과 대상 파일은 수정하지 말고, git 커밋도 하지 마세요.

## 대상과 비교 자료
- 대상: `or-surgical-fire.yaml`(A·B를 합친 파일, 검사 통과).
- 비교: `base-or-surgical-fire.yaml`, `changes-or-surgical-fire.yaml`(50건), `in-or-surgical-fire.json`, 저작자 메모 `notes-or-surgical-fire-A.md`·`notes-or-surgical-fire-B.md`.
- 이 주제는 수술실(OR 1~4) 안에서 동료와 나누는 21상황입니다(환자·보호자 상황 없음). 상대는 마취과 의사(1·6·10·16·18·20), 순회간호사(0·4·8·11·13·17), 스크럽테크·수술기사(2·3·7·9·12·15), 책임 간호사(5·14·19)입니다. 0~14 예방(화재 삼각, 산소 농도 확인, 알코올 소독제 건조, 소작기 holster, 드레이프 아래 산소 고임, 소화 도구 위치, 기도 수술 산소, 고인 소독제, 소작 전 산소 확인, 레이저 안전 물품, 두경부 보충 산소, 드레이프 아래 환기, 발화원 사용 고지, 검상돌기 위 고위험 부위, 타임아웃 화재 위험 평가), 15~20 위기(드레이프 발화, 기도 화재, 환자 가운의 불, 산소 차단, 확산·대피 판단, 화재 뒤 흡입 손상 평가)입니다. 상황마다 대화 상대(persona)는 정본 `ROOT/../nurse/topics/or.yaml`에서 `theme: or-surgical-fire`인 항목의 `persona` 필드로 확인하세요(읽기만).

## 검토할 때
- decoyChips 전부를 비속어·불쾌한 조각 관점에서도 보세요. 품사가 다른 distractorsEn은 전부 표로 정리합니다.
- 저작자 메모의 문장 지적을 하나씩 판정하세요.
- 이 주제에서 특히 볼 것: 산소 농도(FiO2) 조절·기관 튜브 제거·기도 재확보·삽관은 마취과 의사의 몫이고 간호사는 위험을 말하고 확인을 요청하고 소화를 돕는다는 역할 경계(why·notes·정답이 간호사가 산소를 직접 조절하거나 마취과에게 처치를 지시하는 것을 옳다고 가르치는 곳), 기도 화재·드레이프 화재 대응 순서와 생리식염수를 붓는 곳, 소독제 건조 시간·FiO2 기준·환기 시간 같은 수치(새로 쓴 수치가 있으면 지적), 고위험 부위 기준(검상돌기 위), 대피(RACE)와 소화기(PASS), context 어색한 장면이 무례·협박이 아니라 같은 말을 듣는 사람에게 맞지 않게 쓴 곳인지, slider 약 → 강 축.
- **사실 판정은 기억으로 하지 말고 원문과 대조하세요.** ASA 수술실 화재 예방·관리 실무 권고(Practice Advisory for the Prevention and Management of Operating Room Fires — 최신판을 찾아 읽기), FDA의 수술 화재 예방 권고, AORN 지침(안전한 진료 환경·화재 안전), ECRI·APSF·The Joint Commission의 수술 화재 자료 가운데 맞는 것을 찾아 읽고, 사실 판정마다 조회일·출처 URL·확인 수준(원문 확인 / 2차 자료 / 확인 못 함)을 적으세요. AORN 원문이 유료라 공개 요약만 볼 수 있으면 확인 수준을 그대로 적습니다. 확인하지 못한 것을 사실 오류로 단정하지 마세요.
- **keyPhrase 화자 점검:** keyPhrase는 학습자(수술실 간호사)가 하는 말입니다. 상황 persona(상대)·tagline·brief와 대조해 간호사가 아닌 사람(상대, 집도의)이 할 말이 섞였는지 이 주제 keyPhrase 63문장 전부를 판정하세요. 저작 전에 본 후보는 16 「Airway fire — stop the gas and disconnect the circuit!」「Remove the tube and flood the field with saline.」「Re-establish the airway once it's out.」(상대가 마취과 의사인데 간호사가 기도 처치를 지시), 18 「Shut off the oxygen at the source immediately.」(상대가 마취과 의사, tagline이 같은 지시를 먼저 함), 20 「We may need early intubation and ICU transfer.」, keyPhrase 아닌 6.4 「I'll let anesthesia know…」(상대가 마취과 의사)·10.4 「I'll manage the FiO2…」·16.3·18.3(tagline과 같은 문자열이고 상대가 할 말)입니다.
- **tagline·persona 대조(DECISIONS 2026-12-03·2026-12-04, 이번 묶음부터 검토 A 범위):** tagline은 대화 화면에서 상대 캐릭터의 첫 대사로 나오고(생성 시나리오의 steps가 비어 있음), 서버 롤플레이 프롬프트에도 들어갑니다. 21상황마다 persona(sub·personality·mood·speakingStyle)·tagline·brief·goals를 학습자의 첫 keyPhrase(X.0)·order 첫 줄과 나란히 놓고 다음을 판정하세요. 묶음 10은 검토 A가 persona와 keyPhrase만 대조해서 이 결함을 놓쳤습니다.
  - (가) keyPhrase가 상대의 목소리다 → 학습자 역할을 뒤집는 seed 수정(persona.sub·tagline·brief·goals).
  - (나) tagline이 학습자 쪽의 말이다(학습자가 할 지시·보고·설명을 상대가 한다), 또는 persona가 학습자를 묘사한다 → tagline을 상대의 말로, 필요하면 persona 성격·기분도.
  - (다) tagline이 상대의 말이긴 하지만, 학습자가 이어서 묻거나 확인하거나 보고할 내용을 상대가 먼저 말한다 → tagline을 바꾼다(묶음 10의 sterile-field 0 「카트가 다 갖춰졌다」가 HIGH로 잡힌 꼴).
  - 고친 tagline은 새 상대가 학습자에게 할 수 있는 말이고, 학습자의 첫 keyPhrase와 order 첫 줄로 자연스럽게 이어져야 합니다. 상대가 학습자에게 처치를 지시하는 위기 장면이면, 학습자의 첫 keyPhrase가 그 지시에 대한 응답·복창·보고로 읽히는지 봅니다.
  - tagline과 같은 문자열인 문장(X.0이나 X.3)은 학습자의 말이면 그대로 둡니다. 그 문장이 상대가 할 말이면(학습자가 마취과 의사에게 「get me epinephrine」을 말하는 꼴) keyPhrase가 아닌 문장의 고칠 것에 넣고 en·ko·chunks와 v46 필드를 새로 쓰라고 적습니다.
- keyPhrase 문장(`in-…json`의 keyPhrases)의 en은 고칠 대상이 아닙니다. '사용자 결정 필요'로 따로 보고합니다. ko만 고치는 것은 결정 11 범위라 고칠 것에 넣어도 됩니다. keyPhrase가 아닌 문장의 사실 오류나 지킬 수 없는 약속은 고칠 en·ko·chunks를 구체적으로 적고, 그 문장의 v46 필드도 새로 쓰라고 적으세요.
- **keyPhrase 결정 목록은 지난 오너 결정과 같은 기준으로 판정하세요.** 오너가 앞선 묶음에서 '추천대로' 받아들인 기준입니다.
  - 간호사가 의사나 마취과의 몫(진단, 마취·수술 위험 설명, 예후나 나쁜 소식 고지, 처치 결정, 오더, 약 조절 결정)을 하는 말은 집도의·마취과에게 연결하거나 요청하거나 오더에 따르는 꼴로 바꿨습니다(core-family-or 15·16·20, core-language-or의 설명 주체, core-safety-or "ask anesthesia to lower the oxygen"·"ask for an X-ray", or-bleeding의 승압제는 마취과 몫, or-preop-anxiety "Your anesthesia team can explain how they keep you safe.").
  - 대량수혈 프로토콜은 간호사가 발동하지 않고 혈액은행에 전화하는 꼴로 바꿨습니다.
  - 사실이 틀린 처치·규칙을 말하는 문장은 바꿨습니다(ER 「…flushing your line」 → 「…switching your line to plain saline」, 수막구균혈증 airborne → droplet). 이 주제의 기도 화재 대응·수치·위험 부위 문장은 원문 대조 결과에 따라 바꾸기/유지를 권하세요.
  - 이미 정한 것: 9.1 「Can we lower the oxygen before the laser fires?」는 요청 꼴이라 유지합니다(묶음 7 core-safety-or의 "ask anesthesia to lower the oxygen" 결정과 같은 꼴, README 묶음 7). 같은 요청 꼴인 1.1·6.1·10.1도 이 기준으로 판정하세요.
  - 절대 규칙처럼 읽히지만 사실이 아닌 말은 조건을 넣어 바꿨습니다(core-safety-or "We shouldn't close until it's found or the X-ray is clear.").
  - 지킬 수 없는 약속, 시간 약속은 바꿨습니다(core-safety-or "Let's take thirty seconds…" → "Let's take a moment…", or-preop-anxiety 7.2 "ensure" 빼기).
  - 단정적인 위로와 결과 보장, 지킬 수 없는 비밀 약속은 바꿨습니다(ER 결정).
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않습니다. 상황 persona를 보고 판정하세요.
  - 표현만 어색하거나 안전·사실 문제가 없는 문장은 유지를 권했고, 오너도 유지했습니다. 바꿀 이유가 약하면 "유지"를 권하세요.
- 사용자 결정 목록은 `fix-or-surgical-fire-A.md`에 **"## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)"** 절로 씁니다. 묶음 7의 `fix-core-safety-or-A.md` §9가 본보기입니다(열어서 모양을 보세요). 항목마다 `K번호 · 상황 번호.문장 번호 · 현재 en · 문제 · 대안 en · 대안 chunks(V5·V8·V9를 함수로 확인) · words · ko · 권고(바꾸기/유지, 강약) · 연쇄 영향(example·exKo·뉘앙스·order 줄·seed brief·goals·tagline)`을 적습니다. 유지를 권하는 것도 검토했다면 한 줄로 남기고, keyPhrase chunks가 구 경계를 끊은 것은 대안 chunks와 함께 보고만 합니다.
- seed 결정 목록은 §9 안에 **"### 9-1. keyPhrase 화자·tagline·persona 점검 — seed 결정"** 절로 씁니다. 묶음 10의 `fix-or-scrub-gowning-A.md` §9-1이 본보기입니다(열어서 모양을 보세요). 21상황 표(persona · tagline의 목소리 · brief·goals가 말하는 학습자 · 첫 keyPhrase · order 첫 줄 · 판정 (가)/(나)/(다)/✓)를 먼저 두고, 고칠 상황마다 `상황 · 현재 값 · 문제 · 제안 값(persona.sub·tagline·brief·goals 가운데 바꿀 것만, 영어 tagline은 실제 쓸 문장) · 권고 강약`을 적습니다. 판정 기준은 DECISIONS 2026-12-03(keyPhrase는 두고 seed를 고친다)·2026-12-04(persona만 바꾸는 상황도 tagline을 새 상대의 말로)입니다. 바꿀 이유가 약한 곳은 ✓로 두세요.

## 결과
- `fix-or-surgical-fire-A.md`로 저장하세요. 묶음 7의 `fix-core-safety-or-A.md`와 같은 절 구성(점수, 심각한 문제, 고칠 것 단어·뉘앙스·문장, 저작자 메모 판정, 표, 기계적 전수 확인, §9 사용자 결정(§9-1 seed 결정 포함), B에게 넘길 것, 종합)을 따릅니다. 끊겨도 남도록 절마다 이어 쓰며 저장하세요.
- 돌려줄 말: 고칠 것 개수와 그중 안전·사실 개수, 심각한 문제, keyPhrase 결정 목록(바꾸기/유지 권고 포함), seed 결정 목록(상황별 (가)/(나)/(다)와 제안 tagline)을 한국어로 구조화해서.
