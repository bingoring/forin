당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 수정 담당입니다. 지시서 `ROOT/pipeline/FIX.md`(맨 위 공통 절, "v46 보강 수정" 절, 맨 아래 "한 번에 저작 수정" 절)를 읽으세요. 기준은 `ROOT/lesson_author_brief.md`의 v45 두 절, v46 절, 결정 11 절, 수정 모드 절입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch13-1e3ed5/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-hypothermia
- 같은 폴더에서 다른 에이전트들이 동시에 일할 수 있습니다. 새로 만드는 파일 이름에는 반드시 `or-hypothermia`를 넣고, 다른 주제의 파일은 건드리지 마세요. 주제 이름이 없는 공용 파일도 고치지 마세요. 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 고칠 파일과 목록
- 고칠 파일: `or-hypothermia.yaml`과 `changes-or-hypothermia.yaml`. **고치기 전에 두 파일을 `or-hypothermia.pre-fix.yaml`, `changes-or-hypothermia.pre-fix.yaml`로 복사해 두고**, 스크립트 `fix_or-hypothermia.py`가 pre-fix 파일을 읽어 결과를 쓰게 하세요(다시 돌려도 같은 결과가 나오게). 새 값은 데이터 파일 `fix_or-hypothermia_data_N.yaml`에 나눠 씁니다.
- **YAML에서 `on`·`off`·`yes`·`no`·`true`·`false`·`null`처럼 불리언이나 빈 값으로 읽히는 낱말은 반드시 따옴표로 감싸세요.** 옆 주제에서 따옴표 없는 `on`이 오답 조각의 문자열 `True`가 되었고 검사기 V11은 이것을 잡지 못합니다. 이 주제는 가온기를 켜고 끄는 말이 많습니다. 다 고친 뒤 스크립트로 모든 목록 필드(chips·decoyChips·distractorsEn·distractorsKo·decoy·blank 보기 등)에 불리언이나 문자열 `True`·`False`·`None`이 남지 않았는지 다시 찾으세요(`ok` 필드의 불리언은 정상입니다).
- 검토 목록: `fix-or-hypothermia-A.md`(고칠 것 50건: 단어 W1~W21, 뉘앙스 N1~N10, context C1~C3, swap ko SK1~SK5, 문장 S1~S5, keyPhrase ko KO1~KO6, §7 표, §10 B에게 넘길 것), `fix-or-hypothermia-B.md`(149건: 안전 48·정답 둘 28·기타 73. 칸별로 오답1 63·오답2 26·빈칸 31·decoy 15·order 14장). 번호 체계가 목록마다 다르니 상황 제목과 문장 en으로 위치를 맞추세요.
- 검토 B는 새 값을 모두 넣은 사본 `_reviewB_or-hypothermia_after.yaml`(검사 통과)을 남겼습니다. B 목록의 값은 이 사본에서 가져와도 됩니다. 다만 사본의 v46 값은 **옛 문장·옛 ko 기준**입니다. A 목록이 문장 en·ko를 바꾼 문장은 새 문장·새 ko에 맞춰 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)를 다시 쓰세요.
  - en이 바뀌는 비keyPhrase 문장: 5.3(S1)·9.2(S2)·17.4(S3). 새 en·chunks·words·ko는 A 목록 §5-1 표의 값을 그대로 씁니다.
  - ko만 바뀌는 문장: 3.5·9.5·20.3(S4), keyPhrase 0.0(KO1)·1.0(KO2)·6.2(KO3)·12.2(KO4 — 오너가 12.2 유지를 골라 적용)·13.2(KO5)·19.0(KO6). 정답 ko를 고친 문장은 오답 둘도 새 ko의 틀(말끝 포함)에 맞춰 다시 쓰고, 오답에 남은 `그녀`·`그가`도 뺍니다.
  - chunks만 바뀌는 비keyPhrase 문장: 0.5·6.3·11.3(S5). decoy와 blank가 새 조각과 어긋나지 않는지 보세요.
  - 새로 쓰는 why에는 「이 문장은 말투 연습으로만 익혀요」 같은 단서를 넣지 마세요.
- **`온풍기`는 단어 카드 ko(W9 반영 뒤)에 맞춰 통일합니다.** 1.0 tag와 오답, 1.4 오답, 13.2 tag와 오답, order 1·13 ko와 why(A §10).
- order: **B 사본의 order를 바탕으로** A 목록 §10의 order 지적 가운데 아래 「넘기는 것」이 아닌 것을 고치세요: ★ 15 줄 3(`Whatever you order, I'll run it through the warmer.`), 20 줄 2(`I'm letting anesthesia know right now.`)와 order 20 why, 20 줄 3, 16 줄 4(`I'll keep the crash cart close by…`), 17 줄 3(`Let's increase his oxygen…`), ko만 고치는 줄(1 줄 2·13 줄 3·6 줄 4·9 줄 2·3).
- 빈칸 선택지 순서는 B 사본의 순서를 그대로 씁니다. 빈칸 정답 칸 분포(28·28·28·28)와 swap·context 정답 칸 분포(7·7·7)가 다시 몰리지 않게 하세요. slider 정답 칸은 A가 N 항목에서 정한 값을 따릅니다.

## 상황 20 — 검토 A가 이깁니다
- 검토 A N5([사실])는 가온 중 체온이 높이 오를 때 **가온을 끄거나 가온 장비를 치우는 것이 바른 처치**라고 원문으로 판정했습니다(3M 사용 설명서 「discontinue therapy when the therapeutic goal is reached」, AAGBI QRH 「Remove … heating devices」). 그래서 slider 20이 「Turn the warming off right now.」를 오답으로 둔 것을 고칩니다.
- 검토 B 지시문은 「가온을 끄거나 미루기」를 실패로 보라고 했습니다(예방 장면 기준). **상황 20에서는 이 기준이 맞지 않습니다.** B 사본의 20.x 오답·빈칸 보기·order 줄에서 「가온을 끄자」 「담요를 치우자」가 오답으로 남았으면 정답이 둘이므로 고치세요. 20의 오답은 가온을 더 하거나 그대로 두는 말, 환자를 다 벗겨 급히 식히는 말, 마취과에 알리기를 빼거나 늦추는 말처럼 실제로 틀린 쪽으로 씁니다.
- 상황 20에는 마취과에 알리는 단계가 들어갑니다(order 20 줄 2, seed 20 brief·goals는 다음 단계). 오답이 알리기를 빼거나 늦추면 실패입니다.

## 오너 결정 — 이번 단계에서 할 것과 넘길 것
- 오너가 결정 4~6을 「권고대로」 정했습니다(2026-12-08). keyPhrase en 3문장(K1 5.2·K3 15.0·K4 19.2) 교체, keyPhrase chunks 15건 다시 자르기, seed 20상황 교체는 **다음 단계(Opus 교체, 다른 담당)**가 그 연쇄와 함께 합니다. **이번 단계에서는 keyPhrase 문장의 en·chunks를 절대 바꾸지 마세요.** 12.2는 유지로 정해졌으니 ko만 KO4로 고칩니다.
- **다음 단계로 넘기는 것(지금 건드리지 마세요):** 5.2·15.0·19.2의 v46 필드(B 사본 값 그대로), 그 문장을 example로 쓰는 단어의 example·exKo, K에 딸린 order 줄(5 줄 3·15 줄 2·19 줄 4), keyPhrase chunks(A §9-3). 돌려줄 말에 「넘긴 것」으로 적으세요. 단, C1(context 19)은 A가 「어느 쪽이든 고친다」고 했으니 **지금 고칩니다**.
- **유지하는 keyPhrase에 결정 없이 고칠 것(A §9-2 「유지할 때 고칠 것」):** 6.2·11.2 why에 「간격은 기관 정책을 따라요」, 14.0 why에 「섭씨」(약), 17.1 why에 「약은 처방을 요청해요」, 17.2 why에 「회복실 프로토콜·처방에 따라」, 20.0 why에 「다른 원인도 있을 수 있어 마취과와 함께 봐요」. why가 그 처치나 간격을 옳다고 단정하지 않게 쓰세요.
- **seed는 다음 단계에서 바뀝니다(검토 A §9-1 권고안, 선택 B).** sub는 그대로이고 tagline이 상대가 묻거나 상황을 알리는 말로 바뀝니다. 상대가 마취과 의사인 10·12·15·16·18·19에서 새로 쓰는 오답·order 줄이 「마취과에」 「anesthesia」를 3인칭으로 쓰지 않게 하세요(상대가 순회간호사인 20의 `I'm letting anesthesia know`는 맞습니다). 2·7의 새 tagline은 상대가 데우지 않은 수액·세척액을 꺼내는 장면이라, 같은 상황의 「데우지 않고 쓰자」 오답은 그대로 오답입니다.

## 할 일
- 우선순위: 불쾌한 오답·조각(A W1·W2: chick·gay·fart·dolt) → 안전(B 목록의 안전 항목) → 사실·범위(A N5·N2·S3) → 정답 둘(B 목록, A W3·W4·W7·W11·W12) → 같은 상황 안에서 어긋나는 카드(A N1·N2·C1, slider 2·13) → 나머지 전부. 틀렸다고 판단한 항목만 이유를 적고 건너뛰세요.
- A와 B가 같은 자리에 다른 값을 냈으면 안전한 쪽을 고르고, 그다음 v46 필드(문장 낱장·order)는 B, 단어·뉘앙스는 A를 따릅니다. 상황 20은 위 절대로 A를 따릅니다.
- 문장 ko·en을 바꾸면 그 문장의 v46 필드와 그 문장을 example로 쓰는 단어의 example·exKo를 맞추고, `changes-or-hypothermia.yaml`에 적으세요. 결정 11로 단어를 지우거나 태그를 바꾸면 상황마다 서로 다른 단어 8개(V3)와 뉘앙스 word가 문장에 있는지(V15)를 확인하세요. A가 부탁한 W 반복 검사(새 9.2·swap 3·5.3, A §10 끝)를 `check_theme_repetition`으로 확인하세요.
- decoy 기준은 브리프 그대로입니다("청크 자리에 넣어 읽은 문장이 ko에 맞는 다른 문장이 되는가"). 검토 B가 md의 「판정 기준」에 적은 선을 따르세요.
- 확인·위기 문장의 오답은 2026-11-24 결정 "안전 우선, 하나는 같은 모양 목표"를 따릅니다. 검토 B가 오답 둘 다 사실문으로 남긴 문장은 그대로 둡니다. 새로 쓰는 오답도 정답과 같은 어미·비슷한 길이로 쓰고, 오답에만 나오는 어미나 표지를 만들지 마세요. 검토 B가 세어 둔 모양 단서 표지(조건·때 절, 「다음 단계」 꼴, 「~해요」 계열)를 새 값에서 다시 오답 쪽으로 몰지 마세요. 「오답 둘 중 하나는 정답 길이 이하」도 새 값에서 지키세요. 검토 B 사본에는 오답 전용 어간 8개가 상한 5에 붙어 있으니(B 목록 「세기」), 새 값이 그 어간을 더 쓰지 않게 하세요.
- 확인 대상(중심 체온, 수액·세척액·혈액 온도, 덮이지 않은 피부)을 바꾸는 오답, 방향을 뒤집는 오답(내려감 ↔ 올라감, 유도 전 ↔ 유도 뒤), 예방 장면(0~14)에서 가온을 끄거나 미루는 오답, 감시 간격을 늘리는 오답, 노출을 늘리는 오답, 강제공기 가온기를 담요 없이 호스로 불거나 호스를 담요 밑에 넣는 오답, 위기(15~19)에서 알리기·도움 요청·재가온을 늦추는 오답, 간호사가 떨림 약·혈액제제·상급 재가온·코드 결정을 혼자 정하는 오답, 환자(5)에게 잘못된 안심이나 지킬 수 없는 약속을 주는 오답은 쓰지 마세요.
- 끝나면 `ko | 오답1 | 오답2`와 오답 전용 낱말 빈도(어간 기준, 상한 5)를 다시 확인하고, `python3 ROOT/verify_one_theme.py or ROOT/wip/icu-or-rest/or/or-hypothermia.yaml`로 위반 0건 `==> 통과`까지 고치세요. W18~W21 경고도 0이 목표입니다. 이어서 `cd ROOT/wip/icu-or-rest && python3 kpcheck.py or-hypothermia`가 63/63인지 확인하세요.
- 고치기 전과 후를 필드 단위로 비교해 바뀐 것 전부를 `_fixcheck_or-hypothermia.txt`에 출력하고, 목록의 항목과 하나씩 대조하세요.

## 돌려줄 말 (한국어, 구조화)
- 반영한 항목 수(A·B 각각), 건너뛴 항목과 이유, 다음 단계로 넘긴 항목, changes 건수, 검사 결과 한 줄, kpcheck 결과
- 오답 둘 다 사실문인 문장 수, 정답 칸 분포(빈칸·swap·context·slider), 모양 단서 표지의 정답·오답 빈도, 길이 규칙 위반 수, 불리언·`True` 다시 찾기 결과
- 상황 20에서 「가온 끄기·치우기」를 오답으로 둔 곳을 찾아 고친 목록(옛 값 → 새 값)
- **A 목록 때문에 문장 en·ko가 바뀌어 v46 필드를 새로 쓴 문장 목록**과 그 문장의 `ko | 오답1 | 오답2 | decoy | blank`(검토 B를 거치지 않은 값이라 부르는 쪽이 다시 판정합니다)
- B 사본과 다르게 넣은 값(order 줄 포함)과 그 이유
