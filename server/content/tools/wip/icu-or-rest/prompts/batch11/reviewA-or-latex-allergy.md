당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 검토자입니다. 지시서 `ROOT/pipeline/REVIEW.md` 맨 아래 "한 번에 저작 검토" 절의 **A 검토**를 합니다. 그 절이 가리키는 v45 절 1~7, 기계적 전수 확인 전부, v46 절 7번(context·swap)이 범위입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-latex-allergy
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `or-latex-allergy`와 `reviewA`를 넣고, 다른 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)과 대상 파일은 수정하지 말고, git 커밋도 하지 마세요.

## 대상과 비교 자료
- 대상: `or-latex-allergy.yaml`(A·B를 합친 파일, 검사 통과).
- 비교: `base-or-latex-allergy.yaml`, `changes-or-latex-allergy.yaml`(59건), `in-or-latex-allergy.json`, 저작자 메모 `notes-or-latex-allergy-A.md`·`notes-or-latex-allergy-B.md`.
- 이 주제는 21상황이고 상황마다 문장이 6개입니다. 환자(수술 전 대기실): 0 문진·5 첫 케이스 배정 설명·6 식품 교차반응·8 이전 반응 병력, 보호자: 13 척수이분증 소아의 어머니, 동료 간호사(OR 5): 1 환경 준비·2 니트릴 장갑·3 물품 함유 파악·4 경고 표지·7 기구 대체·10 약병 고무마개·11 지혈대·튜브 포트·12 공기 중 분진, 순회간호사: 9 팀 공지·17 노출원 제거, 마취과 의사: 14 초기 증상 감시·15 아나필락시스·16 원인 미상 반응·18 순환 허탈·19 기관지 경련·20 재노출 방지입니다. 상황마다 대화 상대(persona)는 정본 `ROOT/../nurse/topics/or.yaml`에서 `theme: or-latex-allergy`인 항목의 `persona` 필드로 확인하세요(읽기만).

## 검토할 때
- decoyChips 전부를 비속어·불쾌한 조각 관점에서도 보세요. 품사가 다른 distractorsEn은 전부 표로 정리합니다.
- 저작자 메모의 문장 지적을 하나씩 판정하세요.
- 이 주제에서 특히 볼 것: 아나필락시스 처치(에피네프린 투여·용량, 수액 속도, 산소, 기관지 확장제)는 마취과 의사의 몫이고 간호사는 준비하고 알리고 도움을 부르고 노출원을 치운다는 역할 경계, 약병 고무마개를 벗기는 방법이 지금도 권장되는지(10), 첫 순서 배정과 밤새 가라앉는 분진의 근거(5), 미국에서 파우더 라텍스 장갑의 지위와 12상황 전제(tagline·12.3 「Powdered latex gloves were just used next door」), 식품 교차반응(6), 척수이분증 고위험(13), 환자·보호자 상황(0·5·6·8·13)의 단정적 안심·결과 보장·진단 단정, context 어색한 장면이 같은 말을 듣는 사람(환자·보호자·마취과 의사)에게 맞지 않게 쓴 곳인지, slider 약 → 강 축.
- **사실 판정은 기억으로 하지 말고 원문과 대조하세요.** AORN 지침(라텍스 안전), ASA·AAAAI 등 학회의 라텍스 알레르기 자료, FDA(파우더 장갑 금지 규정, 의료기기의 천연고무 라텍스 표시 지침), 아나필락시스 처치 지침(WAO·ASA 등) 가운데 맞는 것을 찾아 읽고, 사실 판정마다 조회일·출처 URL·확인 수준(원문 확인 / 2차 자료 / 확인 못 함)을 적으세요. AORN 원문이 유료라 공개 요약만 볼 수 있으면 확인 수준을 그대로 적습니다. 확인하지 못한 것을 사실 오류로 단정하지 마세요.
- **keyPhrase 화자 점검:** keyPhrase는 학습자(수술실 간호사)가 하는 말입니다. 상황 persona(상대)·tagline·brief와 대조해 간호사가 아닌 사람(상대, 집도의)이 할 말이 섞였는지 이 주제 keyPhrase 63문장 전부를 판정하세요. 저작 전에 본 후보는 19 「Increasing oxygen to one hundred percent.」(상대가 마취과 의사), 15 「I'm opening fluids wide and calling for help.」·16 「Hold any new medications while we investigate.」·18 「I'm cycling the blood pressure every minute.」(수액·약 보류·모니터 설정을 누가 정하는지), keyPhrase 아닌 15.4·18.3·19.3·19.5(마취과 의사가 할 말이 학습자 문장으로 들어 있음)입니다.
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
  - 사실이 틀린 처치·규칙을 말하는 문장은 바꿨습니다(ER 「…flushing your line」 → 「…switching your line to plain saline」, 수막구균혈증 airborne → droplet). 이 주제의 약병 마개(10)·첫 순서 배정(5)·파우더 장갑(12) 문장은 원문 대조 결과에 따라 바꾸기/유지를 권하세요.
  - 이미 정한 것: 묶음 9에서 「Succinylcholine is drawn up and ready.」를 유지했습니다(상대 마취과 의사가 바로 앞에서 요청한 약을 준비했다는 수동 보고, or-emergency-open 「Uterotonics are drawn up and ready…」 유지와 같은 꼴). 15.0 「Epinephrine is drawn up and ready.」는 상대가 tagline에서 먼저 에피네프린을 요청하는 장면이라 같은 꼴로 보입니다. 이 기준으로 판정하고, 다르면 근거를 적으세요. 18.0 「Epinephrine is ready — tell me the dose.」도 함께 보세요.
  - 절대 규칙처럼 읽히지만 사실이 아닌 말은 조건을 넣어 바꿨습니다(core-safety-or "We shouldn't close until it's found or the X-ray is clear.").
  - 지킬 수 없는 약속, 시간 약속은 바꿨습니다(core-safety-or "Let's take thirty seconds…" → "Let's take a moment…", or-preop-anxiety 7.2 "ensure" 빼기).
  - 단정적인 위로와 결과 보장, 지킬 수 없는 비밀 약속은 바꿨습니다(ER 결정).
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않습니다. 상황 persona를 보고 판정하세요.
  - 표현만 어색하거나 안전·사실 문제가 없는 문장은 유지를 권했고, 오너도 유지했습니다. 바꿀 이유가 약하면 "유지"를 권하세요.
- 사용자 결정 목록은 `fix-or-latex-allergy-A.md`에 **"## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)"** 절로 씁니다. 묶음 7의 `fix-core-safety-or-A.md` §9가 본보기입니다(열어서 모양을 보세요). 항목마다 `K번호 · 상황 번호.문장 번호 · 현재 en · 문제 · 대안 en · 대안 chunks(V5·V8·V9를 함수로 확인) · words · ko · 권고(바꾸기/유지, 강약) · 연쇄 영향(example·exKo·뉘앙스·order 줄·seed brief·goals·tagline)`을 적습니다. 유지를 권하는 것도 검토했다면 한 줄로 남기고, keyPhrase chunks가 구 경계를 끊은 것은 대안 chunks와 함께 보고만 합니다.
- seed 결정 목록은 §9 안에 **"### 9-1. keyPhrase 화자·tagline·persona 점검 — seed 결정"** 절로 씁니다. 묶음 10의 `fix-or-scrub-gowning-A.md` §9-1이 본보기입니다(열어서 모양을 보세요). 21상황 표(persona · tagline의 목소리 · brief·goals가 말하는 학습자 · 첫 keyPhrase · order 첫 줄 · 판정 (가)/(나)/(다)/✓)를 먼저 두고, 고칠 상황마다 `상황 · 현재 값 · 문제 · 제안 값(persona.sub·tagline·brief·goals 가운데 바꿀 것만, 영어 tagline은 실제 쓸 문장) · 권고 강약`을 적습니다. 판정 기준은 DECISIONS 2026-12-03(keyPhrase는 두고 seed를 고친다)·2026-12-04(persona만 바꾸는 상황도 tagline을 새 상대의 말로)입니다. 바꿀 이유가 약한 곳은 ✓로 두세요.

## 결과
- `fix-or-latex-allergy-A.md`로 저장하세요. 묶음 7의 `fix-core-safety-or-A.md`와 같은 절 구성(점수, 심각한 문제, 고칠 것 단어·뉘앙스·문장, 저작자 메모 판정, 표, 기계적 전수 확인, §9 사용자 결정(§9-1 seed 결정 포함), B에게 넘길 것, 종합)을 따릅니다. 끊겨도 남도록 절마다 이어 쓰며 저장하세요.
- 돌려줄 말: 고칠 것 개수와 그중 안전·사실 개수, 심각한 문제, keyPhrase 결정 목록(바꾸기/유지 권고 포함), seed 결정 목록(상황별 (가)/(나)/(다)와 제안 tagline)을 한국어로 구조화해서.
