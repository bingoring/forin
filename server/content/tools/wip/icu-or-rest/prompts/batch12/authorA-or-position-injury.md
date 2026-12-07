당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱)의 학습 콘텐츠 저작자입니다. 지시서 `ROOT/pipeline/TASK.md` 맨 아래 "한 번에 저작" 절의 **A — 단어·뉘앙스**를 맡습니다. 그 절이 가리키는 "보강 저작" 절 항목과 `ROOT/lesson_author_brief.md`의 해당 절을 먼저 읽으세요.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-position-injury
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 파일 이름에 반드시 주제 이름(or-position-injury)과 A를 넣고, 다른 주제나 다른 반쪽의 파일은 건드리지 마세요. 이름이 비슷한 `or-positioning` 파일도 다른 주제입니다. 폴더에 있는 다른 주제의 build 스크립트를 베끼지 말고 이 주제의 스크립트를 처음부터 쓰세요.
- 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 입력과 출력
- 입력: `base-or-position-injury.yaml`, `in-or-position-injury.json`.
- 출력: `or-position-injury.A.yaml`(필요하면 `changes-or-position-injury.yaml`, `notes-or-position-injury-A.md`도).

## 이 주제의 장면
학습자는 수술실·회복실 간호사입니다. 상황마다 문장이 5개입니다(`in-…json`에는 persona가 없습니다).
- 동료 순회간호사(OR 2): 0~14 예방 — 0 척골신경(팔꿈치), 1 쇄석위 비골신경, 2 드레이프 전 압력점 전체 점검, 3 각막 보호(눈 윤활·테이프), 4 귀·코 압박, 5 안전대 아래 패딩, 6 상완신경총 견인(팔 외전 각도), 7 장시간 수술의 압박 부위 재평가, 8 복와위 안면 부종과 눈 압박, 9 천골·발꿈치 욕창 위험, 10 팔 받침대 각도 낮추기, 11 마른 체형 환자의 뼈 돌출부, 12 당뇨·순환 저하 환자의 말초, 13 안전대 아래 말초 맥박·피부 온도, 14 집도의 동의를 받은 미세 재배치
- 환자(회복실 PACU BAY 2): 15 54세 남성 — 깨어난 뒤부터 손이 저리고 힘이 없다, 16 63세 여성 — 깨어난 뒤 한쪽 시야가 흐리고 어둡다(수술 후 시력 손상 의심)
- 동료 회복실 간호사(PACU BAY 2): 17 구획증후군 조기 징후, 18 진한 찻빛 소변과 압박성 횡문근융해 의심, 19 여덟 시간 수술 뒤 인계 전 전신 피부·신경 재평가, 20 체위 관련 손상의 기록과 사건 보고

## 지킬 것
- 뉘앙스 why·notes는 미국 병원 관행(AORN 수술 체위·압박 손상 지침, ASA 말초신경병증 예방 실무 권고, ASA 수술 후 시력 손상 실무 권고, NPIAP 압박 손상 자료, 기관 정책)에 맞는 사실만 씁니다. **수치(각도, 재평가 간격, 시간, 검사 기준값 등)를 새로 쓰지 마세요.** 문장에 이미 있는 수치(ninety degrees, two fingers, two-hour mark, eight hours, 「in an hour」)도 why에서 근거로 풀어 쓰거나 다른 수치를 덧붙이지 마세요(검토가 원문으로 판정합니다). 기관 정책·담당 의사 판단을 따른다고 씁니다. 오답 조각(decoyChips)에 비속어나 성적인 말이 들어가면 V21 오류입니다.
- 이 주제의 핵심은 「신경·압박 손상이 생기기 쉬운 부위를 알고 미리 막고, 수술 뒤 이상 소견은 객관적으로 사정해 바로 보고하고 기록한다」입니다. 신경 손상·시력 손상·구획증후군·횡문근융해의 **진단과 검사·처치 결정은 의사의 몫**이고, 수술 중 체위를 바꾸는 것은 **집도의·마취과와 함께 정하는 일**입니다. 간호사는 사정하고, 위험을 말하고, 바로 보고하고, 기록합니다. swap·slider·context의 정답과 why가 간호사가 진단하거나 검사·처치를 혼자 정하는 것을 옳다고 가르치면 안 됩니다.
- 환자 상황(15·16)에서는 단정적인 안심과 결과 보장(「곧 다 나을 거예요」), 손상 원인이나 진단을 간호사가 단정하는 말, 지킬 수 없는 약속을 정답으로 가르치지 마세요. 시력 변화(16)는 응급으로 다루는 것이 맞습니다.
- **context는 처음부터 핸드오프 모양으로 씁니다**(TASK.md "v46 보강" 9번). 어색한 장면은 같은 말을 **듣는 사람에게 맞지 않게** 쓴 곳으로 만드세요(예: 환자에게 풀이 없이 쓴 전문어 「ulnar neuropathy」「rhabdomyolysis」, 위기 순간에 동료에게 지나치게 풀어 쓴 말). 무례하거나 협박하는 말은 「같은 뜻·안 맞는 자리」가 아닙니다.
- slider는 정답 칸을 섞고(가운데만 쓰면 ✕) 보기 길이를 비슷하게 맞춥니다(W20). slider는 약 → 강 축이 하나로 이어지게 씁니다(앞 묶음 검토에서 축이 깨진 slider가 많이 나왔습니다).
- **정답 위치를 주제 안에서 고르게 나눕니다.** 앱은 보기를 적힌 순서대로 보여 주므로 위치가 몰리면 요령으로 맞힐 수 있습니다. swap의 정답 칸(options 0~2)과 context의 어색한 장면 칸(scenes 0~2)을 주제 전체에서 대략 7·7·7로 나누고, slider `answerAt`도 한쪽으로 몰지 마세요. 다 쓴 뒤 스크립트로 세어 확인합니다.
- 문장 en·ko가 틀렸거나 간호사가 지킬 수 없는 약속이면 고치지 말고 notes에 적으세요. keyPhrase 문장의 en·chunks는 절대 바꾸지 않습니다.
- **keyPhrase를 말하는 사람이 학습자(간호사)와 맞는지, 사실이 맞는지 보고 의심되면 notes에 적으세요.** 그런 문장을 뉘앙스의 why·notes에서 옳다고 설명하지 마세요. 저작 전에 본 의심 후보는 다음과 같습니다(판정은 검토가 합니다).
  - 0 「Keep the forearms supinated to protect the ulnar nerve.」와 tagline 「Let's tuck the arms with the forearms supinated…」, 0.3(keyPhrase 아님) 「I'll tuck both arms with the palms turned up.」 — 팔을 몸 옆에 붙일 때와 팔 받침대에 둘 때 전완 자세 규칙이 같은지
  - 3 「The eyes are lubricated and taped shut.」 — 눈 보호를 누가 하는지(상대 순회간호사의 tagline도 같은 말)
  - 7 「We're past the two-hour mark — let's reassess pressure points.」와 7.4(keyPhrase 아님) 「…reassess again in an hour.」 — 재평가 간격 수치
  - 15 「Some positioning-related numbness can happen and often improves.」 — 환자에게 하는 호전 예측(단정 위로인지)
  - 18 「Let's send a CK and notify the team.」 — 오더 없이 간호사가 검사를 보내는 꼴
  - 19 「After eight hours we check every pressure point.」 — 여덟 시간이 지나야 확인한다는 뜻으로 읽힘
  - 2 「Everything's padded and nothing's compressed.」 — 확인 뒤 보고인지, 확인 없는 안심인지
- 이 주제는 상대(0~14 순회간호사, 17~20 회복실 간호사)가 학습자와 같은 직군이라, tagline이 학습자의 keyPhrase를 먼저 말하는 곳이 많습니다. seed는 검토가 다루므로 고치지 말고, 뉘앙스에서 상대를 학습자로 착각한 장면을 쓰지 마세요.
- 지난 OR 묶음의 검토 A에서 되풀이해 나온 것을 뉘앙스(swap·slider·context의 정답과 why)에서 피하세요.
  - 간호사가 의사의 몫(진단, 검사·처치 결정, 수술 중 체위 변경 결정)을 스스로 하는 말을 정답으로 가르치기
  - 지킬 수 없는 약속, 결과 보장, 시간 약속
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르기
  - 호출이나 보고 대상을 바꾸기

끝나면 지시서의 "돌려줄 말"을 한국어로 짧게 돌려주세요. 정답 위치 분포(swap·context·slider)와 notes에 적은 keyPhrase 의심 목록도 한 줄씩 덧붙이세요.
