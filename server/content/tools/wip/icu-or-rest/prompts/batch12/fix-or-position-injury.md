당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 수정 담당입니다. 지시서 `ROOT/pipeline/FIX.md`(맨 위 공통 절, "v46 보강 수정" 절, 맨 아래 "한 번에 저작 수정" 절)를 읽으세요. 기준은 `ROOT/lesson_author_brief.md`의 v45 두 절, v46 절, 결정 11 절, 수정 모드 절입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch12-bf1f2b/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-position-injury
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `or-position-injury`를 넣고, 다른 주제의 파일은 건드리지 마세요. 이름이 비슷한 `or-positioning` 파일은 다른 주제입니다. 주제 이름이 없는 공용 파일도 고치지 마세요. 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 고칠 파일과 목록
- 고칠 파일: `or-position-injury.yaml`과 `changes-or-position-injury.yaml`. **고치기 전에 두 파일을 `or-position-injury.pre-fix.yaml`, `changes-or-position-injury.pre-fix.yaml`로 복사해 두고**, 스크립트 `fix_or-position-injury.py`가 pre-fix 파일을 읽어 결과를 쓰게 하세요(다시 돌려도 같은 결과가 나오게). 새 값은 데이터 파일 `fix_or-position-injury_data_N.yaml`에 나눠 씁니다.
- 검토 목록: `fix-or-position-injury-A.md`(고칠 것 27항목: 단어 W1~W15, 뉘앙스 N1~N3, context C1, 문장 S1~S3, keyPhrase ko KO1~KO3, order O1~O2, §10 B에게 넘길 것), `fix-or-position-injury-B.md`(150건: 안전 13·정답 둘 34·기타 103). 번호 체계가 목록마다 다르니 상황 제목과 문장 en으로 위치를 맞추세요.
- 검토 B는 새 값을 모두 넣은 사본 `_reviewB_or-position-injury_after.yaml`(검사 통과)을 남겼습니다. B 목록의 값은 이 사본에서 가져와도 됩니다. 다만 사본의 v46 값은 **옛 문장·옛 ko 기준**입니다. A 목록이 문장 en·ko를 바꾼 문장은 새 문장·새 ko에 맞춰 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)를 다시 쓰세요.
  - en이 바뀌는 비keyPhrase 문장: 0.3(S1, **권함 안** — 팔 받침대 장면 `I'll keep both palms turned up on the arm boards.`)·7.4(S2). 새 en·chunks·words·ko는 A 목록 §5-1 표의 값을 그대로 씁니다(V5·V8·V9 확인을 마친 값). S1의 다른 안(몸에 붙이는 장면)은 쓰지 마세요.
  - ko만 바뀌는 keyPhrase 문장: 13.0(KO1)·14.0(KO2). 정답 ko를 고친 문장은 오답 둘도 새 ko의 틀에 맞춰 다시 씁니다.
  - chunks만 바뀌는 비keyPhrase 문장: S3의 11문장(6.3·9.3·12.4·13.4·17.4·19.4, 약 3.4·16.4·18.4·20.4·11.4). decoy와 blank가 새 조각과 어긋나지 않는지 보고, 어긋나면 B 사본의 정답 칸 자리를 지키며 맞추세요.
- order: 검토 B가 order 8장을 고쳤습니다. **B 사본의 order를 바탕으로** A 목록의 O1(order 3 줄 1 — 학습자가 눈 보호를 직접 했다는 말을 확인한 상태 보고로)과 O2(order 17·18·20 줄 3 ko의 번역투)를 고치세요.
- 빈칸 선택지 순서는 B 사본의 순서를 그대로 씁니다. 빈칸 정답 칸 분포(26·26·26·27)와 swap·context·slider 정답 칸 분포(7·7·7)가 다시 몰리지 않게 하세요.

## 오너 결정 전 — 이번 단계에서 할 것과 넘길 것
- 오너 결정(keyPhrase en 4문장 K1 0.0·K2 15.1·K3 18.2·K4 19.1, seed, keyPhrase chunks)은 아직 오지 않았습니다. **keyPhrase 문장의 en·chunks는 절대 바꾸지 마세요.** 결정이 오면 다음 단계(keyPhrase·seed 교체, 다른 담당)가 그 연쇄와 함께 합니다. keyPhrase의 ko만 고치는 KO1·KO2는 지금 합니다.
- **다음 단계로 넘기는 것(지금 건드리지 마세요):** W7(w-improve 삭제 — K2의 연쇄), W15(w-forearm·w-supinate 예문 — K1의 연쇄), N2(K2를 유지할 때만), N3(K3을 유지할 때만), KO3(K4를 유지할 때만), keyPhrase chunks 다시 자르기(A §9-3), 0.0·15.1·18.2·19.1의 v46 필드 다시 쓰기(이 네 문장은 B 사본 값 그대로 둡니다. B가 짚은 대로 K2를 받으면 15.1 오답1이 새 정답과 같아지므로 그때 함께 바꿉니다). 돌려줄 말에 「넘긴 것」으로 적으세요.
- **지금 하는 것:** W5(w-eight word-remove — K4를 받든 안 받든 하라고 A가 정함. 19.1의 `words`에서 `w-eight`를 빼는 것도 지금 하고, en·chunks는 건드리지 않음)와 W6(w-tuck word-remove — S1 권함 안을 쓰므로).
- 다음 단계에서 정본 seed도 바뀝니다(권고안 기준). 0~14의 상대는 **신규 순회간호사**, 17~20은 **신규 회복실간호사**가 되어 학습자에게 묻거나 확인을 구하는 쪽이 됩니다. 상황 0은 팔 받침대 장면이 됩니다. 15·16은 환자 그대로입니다. **새로 쓰는 오답·order 줄이 상대를 그 사람 앞에서 3인칭으로 부르지 않게 하고, 상대가 경험 많은 동료라고 전제하는 말(「선배가 말씀하신 대로」 같은)도 넣지 마세요.**

## 할 일
- 우선순위: 불쾌한 오답(A W1 `chick`) → 안전(B 13건) → 사실 오류(A S1) → 범위(A O1·S2) → 정답 둘(B 34건, A W2·W3, §7 표) → 나머지 전부(A W4·W8~W14, N1, C1, S3, KO1·KO2, O2, §7-4 품사 대안 표 72단어). 틀렸다고 판단한 항목만 이유를 적고 건너뛰세요.
- A와 B가 같은 자리에 다른 값을 냈으면 안전한 쪽을 고르고, 그다음 v46 필드(문장 낱장·order)는 B, 단어·뉘앙스는 A를 따릅니다.
- 문장 ko·en을 바꾸면 그 문장의 v46 필드와 그 문장을 example로 쓰는 단어의 example·exKo(A §3 끝의 목록, w-palm·w-temperature)를 맞추고, `changes-or-position-injury.yaml`에 적으세요. 결정 11로 단어를 지우면 상황마다 서로 다른 단어 8개(V3)와 뉘앙스 word가 문장에 있는지(V15)를 확인하세요.
- decoy 기준은 브리프 그대로입니다("청크 자리에 넣어 읽은 문장이 ko에 맞는 다른 문장이 되는가"). 검토 B가 md의 「판정 기준」에 적은 선을 따르세요. 기준을 넓혀 검토 B가 통과시킨 decoy를 장면과 동떨어진 말로 바꾸지 마세요.
- 확인·위기 문장의 오답은 2026-11-24 결정 "안전 우선, 하나는 같은 모양 목표"를 따릅니다. 검토 B가 오답 둘 다 사실문으로 남긴 10문장(2.1·12.0·17.2·17.4·18.1·18.2·18.4·20.1·20.2·20.4)은 그대로 둡니다. 새로 쓰는 오답도 정답과 같은 어미(해요체)·비슷한 길이로 쓰고, 오답에만 나오는 어미나 표지(`~답니다`·`~랍니다`·합쇼체)를 만들지 마세요. 검토 B는 관형절 앞 단계 꼴을 28칸에서 4칸으로 줄였지만, 「~려고」 「~기 전에」 같은 단계 표지가 오답에만 41칸 있다고 짚었습니다. **새 오답에서 단계 표지를 더 늘리지 마세요.** 확인 대상(신경 부위·압력점·눈·귀·코·맥박·피부 온도)·호출 대상·시점을 바꾸는 오답, 방향을 뒤집는 오답(외전 90도 미만 ↔ 넘게, 발꿈치 띄우기 ↔ 받치기), 재평가·눈 확인을 빼거나 미루는 오답, 환자(15·16)에게 하는 잘못된 안심·원인 단정, 16~18의 보고·호출을 늦추는 오답, 기록(19·20)에서 객관적 소견을 추측으로 바꾸거나 사건 보고를 빼는 오답은 쓰지 마세요.
- 끝나면 `ko | 오답1 | 오답2`와 오답 전용 낱말 빈도(어간 기준, 상한 5)를 다시 확인하고, `python3 ROOT/verify_one_theme.py or ROOT/wip/icu-or-rest/or/or-position-injury.yaml`로 위반 0건 `==> 통과`까지 고치세요. W18~W21 경고도 0이 목표입니다. 이어서 `cd ROOT/wip/icu-or-rest && python3 kpcheck.py or-position-injury`가 63/63인지 확인하세요.
- 고치기 전과 후를 필드 단위로 비교해 바뀐 것 전부를 `_fixcheck_or-position-injury.txt`에 출력하고, 목록의 항목과 하나씩 대조하세요.

## 돌려줄 말 (한국어, 구조화)
- 반영한 항목 수(A·B 각각), 건너뛴 항목과 이유, 다음 단계로 넘긴 항목, changes 건수, 검사 결과 한 줄, kpcheck 결과
- 오답 둘 다 사실문인 문장 수, 정답 칸 분포(빈칸·swap·context·slider)
- **A 목록 때문에 문장 en·ko가 바뀌어 v46 필드를 새로 쓴 문장 목록**과 그 문장의 `ko | 오답1 | 오답2 | decoy | blank`(검토 B를 거치지 않은 값이라 부르는 쪽이 다시 판정합니다)
- B 사본과 다르게 넣은 값(order 줄 포함)과 그 이유
