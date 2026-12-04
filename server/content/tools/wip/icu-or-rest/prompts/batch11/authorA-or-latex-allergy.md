당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱)의 학습 콘텐츠 저작자입니다. 지시서 `ROOT/pipeline/TASK.md` 맨 아래 "한 번에 저작" 절의 **A — 단어·뉘앙스**를 맡습니다. 그 절이 가리키는 "보강 저작" 절 항목과 `ROOT/lesson_author_brief.md`의 해당 절을 먼저 읽으세요.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-latex-allergy
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 파일 이름에 반드시 주제 이름(or-latex-allergy)과 A를 넣고, 다른 주제나 다른 반쪽의 파일은 건드리지 마세요. 폴더에 있는 다른 주제의 build 스크립트를 베끼지 말고 이 주제의 스크립트를 처음부터 쓰세요.
- 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 입력과 출력
- 입력: `base-or-latex-allergy.yaml`, `in-or-latex-allergy.json`.
- 출력: `or-latex-allergy.A.yaml`(필요하면 `changes-or-latex-allergy.yaml`, `notes-or-latex-allergy-A.md`도).

## 이 주제의 장면
학습자는 수술실 간호사입니다. 상황마다 문장이 6개입니다.
- 환자(수술 전 대기실 Preop Bay 3): 0 라텍스 알레르기 문진, 5 아침 첫 케이스 배정 이유 설명, 6 바나나·아보카도 등 식품 교차반응, 8 이전 라텍스 반응 병력. 보호자: 13 척수이분증 소아의 어머니(고위험 선별).
- 동료 간호사(OR 5): 1 라텍스 프리 환경 준비, 2 라텍스 프리(니트릴) 장갑, 3 물품의 라텍스 함유 파악, 4 경고 표지, 7 라텍스 기구 대체, 10 약병 고무마개, 11 지혈대·튜브 포트, 12 공기 중 라텍스 분진. 순회간호사(OR 5): 9 팀 공지, 17 노출원 즉시 제거.
- 마취과 의사(OR 5): 14 노출 뒤 초기 증상 감시, 15 라텍스 아나필락시스, 16 원인 미상의 술중 반응, 18 순환 허탈과 에피네프린, 19 기관지 경련, 20 재노출 방지.

## 지킬 것
- 뉘앙스 why·notes는 미국 병원 관행(AORN 지침, ASA·AAAAI 등 학회 자료, FDA 라벨링)에 맞는 사실만 씁니다. **수치(에피네프린 용량, 환기 시간, 반응이 나타나는 시간 등)를 새로 쓰지 마세요.** 기관 정책·라텍스 안전 프로토콜·마취과 지시를 따른다고 씁니다. 오답 조각(decoyChips)에 비속어나 성적인 말이 들어가면 V21 오류입니다.
- 이 주제의 핵심은 「라텍스 알레르기를 문진으로 찾아 모두에게 알리고, 환경·물품을 라텍스 프리로 바꾸고, 반응이 오면 바로 알리고 노출원을 치우고 마취과의 처치를 돕는다」입니다. 아나필락시스 처치(에피네프린 투여 결정·용량, 수액 속도, 산소, 기관지 확장제)는 **마취과 의사의 몫**이고, 간호사는 준비하고, 알리고, 도움을 부르고, 노출원을 치웁니다. swap·slider·context의 정답과 why가 간호사가 처치를 결정하거나 마취과에게 처치를 지시하는 것을 옳다고 가르치면 안 됩니다.
- 환자·보호자 상황(0·5·6·8·13)에서는 단정적인 안심과 결과 보장(「이제 반응은 없을 거예요」), 진단을 간호사가 단정하는 말, 지킬 수 없는 약속을 정답으로 가르치지 마세요.
- **context는 처음부터 핸드오프 모양으로 씁니다**(TASK.md "v46 보강" 9번). 어색한 장면은 같은 말을 **듣는 사람에게 맞지 않게** 쓴 곳으로 만드세요(예: 환자·보호자에게 풀이 없이 쓴 전문어 「cross-reactivity」「IgE-mediated」, 위기 순간에 마취과 의사에게 지나치게 풀어 쓴 말). 무례하거나 협박하는 말은 「같은 뜻·안 맞는 자리」가 아닙니다.
- slider는 정답 칸을 섞고(가운데만 쓰면 ✕) 보기 길이를 비슷하게 맞춥니다(W20). slider는 약 → 강 축이 하나로 이어지게 씁니다(앞 묶음 검토에서 축이 깨진 slider가 많이 나왔습니다).
- **정답 위치를 주제 안에서 고르게 나눕니다.** 앱은 보기를 적힌 순서대로 보여 주므로 위치가 몰리면 요령으로 맞힐 수 있습니다. swap의 정답 칸(options 0~2)과 context의 어색한 장면 칸(scenes 0~2)을 주제 전체에서 대략 7·7·7로 나누고, slider `answerAt`도 한쪽으로 몰지 마세요. 다 쓴 뒤 스크립트로 세어 확인합니다.
- 문장 en·ko가 틀렸거나 간호사가 지킬 수 없는 약속이면 고치지 말고 notes에 적으세요. keyPhrase 문장의 en·chunks는 절대 바꾸지 않습니다.
- **keyPhrase를 말하는 사람이 학습자(간호사)와 맞는지, 사실이 맞는지 보고 의심되면 notes에 적으세요.** 그런 문장을 뉘앙스의 why·notes에서 옳다고 설명하지 마세요. 저작 전에 본 의심 후보는 다음과 같습니다(판정은 검토가 합니다).
  - 10 「That stopper contains latex — don't spike it.」「Let's use a latex-free vial or remove the stopper.」와 10.5(keyPhrase 아님) 「I'll remove the stopper before I spike the bag.」 — 마개를 벗기는 방법이 지금도 권장되는지, 약병과 수액백을 섞은 것은 아닌지
  - 5 「Being first lowers latex particles in the air.」「The room is cleanest at the start of the day.」와 5.3·5.4 — 첫 순서 배정과 밤새 가라앉는 분진의 근거
  - 12 「No powdered latex gloves anywhere near this case.」와 tagline·12.3 「Powdered latex gloves were just used next door」 — 미국에서 파우더 장갑의 지위(FDA 규제)와 장면 전제
  - 19 「Increasing oxygen to one hundred percent.」 — 상대가 마취과 의사이고 산소는 마취과가 조절함
  - 15 「I'm opening fluids wide and calling for help.」, 16 「Hold any new medications while we investigate.」, 18 「I'm cycling the blood pressure every minute.」 — 수액 속도·약 보류·모니터 설정을 누가 정하는지
  - 15.0 「Epinephrine is drawn up and ready.」 — 상대가 tagline에서 먼저 에피네프린을 요청하는 장면(앞 묶음의 「Succinylcholine is drawn up and ready.」 유지와 같은 꼴인지는 검토가 봄)
  - 0 「That definitely counts, and it's important we know.」 — 단정
  - 15.4·18.3·19.3·19.5(keyPhrase 아님) — 마취과 의사가 할 말(「get me epinephrine」「I can barely ventilate her」)이 학습자 문장으로 들어 있음
  - 16.0 ko 「그녀가」 — 번역투
- 지난 OR 묶음의 검토 A에서 되풀이해 나온 것을 뉘앙스(swap·slider·context의 정답과 why)에서 피하세요.
  - 간호사가 의사·마취과의 몫(진단, 처치 결정, 약·용량·수액 결정)을 스스로 하는 말을 정답으로 가르치기
  - 지킬 수 없는 약속, 결과 보장, 시간 약속
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르기(상대가 마취과 의사인 상황에서 「anesthesia」를, 환자 앞에서 환자를 「she」로 부르는 것 포함)
  - 호출이나 보고 대상을 바꾸기

끝나면 지시서의 "돌려줄 말"을 한국어로 짧게 돌려주세요. 정답 위치 분포(swap·context·slider)와 notes에 적은 keyPhrase 의심 목록도 한 줄씩 덧붙이세요.
