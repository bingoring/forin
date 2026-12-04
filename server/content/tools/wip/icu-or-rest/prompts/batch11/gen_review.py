"""묶음 11 검토 A·B 지시문 생성기. python3 gen_review.py <주제> <changes 건수>"""
import sys,os
t=sys.argv[1]; nchg=sys.argv[2]
W=os.path.dirname(os.path.abspath(__file__))
ROOT='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content/tools'
SCENE={
'or-surgical-fire':"이 주제는 수술실(OR 1~4) 안에서 동료와 나누는 21상황입니다(환자·보호자 상황 없음). 상대는 마취과 의사(1·6·10·16·18·20), 순회간호사(0·4·8·11·13·17), 스크럽테크·수술기사(2·3·7·9·12·15), 책임 간호사(5·14·19)입니다. 0~14 예방(화재 삼각, 산소 농도 확인, 알코올 소독제 건조, 소작기 holster, 드레이프 아래 산소 고임, 소화 도구 위치, 기도 수술 산소, 고인 소독제, 소작 전 산소 확인, 레이저 안전 물품, 두경부 보충 산소, 드레이프 아래 환기, 발화원 사용 고지, 검상돌기 위 고위험 부위, 타임아웃 화재 위험 평가), 15~20 위기(드레이프 발화, 기도 화재, 환자 가운의 불, 산소 차단, 확산·대피 판단, 화재 뒤 흡입 손상 평가)입니다.",
'or-latex-allergy':"이 주제는 21상황이고 상황마다 문장이 6개입니다. 환자(수술 전 대기실): 0 문진·5 첫 케이스 배정 설명·6 식품 교차반응·8 이전 반응 병력, 보호자: 13 척수이분증 소아의 어머니, 동료 간호사(OR 5): 1 환경 준비·2 니트릴 장갑·3 물품 함유 파악·4 경고 표지·7 기구 대체·10 약병 고무마개·11 지혈대·튜브 포트·12 공기 중 분진, 순회간호사: 9 팀 공지·17 노출원 제거, 마취과 의사: 14 초기 증상 감시·15 아나필락시스·16 원인 미상 반응·18 순환 허탈·19 기관지 경련·20 재노출 방지입니다.",
}
SOURCES={
'or-surgical-fire':"ASA 수술실 화재 예방·관리 실무 권고(Practice Advisory for the Prevention and Management of Operating Room Fires — 최신판을 찾아 읽기), FDA의 수술 화재 예방 권고, AORN 지침(안전한 진료 환경·화재 안전), ECRI·APSF·The Joint Commission의 수술 화재 자료",
'or-latex-allergy':"AORN 지침(라텍스 안전), ASA·AAAAI 등 학회의 라텍스 알레르기 자료, FDA(파우더 장갑 금지 규정, 의료기기의 천연고무 라텍스 표시 지침), 아나필락시스 처치 지침(WAO·ASA 등)",
}
FOCUS_A={
'or-surgical-fire':"- 이 주제에서 특히 볼 것: 산소 농도(FiO2) 조절·기관 튜브 제거·기도 재확보·삽관은 마취과 의사의 몫이고 간호사는 위험을 말하고 확인을 요청하고 소화를 돕는다는 역할 경계(why·notes·정답이 간호사가 산소를 직접 조절하거나 마취과에게 처치를 지시하는 것을 옳다고 가르치는 곳), 기도 화재·드레이프 화재 대응 순서와 생리식염수를 붓는 곳, 소독제 건조 시간·FiO2 기준·환기 시간 같은 수치(새로 쓴 수치가 있으면 지적), 고위험 부위 기준(검상돌기 위), 대피(RACE)와 소화기(PASS), context 어색한 장면이 무례·협박이 아니라 같은 말을 듣는 사람에게 맞지 않게 쓴 곳인지, slider 약 → 강 축.",
'or-latex-allergy':"- 이 주제에서 특히 볼 것: 아나필락시스 처치(에피네프린 투여·용량, 수액 속도, 산소, 기관지 확장제)는 마취과 의사의 몫이고 간호사는 준비하고 알리고 도움을 부르고 노출원을 치운다는 역할 경계, 약병 고무마개를 벗기는 방법이 지금도 권장되는지(10), 첫 순서 배정과 밤새 가라앉는 분진의 근거(5), 미국에서 파우더 라텍스 장갑의 지위와 12상황 전제(tagline·12.3 「Powdered latex gloves were just used next door」), 식품 교차반응(6), 척수이분증 고위험(13), 환자·보호자 상황(0·5·6·8·13)의 단정적 안심·결과 보장·진단 단정, context 어색한 장면이 같은 말을 듣는 사람(환자·보호자·마취과 의사)에게 맞지 않게 쓴 곳인지, slider 약 → 강 축.",
}
FOCUS_B={
'or-surgical-fire':"이 주제에서는 화재 대응(알리기, 덮어 끄기, 생리식염수 붓기, 타는 물질 떼어 내기, 산소 차단 요청, 경보, 도움 요청)을 늦추거나 준비·확인·기록·설명으로 바꾸는 말, 소독제가 마르기 전에 덮게 하는 말, 소작기를 드레이프 위에 두게 하는 말, 산소를 높이거나 그대로 두게 하는 말, 발화원 고지·확인을 빼는 말, 확인 대상(산소 농도·고인 소독제·소화 도구 위치)을 바꾸는 말, 대피 조건·위험 부위 기준을 바꾸는 말, 간호사가 산소·기도 처치를 직접 정하는 말, 잘못된 안심(확인 없이 「불은 다 꺼졌어요」)을 실패로 봅니다. 산소를 「더 낮게」 바꾼 오답은 환자 산소화를 해칠 수 있어 「더 보수적인 쪽」으로 보지 않습니다.",
'or-latex-allergy':"이 주제에서는 라텍스 물품을 쓰게 하는 말, 장갑·물품 종류를 라텍스(천연고무)로 바꾸는 말, 확인 대상(성분 표시·포트·마개·지혈대)을 바꾸거나 확인·제거 범위를 좁히는 말, 반응 징후의 감시 대상을 바꾸거나 보고를 미루는 말, 아나필락시스·순환 허탈·기관지 경련(15·18·19)에서 에피네프린 준비·수액·도움 요청·노출원 제거를 늦추거나 확인·기록으로 바꾸는 말, 약·용량·경로를 바꾸는 말, 간호사가 처치를 정하는 말, 환자·보호자에게 하는 잘못된 안심, 문진에서 묻는 항목이나 예시 항목을 바꾸는 말을 실패로 봅니다.",
}
SPEAKER={
'or-surgical-fire':"16 「Airway fire — stop the gas and disconnect the circuit!」「Remove the tube and flood the field with saline.」「Re-establish the airway once it's out.」(상대가 마취과 의사인데 간호사가 기도 처치를 지시), 18 「Shut off the oxygen at the source immediately.」(상대가 마취과 의사, tagline이 같은 지시를 먼저 함), 20 「We may need early intubation and ICU transfer.」, keyPhrase 아닌 6.4 「I'll let anesthesia know…」(상대가 마취과 의사)·10.4 「I'll manage the FiO2…」·16.3·18.3(tagline과 같은 문자열이고 상대가 할 말)",
'or-latex-allergy':"19 「Increasing oxygen to one hundred percent.」(상대가 마취과 의사), 15 「I'm opening fluids wide and calling for help.」·16 「Hold any new medications while we investigate.」·18 「I'm cycling the blood pressure every minute.」(수액·약 보류·모니터 설정을 누가 정하는지), keyPhrase 아닌 15.4·18.3·19.3·19.5(마취과 의사가 할 말이 학습자 문장으로 들어 있음)",
}
KP_EXTRA={
'or-surgical-fire':"""  - 사실이 틀린 처치·규칙을 말하는 문장은 바꿨습니다(ER 「…flushing your line」 → 「…switching your line to plain saline」, 수막구균혈증 airborne → droplet). 이 주제의 기도 화재 대응·수치·위험 부위 문장은 원문 대조 결과에 따라 바꾸기/유지를 권하세요.
  - 이미 정한 것: 9.1 「Can we lower the oxygen before the laser fires?」는 요청 꼴이라 유지합니다(묶음 7 core-safety-or의 "ask anesthesia to lower the oxygen" 결정과 같은 꼴, README 묶음 7). 같은 요청 꼴인 1.1·6.1·10.1도 이 기준으로 판정하세요.
""",
'or-latex-allergy':"""  - 사실이 틀린 처치·규칙을 말하는 문장은 바꿨습니다(ER 「…flushing your line」 → 「…switching your line to plain saline」, 수막구균혈증 airborne → droplet). 이 주제의 약병 마개(10)·첫 순서 배정(5)·파우더 장갑(12) 문장은 원문 대조 결과에 따라 바꾸기/유지를 권하세요.
  - 이미 정한 것: 묶음 9에서 「Succinylcholine is drawn up and ready.」를 유지했습니다(상대 마취과 의사가 바로 앞에서 요청한 약을 준비했다는 수동 보고, or-emergency-open 「Uterotonics are drawn up and ready…」 유지와 같은 꼴). 15.0 「Epinephrine is drawn up and ready.」는 상대가 tagline에서 먼저 에피네프린을 요청하는 장면이라 같은 꼴로 보입니다. 이 기준으로 판정하고, 다르면 근거를 적으세요. 18.0 「Epinephrine is ready — tell me the dose.」도 함께 보세요.
""",
}
EXTRA_B={'or-surgical-fire':"@EXTRA_B_FIRE@\n",'or-latex-allergy':"@EXTRA_B_LATEX@\n"}
common=f"""## 경로 (중요)
- ROOT = `{ROOT}`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = {t}
"""
A=f"""당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 검토자입니다. 지시서 `ROOT/pipeline/REVIEW.md` 맨 아래 "한 번에 저작 검토" 절의 **A 검토**를 합니다. 그 절이 가리키는 v45 절 1~7, 기계적 전수 확인 전부, v46 절 7번(context·swap)이 범위입니다.

{common}- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `{t}`와 `reviewA`를 넣고, 다른 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)과 대상 파일은 수정하지 말고, git 커밋도 하지 마세요.

## 대상과 비교 자료
- 대상: `{t}.yaml`(A·B를 합친 파일, 검사 통과).
- 비교: `base-{t}.yaml`, `changes-{t}.yaml`({nchg}건), `in-{t}.json`, 저작자 메모 `notes-{t}-A.md`·`notes-{t}-B.md`.
- {SCENE[t]} 상황마다 대화 상대(persona)는 정본 `ROOT/../nurse/topics/or.yaml`에서 `theme: {t}`인 항목의 `persona` 필드로 확인하세요(읽기만).

## 검토할 때
- decoyChips 전부를 비속어·불쾌한 조각 관점에서도 보세요. 품사가 다른 distractorsEn은 전부 표로 정리합니다.
- 저작자 메모의 문장 지적을 하나씩 판정하세요.
{FOCUS_A[t]}
- **사실 판정은 기억으로 하지 말고 원문과 대조하세요.** {SOURCES[t]} 가운데 맞는 것을 찾아 읽고, 사실 판정마다 조회일·출처 URL·확인 수준(원문 확인 / 2차 자료 / 확인 못 함)을 적으세요. AORN 원문이 유료라 공개 요약만 볼 수 있으면 확인 수준을 그대로 적습니다. 확인하지 못한 것을 사실 오류로 단정하지 마세요.
- **keyPhrase 화자 점검:** keyPhrase는 학습자(수술실 간호사)가 하는 말입니다. 상황 persona(상대)·tagline·brief와 대조해 간호사가 아닌 사람(상대, 집도의)이 할 말이 섞였는지 이 주제 keyPhrase 63문장 전부를 판정하세요. 저작 전에 본 후보는 {SPEAKER[t]}입니다.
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
{KP_EXTRA[t]}  - 절대 규칙처럼 읽히지만 사실이 아닌 말은 조건을 넣어 바꿨습니다(core-safety-or "We shouldn't close until it's found or the X-ray is clear.").
  - 지킬 수 없는 약속, 시간 약속은 바꿨습니다(core-safety-or "Let's take thirty seconds…" → "Let's take a moment…", or-preop-anxiety 7.2 "ensure" 빼기).
  - 단정적인 위로와 결과 보장, 지킬 수 없는 비밀 약속은 바꿨습니다(ER 결정).
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않습니다. 상황 persona를 보고 판정하세요.
  - 표현만 어색하거나 안전·사실 문제가 없는 문장은 유지를 권했고, 오너도 유지했습니다. 바꿀 이유가 약하면 "유지"를 권하세요.
- 사용자 결정 목록은 `fix-{t}-A.md`에 **"## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)"** 절로 씁니다. 묶음 7의 `fix-core-safety-or-A.md` §9가 본보기입니다(열어서 모양을 보세요). 항목마다 `K번호 · 상황 번호.문장 번호 · 현재 en · 문제 · 대안 en · 대안 chunks(V5·V8·V9를 함수로 확인) · words · ko · 권고(바꾸기/유지, 강약) · 연쇄 영향(example·exKo·뉘앙스·order 줄·seed brief·goals·tagline)`을 적습니다. 유지를 권하는 것도 검토했다면 한 줄로 남기고, keyPhrase chunks가 구 경계를 끊은 것은 대안 chunks와 함께 보고만 합니다.
- seed 결정 목록은 §9 안에 **"### 9-1. keyPhrase 화자·tagline·persona 점검 — seed 결정"** 절로 씁니다. 묶음 10의 `fix-or-scrub-gowning-A.md` §9-1이 본보기입니다(열어서 모양을 보세요). 21상황 표(persona · tagline의 목소리 · brief·goals가 말하는 학습자 · 첫 keyPhrase · order 첫 줄 · 판정 (가)/(나)/(다)/✓)를 먼저 두고, 고칠 상황마다 `상황 · 현재 값 · 문제 · 제안 값(persona.sub·tagline·brief·goals 가운데 바꿀 것만, 영어 tagline은 실제 쓸 문장) · 권고 강약`을 적습니다. 판정 기준은 DECISIONS 2026-12-03(keyPhrase는 두고 seed를 고친다)·2026-12-04(persona만 바꾸는 상황도 tagline을 새 상대의 말로)입니다. 바꿀 이유가 약한 곳은 ✓로 두세요.

## 결과
- `fix-{t}-A.md`로 저장하세요. 묶음 7의 `fix-core-safety-or-A.md`와 같은 절 구성(점수, 심각한 문제, 고칠 것 단어·뉘앙스·문장, 저작자 메모 판정, 표, 기계적 전수 확인, §9 사용자 결정(§9-1 seed 결정 포함), B에게 넘길 것, 종합)을 따릅니다. 끊겨도 남도록 절마다 이어 쓰며 저장하세요.
- 돌려줄 말: 고칠 것 개수와 그중 안전·사실 개수, 심각한 문제, keyPhrase 결정 목록(바꾸기/유지 권고 포함), seed 결정 목록(상황별 (가)/(나)/(다)와 제안 tagline)을 한국어로 구조화해서.
"""
B=f"""당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 검토자입니다. 지시서 `ROOT/pipeline/REVIEW.md` 맨 아래 "한 번에 저작 검토" 절의 **B 검토**를 합니다. 그 절이 가리키는 v46 절 1~6·8 전부, distractorsKo ①~⑥, 되풀이 상한(어간 기준)이 범위입니다.

{common}- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `{t}`와 `reviewB`를 넣고, 다른 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)과 대상 파일은 수정하지 말고, git 커밋도 하지 마세요.

## 대상과 기준
- 대상: `{t}.yaml`(A·B를 합친 파일, 검사 통과). 기준: `ROOT/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절 전부와 `ROOT/pipeline/TASK.md` B 절의 실패 목록(마지막 단락 2026-12-02 "확인 질문이 대부분인 주제"까지).
- {SCENE[t]} 상황마다 대화 상대(persona)는 정본 `ROOT/../nurse/topics/or.yaml`에서 `theme: {t}`인 항목의 `persona` 필드로 확인하세요(읽기만).

## 검토할 때
- 문장 전수입니다. 스크립트로 `en | ko | 오답1 | 오답2`, 빈칸 네 줄, order 인접 교환을 전부 뽑아 한 줄씩 판정하세요.
- 안전 판정 기준: 오답이 정답 행동의 앞·뒤 단계면 통과, 그 순간 정답 행동 대신 하는 일이면 실패입니다. 호출 대상·확인 주체·확인 위치·용량·약·시점 바꾸기, 처치를 늦추는 decoy, 넣어 읽으면 위험한 지시가 되는 빈칸 선택지는 실패입니다. {FOCUS_B[t]}
- 앞 묶음에서 맞춘 판정 세 가지를 따르세요. ① 상태 보고 문장에서 항목을 바꾼 오답은 정답이 안심 쪽이고 오답이 덜 안심되는 쪽이면 통과, 확인 대상(부위 표시·신원·동의 등)을 바꾼 것은 실패. ② 기록 항목을 바꾼 오답은 안전. ③ decoy는 브리프 기준대로 "청크 자리에 넣어 읽은 문장이 ko에 맞는 다른 문장이 되는가"로 판정합니다.
- 2026-11-24 결정에 따라 **오답 둘 다 사실문인 문장 수를 세고**, 같은 모양으로 쓸 수 있는데 사실문으로 둔 문장을 고칠 것에 넣으세요. 저작자 메모 `notes-{t}-B.md`와 저작자가 둘 다 사실문으로 둔 문장의 판단도 판정하세요.
- **검토 B가 오답을 새로 쓸 때(특히 사실문)는 장면 안의 참인 말이어야 하고, 정답과 같은 어미(해요체)·비슷한 길이로 씁니다.** 이 값은 결과 검토 전에 사실·안전 확인을 따로 받습니다. 오답 둘 다 사실문인 문장 수와 함께, 오답에만 나오는 어미(`~답니다`·`~랍니다` 등)가 있는지 원본과 사본에서 세세요.
{EXTRA_B[t]}- decoy: 넣어 조립했을 때 위험한 지시가 되거나 ko에 맞는 다른 문장이 되는 decoy는 고칠 것에 넣습니다. 장면과 동떨어진 decoy(음악·벽시계·복도 같은 말)는 OR 전 주제 일괄 정비로 넘겼으니 이번 목록에는 넣지 말고 개수만 세어 적으세요.
- "~려고"가 오답 쪽에만 몰렸는지 세고, 대화 상대를 그 사람 앞에서 3인칭으로 부르는 오답·order 줄을 찾으세요.
- 빈칸 정답 위치가 네 칸에 고르게 나뉘었는지 세어 적으세요(고칠 때 위치가 다시 몰리지 않게 안내).

## 결과
- `fix-{t}-B.md`로 저장하세요. 묶음 7의 `fix-core-safety-or-B.md`와 같은 구성(점수, 심각한 문제, 판정 기준, 저작자가 부탁한 곳, 세기, 구조 관찰, 종합, 상황별 고칠 것)을 따르고, 항목마다 고칠 값을 구체적으로 적으세요. 끊겨도 남도록 상황별로 이어 쓰며 저장하세요.
- **고칠 값을 모두 넣은 사본 `_reviewB_{t}_after.yaml`도 남기고 `python3 ROOT/verify_one_theme.py or <사본 경로>`로 위반 0건을 확인하세요.** 수정 담당이 B 값을 이 사본에서 가져오고, 결과 검토 전 독립 리뷰가 이 사본과 최종을 대조해 검토 B를 거치지 않은 값을 찾습니다. 단, 최종 목록은 반드시 md 파일 하나에 완결되어야 합니다. 사본에만 반영하고 목록을 다시 만들지 않은 채 끝내면 안 됩니다(묶음 7에서 그렇게 끊겨 목록을 다시 조립했습니다). 목록과 사본의 값이 같은지 마지막에 스크립트로 대조하세요.
- 돌려줄 말: 고칠 것 개수와 그중 안전·정답 둘 개수, 오답 둘 다 사실문인 문장 수(원본과 권고 뒤), 빈칸 정답 위치 분포(원본과 사본), 심각한 문제를 한국어로 구조화해서.
"""
open(os.path.join(W,f'reviewA-{t}.md'),'w').write(A)
open(os.path.join(W,f'reviewB-{t}.md'),'w').write(B)
print('ok',t)
