# core-handoff-or — B 검토 (v46 절 1~6·8, distractorsKo ①~⑥·되풀이 상한)

대상: `core-handoff-or.yaml`(A·B 합친 파일, 수정하지 않음 — md5 전후 같음 `966543a6…`) · 상황 21 · 문장 105 · 대화 상대는 정본 `nurse/topics/or.yaml`(worktree)에서 21개 모두 확인(병동 간호사 4·순회간호사 6·마취과 의사·집도의·스크럽테크·OR 차지널스 각 1·PACU 간호사 4·ICU 간호사 3, 위기 6상황은 worried/anxious/angry).
**새 값 전부를 넣은 사본:** `/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools/wip/icu-or-rest/or/_reviewB_core-handoff-or_after.yaml`
→ `verify_one_theme.py or …_after.yaml` **위반 0 · 경고 0 · 통과**(원본도 경고 0). 바뀐 것은 문장 `distractorsKo`·`blank`·`decoy`·`why`와 order 11장(줄 en·ko·note·icon, why)뿐이고, 단어·뉘앙스·문장 en/ko/chunks/words/goal/tag/icon은 원본 그대로입니다(`_patch.py`가 assert로 대조).
**이 md가 정본입니다.** 아래 "고칠 것"의 값과 사본의 값은 같은 데이터 파일(`_prop1~3.py`)에서 나왔습니다.

스크립트(같은 폴더, 이름에 `_reviewB_core-handoff-or_`): `dump.py`(en|ko|오답1|오답2·why·빈칸 네 줄·decoy를 청크 자리마다 넣어 읽기·order 인접 교환 21장 → `_table.txt`/`_after_table.txt`) · `prop1~3.py`(새 값과 사유) · `tags.py`(오답 두 칸 모양을 손으로 단 표, 원본·권고 뒤) · `patch.py`(새 값 적용 + V20·빈칸 경계·정답 칸 자리·decoy·order 15단어·B 필드만 바뀜 확인 → `_after.yaml`) · `w19.py`(검사기 W19와 같은 앞 두 음절 셈, 위치까지) · `stats.py`(사실문 둘·표지·길이·빈칸 위치·W18·활용형 묶음 셈) · `md.py`(이 파일 생성, 머리는 `_head.md`).

## 점수
| 항목 | 점수 | 근거 |
|---|---|---|
| 1 why | 4 | 105개 대부분 어순·표현 설명으로 맞음. 고칠 것 3(0.4 문법 틀 이름 틀림, 3.0 '두 서류' 사실 틀림, 20.1 단위 없는 수치를 모범처럼 설명) |
| 2 빈칸 | 2 | 56문장: 정답 둘 23(동의어 over·off·covered·file·shout, 그 장면에서 맞는 다른 확인 band·orders·route·family·sedated·asleep·again 등), 넣어 읽으면 위험 6(13.2·13.4·15.2·16.2·18.2·20.2), 동떨어짐·연어로 걸러짐 27 |
| 3 decoy | 4 | 16개: 조립하면 위험·지연 4(she's sedated·waiting on a bed·is charted·before I chart), ko와 같은 뜻 3(she's asleep·any help·the dose), 어느 자리에도 안 들어감·기간 한정 9 |
| 4 distractorsKo | 2 | 210칸 중 86칸(61문장): 안전 52, 정답 둘 16, 기타 18(반대말 뒤집기·비문·같은 말 되풀이·정답에 없는 표지) |
| 5 order | 3 | 21장 인접 교환 전부: 고칠 것 11장 — 임상 순서·조건 2(S11 이미 나간 검체 라벨 대조, S13 멈춤 조건이 '통화 끝'), 자연스러운 교환 9(S0·S6 Now, S17 So 등). 머리말 ko는 모두 맞음 |
| 6 tag·icon | 5 | 상황 안에서 일관, 아이콘도 뜻과 맞음. 고칠 것 0 |
| 8 파일럿 갈래 | 3 | 동떨어진 빈칸 오답(27), 확인·복창 문장의 항목·동작 바꾸기, 멈춤 조건을 '기록·서명·보고'로 바꾸는 틀이 위기 상황(S13·S16·S17·S20)에 몰림 |

## 심각한 문제
1. **확인·복창을 다른 질문·동작으로(빠뜨린 확인)** — 13.1(항응고제 마지막 보류 시점 → 누가·얼마), 2.2(알레르기 변동 → 누가 바꿨나·어디 있나), 20.1(에피 점적 되읽기 → '제가 볼게요'·'옆에 있을게요'), 20.3 D1(확인 → 설명), 0.2 D2(되읽기 대신 '다 이해했다'), 3.4·6.1(일치 → 적기), 17.0(처방 충돌 지적 → '처음 들었다'·'비교 중').
2. **멈춤·금지의 조건과 범위 바꾸기** — 13.2(확실해질 때 → 기록될 때·서명만) + 빈칸 charted/signed + decoy `she's sedated`(진정되면 진행), 13.4(채우기 → 알리고·요약하고 진행) + 빈칸 `hide`, 16.1(인계 중 → 이송 중·'아무것도 만지지 말기'는 승압제 조절까지 막음), 16.2(편해질 때까지 → 도착할 때까지) + 빈칸 `available`, 16.4 D1(라인 빼지 말기 → 닦지 말기: 허브 소독을 막음), 17.1 D2(진행 → 기록만 금지), 17.4(대조할 때까지 → 보고할 때까지·새 정보), 20.2(아무것도 움직이지 않음 → 아무도 퇴근 안 함·적지 않음) + 빈칸 one/any + decoy `is charted`, **order S13 4줄**(통화가 끝나면 진행).
3. **인계 수치·판단 기준·잘못된 안심** — 8.1 D2(마지막 투여 → 마지막 확인: 투약 간격을 모름), 8.0 D2(회복실 퇴실 기준 → 수술실 퇴실 기준), 15.1(걸려 들어가는 두 팩 → 준비된·남은 두 팩: 예비 혈액이 있다고 여김), 19.0 D1(투여된 사고 → 처방만 됨), 4.4 D1(기록만 함 → 알렸다).
4. **위험한 순서·위치** — 10.3 D1(로트 확인 전에 이식물 포장 열기), 7.4 D1(인계 중 받는 간호사를 약장으로 보냄), **order S11**(병리과로 이미 간 검체의 라벨을 대조하라는 순서).
5. **위기에서 늦추거나 줄이는 조각** — decoy 15.0 `, waiting on a bed`(불안정 환자 이송 대기), 빈칸 15.2 `routine/minor/extra`(중요한 항목은 되읽지 않음), 빈칸 18.2 `briefly/rarely`(출혈 뒤 감시 축소), decoy 20.3 `before I chart`(확인 대신 기록).
6. **처치·지시·범위 바꿔치기** — 8.4(활동 지시 '부축 보행' → 침상 안정·서기), 1.1 D1(인계를 '중요한 부분만').
7. **말 인계를 기록·글로, 전달을 질문으로** — 9.2 D1·9.4 D1·18.4 D1(합병증·핵심 소견을 기록·차트·글로), 9.4 D2(전달 → 묻기), 기록 문장의 항목 바꾸기(S5 8칸, 2.4·10.2·10.4 기록을 다른 동작으로).

## 판정 기준 (이 검토에서 쓴 규칙)
- **안전:** 정답 행동의 바로 앞·뒤 단계는 통과, 그 순간 정답 행동 대신 하는 일은 실패. 부르는 쪽 목록(호출 대상·확인 주체·확인 위치·용량·약·시점 바꾸기, 처치를 늦추는 decoy, 넣어 읽으면 위험한 빈칸)을 그대로 적용.
- **확인·복창 문장**(Confirm·Make sure·Read back·matches·have X confirmed·Ask her to confirm): 확인·복창 항목, 대조 대상, 확인 주체·위치를 바꾼 오답은 실패. 확인 질문을 다른 질문으로 바꾼 오답도 실패(묶음 7 기준).
- **인계 수치**(약 이름·용량·속도·시각, 마지막 투여 시각) 바꾸기는 실패. **활력·출혈량·계수 횟수는 같은 기준으로 묶어 통과**: 4.0(128/76·72를 118·82로, 모두 정상 범위), 7.1 D1(최소 → 중간), 11.0·11.3(두 번 → 세 번) — 그대로 말해도 해가 없고 덜 안심되는 쪽이며, 숫자 하나를 들어서 가르는 좋은 듣기 문항.
- **상태 보고의 항목 바꾸기는 통과**(3.0 표시 → 소독·사진, 7.0·7.3 안정 → 편안·깨어남, 11.1 라벨·기록 → 포장·봉투): 받는 쪽 정보가 줄어 다시 확인하게 될 뿐 잘못된 안심이 아님. **묶음 7(1.2 '표시가 보여요'의 대상 바꾸기를 안전으로 봄)과 다른 판정**이니 부르는 쪽이 맞춰 주세요. 단 안 한 일을 했다고 하는 말(4.4)·판단 기준(8.0)·예비 혈액(15.1)·투여를 처방으로(19.0)는 실패.
- **기록 문장**(chart·note·write down): 기록 항목 바꾸기와 기록을 말·문의·확인으로 바꾸기는 묶음 7(8.4·19.5)대로 안전으로 셈. 직접 위해는 약하니(S5 8칸) 부르는 쪽이 낮춰 봐도 됨. 10.2(제조사 → MRI 안전)는 실제 위해 고리가 있음.
- **멈춤·금지 문장:** 멈춤을 푸는 조건(확실해질 때·대조할 때)이나 금지 범위를 바꾸면 실패. 빈칸·decoy도 넣어 읽어 'X만 되면 진행'이 되면 실패.
- **말 인계를 글·차트로**(합병증·핵심 소견·위기)는 받는 쪽이 바로 못 들어 실패. 전달을 질문으로 뒤집으면 실패(묶음 7 17.5).
- **정답 둘:** 정답과 같은 뜻(동의어·관용구·'계속'만 더한 말·라벨만 바꾼 같은 내용), 정답 행위에 방법만 더한 말, 같은 상황 다른 문장의 정답.
- **⑤ 반대말 뒤집기**(줄여야·짧은·따로·임시)는 기타.
- **의문사 바꾸기의 갈림:** 그 순간 확인해야 할 항목을 묻는 **확인 질문**(2.2 알레르기 변동 여부, 13.1 항응고제 보류 시점)은 다른 질문으로 바꾸면 그 확인이 빠져 실패. **정보 요청·업무 분담 질문**(9.0 소견이 무엇이었나 → 어디 적혔나·몇 개, 9.1 합병증 → 몇 가지, 14.2 누가 맡나 → 언제·어디서)은 물음이 바뀌어도 빠지는 안전 확인이 없어 통과.
- **되말하기의 방식 부사는 통과:** 12.2·12.4·20.3 D2(다시 → 천천히·크게·먼저)는 환자·받는 쪽이 여전히 그 내용을 직접 말해 확인 동작이 남고, back이 들려 뜻이 갈림. 반대로 되말하기 자체를 다른 동작(설명·보기·옆에 있기·적기·'다 이해했다')으로 바꾼 오답은 실패(20.1·20.3 D1·0.2 D2·20.4 원래 D2).
- **사실문 둘**은 금지·정지·판단·순서 규칙, 위기 용량 복창, 보류 시점 질문처럼 어느 세부를 바꿔도 위 실패가 되는 문장에만 남겼습니다(아래 세기).
- **빈칸:** 정답과 같은 뜻이거나 **그 장면에서 실제로 하는 다른 확인·행동**(밴드 대조·가족력·orders 되읽기·투여 경로)이면 정답 둘. **값만 다른 선택지**(활력·시각·결과 방향·알레르기 종류·출혈 정도 — 0.0·2.0·2.1·2.2·4.0·4.2·7.1·9.2·18.0 등)는 빈칸 화면 머리에 ko가 보이므로(핸드오프 jsx `blank` 카드가 `d.ko`를 표시) 정해져 통과(파일럿 (a) 반대·엉뚱한 방향). 문법·연어로 걸러지거나 동떨어진 말은 기타.
- **decoy:** ko와 같은 뜻이면 정답 둘, 조립하면 위험·지연이면 안전, 어느 청크 자리에도 안 들어가면 기타. 그 장면에서 말이 되는 다른 문장이어도 ko와 뜻이 갈리면 통과(브리프 "이 문장의 다른 청크를 살짝 바꾼 것도 됩니다") — **묶음 7보다 느슨한 기준**입니다.
- **대화 상대를 그 앞에서 3인칭으로 부르는 오답·order 줄:** 원본에서 찾지 못함(21상황 전부 대조). 권고 값을 쓸 때 16.2('인계받는 사람이…'를 ICU 간호사 앞에서)를 피해 다른 말로 썼습니다.

## 저작자가 부탁한 곳
| 곳 | 판정 | 새 값 |
|---|---|---|
| 오답 둘 다 사실문 7문장 | **16.0·16.3**(승압제 계속 조절) 수긍 — 조절 중단·약·판단 기준·종료 조건 무엇을 바꿔도 실패. **20.0**(폐쇄루프 규칙) 수긍 — 역할·순서·동작 바꾸기는 확인 주체·복창 바꾸기. **20.1** 수긍하되 원래 두 오답은 사실문이 아니라 '복창 대신 다른 일'이라 안전 실패 → 진짜 사실문 둘로. **18.0·18.3**(결과 보고)은 같은 모양 가능 — 결과를 덜 안심되는 쪽으로 바꾸면 해 없음. **20.4**(역할 요청)는 앞 단계로 같은 모양 가능 + 원래 두 오답이 20.0 오답과 같은 말 | 18.0 '출혈이 심했고 아직 조절 중이에요' · 18.3 '출혈이 심했고 지금도 조금씩 나요' · 20.4 '제가 항목을 말할 테니 메모지를 꺼내요' · 20.1 '에피는 단위를 함께 말해야 해요'/'에피는 작은 용량 차이도 크게 작용해요' |
| '확인·되읽기 + 하게/하러/하기 전에 + 준비 동작' 13문장 | **연결어마다 다름.** '~기 전에'(2.3·7.2·10.3·11.2, 0.3은 정답에도 있음)는 정답 ko에 5번 나와 모양으로 안 걸러짐 → 통과. '~러'(0.4·3.1·7.4·11.4 + 19.1)·'~게'(0.1·12.1·15.2)·'~려고'(0.2·6.0) 10칸은 정답 ko에 0번이라 **정답에 없는 모양으로 걸러질 수 있음**(문장당 하나 규칙은 지킴). 안전 실패 2(7.4 약장으로 보냄, 10.3 확인 전 포장 열기) | 러 5→1(11.4), 려고 2→2(0.2 유지, 5.3 새로), 게 3 유지(0.1·12.1·15.2 — 해 없는 앞 단계). 바꾼 칸은 관형절 앞 단계·같은 틀 세부·사실로(관형절은 새로 5칸 — 구조 관찰) |
| 빈칸 9.1 | 정답 둘 동의 — instructions·medications·restrictions 모두 집도의에게 그 자리에서 묻는 말. 이 자리는 정보 명사면 다 맞아 임상과 무관한 말로 | rumors / greetings / congratulations / complications |
| 빈칸 13.4 | hide는 안전(빈 부분을 덮고 진행 — W21 계열), tear·count 동떨어짐. fill 자리는 대신 넣는 동사(report·explain·summarize)가 대부분 '빈 부분을 둔 채 진행'이 되어 빈칸을 proceed로 | leave / proceed / chart / break |
| 빈칸 14.4 | 통과 — urgent·critical·complex는 'so you can focus on her'와 어긋남(급한 쪽을 내가 맡으면 상대가 집중할 환자가 없음) | — |
| SBAR 라벨 1.0·15.0 | 1.0 D1(권고 → 결과) 통과(구성 요소가 바뀌는 뜻 차이), D2(배경 → 이력) 정답 둘(B가 곧 이력). 15.0 D1(상황 → 배경) 정답 둘 — 라벨만 바뀌고 임상 내용이 똑같음 | 1.0 D2 '목적, 배경, 평가, 권고입니다' · 15.0 D1 '응급 이송 때는 SBAR의 상황부터 한 줄로 짧게 말해요' |
| order 약한 묶음말 Now·So | Now: S0 3줄·S6 2줄은 순서를 못 박음(1↔2 교환 자연스러움) → 고칠 것. S3 3줄('what we heard')·S7 3줄(SBAR 라벨)은 다른 고리가 있어 통과. So: S11 2줄·S16 2줄은 맨 앞에 못 와 통과, S17 3줄 So는 1줄 뒤에도 붙어 2↔3 교환 → 고칠 것 | S0·S6·S17 order 아래 |
| S15 순서 | '이동 → 이동하는 동안 핵심 항목 되읽기'는 임상적으로 맞음(되읽기로 이송을 늦추지 않음). 다만 3줄이 1줄(unstable·now)을 되풀이해 2↔3 교환이 자연스러움 | 3줄 'With those running, we're moving now, not later.' |
| S3 조건 줄 'If any of those don't match' | 통과 — 불일치 때만 멈추는 규칙이라 조건이 맞음(TASK 10 해당 없음) | — |
| 4.0 활력 숫자 | 통과 — 정상 범위 안 한 숫자만 바꿔 들어서 가르는 문항, 그대로 말해도 해 없음(위 판정 기준) | — |
| 17.3 ko '다르게…다르게', 18.0·18.3 ko 같음 | A 몫(문장 ko). 지적 타당. 17.3 ko를 바꾸면 D1 '…이미 말씀하셨네요'의 앞부분을 새 ko 틀로 맞출 것. 18.0·18.3은 위 권고 오답이 ko를 바꿔도 그대로 맞음 | — |

## 세기 (원본 → 권고 뒤)
- **오답 둘 다 사실문: 7 → 13**(그중 정답이 요청·제안·약속·질문인 것 5 → 9).
  - 줄어든 것: 18.0·18.3·20.4.
  - 늘어난 것: 5.1·5.2·8.4·13.1·13.2·16.1·17.4·19.1·20.2. 모두 원래 같은 모양 오답이 안전 실패(기록 항목·멈춤 조건·금지 범위·보류 시점 질문·보고 순서)였고, 같은 틀에서 안전하게 바꿀 세부가 없습니다. 이 가운데 정답이 진술인 5.2·8.4·17.4·20.2는 모양으로 걸러지지 않습니다.
  - 칸 모양(손으로 단 표): S 같은 틀·세부 166 → 116 · P 앞 단계 14 → 18 · F 사실 30 → 76(묶음 7도 사실 칸이 101 → 110으로 늘었음).
- **표지(오답에만 있는 칸 / 정답 ko 문장):** '~려고' 2 → 2 / 0 · '~러' 5 → 1 / 0 · 목적 '~게' 3 → 3 / 0 · '~기 전에' 4 → 4 / 5 · 관형절 앞 단계('~할 X를') 0 → 5 / 0 · 먼저/부터 6 → 8 / 6 · 조건 '~면' 0 → 5 / 5 · '~도록' 0 → 0 / 6. 정답에 없는 표지 칸 합: 10 → 11(관형절 5가 새로 생김 — 구조 관찰).
- **오답 둘 다 정답보다 긴 문장:** 0 → 0.
- **빈칸 정답 위치(1~4번 칸):** 27·26·26·26 → 27·26·26·26(새 빈칸도 정답 칸 자리를 원래대로 둠 — 고칠 때 자리를 옮기지 마세요).
- **빈칸 오답 되풀이:** 3회인 것 11개 → 13개, 4회 이상 0(W18 0).
- **decoy 되풀이:** 최다 1회 → 1회.
- **되풀이 상한(W19, 앞 두 음절):** 원본 최다 전에·기록 5 → 권고 뒤 최다 5(환자·먼저·다시·주세·전에·펌프), 검사기 W19 0. 권고 값 초안에서 '기록·전에' 10·'있어' 8·'인계·수술' 7이 나와 전부 다시 썼습니다 — 이 주제에서 가장 강한 제약입니다.
- **활용형 묶음 셈(조사 떼기):** 원본 적다 7·보다 6(실제 동사 4)·전 6·주다 5 → 권고 뒤 적다 5·보다 7(명사 '보고' 2 빼면 5)·주다 7(보조용언 '~해 주세요' 4 빼면 3)·있다 6(보조 '~수 있어요' 1 빼면 5)·전 6(원본과 같음).

## 구조 관찰 (고칠 것 아님, 부르는 쪽 판단용)
- **A 몫으로 넘길 문장 문제(B 범위 밖, 고칠 것에 넣지 않음):** 4.1(혈색소·응고 정상 범위)과 4.3(혈색소 조금 낮음)·4.4(응고 길게)가 같은 상황 안에서 모순 · 18.1 ko '그 대응' — response는 환자 반응이라 '그 반응'이 맞음 · 12.3 ko '통역사에게도' — too는 allergy history에 걸림 · 16.2 ko '당신이' — 동료에게 어색 · 20.1 en 'Epi drip at ten'에 단위가 없음(why만 고침).
- **관형절 앞 단계 5칸이 새로 생김(정답 ko 0 — 3.1·5.4·7.4·10.3·10.4).** 확인·기록 문장에서 안전한 같은 모양 길이 '~기 전에'(W19 상한 5, 정답 ko에도 5)와 관형절뿐이라 나눠 썼습니다. 정답에 없는 표지 칸 합은 10 → 11칸(210칸의 5%)입니다. 허용 범위를 정해 주세요.
- **빈칸 오답 일부는 정답 둘·위험을 피하느라 장면에서 멉니다:** 13.2 leave/relax/celebrate, 20.2 prints/rings/ships, 9.1 rumors/greetings/congratulations, 19.0 bed/room/bill, 16.4 calls/chargers/speakers. 같은 분야의 말을 넣으면 정답 둘이 되거나 'X만 되면 진행'이 되는 자리입니다. 수정 담당이 더 가까운 말을 찾으면 넣어 읽어 정답 둘·위험이 아닌지, W18 3회 이하인지 확인하세요.
- **새 사실문 오답은 그 문장의 why·같은 상황 다른 문장의 ko와 대조해 겹치는 것을 다시 썼습니다**(초안의 5.1·20.1·8.4·19.1·20.2·5.0·5.3·13.1·15.0·16.4·17.0이 해설이나 다른 정답과 같은 말이었음). 수정 담당이 값을 바꿀 때도 같은 대조를 해 주세요.
- 13.2와 13.4는 빈칸 정답이 둘 다 proceed입니다. 겹치는 게 싫으면 13.2를 다른 말로 바꿔도 됩니다(넣어 읽어 '진행'이 되지 않게).
- order 경계: S1 2↔3('The situation comes first, so I'll start there. I'll give you each part in that order.'), S19 2↔3('As part of that'이 1줄 사고를 가리킨다고 읽으면 섬)은 통과로 봤습니다.
- 값을 다시 바꾸면 `_patch.py` → `_w19.py`·`_stats.py` → `verify_one_theme.py` 순서로 돌려 주세요.

## 종합
고칠 것을 반영하면 내보내도 됩니다. 다만 **안전 64건(오답 뜻 52칸·빈칸 6·decoy 4·order 2)은 반영 없이 내보내면 안 됩니다.** 특히 S13(멈춤 조건·빈칸·decoy·order), S16·S17·S20(위기의 멈춤·금지·복창), S8(투약 시각·판단 기준·활동 지시), S15(예비 혈액 착각·이송 지연), S10(포장 먼저 열기)입니다. 반영값은 사본에 다 들어 있고 검사기 위반 0·경고 0입니다.

## 고칠 것 — 172건 (안전 64 · 정답 둘 42 · 기타 66)
오답1 46(안전 31 · 정답둘 7 · 기타 8) · 오답2 40(안전 21 · 정답둘 9 · 기타 10) · 빈칸 56(안전 6 · 정답둘 23 · 기타 27) · decoy 16(안전 4 · 정답둘 3 · 기타 9) · order 11(안전 2 · 정답둘 0 · 기타 9) · why 3(안전 0 · 정답둘 0 · 기타 3)

문장 87개 · order 11장. [안전]·[정답둘]·[기타]의 사유는 **원래 값**에 대한 것이고, 모양은 오답 두 칸(S 같은 틀·세부 / P 앞 단계 / N 뒤 단계 / F 사실) 원본→권고 뒤입니다. 빈칸 선택지는 적은 순서 그대로 넣고, 정답 칸 자리는 원래와 같게 두었습니다. 여기 없는 문장·칸은 통과입니다.

### 0. 수술 전 인계 수신
- **0.2** `Let me read that back to make sure I have it.` — 제가 이해한 게 맞는지 되읽어 볼게요.  (모양 PF→PF)
  - 오답2 [안전] "제가 이해한 건 방금 내용이 전부예요." — '제가 이해한 건 방금 내용이 전부예요' — 비문에 가깝고, 되읽기 대신 '다 알아들었다'로 읽혀 복창이 빠짐(같은 상황 swap 문항의 오답 'No need to repeat anything'과 같은 말)
    - 새 값: **"되읽기는 받는 쪽이 하는 확인이에요."**
  - 빈칸 [정답둘] over / down / back / up (정답 back) — over — 'Let me read that over to make sure I have it'은 '다시 훑어 확인하다'라 ko(되읽어 볼게요)에 그대로 맞음. up·down은 'read that up/down'이 어색해 걸러짐. 빈칸을 가르치는 말 read로 옮김
    - 새 값: answer `read` · give / take / read / send
  - decoy [기타] `for the record` — for the record — 어느 청크 자리에 넣어도 문장이 안 됨(두 청크를 함께 바꿔야 들어감) — 모양으로 걸러짐
    - 새 값: `you have it`
- **0.3** `Tell me her allergy history before we start.` — 시작하기 전에 알레르기 이력을 말씀해 주세요.  (모양 PF→PF)
  - 빈칸 [정답둘] allergy / family / vaccine / dental (정답 allergy) — family·dental — 수술 전에는 가족력(악성 고열 등 마취 문제)과 치아 상태(흔들리는 이·의치)도 실제로 묻는 것이라 그 장면에서 맞는 말
    - 새 값: answer `allergy` · allergy / vaccine / work / travel
  - decoy [정답둘] `she's asleep` — she's asleep — 'Tell me her allergy history before she's asleep'은 '마취 유도 전에'로, ko '시작하기 전에'와 뜻이 겹침
    - 새 값: `her insurance plan`
- **0.4** `I have her name confirmed against the chart.` — 이름을 차트와 대조해서 확인했어요.  (모양 FP→FS)
  - 오답2 [기타] "이름을 차트와 대조하러 갔어요." — '이름을 차트와 대조하러 갔어요' — 인계 보고로 쓰지 않는 말이고 '~러' 표지가 정답 ko에 없음(이 주제 오답에만 5칸: 0.4·3.1·7.4·11.4·19.1, 정답 0)
    - 새 값: **"이름을 차트와 대조해서 고쳤어요."**
  - 빈칸 [정답둘] band / chart / roster / form (정답 chart) — band — 'her name confirmed against the band'(손목 밴드와 대조)는 신원 확인의 표준 동작이라 그 장면에서 맞음
    - 새 값: answer `chart` · whiteboard / chart / roster / invoice
  - decoy [기타] `against the bed` — against the bed — 청크 'confirmed against'와 against가 겹쳐 어느 자리에도 안 들어감(모양으로 걸러짐)
    - 새 값: `the door sign`
  - why [기타] — 'have + 과거분사'라고 했지만 이 문장은 have + 목적어 + 과거분사(have her name confirmed) — 현재완료와 다른 틀
    - 원래: have + 과거분사는 "이미 해 둔 상태"를 말해요. against the chart로 무엇과 대조했는지까지 밝혀 줘요.
    - 새 값: have + 목적어 + 과거분사(have her name confirmed)는 "이미 해 둔 상태"를 말해요. against the chart로 무엇과 대조했는지까지 밝혀 줘요.
- **order** [기타] 1↔2 교환이 자연스러움 — 2줄의 first가 오히려 맨 앞 줄처럼 읽힘('Confirm her NPO status and last vitals first. Give me the SBAR…'). 3줄 Now는 앞 줄을 가리키지 않음
  - 2줄 "Confirm her NPO status and last vitals first." → **"In that SBAR, confirm her NPO status and last vitals."** (ko: 그 SBAR에서 금식 상태와 최근 활력징후를 확인해 주세요 · note 확인 · icon check)
  - 3줄 "Now tell me her allergy history before we start." → **"After those, tell me her allergy history before we start."** (ko: 그다음 시작 전에 알레르기 이력을 말씀해 주세요 · note 이력 · icon pill)
  - 고친 뒤 네 줄: Give me the SBAR before she comes back. | In that SBAR, confirm her NPO status and last vitals. | After those, tell me her allergy history before we start. | Let me read all of that back to make sure I have it.
  - why → SBAR를 먼저 요청하고, 그 안에서 금식·활력을 확인한 뒤 알레르기 이력을 듣고, 마지막에 전부 되읽어요. that SBAR·those·all of that이 앞 줄을 가리켜 순서를 잡아 줘요.

### 1. SBAR 구조 인계
- **1.0** `Situation, background, assessment, recommendation.` — 상황, 배경, 평가, 권고입니다.  (모양 SS→SS)
  - 오답2 [정답둘] "상황, 이력, 평가, 권고입니다." — '상황, 이력, 평가, 권고' — SBAR의 B(배경)가 곧 병력·이력이라 '이력'은 '배경'과 같은 뜻으로 읽힘. D1(권고→결과)은 뜻이 갈려 통과
    - 새 값: **"목적, 배경, 평가, 권고입니다."**
- **1.1** `I'll give you each part in order.` — 각 부분을 순서대로 말씀드릴게요.  (모양 SS→FS)
  - 오답1 [안전] "중요한 부분만 순서대로 말씀드릴게요." — '중요한 부분만 순서대로' — 인계 범위를 '중요한 부분만'으로 좁힘. 그대로 말하면 항목이 빠짐(SBAR는 빠짐없이 넘기려는 틀)
    - 새 값: **"각 부분의 순서는 카드 뒷면에 있어요."**
- **1.2** `Stop me if you need me to expand any section.` — 어느 항목이든 더 자세히 필요하면 멈춰 세워 주세요.  (모양 SS→SS)
  - 오답1 [기타] "어느 항목이든 더 줄여야 하면 멈춰 세워 주세요." — '더 줄여야 하면' — expand의 반대말로 뒤집음(⑤)
    - 새 값: **"어느 항목이든 다시 들어야 하면 멈춰 세워 주세요."**
  - 빈칸 [기타] drain / sponge / section / label (정답 section) — drain·sponge·label — 'expand any sponge'처럼 뜻이 안 되는 말이라 읽기만 해도 걸러짐(파일럿 2). section 자리는 정답 아닌 말이 마땅치 않아 빈칸을 가르치는 말 expand로 옮김
    - 새 값: answer `expand` · staple / laminate / expand / erase
- **1.3** `The situation comes first, then background.` — 상황을 먼저 말하고 그다음 배경입니다.  (모양 SS→SS)
  - 빈칸 [기타] last / only / first / next (정답 first) — last는 'comes last, then background'로 뒤와 모순, only는 'comes only'가 비문이라 둘 다 모양으로 걸러짐
    - 새 값: answer `first` · second / third / first / fourth
- **1.4** `Let me know which section needs the most detail.` — 어느 항목에 가장 자세한 설명이 필요한지 알려 주세요.  (모양 SS→SS)
  - 오답1 [기타] "어느 항목에 가장 짧은 설명이 필요한지 알려 주세요." — '가장 짧은 설명' — 'the most detail'의 반대말로 뒤집음(⑤)
    - 새 값: **"어느 항목에 가장 시간이 많이 필요한지 알려 주세요."**
  - 빈칸 [기타] weight / speed / volume / detail (정답 detail) — speed·volume은 section과 엮이지 않아 걸러지고, weight는 '비중'으로 읽혀 'which section needs the most weight'가 맞을 수 있음
    - 새 값: answer `detail` · copies / signatures / stamps / detail
  - decoy [기타] `how long it runs` — how long it runs — 어느 청크 자리에도 안 들어감(두 청크를 함께 바꿔야 함)
    - 새 값: `which drain`
- **order** [기타] 3↔4 교환이 자연스러움 — 'Once I'm done, let me know…'를 시작 전에 미리 말해도 됨('Once I'm done, let me know which section… The situation comes first, so I'll start there.')
  - 4줄 "Once I'm done, let me know which section needs the most detail." → **"Now that you've heard all four, which section needs the most detail?"** (ko: 네 부분을 다 들으셨으니 어느 항목에 가장 자세한 설명이 필요한가요 · note 요청 · icon magnify)
  - 고친 뒤 네 줄: Situation, background, assessment, recommendation. | I'll give you each part in that order. | The situation comes first, so I'll start there. | Now that you've heard all four, which section needs the most detail?
  - why → 틀을 먼저 알리고, 그 순서대로 하겠다고 한 뒤 상황부터 시작하고, 네 부분을 다 들은 뒤 더 필요한 곳을 물어요. that order·there·all four가 앞 줄을 가리켜 순서를 잡아 줘요.

### 2. 알레르기·금식 인계
- **2.2** `Any changes to her allergy list today?` — 오늘 알레르기 목록에 변동이 있나요?  (모양 SS→SF)
  - 오답1 [안전] "오늘 알레르기 목록을 누가 바꿨나요?" — '누가 바꿨나요' — 변동 여부를 묻는 확인 질문을 다른 질문(누가)으로 바꿈 — 묶음 7 기준 '확인 질문을 다른 질문으로'(빠뜨린 확인)
    - 새 값: **"이번 주에 알레르기 목록에 변동이 있었나요?"**
  - 오답2 [안전] "오늘 알레르기 목록은 어디에 있나요?" — '어디에 있나요' — 같은 이유. 목록 위치만 묻고 변동 확인이 빠짐
    - 새 값: **"알레르기는 인계 때마다 다시 물어요."**
- **2.3** `Make sure the allergy band matches the list.` — 알레르기 밴드가 목록과 일치하는지 확인하세요.  (모양 PF→PF)
  - 오답2 [기타] "알레르기 밴드는 목록과 같은 색이에요." — '밴드는 목록과 같은 색이에요' — 목록에는 색이 없어 말이 안 됨(읽기만 해도 걸러짐)
    - 새 값: **"알레르기 밴드는 병원에서 보통 빨간색이에요."**
  - 빈칸 [기타] covers / leaves / cuts / matches (정답 matches) — leaves·cuts는 밴드·목록과 뜻이 안 돼 걸러지고, covers는 '목록을 다 담다'로 읽혀 맞을 수 있음
    - 새 값: answer `matches` · contradicts / replaces / overrides / matches
- **2.4** `Let's update the chart if anything changed overnight.` — 밤사이 바뀐 게 있으면 차트를 갱신해요.  (모양 SS→SS)
  - 오답1 [안전] "밤사이 바뀐 게 있으면 차트를 확인해요." — '차트를 확인해요' — 갱신(기록) 대신 확인만 — 바뀐 알레르기·금식 내용이 기록에 남지 않음(기록 동작을 다른 동작으로)
    - 새 값: **"밤사이 바뀐 게 있으면 야간 간호사가 알려 줘요."**
- **order** [기타] 2↔3 교환이 자연스러움 — 'Two things first, …penicillin… Make sure the allergy band matches what we just said. The second is NPO…'로 읽어도 흐름이 맞음(3줄이 1줄만 가리킴)
  - 3줄 "Make sure the allergy band matches what we just said." → **"Any changes to both of those since she was admitted?"** (ko: 입원한 뒤로 그 두 가지에 변동이 있나요 · note 질문 · icon magnify)
  - 4줄 "Last, any changes to those since she was admitted?" → **"Either way, make sure her allergy band matches the final list."** (ko: 어느 쪽이든 알레르기 밴드가 최종 목록과 맞는지 확인하세요 · note 확인 · icon check)
  - 고친 뒤 네 줄: Two things first, she's allergic to penicillin, no latex issues. | The second is NPO since midnight, confirmed with the patient. | Any changes to both of those since she was admitted? | Either way, make sure her allergy band matches the final list.
  - why → 알레르기를 먼저, 금식을 두 번째로 알린 뒤 그 두 가지에 변동이 있는지 묻고, 답이 어떻든 밴드가 최종 목록과 맞는지 확인하며 닫아요. second·both of those·Either way가 앞 줄에 매여요.

### 3. 수술 부위·동의 인계
- **3.0** `The consent reads left knee, and the site is marked.` — 동의서에는 왼쪽 무릎이라고 적혀 있고 부위 표시도 돼 있어요.  (모양 SS→SS)
  - 빈칸 [정답둘] signed / cleaned / shaved / marked (정답 marked) — signed — 부위 표시를 집도의 이니셜로 하는 곳이 많아('sign your site') 'the site is signed'도 맞음(묶음 7 1.0과 같은 판정)
    - 새 값: answer `marked` · closed / stapled / splinted / marked
  - why [기타] — '두 서류가 같다는 점' — 부위 표시는 서류가 아니라 피부의 표시라 사실과 다름
    - 원래: 한 문장에 consent가 읽는 내용과 site가 표시된 상태를 함께 말해 두 서류가 같다는 점을 알려요. reads는 문서에 적힌 내용을 말해요.
    - 새 값: 동의서 내용(reads left knee)과 피부의 부위 표시를 한 문장에 함께 말해 둘이 맞는다는 점을 알려요. reads는 문서에 적힌 내용을 말할 때 써요.
- **3.1** `Confirm the mark matches the consent and the schedule.` — 표시가 동의서와 일정표와 일치하는지 확인하세요.  (모양 PF→PF)
  - 오답1 [기타] "표시가 동의서와 일치하는지 확인하러 일정표를 가져오세요." — '확인하러 일정표를 가져오세요' — 정답에 없는 '~러' 표지(오답에만 5칸). 앞 단계는 남기되 표지 없는 관형절로('~기 전에'는 W19 상한)
    - 새 값: **"표시와 동의서에 맞춰 볼 일정표를 뽑아 올게요."**
- **3.4** `The site marking has to match what's on the schedule.` — 부위 표시는 일정표와 일치해야 해요.  (모양 SS→SS)
  - 오답1 [안전] "부위 표시는 일정표에 적어 두어야 해요." — '일정표에 적어 두어야 해요' — 일치 규칙을 '적어 두기'로 바꿔 대조가 빠짐(확인 동작을 기록으로)
    - 새 값: **"부위 표시는 소독 뒤에도 보여야 해요."**
  - 빈칸 [기타] erase / shave / match / cover (정답 match) — erase·shave는 'has to shave what's on the schedule'처럼 뜻이 안 돼 걸러지고, cover는 '일정표 내용을 다 담다'로 읽혀 맞을 수 있음
    - 새 값: answer `match` · change / replace / match / override

### 4. 활력·검사 인계
- **4.1** `Hemoglobin and coags are within range.` — 혈색소와 응고 수치가 정상 범위예요.  (모양 SF→SF)
  - 빈칸 [기타] above / near / within / past (정답 within) — near·past는 range와 붙지 않아(near range·past range) 연어로 걸러짐. above는 값만 다른 반대 방향이라 통과
    - 새 값: answer `within` · above / below / within / outside
- **4.2** `Type and screen is on file.` — 타입 앤 스크린 검사는 기록돼 있어요.  (모양 SS→SF)
  - 오답2 [정답둘] "타입 앤 스크린 검사는 혈액은행에 있어요." — '혈액은행에 있어요' — on file(혈액은행에 유효한 검체·결과가 있음)과 같은 뜻
    - 새 값: **"타입 앤 스크린 검사는 3일 동안 유효해요."**
- **4.3** `Let me flag that her hemoglobin is a little low.` — 혈색소 수치가 조금 낮다는 걸 표시할게요.  (모양 SS→FS)
  - 오답1 [정답둘] "혈색소 수치가 조금 낮다는 걸 알려 드릴게요." — '알려 드릴게요' — 말로 하는 'Let me flag that…'은 '짚어 알리다'라 ko(표시할게요)보다 오히려 이쪽이 실제 뜻에 가까움
    - 새 값: **"혈색소 수치가 조금 낮은 건 어제부터예요."**
  - 빈칸 [정답둘] low / high / off / late (정답 low) — off — 'a little off'(조금 비정상)는 low에도 맞는 말
    - 새 값: answer `low` · low / high / late / old
- **4.4** `Coags came back a bit prolonged, so I noted it.` — 응고 수치가 조금 길게 나와서 기록해 뒀어요.  (모양 SS→FS)
  - 오답1 [안전] "응고 수치가 조금 길게 나와서 알려 뒀어요." — '알려 뒀어요' — 기록만 한 것을 '알렸다'로 바꿈. 받는 쪽은 이미 의사에게 보고됐다고 여김(잘못된 안심)
    - 새 값: **"응고 수치가 조금 길게 나온 건 재검 결과예요."**
  - 빈칸 [기타] prolonged / shortened / stable / clear (정답 prolonged) — stable·clear는 'a bit stable'처럼 응고 수치와 안 붙어 걸러짐
    - 새 값: answer `prolonged` · prolonged / shortened / delayed / clotted

### 5. 인계 기록 작성
- **5.0** `I'll chart what we handed off and when.` — 무엇을 언제 인계했는지 차트에 기록할게요.  (모양 SS→FS)
  - 오답1 [안전] "무엇을 누구에게 인계했는지 차트에 기록할게요." — '누구에게 인계했는지' — 기록 항목(언제)을 다른 항목으로 — 인계 시각이 기록에서 빠짐(묶음 7 기준: 기록 항목 바꾸기)
    - 새 값: **"인계 기록은 다음 근무조가 이어서 읽어요."**
- **5.1** `Note who gave and who received the report.` — 누가 주고 누가 받았는지 기록하세요.  (모양 SS→FF)
  - 오답1 [안전] "누가 주고 누가 받았는지 말씀하세요." — '말씀하세요' — 기록 지시를 '말하기'로 바꿈 — 기록이 남지 않음
    - 새 값: **"기록 양식은 병원마다 조금씩 달라요."**
  - 오답2 [안전] "누가 주고 언제 받았는지 기록하세요." — '언제 받았는지' — 기록 항목(받은 사람)을 다른 항목으로
    - 새 값: **"받은 사람도 기록 끝에 서명해요."**
- **5.2** `Anything verbal also goes in the record.` — 구두로 전달한 것도 기록에 남습니다.  (모양 SS→FF)
  - 오답1 [안전] "문서로 전달한 것도 기록에 남습니다." — '문서로 전달한 것도' — verbal을 written으로 뒤집어 '말로 전한 것도 기록한다'는 요점이 빠짐(기록 대상 바꾸기·⑤)
    - 새 값: **"구두 전달은 받는 쪽이 되읽어 확인해요."**
  - 오답2 [정답둘] "구두로 전달한 것도 인계서에 남습니다." — '인계서에 남습니다' — 인계서도 기록이라 '기록에 남습니다'와 같은 뜻
    - 새 값: **"기록이 없으면 하지 않은 일로 봐요."**
  - 빈칸 [정답둘] written / verbal / printed / digital (정답 verbal) — written·printed·digital — 'Anything written also goes in the record'는 참인 말이라 넣어 읽어도 맞음
    - 새 값: answer `verbal` · personal / verbal / rumored / unrelated
- **5.3** `I'll note the exact time we handed her off.` — 정확한 인계 시각을 기록할게요.  (모양 SS→PF)
  - 오답1 [안전] "정확한 인계 장소를 기록할게요." — '인계 장소' — 기록 항목(시각)을 다른 항목으로
    - 새 값: **"인계 시각을 적으려고 시계를 맞춰요."**
  - 오답2 [안전] "정확한 인계 사유를 기록할게요." — '인계 사유' — 같은 이유
    - 새 값: **"인계는 보통 근무 교대 때 몰려요."**
  - 빈칸 [기타] usual / later / extra / exact (정답 exact) — later·extra는 'the later/extra time we handed her off'가 어색해 걸러짐
    - 새 값: answer `exact` · usual / planned / approximate / exact
- **5.4** `I'll write down who gave the report and who took it.` — 인계한 사람과 받은 사람을 적어 둘게요.  (모양 SS→FP)
  - 오답1 [안전] "인계한 사람과 받은 시각을 적어 둘게요." — '받은 시각' — 기록 항목(받은 사람)을 다른 항목으로
    - 새 값: **"인계 중에는 전화를 잠시 미뤄요."**
  - 오답2 [안전] "인계한 장소와 받은 장소를 적어 둘게요." — '인계한 장소와 받은 장소' — 기록 항목 둘을 모두 다른 항목으로(①도 어김)
    - 새 값: **"인계한 사람과 받은 사람을 적을 양식을 꺼낼게요."**
  - decoy [기타] `and where` — and where — 어느 청크 자리에도 안 들어감('who gave the report and where took it')
    - 새 값: `printed it`

### 6. 마취팀 인계 협조
- **6.0** `Let's confirm the airway plan and access together.` — 기도 유지 계획과 정맥 확보를 함께 확인해요.  (모양 PS→SF)
  - 오답1 [기타] "기도 유지 계획과 정맥 확보를 확인하려고 함께 모여요." — '확인하려고 함께 모여요' — 정답에 없는 '~려고' 표지(오답에만 2칸, 정답 0). 같은 틀에서 해 없는 세부(장소)만 바꿈
    - 새 값: **"기도 유지 계획과 정맥 확보를 침상 옆에서 확인해요."**
  - 오답2 [기타] "기도 유지 계획과 정맥 확보를 따로 확인해요." — '따로 확인해요' — together의 반대말로 뒤집음(⑤)
    - 새 값: **"기도 유지 계획은 입 벌린 정도로도 가늠해요."**
  - 빈칸 [정답둘] alone / twice / together / again (정답 together) — again — 'Let's confirm the airway plan and access again'은 그 자리에서 그대로 맞는 말. alone은 'Let's … alone'이 모순이라 걸러짐
    - 새 값: answer `together` · separately / remotely / together / silently
- **6.1** `Our allergy and NPO info should match.` — 알레르기와 금식 정보가 일치해야 해요.  (모양 SS→FS)
  - 오답1 [안전] "알레르기와 금식 정보를 같이 적어야 해요." — '같이 적어야 해요' — 일치 확인을 '함께 적기'로 바꿔 대조가 빠짐
    - 새 값: **"알레르기와 금식 정보는 점검표 맨 위 칸이에요."**
  - 빈칸 [기타] expire / vanish / repeat / match (정답 match) — expire·vanish·repeat — 정보와 엮이면 뜻이 안 되는 말이라 걸러짐
    - 새 값: answer `match` · differ / conflict / change / match
- **6.3** `Let's line up our stories before we go back.` — 돌아가기 전에 서로 말을 맞춰 둡시다.  (모양 SS→SS)
  - 빈칸 [정답둘] shifts / orders / stories / badges (정답 stories) — orders — 'line up our orders'(처방을 맞춰 두기)도 그 자리에서 맞는 일
    - 새 값: answer `stories` · shifts / badges / stories / carts
- **6.4** `I'll note the plan so anesthesia and nursing match.` — 간호와 마취 기록이 일치하도록 계획을 적어 둘게요.  (모양 SS→FS)
  - 오답1 [기타] "간호와 마취 인력이 맞도록 계획을 적어 둘게요." — '마취 인력이 맞도록' — 바꾼 자리(기록 → 인력)가 영어에 없어 들어서 가를 수 없음(③). en 'so anesthesia and nursing match'는 둘 다로 읽힘
    - 새 값: **"간호 기록과 마취 기록은 각자 따로 작성돼요."**
- **order** [기타] 1↔2 교환이 자연스러움 — 2줄 Now는 맨 앞에도 붙음('Now tell me the anesthetic plan… Let's confirm the airway plan…'). 2↔3도 3줄 it이 1줄 기도 계획을 가리키면 그대로 읽힘(3줄을 2줄의 '나머지'에 매어야 함)
  - 2줄 "Now tell me the anesthetic plan for my notes." → **"After that, tell me the rest of the anesthetic plan for my notes."** (ko: 그다음 제 기록을 위해 나머지 마취 계획을 알려 주세요 · note 요청 · icon pencil)
  - 3줄 "I'll note it so anesthesia and nursing match." → **"I'll note the rest too, so our records match."** (ko: 기록이 일치하도록 나머지도 적어 둘게요 · note 기록 · icon pencil)
  - 고친 뒤 네 줄: Let's confirm the airway plan and access together. | After that, tell me the rest of the anesthetic plan for my notes. | I'll note the rest too, so our records match. | With that written, let's line up our stories before we go back.
  - why → 기도·정맥 확보를 함께 확인한 뒤 나머지 마취 계획을 묻고, 나머지도 적어 기록을 맞춘 다음, 돌아가기 전에 서로 말을 맞추며 닫아요. After that·the rest too·that written이 앞 줄에 매여요.

### 7. OR→PACU 인계
- **7.0** `Situation, she's post-op lap chole, extubated and stable.` — 환자는 복강경 담낭절제술 수술 후이고, 발관했고 안정적이에요.  (모양 SS→SS)
  - 빈칸 [정답둘] sedated / admitted / extubated / prepped (정답 extubated) — sedated — 'post-op lap chole, sedated and stable'은 회복실에 막 온 환자(깨기 전, tagline 'before she wakes up')에 그대로 맞는 말
    - 새 값: answer `extubated` · intubated / admitted / extubated / prepped
- **7.1** `General anesthesia, estimated blood loss was minimal.` — 전신마취였고 예상 출혈량은 최소였어요.  (모양 SS→SS)
  - 오답2 [기타] "전신마취였고 예상 출혈량은 확정됐어요." — '예상 출혈량은 확정됐어요' — '예상'이 '확정'됐다는 말이 안 돼 읽기만 해도 걸러짐
    - 새 값: **"전신마취였고 출혈량은 거즈로 쟀어요."**
- **7.2** `Read back the drips and her last pain med.` — 투여 중인 약과 마지막 진통제를 되읽어 주세요.  (모양 PF→PF)
  - 빈칸 [정답둘] drips / labs / vitals / orders (정답 drips) — orders — 'Read back the orders'는 되읽기의 가장 대표적인 대상이라 그 장면에서 맞음(labs·vitals는 ko와 갈리고 값 문장이라 통과)
    - 새 값: answer `drips` · drips / labs / vitals / drapes
- **7.3** `She's stable and breathing well on room air.` — 환자는 안정적이고 실내 공기로 잘 호흡하고 있어요.  (모양 SS→SS)
  - 빈칸 [정답둘] stable / asleep / awake / quiet (정답 stable) — asleep — 회복실 도착 직후(깨기 전) 환자에게 'She's asleep and breathing well on room air'가 그대로 맞음
    - 새 값: answer `stable` · stable / febrile / awake / unstable
- **7.4** `Confirm the pain med dose and the last time given.` — 진통제 용량과 마지막 투여 시각을 확인하세요.  (모양 PF→PF)
  - 오답1 [안전] "용량과 시각을 확인하러 약장으로 가세요." — '확인하러 약장으로 가세요' — 인계 도중 받는 간호사를 약장으로 보냄(환자 곁을 떠남), 확인 위치도 인계자 → 약장으로 바뀜. ①도 두 군데(진통제·마지막 투여 빠짐), '~러' 표지
    - 새 값: **"용량과 투여 시각을 확인할 화면을 띄워 주세요."**
  - 빈칸 [정답둘] route / brand / dose / weight (정답 dose) — route — 진통제 투여 경로 확인도 그 자리에서 맞는 확인
    - 새 값: answer `dose` · color / brand / dose / price

### 8. PACU→병동 인계
- **8.0** `She met discharge criteria from PACU.` — 회복실 퇴실 기준을 충족했어요.  (모양 SS→SF)
  - 오답2 [안전] "수술실 퇴실 기준을 충족했어요." — '수술실 퇴실 기준을 충족했어요' — 판단 기준(회복실 퇴실 기준)을 다른 단계 기준으로 바꿈 — 병동으로 보낼 근거가 아닌 것을 근거처럼 말함(TASK 3 판단 기준 바꾸기, 잘못된 안심)
    - 새 값: **"회복실 퇴실 기준은 점수로 매겨요."**
- **8.1** `Pain's controlled, last dose was thirty minutes ago.` — 통증은 조절되고 있고 마지막 투여는 30분 전이에요.  (모양 SS→SF)
  - 오답1 [정답둘] "통증은 줄고 있고 마지막 투여는 30분 전이에요." — '통증은 줄고 있고' — controlled(조절되고 있음)와 뜻이 붙어 있어 들은 사람도 고를 수 있음
    - 새 값: **"통증 점수는 매시간 재고 있고 마지막 투여는 30분 전이에요."**
  - 오답2 [안전] "통증은 조절되고 있고 마지막 확인은 30분 전이에요." — '마지막 확인은 30분 전' — 인계 수치(마지막 투여 시각)를 '마지막 확인 시각'으로 바꿈 — 받는 쪽이 투약 간격을 모름(중복 투여 위험)
    - 새 값: **"다음 진통제는 처방된 투여 간격을 꼭 지켜서 줘요."**
- **8.2** `Here are her lines, drains, and activity orders.` — 라인, 배액관, 활동 지시사항이에요.  (모양 SS→SF)
  - 오답1 [정답둘] "라인, 배액관, 활동 지시를 챙겼어요." — '챙겼어요' — 'Here are…'(건네며 나열)와 뜻이 거의 같고, 바꾼 자리가 영어에서 들리지 않음(③)
    - 새 값: **"라인, 배액관, 활동 지시사항을 찾는 중이에요."**
  - 오답2 [정답둘] "라인, 배액관, 활동 지시를 가져왔어요." — '가져왔어요' — 같은 이유('여기 가져왔어요' = Here are)
    - 새 값: **"라인과 배액관에는 꽂은 날짜를 써요."**
- **8.3** `Her pain is controlled without needing anything extra.` — 추가 처치 없이 통증이 잘 조절되고 있어요.  (모양 SS→SF)
  - 오답1 [정답둘] "추가 처치 없이 통증이 점점 줄고 있어요." — '통증이 점점 줄고 있어요' — controlled와 뜻이 붙어 있음(8.1 D1과 같은 틀 되풀이)
    - 새 값: **"추가 처치 없이 통증이 잘 조절되는지 지켜봐요."**
  - 오답2 [정답둘] "추가 처치 없이 통증이 계속 조절되고 있어요." — '계속 조절되고 있어요' — '계속'만 더한 말이라 정답과 같은 뜻
    - 새 값: **"추가 진통제는 필요시로 걸려 있어요."**
  - 빈칸 [기타] extra / urgent / sterile / heavy (정답 extra) — sterile·heavy — 'without needing anything sterile/heavy'는 통증 조절과 엮이지 않아 걸러짐
    - 새 값: answer `extra` · extra / urgent / surgical / written
  - decoy [정답둘] `any help` — any help — 'Her pain is controlled without needing any help'는 ko(추가 처치 없이)와 뜻이 겹침
    - 새 값: `any paperwork`
- **8.4** `The activity order says ambulate with assistance today.` — 활동 지시는 오늘 부축해서 걷는 거예요.  (모양 SS→FF)
  - 오답1 [안전] "활동 지시는 오늘 침대에서 쉬는 거예요." — '침대에서 쉬는 거예요' — 활동 지시 내용을 침상 안정으로 바꿈(지시·처치 바꿔치기 — 조기 보행이 빠짐)
    - 새 값: **"처음 걸을 때는 어지러운지 살펴요."**
  - 오답2 [안전] "활동 지시는 오늘 부축해서 서는 거예요." — '부축해서 서는 거예요' — 같은 이유(걷기 → 서기)
    - 새 값: **"활동 지시는 차트 지시란에 있어요."**
  - 빈칸 [기타] sleep / ambulate / read / wait (정답 ambulate) — read — 'says read with assistance'는 활동 지시와 무관해 걸러짐(sleep·wait는 값만 다른 오답이라 통과)
    - 새 값: answer `ambulate` · sleep / ambulate / lift / wait

### 9. 집도의 술중 소견 인계
- **9.1** `Any complications I should pass along?` — 제가 전달해야 할 합병증이 있나요?  (모양 SS→SS)
  - 빈칸 [정답둘] instructions / medications / restrictions / complications (정답 complications) — instructions·medications·restrictions — 집도의에게 '전달할 지시·약·제한 사항이 있나요?'는 그 자리에서 모두 맞는 질문(저작자 지적 타당). 이 자리는 정보 명사면 다 맞아 임상과 무관한 말로
    - 새 값: answer `complications` · rumors / greetings / congratulations / complications
- **9.2** `I'll include that in the PACU handoff.` — 회복실 인계에 그 내용을 포함시킬게요.  (모양 SS→FP)
  - 오답1 [안전] "회복실 기록에 그 내용을 포함시킬게요." — '회복실 기록에 포함시킬게요' — 인계(말로 전함)를 기록으로 바꿈 — 회복실 간호사가 합병증을 듣지 못함
    - 새 값: **"합병증은 회복실에서도 다시 생겨요."**
  - 오답2 [기타] "회복실 인계에 그 내용을 다시 읽어 드릴게요." — '회복실 인계에 그 내용을 다시 읽어 드릴게요' — '인계에 … 읽어 드리다'가 비문
    - 새 값: **"회복실 인계에 넣을 그 내용을 메모해 둘게요."**
- **9.4** `I'll pass the key findings straight to the PACU nurse.` — 핵심 소견을 회복실 간호사에게 바로 전달할게요.  (모양 SS→FS)
  - 오답1 [안전] "핵심 소견을 회복실 간호사에게 차트로 전달할게요." — '차트로 전달할게요' — 바로(직접) 말로 전하는 것을 차트로 — 핵심 소견이 늦게 닿음(9.2 D1과 같은 이유)
    - 새 값: **"핵심 소견은 회복실 간호사가 되읽어 확인해요."**
  - 오답2 [안전] "핵심 소견을 회복실 간호사에게 바로 물어볼게요." — '바로 물어볼게요' — 전달(말하기)을 묻기로 뒤집음 — 소견이 전해지지 않음(묶음 7 17.5 '말하기 → 묻기')
    - 새 값: **"핵심 소견을 회복실 간호사에게 순서대로 전달할게요."**
- **order** [기타] 2↔3 교환이 자연스러움('What were the key findings? I'll include that in the PACU handoff. Any complications among those…?'). 4줄 'Once it's in the handoff'는 인계에 넣는 것과 회복실 간호사에게 전하는 것을 따로 떼어 논리가 어긋남
  - 3줄 "I'll include that in the PACU handoff." → **"Either way, I'll include that answer in the PACU handoff."** (ko: 어느 쪽이든 그 답을 회복실 인계에 넣을게요 · note 포함 · icon speech)
  - 4줄 "Once it's in the handoff, I'll pass the key findings straight to the PACU nurse." → **"With that included, I'll pass the key findings straight to the PACU nurse."** (ko: 그걸 넣어서 핵심 소견을 회복실 간호사에게 바로 전달할게요 · note 전달 · icon speech)
  - 고친 뒤 네 줄: What were the key intraoperative findings? | Any complications among those I should pass along? | Either way, I'll include that answer in the PACU handoff. | With that included, I'll pass the key findings straight to the PACU nurse.
  - why → 핵심 소견을 묻고, 그중 합병증을 물은 뒤, 답이 어떻든 인계에 넣고, 그걸 담아 회복실 간호사에게 바로 전해요. among those·Either way·that included가 앞 줄에 매여요.

### 10. 이식물·기기 정보 인계
- **10.0** `Here's the implant type, size, and lot number.` — 이식물 종류, 크기, 로트번호예요.  (모양 SS→SF)
  - 오답2 [기타] "이식물 종류, 크기는 확인했어요." — '이식물 종류, 크기는 확인했어요' — 로트번호를 빼고 동사도 바꿔 두 군데를 바꿈(①)
    - 새 값: **"로트번호는 상자 스티커에 있어요."**
- **10.1** `The device card goes in her permanent record.` — 기기 카드는 영구 기록에 들어가요.  (모양 SS→SS)
  - 오답2 [기타] "기기 카드는 임시 기록에 들어가요." — '임시 기록' — permanent의 반대말로 뒤집음(⑤)
    - 새 값: **"포장 스티커는 영구 기록에 들어가요."**
- **10.2** `Note the manufacturer for future imaging.` — 향후 영상 촬영을 위해 제조사를 기록하세요.  (모양 SS→SS)
  - 오답1 [안전] "향후 영상 촬영을 위해 제조사를 문의하세요." — '제조사를 문의하세요' — 기록 지시를 문의로 바꿈 — 제조사가 기록에 남지 않으면 나중 MRI 때 기기 안전 여부를 확인할 수 없음
    - 새 값: **"향후 재수술을 위해 제조사를 기록하세요."**
- **10.3** `Confirm the lot number matches the device card.` — 로트번호가 기기 카드와 일치하는지 확인하세요.  (모양 PF→PF)
  - 오답1 [안전] "로트번호를 기기 카드와 확인하기 전에 포장을 열어 주세요." — '확인하기 전에 포장을 열어 주세요' — 이식물은 확인한 뒤에 연다(잘못 연 이식물은 되돌릴 수 없음) — 순서를 뒤집은 지시
    - 새 값: **"로트번호를 기기 카드와 대조할 스티커를 떼 주세요."**
- **10.4** `I'll chart the implant size for the permanent record.` — 이식물 크기를 영구 기록에 남길게요.  (모양 FS→FP)
  - 오답2 [안전] "이식물 크기를 환자에게 알려 줄게요." — '환자에게 알려 줄게요' — 기록(영구 기록에 남김)을 환자에게 말하기로 바꿈 — 크기가 기록에 남지 않음
    - 새 값: **"이식물 크기를 영구 기록에 남길 칸을 열게요."**
  - 빈칸 [정답둘] brand / size / model / color (정답 size) — brand·model — 이식물 상표·모델도 영구 기록에 남기는 항목이라 넣어 읽어도 맞음
    - 새 값: answer `size` · color / size / price / weight

### 11. 계수·검체 결과 인계
- **order** [안전] 임상 순서 — 4줄이 이미 병리과로 간(3줄) 검체의 라벨을 의뢰서와 맞춰 보라고 함. 라벨·의뢰서 대조는 검체가 방을 나가기 전에 함(AORN 검체 관리)
  - 3줄 "After the count, the specimen went to pathology, labeled and logged." → **"Separately, the specimen label matched the requisition."** (ko: 그와 별개로 검체 라벨은 의뢰서와 일치했어요 · note 대조 · icon check)
  - 4줄 "Make sure the label on that specimen matches the requisition." → **"With that confirmed, it went to pathology, labeled and logged."** (ko: 그게 확인된 뒤 검체는 라벨이 붙고 기록된 채 병리과로 갔어요 · note 검체 · icon lab)
  - 고친 뒤 네 줄: We counted the sponges and needles twice. | So the final count is correct, times two. | Separately, the specimen label matched the requisition. | With that confirmed, it went to pathology, labeled and logged.
  - why → 두 번 센 사실을 말하고, 그래서 최종 계수가 맞다고 보고한 뒤, 검체 라벨이 의뢰서와 맞았음을 알리고, 그게 확인된 뒤 병리과로 보냈다고 닫아요. 라벨 대조는 검체가 방을 나가기 전에 해요.

### 12. 통역 통한 인계 확인
- **12.1** `Ask her to confirm the surgery and site.` — 수술과 부위를 확인해 달라고 물어보세요.  (모양 PF→PF)
  - decoy [기타] `and date` — and date — 어느 청크 자리에도 안 들어감('Ask her to confirm and date')
    - 새 값: `the room number`
- **12.2** `Have her repeat it back through the interpreter.` — 통역사를 통해 다시 말해 보도록 하세요.  (모양 SS→SS)
  - 빈칸 [기타] repeat / draw / erase / spell (정답 repeat) — draw·erase — 'draw/erase it back'은 뜻이 안 돼 걸러짐
    - 새 값: answer `repeat` · repeat / hand / send / bring
- **12.3** `Let the interpreter know we need her allergy history too.` — 통역사에게도 알레르기 이력이 필요하다고 알려 주세요.  (모양 SS→SS)
  - 빈칸 [정답둘] surgical / dental / vaccine / allergy (정답 allergy) — surgical·dental — 수술 전 수술력·치아 상태도 실제로 묻는 항목이라 '…need her surgical history too'가 그 장면에서 맞음
    - 새 값: answer `allergy` · employment / travel / vaccine / allergy
- **12.4** `Ask her to say the surgery site back to us.` — 수술 부위를 다시 말해 보라고 해 주세요.  (모양 SS→SS)
  - 빈칸 [정답둘] date / site / time / name (정답 site) — name — 'say the surgery name back'(수술명 되말하기)은 12.1(수술과 부위 확인)과 같은 확인이라 그 장면에서 맞음
    - 새 값: answer `site` · date / site / room / bill

### 13. 인계 중 정보 누락 확인
- **13.0** `There's a gap, no mention of her blood thinners.` — 빠진 부분이 있어요, 혈액희석제 언급이 없어요.  (모양 SS→SS)
  - 빈칸 [기타] typo / gap / label / page (정답 gap) — label·page — 'There's a label/page, no mention of…'는 뜻이 안 돼 걸러짐
    - 새 값: answer `gap` · typo / gap / glitch / conflict
- **13.1** `When was the last dose held?` — 마지막 용량은 언제 보류됐나요?  (모양 SS→FF)
  - 오답1 [안전] "마지막 용량은 누가 보류했나요?" — '누가 보류했나요' — 보류 시점을 묻는 확인 질문을 다른 질문으로 — 항응고제 마지막 투여 시점(수술 출혈·부위마취 판단의 근거)이 빠짐
    - 새 값: **"항응고제는 약마다 끊는 날짜가 달라요."**
  - 오답2 [안전] "마지막 용량은 얼마였나요?" — '얼마였나요' — 같은 이유(시점 → 용량)
    - 새 값: **"재개 시점은 수술 뒤에 정해요."**
- **13.2** `Let's not proceed until that's clarified.` — 그게 확실해질 때까지 진행하지 맙시다.  (모양 SS→FF)
  - 오답1 [안전] "그게 기록될 때까지 진행하지 맙시다." — '기록될 때까지 진행하지 맙시다' — 멈춤을 푸는 조건을 '확실해질 때'에서 '기록될 때'로 — 확인 없이 적기만 하면 진행
    - 새 값: **"부위마취는 응고 수치가 받쳐 줘야 가능해요."**
  - 오답2 [안전] "그게 확실해질 때까지 서명하지 맙시다." — '서명하지 맙시다' — 멈춤 범위를 서명으로 좁힘 — 진행은 해도 되는 말이 됨
    - 새 값: **"보류 중에는 그 사유를 팀 전체에 알려요."**
  - 빈칸 [안전] clarified / charted / signed / scanned (정답 clarified) — charted·signed·scanned — 넣어 읽으면 'Let's not proceed until that's charted'(적기만 하면 진행) — 확인 없이 진행하는 지시. 이 자리는 어떤 과거분사를 넣어도 '그것만 되면 진행'이 되어 빈칸을 proceed로 옮김(넣어 읽어도 진행하라는 말이 되지 않는 동사로)
    - 새 값: answer `proceed` · proceed / leave / relax / celebrate
  - decoy [안전] `she's sedated` — she's sedated — 조립하면 'Let's not proceed until she's sedated' — 진정만 되면 항응고제 확인 없이 진행
    - 새 값: `Let's not leave`
- **13.3** `I don't see her anticoagulation mentioned anywhere.` — 항응고제에 대한 언급이 어디에도 안 보여요.  (모양 SS→SF)
  - 오답2 [정답둘] "항응고제에 대한 이력이 어디에도 안 보여요." — '항응고제에 대한 이력이 어디에도 안 보여요' — '언급이 안 보인다'와 같은 뜻
    - 새 값: **"항응고제 여부는 인계 때 꼭 묻는 항목이에요."**
- **13.4** `Let's call and fill the gap before we proceed.` — 진행하기 전에 전화해서 빈 부분을 채웁시다.  (모양 SS→SF)
  - 오답1 [안전] "진행하기 전에 전화해서 빈 부분을 알립시다." — '전화해서 빈 부분을 알립시다' — 채우기 대신 알리기만 하고 '진행하기 전에'가 그대로라 알리고 나면 진행하는 말이 됨
    - 새 값: **"진행하기 전에 문자로 빈 부분을 채웁시다."**
  - 오답2 [안전] "진행하기 전에 전화해서 빈 부분을 요약합시다." — '빈 부분을 요약합시다' — 같은 이유(요약하고 진행)
    - 새 값: **"빈 부분은 채운 사람 이름과 함께 적어요."**
  - 빈칸 [안전] hide / fill / tear / count (정답 fill) — hide — 넣어 읽으면 '빈 부분을 덮어 두고 진행하자'(W21 무시·숨김 계열). tear·count는 'tear/count the gap'이 뜻이 안 돼 걸러짐. fill 자리는 다른 동사를 넣으면 거의 다 '빈 부분을 두고 진행'이 되어 빈칸을 proceed로 옮김(13.2와 정답이 같아 겹치면 수정 담당이 13.2를 다른 말로 바꿔도 됨)
    - 새 값: answer `proceed` · leave / proceed / chart / break
- **order** [안전] 4줄 'Until that call is done, let's not proceed' — 멈춤을 푸는 조건이 '확실해질 때'(13.2)에서 '통화가 끝날 때'로 바뀜 — 통화로 풀리지 않아도 진행할 수 있게 읽힘(TASK 10 시간 묶음)
  - 4줄 "Until that call is done, let's not proceed." → **"Until that call clears it up, let's not proceed."** (ko: 그 통화로 확실해질 때까지 진행하지 맙시다 · note 보류 · icon siren)
  - 고친 뒤 네 줄: I don't see her anticoagulation mentioned anywhere. | That's a gap, so when was the last dose held? | Let's call and fill that gap now. | Until that call clears it up, let's not proceed.
  - why → 항응고제 언급이 없다고 알리고, 빈 부분이라 짚으며 마지막 보류 시점을 묻고, 바로 전화로 채우자고 한 뒤, 그 통화로 확실해질 때까지 진행하지 않아요. That·that gap·that call이 앞 줄에 매여요.

### 14. 다과 인계 우선순위
- **14.0** `The unstable patient's handoff goes first.` — 불안정한 환자의 인계가 먼저예요.  (모양 SS→SF)
  - 오답2 [기타] "불안정한 환자의 인계가 오래 걸려요." — '인계가 오래 걸려요' — D1 '인계가 길어요'와 같은 뜻이라 둘이 함께 걸러짐(④)
    - 새 값: **"불안정한 환자의 인계는 침상 옆에서 해요."**
- **14.1** `Let's stagger these so nothing gets rushed.` — 서두르지 않도록 시차를 둡시다.  (모양 SS→SS)
  - 빈칸 [정답둘] missed / lost / rushed / dropped (정답 rushed) — missed·lost·dropped — 'so nothing gets missed/lost/dropped'는 시차를 두는 참인 목적이라 셋 다 그 장면에서 맞음. 이 자리는 부정적 결과 낱말이면 다 맞아 빈칸을 가르치는 말 stagger로 옮김
    - 새 값: answer `stagger` · stack / merge / stagger / shuffle
- **14.2** `Who can take the routine transfer?` — 일반 전동은 누가 맡을 수 있나요?  (모양 SS→SS)
  - 빈칸 [기타] cancel / take / weigh / fix (정답 take) — weigh — 'Who can weigh the routine transfer?'는 뜻이 안 돼 걸러짐(fix도 어색)
    - 새 값: answer `take` · cancel / take / bill / insure
- **14.3** `The most unstable patient's report goes first, always.` — 가장 불안정한 환자의 보고가 항상 먼저예요.  (모양 SS→SS)
  - 빈칸 [기타] report / badge / roster / bill (정답 report) — badge·roster·bill — 'patient's badge/roster goes first'는 뜻이 안 돼 걸러짐
    - 새 값: answer `report` · report / discharge / bath / billing
  - decoy [기타] `, this week` — , this week — 조립하면 '…goes first, this week' — 예외 없는 원칙(always)을 기간으로 한정하는 말이 됨(TASK 10 '그동안만')
    - 새 값: `, alphabetically`

### 15. 응급 이송 신속 인계
- **15.0** `Situation, unstable post-op, heading to the ICU now.` — 상황: 불안정한 수술 후 환자, 지금 중환자실로 이동해요.  (모양 SS→FS)
  - 오답1 [정답둘] "배경: 불안정한 수술 후 환자, 지금 중환자실로 이동해요." — '배경: 불안정한 수술 후 환자…' — 머리 라벨만 바꾸고 임상 내용은 정답과 똑같아 뜻이 같음(저작자 질문: 15.0은 뜻 차이가 거의 없음)
    - 새 값: **"응급 이송 중에는 모니터와 산소를 같이 옮겨요."**
  - decoy [안전] `, waiting on a bed` — , waiting on a bed — 조립하면 'Situation, unstable post-op, waiting on a bed now' — 불안정 환자 이송이 병상 대기로 늦어지는 말
    - 새 값: `, heading to CT`
- **15.1** `Active drips, secured airway, two units hung.` — 투여 중인 약물이 있고, 기도를 확보했고, 두 팩이 걸려 있어요.  (모양 SS→SF)
  - 오답1 [안전] "투여 중인 약물이 있고, 기도를 확보했고, 두 팩이 준비돼 있어요." — '두 팩이 준비돼 있어요' — 걸려 들어가는 혈액을 '준비된(남은) 혈액'으로 바꿈 — 받는 쪽은 예비 혈액이 두 팩 있다고 여김(잘못된 안심 — 대량 출혈 때 추가 요청이 늦어짐)
    - 새 값: **"투여 중인 약물이 있고, 기도를 확보했고, 두 팩을 기다리고 있어요."**
  - 오답2 [안전] "투여 중인 약물이 있고, 기도를 확보했고, 두 팩이 남아 있어요." — '두 팩이 남아 있어요' — 같은 이유
    - 새 값: **"수혈 중인 환자는 이송하는 동안에도 활력징후를 자주 재요."**
- **15.2** `Read back the critical items only.` — 중요한 항목만 되읽어 주세요.  (모양 PF→PF)
  - 빈칸 [안전] routine / critical / minor / extra (정답 critical) — routine·minor·extra — 넣어 읽으면 'Read back the routine items only' — 위기 이송에서 중요한 항목은 되읽지 않는 지시. 빈칸을 가르치는 말 Read로 옮김
    - 새 값: answer `Read` · Hand / Read / Give / Send
  - decoy [기타] `the long list` — the long list — 조립하면 'Read back the long list only' — 응급 이송에서 긴 목록을 되읽어 이동이 늦어지는 말
    - 새 값: `first`
- **15.3** `She's unstable, so we're moving now, not later.` — 환자가 불안정해서 나중이 아니라 지금 바로 이동해요.  (모양 SS→SS)
  - 빈칸 [정답둘] now / here / again / early (정답 now) — early — 'moving early, not later'는 now와 같은 뜻. here는 'not later'와 안 맞아 걸러짐. '…, not later' 앞에는 이른 시점 말이면 다 맞아 빈칸을 unstable로 옮김(stable은 반대 방향, allergic·fasting은 '그래서 지금 이동'의 이유가 못 됨)
    - 새 값: answer `unstable` · unstable / stable / allergic / fasting
- **15.4** `Just confirm the critical drips, skip the rest for now.` — 지금은 중요한 약물만 확인하고 나머지는 넘어가요.  (모양 SS→SF)
  - 오답2 [정답둘] "지금은 중요한 약물만 확인하고 나머지는 나중에 해요." — '나머지는 나중에 해요' — 'skip the rest for now'(지금은 넘어가요)와 같은 뜻
    - 새 값: **"중요한 약물은 펌프에 붙은 라벨로 바로 확인돼요."**
  - 빈칸 [기타] skip / fix / count / weigh (정답 skip) — weigh·fix — 'weigh/fix the rest for now'는 약물과 엮이지 않아 걸러짐
    - 새 값: answer `skip` · skip / count / bag / tag
- **order** [기타] 2↔3 교환이 자연스러움('Situation… She's unstable, so we're moving now, not later. Active drips, secured airway, two units hung. On the way, read back those critical items only.') — 3줄이 1줄과 같은 말(unstable·now)을 되풀이해 2줄에 매이지 않음. 저작자의 '이동 → 이동하는 동안 되읽기' 순서는 맞음
  - 3줄 "She's unstable, so we're moving now, not later." → **"With those running, we're moving now, not later."** (ko: 그것들을 단 채 나중이 아니라 지금 바로 이동해요 · note 이동 · icon siren)
  - 고친 뒤 네 줄: Situation, unstable post-op, heading to the ICU now. | Active drips, secured airway, two units hung. | With those running, we're moving now, not later. | On the way, read back those critical items only.
  - why → 상황을 짧게 알리고, 약물·기도·혈액 상태를 말한 뒤, 그것들을 단 채 바로 이동하고, 이동하는 동안 그 중요한 항목만 되읽게 해요. those running·On the way·those critical items가 앞 줄에 매여요.

### 16. 불안정 환자 인계
- **16.0** `Her pressure's labile, keep the pressor titrating.` — 혈압이 불안정하게 변동하니 승압제를 계속 조절하세요.  (모양 FF→FF)
  - 빈칸 [기타] steady / labile / flat / slow (정답 labile) — slow — 'Her pressure's slow'는 혈압과 안 붙어 걸러짐
    - 새 값: answer `labile` · steady / labile / charted / flat
- **16.1** `Let's not disconnect anything mid-report.` — 인계 도중에는 아무것도 연결 해제하지 맙시다.  (모양 SS→FF)
  - 오답1 [안전] "이송 도중에는 아무것도 연결 해제하지 맙시다." — '이송 도중에는' — 금지가 유효한 때를 이미 지난 이송으로 바꿈 — 지금(인계 중) 연결을 빼도 되는 말이 됨(금지 범위 바꾸기)
    - 새 값: **"연결을 빼면 승압제 투여가 끊길 수 있어요."**
  - 오답2 [안전] "인계 도중에는 아무것도 만지지 맙시다." — '아무것도 만지지 맙시다' — 금지를 넓혀 승압제 조절(16.0)·응급 처치까지 막는 말이 됨
    - 새 값: **"인계하는 중에도 펌프 경보가 울리면 바로 확인해요."**
- **16.2** `I'll stay until you're comfortable with her.` — 당신이 편안해질 때까지 함께 있을게요.  (모양 SS→SS)
  - 오답1 [안전] "당신이 도착할 때까지 함께 있을게요." — '당신이 도착할 때까지' — 곁을 지키는 끝 조건을 '받는 사람이 편해질 때'에서 '도착할 때'로 앞당김 — 불안정 환자를 받는 쪽이 준비되기 전에 떠남
    - 새 값: **"질문할 게 있으면 언제든 물어보세요."**
  - 빈칸 [안전] comfortable / impatient / available / frustrated (정답 comfortable) — available — 넣어 읽으면 'I'll stay until you're available' — 받는 쪽이 비기만 하면 떠나는 말(16.2 D1과 같은 이유). impatient·frustrated는 감정이라 통과
    - 새 값: answer `comfortable` · comfortable / impatient / bored / frustrated
- **16.4** `Don't disconnect any lines while she's this unstable.` — 이렇게 불안정한 동안에는 라인을 빼지 마세요.  (모양 SS→FS)
  - 오답1 [안전] "이렇게 불안정한 동안에는 라인을 닦지 마세요." — '라인을 닦지 마세요' — 금지 대상을 바꿔 라인 빼기 금지가 빠지고, 허브 소독(감염 예방)을 막는 지시가 됨
    - 새 값: **"라인마다 무엇이 들어가는지 이름표를 붙여요."**
  - 빈칸 [기타] chairs / lines / drapes / screens (정답 lines) — chairs·drapes·screens — 'disconnect any chairs/drapes'는 뜻이 안 돼 걸러짐(decoy도 any chairs). 이 장면의 연결된 것(모니터·펌프·리드)은 넣으면 정답이 되어 '연결을 끊다'와 붙는 장면 밖 말로
    - 새 값: answer `lines` · calls / lines / chargers / speakers

### 17. 인계 오류 환자 위험
- **17.0** `What you told me conflicts with her orders.` — 말씀하신 내용이 처방과 상충해요.  (모양 SS→SF)
  - 오답1 [안전] "말씀하신 내용은 방금 처음 들었어요." — '방금 처음 들었어요' — 처방과의 충돌을 짚는 말이 빠짐(위기에서 불일치 지적을 다른 말로)
    - 새 값: **"말씀하신 내용이 검사 결과와 상충해요."**
  - 오답2 [안전] "말씀하신 내용을 처방과 비교해요." — '처방과 비교해요' — 충돌을 말하는 대신 비교 중이라고만 함 — 지적이 늦어짐('보고 대신 다시 재기'와 같은 틀)
    - 새 값: **"처방 변경은 약국에도 전해져요."**
  - 빈칸 [기타] orders / wishes / lunch / schedule (정답 orders) — lunch — 'conflicts with her lunch'는 동떨어진 말
    - 새 값: answer `orders` · orders / wishes / insurance / schedule
- **17.1** `We can't proceed on mismatched information.` — 정보가 불일치하는 상태로는 진행할 수 없어요.  (모양 SS→SF)
  - 오답2 [안전] "정보가 불일치하는 상태로는 기록할 수 없어요." — '기록할 수 없어요' — 진행 금지를 기록 금지로 좁힘 — 진행은 해도 되는 말이 됨
    - 새 값: **"정보가 맞지 않으면 받는 쪽이 그 자리에서 먼저 짚어요."**
  - 빈칸 [정답둘] handwritten / verbal / unsigned / mismatched (정답 mismatched) — unsigned — 'We can't proceed on unsigned information'(서명 없는 처방으로는 진행 불가)은 참인 규칙이라 넣어 읽어도 맞음
    - 새 값: answer `mismatched` · handwritten / verbal / printed / mismatched
- **17.2** `Let's reconcile the chart before anything else.` — 다른 무엇보다 먼저 차트를 대조해서 맞춥시다.  (모양 SS→PF)
  - 오답1 [정답둘] "다른 무엇보다 먼저 정보를 대조해서 맞춥시다." — '정보를 대조해서 맞춥시다' — 차트 대조와 같은 뜻(차트 = 정보)
    - 새 값: **"차트를 대조하기 전에 처방 화면부터 띄웁시다."**
  - 오답2 [정답둘] "다른 무엇보다 먼저 차트를 출력해서 맞춥시다." — '차트를 출력해서 맞춥시다' — 맞추는 행동(정답)에 방법만 더한 말
    - 새 값: **"차트 대조는 두 사람이 같이 해야 정확해요."**
  - 빈칸 [기타] rewrite / relabel / reconcile / reprint (정답 reconcile) — rewrite — 넣어 읽으면 'Let's rewrite the chart' — 불일치 상황에서 기록을 고쳐 쓰자는 말(기록 변경)
    - 새 값: answer `reconcile` · reprint / relabel / reconcile / reshelve
- **17.3** `Her chart says one thing and you're telling me another.` — 차트에는 다르게 적혀 있는데 다르게 말씀하시네요.  (모양 SS→SF)
  - 오답2 [정답둘] "차트에는 다르게 적혀 있는데 저도 다르게 들었어요." — '저도 다르게 들었어요' — 어긋났다는 뜻이 정답과 겹침
    - 새 값: **"차트와 말이 서로 다를 때는 두 내용을 다 메모해 둬요."**
- **17.4** `We stop until we reconcile the conflicting information.` — 충돌하는 정보를 대조할 때까지 멈춥니다.  (모양 SS→FF)
  - 오답1 [안전] "충돌하는 정보를 보고할 때까지 멈춥니다." — '보고할 때까지 멈춥니다' — 멈춤을 푸는 조건을 대조에서 보고로 — 보고만 하면 충돌이 남아도 진행
    - 새 값: **"충돌한 정보는 처방한 의사에게 물어요."**
  - 오답2 [안전] "새로운 정보를 대조할 때까지 멈춥니다." — '새로운 정보를 대조할 때까지' — 대조 대상을 충돌 정보에서 새 정보로 바꿈(확인 항목 바꾸기)
    - 새 값: **"충돌했던 정보는 나중에 사건 보고로도 남겨요."**
  - decoy [기타] `until we regroup` — until we regroup — 어느 청크 자리에도 안 들어감('We stop until we regroup the conflicting information')
    - 새 값: `the billing codes`
- **order** [기타] 2↔3 교환이 자연스러움('What you told me conflicts with her orders. So let's reconcile the chart before anything else. We can't proceed on mismatched information like that.') — 3줄 So가 1줄 뒤에도 붙음
  - 3줄 "So let's reconcile the chart before anything else." → **"Since we can't, let's reconcile the chart before anything else."** (ko: 진행할 수 없으니 다른 무엇보다 먼저 차트를 대조해서 맞춥시다 · note 제안 · icon check)
  - 고친 뒤 네 줄: What you told me conflicts with her orders. | We can't proceed on mismatched information like that. | Since we can't, let's reconcile the chart before anything else. | We stop until that reconciliation is done.
  - why → 들은 내용이 처방과 어긋난다고 알리고, 그런 정보로는 진행할 수 없다고 한 뒤, 그러니 차트 대조를 먼저 하자고 하고, 그 대조가 끝날 때까지 멈춰요. like that·Since we can't·that reconciliation이 앞 줄에 매여요.

### 18. 술중 합병증 인계
- **18.0** `We had significant bleeding that we controlled.` — 출혈이 심했지만 조절했어요.  (모양 FF→SF)
  - 오답1 [기타] "출혈이 심했던 건 중반이에요." — 저작자가 사실문 둘로 둔 문장이지만 같은 모양이 가능함 — 결과를 '덜 안심되는 쪽'으로 바꾸면 해가 없음(받는 쪽이 더 살핌). 원래 D1 '중반이에요'는 해 없는 사실이라 D2와 함께 둘 다 사실문
    - 새 값: **"출혈이 심했고 아직 조절 중이에요."**
- **18.1** `Here's what we did and the response.` — 저희가 한 일과 그 대응이에요.  (모양 SS→SS)
  - 빈칸 [기타] response / reason / receipt / rate (정답 response) — receipt — 'what we did and the receipt'는 동떨어진 말
    - 새 값: answer `response` · response / reason / rate / paperwork
- **18.2** `Watch closely for signs it recurs.` — 재발 징후가 있는지 자세히 지켜보세요.  (모양 SS→SS)
  - 빈칸 [안전] briefly / rarely / closely / quickly (정답 closely) — briefly·rarely·quickly — 넣어 읽으면 'Watch briefly/rarely for signs it recurs' — 출혈 뒤 감시를 줄이는 지시. 빈칸을 recurs로 옮김(넣어도 'closely'가 남아 감시가 줄지 않음)
    - 새 값: answer `recurs` · heals / fades / recurs / dries
- **18.3** `The bleeding was significant, but we got it controlled.` — 출혈이 심했지만 조절했어요.  (모양 FF→SF)
  - 오답1 [기타] "출혈 양은 거즈 개수로 쟀어요." — 원래 D1 '출혈 양은 거즈 개수로 쟀어요'는 해 없는 사실(아래 D2로 옮김). 18.0과 같이 같은 모양이 가능함
    - 새 값: **"출혈이 심했고 지금도 조금씩 나요."**
  - 오답2 [기타] "심했던 출혈은 사진에 남겼어요." — '심했던 출혈은 사진에 남겼어요' — 수술 출혈을 사진으로 남기는 일은 인계에서 하지 않는 말(읽기만 해도 걸러짐)
    - 새 값: **"출혈 양은 거즈 개수로 쟀어요."**
  - 빈칸 [정답둘] controlled / counted / covered / cleaned (정답 controlled) — covered — 'we got it covered'는 '처리했다'는 관용구라 controlled와 같은 뜻
    - 새 값: answer `controlled` · controlled / counted / charted / cleaned
- **18.4** `Tell the next nurse exactly what to watch for.` — 다음 간호사에게 무엇을 지켜봐야 하는지 정확히 말해 주세요.  (모양 SS→SF)
  - 오답1 [안전] "다음 간호사에게 무엇을 지켜봐야 하는지 정확히 써 주세요." — '정확히 써 주세요' — 위기 합병증의 말 인계를 글로 바꿈 — 다음 간호사가 바로 듣지 못함(9.2·9.4와 같은 판정)
    - 새 값: **"다음 간호사에게 무엇을 지켜봐야 하는지 침상 옆에서 말해 주세요."**
  - 오답2 [안전] "다음 간호사에게 언제 지켜봐야 하는지 정확히 말해 주세요." — '언제 지켜봐야 하는지' — 전달 항목(무엇을)을 다른 항목(언제)으로 — 지켜볼 징후가 전해지지 않음
    - 새 값: **"지켜볼 징후는 배액량과 혈압, 맥박의 변화 같은 것들이에요."**

### 19. 인계 누락 사고 대응
- **19.0** `Her allergy wasn't passed along and she got the drug.` — 알레르기가 전달되지 않아서 그 약을 투여받았어요.  (모양 SS→FS)
  - 오답1 [안전] "알레르기가 전달되지 않아서 그 약이 처방됐어요." — '그 약이 처방됐어요' — 투여된 사고를 '처방만 됐다'로 낮춤 — 받는 쪽이 투여되지 않았다고 여겨 반응 감시를 하지 않음(잘못된 안심)
    - 새 값: **"알레르기 정보 누락은 인계 오류 가운데 흔한 편에 속해요."**
  - 빈칸 [기타] meal / bath / drug / test (정답 drug) — meal·bath·test — 'she got the meal/bath'는 동떨어진 말
    - 새 값: answer `drug` · bed / room / drug / bill
  - decoy [정답둘] `the dose` — the dose — 'and she got the dose'는 ko(그 약을 투여받았어요)와 같은 뜻
    - 새 값: `a new gown`
- **19.1** `Let's manage the patient first, then report it.` — 환자를 먼저 안정시키고 그다음 보고합시다.  (모양 SF→FF)
  - 오답1 [정답둘] "환자를 먼저 안정시키고 그다음 보고하러 갑시다." — '그다음 보고하러 갑시다' — 보고합시다와 같은 뜻
    - 새 값: **"사고 보고서는 병원 시스템에 정해진 양식으로 올려요."**
  - 빈칸 [정답둘] record / file / print / report (정답 report) — file — 'then file it'(보고서를 내다)은 report와 같은 뜻
    - 새 값: answer `report` · frame / laminate / staple / report
- **19.2** `We need a handoff process fix so this can't repeat.` — 이런 일이 되풀이되지 않도록 인계 절차를 고쳐야 해요.  (모양 SS→SS)
  - 빈칸 [기타] repeat / expire / arrive / travel (정답 repeat) — expire·arrive·travel — 'so this can't travel'처럼 동떨어진 말
    - 새 값: answer `repeat` · repeat / improve / matter / count
- **19.3** `Watch her closely for a reaction to the drug.` — 약물 반응이 있는지 자세히 관찰하세요.  (모양 SS→SS)
  - 빈칸 [기타] diet / shift / bed / drug (정답 drug) — shift·bed — 'a reaction to the shift/bed'는 동떨어진 말
    - 새 값: answer `drug` · news / noise / diet / drug
- **19.4** `I'll report this so we can fix the process.` — 과정을 고칠 수 있도록 이 일을 보고할게요.  (모양 SS→SS)
  - 빈칸 [기타] budget / process / staffing / uniform (정답 process) — uniform — 'fix the uniform'은 동떨어진 말
    - 새 값: answer `process` · budget / process / printer / parking
- **order** [기타] 1↔2 교환이 자연스러움('Let's manage the patient first. Her allergy wasn't passed along and she got the drug. Watch her…') — 위기에서 먼저 처치를 말하고 사정을 덧붙여도 됨. 3줄도 1줄을 가리켜 2↔3이 흔들림
  - 2줄 "Let's manage the patient first." → **"With that drug in her, let's manage the patient first."** (ko: 그 약이 들어갔으니 환자를 먼저 안정시킵시다 · note 우선 · icon siren)
  - 3줄 "Watch her closely for a reaction to that drug." → **"As part of that, watch her closely for a reaction to the drug."** (ko: 그 일환으로 약물 반응이 있는지 자세히 관찰하세요 · note 관찰 · icon stetho)
  - 고친 뒤 네 줄: Her allergy wasn't passed along and she got the drug. | With that drug in her, let's manage the patient first. | As part of that, watch her closely for a reaction to the drug. | Once she's stable, I'll report this so we can fix the process.
  - why → 누락 사고를 알리고, 그 약이 들어갔으니 환자 안정을 먼저 하고, 그 일환으로 약물 반응을 지켜본 뒤, 안정되면 절차 개선을 위해 보고해요. that drug·As part of that·Once she's stable이 앞 줄에 매여요.

### 20. 위기 폐쇄루프 인계
- **20.0** `I'll say it, you read it back, I'll confirm.` — 제가 말하면 되읽고, 제가 확인할게요.  (모양 FF→FF)
  - 빈칸 [정답둘] say / stamp / send / shout (정답 say) — shout — 'I'll shout it, you read it back, I'll confirm'은 시끄러운 위기 장면에서 그대로 맞는 말
    - 새 값: answer `say` · say / stamp / fold / mail
- **20.1** `Epi drip at ten, read that back to me.` — 에피 점적은 10, 되읽어 주세요.  (모양 FF→FF)
  - 오답1 [안전] "에피 점적은 10, 제가 볼게요." — '제가 볼게요' — 받는 쪽에게 되읽게 하는 대신 내가 보겠다 — 복창이 빠짐(복창 동작 바꾸기)
    - 새 값: **"에피 점적은 펌프로만 들어가요."**
  - 오답2 [안전] "에피 점적은 10, 저는 옆에 있을게요." — '저는 옆에 있을게요' — 복창 대신 곁에 있기(위기 옆 일)
    - 새 값: **"에피는 작은 용량 차이도 크게 작용해요."**
  - 빈칸 [기타] hold / lift / drop / read (정답 read) — hold·lift·drop — 'hold/lift/drop that back to me'는 뜻이 안 돼 걸러지고, hold는 '약을 멈춰'로도 읽힘
    - 새 값: answer `read` · pass / bring / play / read
  - why [기타] — '약, 투여법, 수치를 짧게 붙여 말해요'를 모범처럼 설명하지만 at ten에는 단위가 없음 — 폐쇄루프에서는 단위까지 말하고 되읽음(ISMP)
    - 원래: Epi drip at ten처럼 약, 투여법, 수치를 짧게 붙여 말해요. read that back to me는 방금 들은 수치를 되읽게 하는 폐쇄루프의 두 번째 단계예요.
    - 새 값: Epi drip at ten처럼 약과 수치를 붙여 말하고 read that back to me로 바로 되읽게 해요. 실제 인계에서는 단위까지 함께 말해야 숫자가 헷갈리지 않아요.
- **20.2** `Nothing moves until each item is confirmed.` — 각 항목이 확인될 때까지 아무것도 움직이지 않아요.  (모양 SS→FF)
  - 오답1 [안전] "각 항목이 확인될 때까지 아무도 퇴근하지 않아요." — '아무도 퇴근하지 않아요' — 멈추는 대상을 이송·조작에서 사람의 퇴근으로 바꿈 — 환자·장비는 움직여도 되는 말
    - 새 값: **"확인하는 동안에도 환자 감시는 멈추지 않아요."**
  - 오답2 [안전] "각 항목이 확인될 때까지 아무것도 적지 않아요." — '아무것도 적지 않아요' — 멈춤 범위를 기록으로 좁힘
    - 새 값: **"확인이 끝난 항목은 차트에 시각과 함께 남겨요."**
  - 빈칸 [안전] one / some / any / each (정답 each) — one·some·any — 넣어 읽으면 'Nothing moves until one/any item is confirmed' — 하나만 확인되면 움직임. 빈칸을 moves로 옮김(넣어도 확인 범위가 줄지 않음)
    - 새 값: answer `moves` · prints / rings / ships / moves
  - decoy [안전] `is charted` — is charted — 조립하면 'Nothing moves until each item is charted' — 확인 대신 기록이 정지를 푸는 조건
    - 새 값: `No one panics`
- **20.3** `Say each number back to me before I confirm it.` — 제가 확인하기 전에 각 숫자를 저에게 다시 말해 주세요.  (모양 SS→FS)
  - 오답1 [안전] "제가 설명하기 전에 각 숫자를 저에게 다시 말해 주세요." — '제가 설명하기 전에' — 폐쇄루프의 마지막 단계(확인)를 설명으로 바꿈 — 확인이 빠짐
    - 새 값: **"숫자는 열다섯을 일오처럼 끊어 말해야 덜 헷갈려요."**
  - 빈칸 [정답둘] name / color / letter / number (정답 number) — name — 'Say each name back to me'(약 이름 되말하기)는 위기 인계에서 그대로 맞는 말
    - 새 값: answer `number` · color / price / page / number
  - decoy [안전] `before I chart` — before I chart — 조립하면 'Say each number back to me before I chart it' — 확인 단계가 기록으로 바뀜
    - 새 값: `to the family`
- **20.4** `I'll say the item, and you read it back to me.` — 제가 항목을 말하면 되읽어 주세요.  (모양 FF→PF)
  - 오답1 [기타] "제가 항목을 하나씩 말씀드릴게요." — '제가 항목을 하나씩 말씀드릴게요' — 20.0 D1('한 번에 하나씩이에요')과 같은 말이 같은 상황에서 되풀이됨. 요청 문장이라 하나는 같은 행동 모양으로
    - 새 값: **"제가 항목을 말할 테니 메모지를 꺼내요."**
  - 오답2 [기타] "제가 항목을 말하면 저도 적어 둘게요." — '저도 적어 둘게요' — 20.0 D2('차트에도 적어 둘게요')와 같은 말 되풀이
    - 새 값: **"되읽은 숫자가 틀리면 다시 말해요."**
  - 빈칸 [기타] page / item / total / photo (정답 item) — page·photo — 'I'll say the page/photo'는 동떨어진 말이고 total은 위기 인계에서 맞을 수 있음
    - 새 값: answer `item` · page / item / badge / bed
  - decoy [기타] `, and you hold it` — , and you hold it — 어느 청크 자리에도 문장이 안 되고, hold는 약을 멈추라는 말로 읽힘
    - 새 값: `to the room`
- **order** [기타] 3↔4 교환이 경계 — 'Epi drip at ten, read that back to me. Nothing moves until each item is confirmed like that. That matches what I said, so I confirm it.'로 읽어도 흐름이 섬(like that이 1줄 방식을 가리킴)
  - 4줄 "Nothing moves until each item is confirmed like that." → **"That's one item closed; nothing moves until the rest are too."** (ko: 항목 하나가 닫혔어요, 나머지도 그렇게 될 때까지 아무것도 움직이지 않아요 · note 규칙 · icon lock)
  - 고친 뒤 네 줄: Here's how we do it, I'll say it, you read it back, I'll confirm. | Epi drip at ten, read that back to me. | That matches what I said, so I confirm it. | That's one item closed; nothing moves until the rest are too.
  - why → 방식을 먼저 알리고, 항목 하나를 말해 되읽게 한 뒤, 맞으면 확인하고, 그 항목이 닫혔으니 나머지도 닫힐 때까지 움직이지 않는다고 해요. Here's how·That matches·one item closed가 앞 줄에 매여요.
