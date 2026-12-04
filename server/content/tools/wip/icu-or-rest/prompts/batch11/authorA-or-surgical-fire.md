당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱)의 학습 콘텐츠 저작자입니다. 지시서 `ROOT/pipeline/TASK.md` 맨 아래 "한 번에 저작" 절의 **A — 단어·뉘앙스**를 맡습니다. 그 절이 가리키는 "보강 저작" 절 항목과 `ROOT/lesson_author_brief.md`의 해당 절을 먼저 읽으세요.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-surgical-fire
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 파일 이름에 반드시 주제 이름(or-surgical-fire)과 A를 넣고, 다른 주제나 다른 반쪽의 파일은 건드리지 마세요. 폴더에 있는 다른 주제의 build 스크립트를 베끼지 말고 이 주제의 스크립트를 처음부터 쓰세요.
- 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 입력과 출력
- 입력: `base-or-surgical-fire.yaml`, `in-or-surgical-fire.json`.
- 출력: `or-surgical-fire.A.yaml`(필요하면 `changes-or-surgical-fire.yaml`, `notes-or-surgical-fire-A.md`도).

## 이 주제의 장면
상황 21개가 모두 수술실(OR 1~4) 안에서 **동료와** 나누는 대화입니다. 환자·보호자와 말하는 상황은 없습니다. 학습자는 수술실 간호사입니다. 상황마다 상대(persona)는 다음과 같습니다(`in-…json`에는 persona가 없습니다).
- 마취과 의사: 1·6·10·16·18·20
- 순회간호사: 0·4·8·11·13·17
- 스크럽테크·수술기사: 2·3·7·9·12·15
- 책임 간호사: 5·14·19
- 0~14 예방: 화재 삼각(산화제·발화원·가연물), 수술 전 산소 농도 확인, 알코올 소독제 건조 대기, 소작기(Bovie)를 holster에 두기, 드레이프 아래 산소 고임 막기, 소화 도구(생리식염수·소화기) 위치 확인, 기도 수술의 산소 낮추기, 환자 아래 고인 소독제 제거, 소작 전 산소 조정 확인, 레이저 안전 물품, 두경부 수술의 보충 산소, 드레이프 아래 환기, 발화원 사용 고지, 검상돌기 위 고위험 부위, 타임아웃의 화재 위험 평가
- 15~20 위기: 드레이프 발화, 기도 화재, 환자 몸(가운)에 붙은 불, 산소 공급 차단, 화재 확산과 대피 판단, 화재 뒤 흡입 손상 평가

## 지킬 것
- 뉘앙스 why·notes는 미국 병원 관행(ASA 수술실 화재 실무 권고, AORN 지침, 시설의 화재 대응 계획)에 맞는 사실만 씁니다. **수치(소독제 건조 시간, FiO2 기준값, 환기 시간 등)를 새로 쓰지 마세요.** 제조사 사용 설명(IFU)·기관 정책·마취과 판단을 따른다고 씁니다. 오답 조각(decoyChips)에 비속어나 성적인 말이 들어가면 V21 오류입니다.
- 이 주제의 핵심은 「발화원·산화제·가연물을 팀이 함께 관리하고, 불이 나면 바로 알리고 끄고 산소를 끊는다」입니다. 산소 농도(FiO2) 조절, 기관 튜브 제거, 기도 재확보, 삽관은 **마취과 의사의 몫**입니다. 간호사는 위험을 말하고, 확인을 요청하고, 소화를 돕고, 도움을 부릅니다. swap·slider·context의 정답과 why가 간호사가 산소를 직접 조절하거나 마취과에게 처치를 지시하는 것을 옳다고 가르치면 안 됩니다. 산소를 「더 낮게」 하는 것도 환자 산소화를 해칠 수 있으므로 간호사가 정할 일로 쓰지 마세요.
- **context는 처음부터 핸드오프 모양으로 씁니다**(TASK.md "v46 보강" 9번). 이 주제는 상대가 모두 동료라서, 어색한 장면은 같은 말을 **듣는 사람에게 맞지 않게** 쓴 곳으로 만드세요(예: 보호자·환자에게 풀이 없이 쓴 전문어, 위기 순간에 동료에게 지나치게 풀어 쓴 말). 무례하거나 협박하는 말은 「같은 뜻·안 맞는 자리」가 아닙니다.
- slider는 정답 칸을 섞고(가운데만 쓰면 ✕) 보기 길이를 비슷하게 맞춥니다(W20). slider는 약 → 강 축이 하나로 이어지게 씁니다(앞 묶음 검토에서 축이 깨진 slider가 많이 나왔습니다).
- **정답 위치를 주제 안에서 고르게 나눕니다.** 앱은 보기를 적힌 순서대로 보여 주므로 위치가 몰리면 요령으로 맞힐 수 있습니다. swap의 정답 칸(options 0~2)과 context의 어색한 장면 칸(scenes 0~2)을 주제 전체에서 대략 7·7·7로 나누고, slider `answerAt`도 한쪽으로 몰지 마세요. 다 쓴 뒤 스크립트로 세어 확인합니다.
- 문장 en·ko가 틀렸거나 간호사가 지킬 수 없는 약속이면 고치지 말고 notes에 적으세요. keyPhrase 문장의 en·chunks는 절대 바꾸지 않습니다.
- **keyPhrase를 말하는 사람이 학습자(간호사)와 맞는지, 사실이 맞는지 보고 의심되면 notes에 적으세요.** 그런 문장을 뉘앙스의 why·notes에서 옳다고 설명하지 마세요. 저작 전에 본 의심 후보는 다음과 같습니다(판정은 검토가 합니다).
  - 16 「Airway fire — stop the gas and disconnect the circuit!」「Remove the tube and flood the field with saline.」「Re-establish the airway once it's out.」 — 상대가 마취과 의사인데 간호사가 기도 처치를 지시하는 꼴, ASA 권고의 순서와 식염수를 붓는 곳(기도)
  - 18 「Shut off the oxygen at the source immediately.」 — 상대가 마취과 의사이고, tagline이 같은 지시를 먼저 함
  - 20 「We may need early intubation and ICU transfer.」 — 삽관·이송 결정은 마취과·의사 몫
  - 11 「A minute of airflow lowers the concentration.」 — 수치
  - 13 「Surgery above the chest is higher fire risk.」 — 위험 부위 기준(검상돌기 위)
  - 6.4 「I'll let anesthesia know before the surgeon starts.」(keyPhrase 아님) — 상대가 마취과 의사인데 마취과를 3인칭으로 부름
  - 10.4 「I'll manage the FiO2 carefully during this case.」(keyPhrase 아님) — 간호사가 산소를 관리하겠다는 말
  - 15.3·16.3·17.3·18.3·19.3·20.3(keyPhrase 아님) — tagline과 같은 문자열이고, 그 가운데 16.3·18.3처럼 상대(마취과 의사)가 할 말이 학습자 문장으로 들어 있음
  - 2 tagline 「the full three minutes」 — 건조 시간은 제품 IFU를 따름
  - 18.1 ko 「굶주려 꺼집니다」 — 번역투
- 지난 OR 묶음의 검토 A에서 되풀이해 나온 것을 뉘앙스(swap·slider·context의 정답과 why)에서 피하세요.
  - 간호사가 의사·마취과의 몫(산소 조절, 기도 처치, 삽관·이송 결정)을 스스로 하는 말을 정답으로 가르치기. 다만 화재를 알리고, 덮어 끄고, 도움을 부르고, 경보를 울리는 것은 수술팀 누구나 하는 일입니다.
  - 지킬 수 없는 약속, 결과 보장, 시간 약속
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르기(상대가 마취과 의사인 상황에서 「anesthesia」를 3인칭으로 부르는 것 포함)
  - 호출이나 보고 대상을 바꾸기

끝나면 지시서의 "돌려줄 말"을 한국어로 짧게 돌려주세요. 정답 위치 분포(swap·context·slider)와 notes에 적은 keyPhrase 의심 목록도 한 줄씩 덧붙이세요.
