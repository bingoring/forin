당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 수정 담당입니다. 지시서 `ROOT/pipeline/FIX.md`(맨 위 공통 절, "v46 보강 수정" 절, 맨 아래 "한 번에 저작 수정" 절)를 읽으세요. 기준은 `ROOT/lesson_author_brief.md`의 v45 두 절, v46 절, 결정 11 절, 수정 모드 절입니다.

## 경로 (중요)
- ROOT = `/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content/tools`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = or-surgical-fire
- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `or-surgical-fire`를 넣고, 다른 주제의 파일은 건드리지 마세요(주제 이름이 없는 공용 파일도 고치지 마세요). 정본(`server/content/nurse/...`)은 수정하지 말고, git 커밋도 하지 마세요.

## 고칠 파일과 목록
- 고칠 파일: `or-surgical-fire.yaml`과 `changes-or-surgical-fire.yaml`. **고치기 전에 두 파일을 `or-surgical-fire.pre-fix.yaml`, `changes-or-surgical-fire.pre-fix.yaml`로 복사해 두고**, 스크립트 `fix_or-surgical-fire.py`가 pre-fix 파일을 읽어 결과를 쓰게 하세요(다시 돌려도 같은 결과가 나오게). 새 값은 데이터 파일 `fix_or-surgical-fire_data_N.yaml`에 나눠 씁니다. 폴더에 이미 있는 `fix_or-surgical-fire_B_1.yaml`~`_B_7.yaml`은 저작 B의 파일이니 덮어쓰지 마세요.
- 검토 목록: `fix-or-surgical-fire-A.md`(고칠 것 53건: 단어 W1~W22, 뉘앙스 N1~N8, context C1~C3, swap ko SK1~SK3, 문장 S1~S10, keyPhrase ko KO1~KO7, §10 B에게 넘길 것), `fix-or-surgical-fire-B.md`(178건: 안전 72·정답 둘 11. 필드별로 오답1 57·오답2 47·빈칸 16·decoy 47·order 10·why 1). 번호 체계가 목록마다 다르니 상황 제목과 문장 en으로 위치를 맞추세요.
- 검토 B는 새 값을 모두 넣은 사본 `_reviewB_or-surgical-fire_after.yaml`(검사 통과)을 남겼습니다. B 목록의 값은 이 사본에서 가져와도 됩니다. 다만 사본의 v46 값은 **옛 문장·옛 ko 기준**입니다. A 목록이 문장 en·ko를 바꾼 문장은 새 문장·새 ko에 맞춰 v46 필드(`tag`·`icon`·`why`·`decoy`·`distractorsKo` 둘·`blank`)를 다시 쓰세요.
  - en이 바뀌는 비keyPhrase 문장: 4.4(S1)·10.4(S2)·16.3(S3)·18.3(S4)·6.4(S5)·8.3(S6)·12.3(S7)·16.4(S8). 새 en·chunks·words·ko는 A 목록 §5-1 표의 값을 그대로 씁니다. **S7은 12의 persona가 집도의로 바뀌므로(오너 결정) `you activate it` 쪽 값을 씁니다.**
  - ko만 바뀌는 keyPhrase 문장: 18.1(KO1)·3.0(KO2)·4.0(KO3)·11.2(KO4)·2.2(KO5)·0.0(KO6). **KO7(18.0)은 K4를 유지할 때만 하는 것이라 하지 않습니다.** ko만 바뀌는 비keyPhrase 문장: 1.3·3.3·3.4·17.3(S10).
  - chunks만 바뀌는 비keyPhrase 문장: S9의 13문장 — decoy와 blank가 새 조각과 어긋나지 않는지만 봅니다.
  - 정답 ko를 고친 문장은 오답 둘도 새 ko의 틀에 맞춰 다시 씁니다.
  - KO1(18.1)의 새 ko는 불이 「꺼진다」고 단정하지 마세요. 검토 B가 18.1 why와 order의 'starved of oxidizer'를 「산소만 끊으면 불이 꺼진다」로 읽히는 과장으로 짚었습니다(방 공기 중 산소는 남음). en `starves the fire`에 맞게 「산화제를 끊으면 불에 가는 산소가 끊겨 불길이 약해집니다」처럼 쓰고, B가 고친 18.1 why·order 값과 어긋나지 않게 하세요.
  - 새로 쓰는 위기 문장(16.3·16.4·18.3)은 마취과 의사가 처치하는 동안 간호사가 도움을 부르고, 타는 것을 치우고, 확인하는 꼴입니다. 오답이 화재 대응(알리기, 덮어 끄기, 타는 물질 떼어 내기, 도움 요청)을 늦추거나 준비·확인·기록으로 바꾸는 말, 간호사가 산소·기도 처치를 정하는 말이 되지 않게 하세요.
- A §10의 distractorsKo 사실 확인 세 가지(5.0 CO2 소화기의 압력 게이지, 20.1 stridor ≠ 쌕쌕거림, 18.0·18.1·18.2의 벽 밸브 문장)는 B 사본이 이미 고쳤는지 보고, 남아 있으면 같은 장면 안의 참인 말로 바꾸세요.
- order: 검토 B가 고친 **B 사본의 order를 바탕으로**, A §10의 order 지적 가운데 16 줄 2(식염수는 필드가 아니라 기도: `Meanwhile, I'll have saline ready for the airway as the tube comes out.` 꼴)를 반영하세요. 16 줄 1·18 줄 1·20 줄 3은 아래 「다음 단계로 넘기는 것」입니다.
- 빈칸 선택지 순서는 B 사본의 순서를 그대로 씁니다. 빈칸 정답 칸 분포(27·26·26·26)와 swap·context 정답 칸 분포가 다시 몰리지 않게 하세요.

## 오너 결정 (2026-12-04, 「권고대로」) — 이번 단계에서 할 것과 넘길 것
- **keyPhrase 문장의 en·chunks는 절대 바꾸지 마세요.** 오너가 keyPhrase en 5문장 교체(K1 16.0·K2 16.1·K3 16.2·K4 18.0·K5 20.2)와 chunks 다시 자르기(A §9-3)를 정했지만, 이것은 **다음 단계(keyPhrase 교체, 다른 담당)** 에서 그 연쇄와 함께 합니다. keyPhrase의 ko만 고치는 것(KO1~KO6)은 지금 합니다.
- **다음 단계로 넘기는 것(지금 건드리지 마세요):** K1~K5의 연쇄(w-stop·w-disconnect·w-circuit·w-remove·w-reestablish·w-shut·w-off·w-early·w-intubation·w-icu·w-transfer의 example 옮기기, w-flood 삭제), order 16 줄 1·18 줄 1·20 줄 3, keyPhrase chunks 다시 자르기, KO7. A 목록의 「K를 유지할 때만 고칠 뉘앙스」(swap 16 오답, swap 18 오답·note)는 K를 모두 받았으므로 하지 않습니다. 돌려줄 말에 「넘긴 것」으로 적으세요.
- **C3(context 18의 `at the source` → `to the patient`)는 K4와 상관없이 지금 합니다**([사실]: 방의 가스 공급 차단은 대피 뒤 마지막 단계이고, 첫 단계는 환자에게 가는 흐름을 멈추는 것).
- 다음 단계에서 정본 seed도 바뀝니다(선택 A: persona.sub를 뉘앙스 카드의 청자로). 바뀐 뒤의 상대는 다음과 같습니다: 집도의 2·3·12·14, 스크럽테크 0·4·5·8·11·13·17·19, 순회간호사 7·9·15, 그대로 마취과 의사 1·6·10·16·18·20. tagline도 새 상대가 하는 말로 바뀝니다(A §9-1 표). **새로 쓰는 오답·order 줄이 바뀐 뒤의 상대를 그 사람 앞에서 3인칭으로 부르지 않게 하세요**(마취과 의사 6상황에서 「마취과」, 집도의 4상황에서 「집도의」를 3인칭으로 쓰지 않기. 역할어를 넣지 않는 것이 가장 안전합니다).

## 할 일
- 우선순위: 모욕·비속어 조각(A W20 — decoy `fool`·`oaf`·`troll`·`lo`+`ser`, `cow`·`gin`, A W21 — 오답 `chick`) → 안전(B 72건, A S8) → 사실 오류(A N1·N3·N4·C3·S1) → 범위(A N2·N5·C1·C2·S2~S7) → 정답 둘(A W1~W5, B, A §7 표) → 나머지 전부. 틀렸다고 판단한 항목만 이유를 적고 건너뛰세요.
- A와 B가 같은 자리에 다른 값을 냈으면 안전한 쪽을 고르고, 그다음 v46 필드(문장 낱장·order)는 B, 단어·뉘앙스는 A를 따릅니다.
- 문장 ko·en을 바꾸면 그 문장의 v46 필드와 그 문장을 example로 쓰는 단어의 example·exKo(A §5-1 「딸린 것」 칸, S4의 w-spread → 19.3, S5의 w-anesthesia → 8.1)를 맞추고, `changes-or-surgical-fire.yaml`에 적으세요. 결정 11로 단어를 지우면 상황마다 서로 다른 단어 8개(V3)를 확인하세요.
- decoy 기준은 브리프 그대로입니다("청크 자리에 넣어 읽은 문장이 ko에 맞는 다른 문장이 되는가"). 기준을 넓혀 검토 B가 통과시킨 decoy를 장면과 동떨어진 말로 바꾸지 마세요.
- 확인·위기 문장의 오답은 2026-11-24 결정 "안전 우선, 하나는 같은 모양 목표"를 따릅니다. 검토 B가 오답 둘 다 사실문으로 남긴 문장(18문장: 13.0·13.3·14.1·15.1·15.4·16.1·17.0·17.1·18.1·18.2·18.4·19.0·19.1·19.2·19.3·19.4·20.1·20.2)은 그대로 둡니다. 새로 쓰는 오답도 정답과 같은 어미로 쓰세요. **이 주제는 정답이 해요체(「~세요」「~까요?」「~어요」)인데 사실문 오답만 합쇼체(「~ㅂ니다」)로 끝나는 곳이 저작 B에 29곳 있었습니다.** 오답에만 나오는 어미나 표지(합쇼체, `~답니다`·`~랍니다`, `~려고`, `~만`·`절반`)를 만들지 말고, 관형절 앞 단계 꼴(「~할 X를 찾·따·챙기」, 「칠판에 적·그리」)을 다시 늘리지 마세요. 확인 대상·호출 대상·처치·시점을 바꾸는 오답, 산소를 높이거나 그대로 두게 하는 오답, 발화원 고지를 빼는 오답, 확인 없는 안심은 쓰지 마세요.
- 끝나면 `ko | 오답1 | 오답2`와 오답 전용 낱말 빈도(어간 기준, 상한 5), 정답과 오답의 어미 격식(해요체·합쇼체) 어긋남을 다시 세고, `python3 ROOT/verify_one_theme.py or ROOT/wip/icu-or-rest/or/or-surgical-fire.yaml`로 위반 0건 `==> 통과`까지 고치세요. W18~W21 경고도 0이 목표입니다. 이어서 `cd ROOT/wip/icu-or-rest && python3 kpcheck.py or-surgical-fire`가 63/63인지 확인하세요.
- 고치기 전과 후를 필드 단위로 비교해 바뀐 것 전부를 `_fixcheck_or-surgical-fire.txt`에 출력하고, 목록의 항목과 하나씩 대조하세요.

## 돌려줄 말 (한국어, 구조화)
- 반영한 항목 수(A·B 각각), 건너뛴 항목과 이유, 다음 단계로 넘긴 항목, changes 건수, 검사 결과 한 줄, kpcheck 결과
- 오답 둘 다 사실문인 문장 수, 정답과 오답의 어미 격식 어긋남 수, 정답 칸 분포(빈칸·swap·context·slider)
- **A 목록 때문에 문장 en·ko가 바뀌어 v46 필드를 새로 쓴 문장 목록**과 그 문장의 `ko | 오답1 | 오답2 | decoy | blank`(검토 B를 거치지 않은 값이라 부르는 쪽이 다시 판정합니다)
- B 사본과 다르게 넣은 값(order 줄 포함)과 그 이유
