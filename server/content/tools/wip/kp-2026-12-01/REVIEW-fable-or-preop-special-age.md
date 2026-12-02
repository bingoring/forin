# or-preop-special-age — 독립 리뷰 (Fable, 검토 B 뒤에 바뀐 값)

대상: `REVIEW-input-or-preop-special-age.md`의 문장 42개와 order 6장(1·9·10·12·17·18). 최종 파일 `or/or-preop-special-age.yaml`로 상황 전체 맥락, 상황 16·17 뉘앙스, 상황 13 말투를 함께 확인했다. 길이(②)와 오답 전용 낱말 빈도는 스크립트로 셌다. 파일은 고치지 않았다.

## 고칠 것

### HIGH

- `[HIGH]` **16.0 decoy `with negative pressure`** — 정답 청크 `with positive pressure` 자리에 그대로 들어가 "I'm ready to help with negative pressure and jaw thrust."가 된다. 정답의 반대말로 만든 decoy다(브리프 "decoy를 반대말로 만들기 — 조립했을 때 그대로 위험한 지시"). 후두경련에서 음압은 처치의 반대이고 음압성 폐부종이라는 합병증 이름이기도 하다. 이번에 새로 쓴 값이다.
  - 제안: `with the mask seal`(→ "I'm ready to help with the mask seal and jaw thrust." 두 사람 마스크 환기에서 실제로 거드는 일이고 ko와는 다름). 다른 안: 첫 청크 자리의 `I'm trained`.

### MEDIUM

- `[MEDIUM]` **16.4 distractorsKo ① `…투여하시는 용량을 기록할게요.`** — 시각을 용량으로 바꿨다. 기록·확인 대상(용량·시각) 바꾸기이고(TASK B 실패 1, 브리프 "바꾸면 안 되는 것: 용량·처치 시점"), 용량 기록도 실제로 하는 일이라 정답 둘에 가깝다.
  - 제안: 정답 동사를 건드리지 않는 바로 앞 단계로 `석시닐콜린 여기 있어요 — 투여하시기 전에 라벨을 읽어 드릴게요.`(행동 모양, 안전, 길이 비슷).
- `[MEDIUM]` **16.4 decoy `you hold it`** — "…I'll note the time you hold it."로 조립된다. 약 맥락에서 hold는 "투여 보류"로 읽히고 push의 반대라, 위기 문장에서 반대말 decoy가 된다.
  - 제안: `you draw it`(준비 단계, 해 없음) 또는 `you label it`.
- `[MEDIUM]` **16.4 blank `note ← guess / drop / hide`** — 셋 다 넣어 읽으면 우스운 말이라 읽기만 해도 걸러진다(파일럿 2번 "장면과 동떨어진 빈칸 오답"). `guess the time`은 엉터리 기록을 보여 주기도 한다. 새로 쓴 값이다.
  - 제안: 빈칸을 `push`로 옮기고 `['push', 'hang', 'mix', 'flush']`(모두 투약 동사, 이 장면에서는 틀림). `note`를 유지하려면 `['note', 'print', 'share', 'set']`.
- `[MEDIUM]` **10.4 distractorsKo ① `…가족분들이 기록해 주시는 것도 도움이 돼요.`** — 알리기(보고)를 기록으로 바꿨다. TASK B 실패 3("처치를 확인·설명·질문·기록…으로 바꾼 오답")이고, 갑작스러운 혼란을 의료진에게 알리지 않고 적어 두기만 하면 보고가 늦어진다.
  - 제안: 알리는 행동은 남기고 사람만 바꾼 `갑작스러운 혼란이 보이면 간병인이 알려 주시는 것도 도움이 돼요.`(en의 `your family` 자리에서 들림, 안전).
- `[MEDIUM]` **11.4 decoy `I found`** — 옛 청크(`know what` / `you told me`)에서는 `you told me` 자리에 맞았는데, 다시 자른 청크(`know` / `what you told me`)에서는 어느 자리에도 맞지 않는다("…know I found."). 모양으로 걸러진다(TASK B 실패 7).
  - 제안: `what I found`(→ "I'll let the anesthesia team know what I found." distractorsKo ① "제가 본 내용을"과 짝이 맞음).
- `[MEDIUM]` **order 12 줄 3↔4** — 줄 4 "Because of that, we'll keep checking your temperature throughout your surgery."는 줄 2(보온 장치를 쓴다) 바로 뒤에 와도 자연스럽고(장치를 쓰니 체온을 계속 본다), 그 뒤의 줄 3 "Both are needed because…"도 "장치와 감시 둘 다"로 읽힌다. 3↔4를 바꿔도 말이 돼서 순서가 하나로 정해지지 않는다.
  - 제안: 줄 4를 줄 3의 말에 묶는다 — `Since you lose heat that fast, we'll keep checking your temperature throughout your surgery.`(14단어) / ko `그렇게 열을 빨리 잃으니 수술 내내 체온을 계속 확인할 거예요`. `that fast`가 줄 3 없이는 가리킬 데가 없다.

### LOW

- `[LOW]` **0.5 decoy `if you prefer`** — `if`가 따로 청크가 되면서 decoy가 어느 자리에도 안 맞는다("if if you prefer"). 게다가 `I'll write it down` + `if you prefer`는 ko와 같은 뜻이다. 제안: `that's quicker`(→ "…if that's quicker for you.").
- `[LOW]` **2.3 decoy `than the arm`** — `than`이 따로 청크가 되어 맞는 자리가 없다("than than the arm"). 제안: `a little drier`(→ "Your skin looks a little drier than it used to." distractorsKo ①과 짝).
- `[LOW]` **1.3 decoy `in the hallway`** — 다시 자른 청크 어느 자리에도 안 맞는 장소 구다(실패 7). 제안: `a gown and gloves`.
- `[LOW]` **7.2 decoy `a loud, rough game`** — calm·safe의 반대말로 만든 decoy다(새로 씀). 위험하지는 않지만 아무도 하지 않을 말이라 듣지 않고 걸러진다. 제안: `a fun, silly game`.
- `[LOW]` **20.0 decoy `the room and warmer humidity`** — "I'm raising the room and warmer humidity now."는 미숙아에게 실제로 하는 다른 처치의 맞는 문장이다(실패 7 "다른 행동의 맞는 문장이 되는 decoy"). 위기 문장에서 온도 올리기가 빠진다. 제안: `the room and hallway temperature`(해 없는 장소 세부만 다름). 다만 이 큰 청크를 대신하는 decoy는 어느 것이든 무언가를 빼게 된다.
- `[LOW]` **15.4 blank `explains ← leaves / charges / guesses`** — `the surgeon guesses everything`·`charges everything`은 우스운 말이라 읽기만 해도 걸러진다(파일럿 2번). 제안: `['explains', 'signs', 'schedules', 'files']`.
- `[LOW]` **15.4 goal 2** — 옛 문장은 "Every minute counts"가 있어 goal 2(신속 진행)였는데, 새 문장은 외과의 설명 동안 곁에 있겠다는 말이라 goal 1(대리 동의 확보)에 맞는다. 제안: goal 1.
- `[LOW]` **10.4 goal 1** — 새 en이 "It also helps…"로 10.2("…nearby helps", goal 2)의 예방 조치 목록을 잇는다. order 10의 why도 예방 안내의 연장으로 설명한다. 제안: goal 2.
- `[LOW]` **10.4 distractorsKo ② `…더 심해지기도 한다고 알려져 있어요.`** — 전해 들은 말 어미로 길이를 맞춘 모양이라 정답("도움이 돼요")과 어미 계열이 달라 걸러진다(실패 5). 제안: `갑작스러운 혼란은 낮보다 저녁이나 밤에 더 심해지는 경우가 많아요.`
- `[LOW]` **3.4 distractorsKo ② `어른 약 용량은…`** — en이 "Every child's dose"에서 "Most of his doses"로 바뀌어 "아이→어른" 자리가 `his`에만 걸린다. 바꾼 자리가 잘 들리지 않는다(③). 제안: `아이 약 용량은 대부분 성별이 아니라 체중으로 계산해요.`(`not his age` 자리에서 들림, 기준인 체중은 그대로).
- `[LOW]` **오답 둘 다 사실문: 12.4 · 16.0 · 18.4 · 20.4 (4문장)** — 2026-11-24 "하나는 같은 모양 목표" 기준으로 셌다.
  - 16.0: 처치 이름을 안전하게 바꿀 세부가 없어 허용 범위로 본다. 두 사실은 참이다.
  - 12.4: 옛 ①은 행동 모양이었는데 사실문으로 바뀌었다. 제안 ①: `체온을 계속 확인하기 전에 체온계부터 붙여 둘 거예요.`
  - 18.4: 제안 ①: `활력징후를 다시 확인하기 전에 볼루스가 다 들어갔는지 볼게요.` 그리고 지금 ① "볼루스는 아이 체중에 맞춰 계산해서 정한 양이에요"는 18.0 오답 "소아 볼루스 양은 체중으로 계산해요"와 같은 사실이라 한 상황에서 되풀이된다.
  - 20.4: en이 "I'll grab…"으로 바뀌었는데 오답은 옛 값 그대로다. 제안 ①: `여분의 모자를 가져오고 인큐베이터 문을 닫을게요.`(물건 하나만 바꿈, 둘 다 보온이라 안전).
- `[LOW]` **장면과 동떨어진 decoy: 16.2 `for a recipe` · 18.2 `his hair improves`(새로 씀) · 18.4 `Once he's bathed` · 20.1 `and sing` · 20.4 `and paint` · 3.4 `not his room`** — 읽기만 해도 걸러진다. 20.1 `and sing`은 다시 자른 청크 어느 자리에도 안 맞고 9.1 decoy와 겹친다. 위기 문장이라 안전 때문에 일부러 고른 것으로 보이지만 기준 문구("장면과 동떨어진 말로 걸러지지 않는가")에는 걸린다. 안전한 대안이 있는 것만 적는다: 3.4 `not his height`, 20.1 `warmed blankets and gases`.
- `[LOW]` **13.0 decoy `like a magic hat`**(값은 안 바뀜, 참고) — 청크가 `works like` / `a magic mask`라 `like`가 겹쳐 맞는 자리가 없다. 제안: `a magic hat`.

### NIT

- `[NIT]` **9.3 · 16.1 · 17.3 distractorsKo 길이** — 오답 둘 다 정답보다 길다(19 → 20·21, 20 → 21·22, 32 → 33·33). "오답 둘 중 하나는 정답 길이 이하"에 한두 자 어긋난다. 3자·1.25배 규칙은 42문장 모두 통과한다(9.4·16.2의 0.78배 오답은 바뀌지 않은 값).
- `[NIT]` **9.3 distractorsKo ② `크림을 바른 자리는 비닐로 덮어 둬요.`** — 위기·확인 문장이 아닌 설명문인데 한 군데 바꾸기가 아니라 다른 사실문이다(① 틀 유지). 참이고 안전해서 급하지 않다.
- `[NIT]` **order 17 줄 3 ko `…호출해 재평가하죠`** — 17.1 ko는 `재평가를 부탁하죠`로 고쳤는데(재평가는 외과의 몫) order 줄은 옛 표현이다. 카드 why의 "서류보다 나쁜 수치"도 줄 2의 "차트 요약"과 맞추면 좋다.
- `[NIT]` **20.0 ko `수술실과 보온기`** — 주제가 수술 전 대기실이고 en은 `the room`이다. 수술실이라고 못 박을 근거가 seed에 없다. why는 "방과 보온기"라고 쓴다. 제안: `지금 방과 보온기 온도를 올리고 있어요.`

## 오너 확인 (keyPhrase en은 검토 제외, 참고만)

- 없음. 16.0 "I'm ready to help with…"·17.2 "the whole team" 모두 간호사 범위 안이고 사실과 어긋나지 않는다. 13.0 "no big needle"(흡입 유도 뒤 IV를 잡으므로 엄밀히는 약속에 가깝다)는 BRIEF에 유지 결정으로 적혀 있어 다시 올리지 않는다.

## 점검했고 문제없던 부류

- 안전(오답·빈칸·decoy): 위 16.0·16.4·10.4 말고는 잘못된 안심, 곁 떠나기, 보고 늦추기, 간호사가 의사 몫 하기가 없다. 16.4는 투여를 `you push it`으로 마취과에 남겼고, 12.4는 `We'll`로 수술팀 감시로 고쳤으며, 9.3은 `a while`로 고쳐 크림 발현 시간이 사실과 맞다.
- 정답 둘: 17.2 오답(동의·알리기), 17.3(지난주 기록·의사 소견서), 15.4(문 앞·설명한 뒤), 7.3, 13.0, 13.1, 17.1 모두 뜻이 분명히 갈린다. 빈칸에서 장면상 맞는 다른 선택지는 찾지 못했다.
- decoy 자리: 1.1, 1.4, 2.0, 3.3, 5.1, 6.0, 7.0, 7.1, 7.3, 9.3, 10.1, 10.2, 10.4, 12.4, 13.1, 14.0, 14.1, 15.4, 16.1, 17.1, 17.2, 17.3, 19.1, 20.3은 같은 모양 자리가 있고 ko와 다른 문장이 된다. 6.2 `for the pharmacy`는 끝자리에 어색하게만 맞는다(지적하지 않음).
- why: 새로 쓴 3.4, 9.3, 10.4, 12.4, 15.4, 16.0, 16.4, 17.2, 17.3, 18.4, 20.4 모두 사실이고 말하는 방식의 이유를 든다. 9.3은 ko와 조금 겹치지만 "바로 바늘을 쓰지 않는 이유"를 더한다.
- tag·icon: 16.0 `처치 지원`/handshake2, 16.4 `약 전달·기록`/pill, 17.2 `팀 의견`, 18.4 `재확인`, 20.4 `담요·문` 모두 10자 이하이고 역할과 맞다.
- order 1·9·10·17·18: 인접 교환이 모두 부자연스럽다. 9는 `Even once it works`·`For that moment`, 17은 `That shows`·`Given that`·`that plan`, 18은 `That and`·`For that`·`Once the bolus is in`으로 묶였다. And·Also·Then 없음, 15단어 이하, note가 줄의 역할과 맞다. 조건·시간 묶음이 행동을 미루지 않는다. persona(17·18 마취과 의사)·brief와 맞다.
- 3인칭: 대화 상대를 그 앞에서 3인칭으로 부르는 문장이 없다(16.4 `you push it`, 15.4의 `the surgeon`은 자리에 없는 제3자, 17.1도 같음).
- 말투: 상황 13은 13.0~13.4 ko와 오답이 모두 반말로 맞는다.
- 되풀이: 오답 전용 낱말은 최대 5회(시간·때)로 상한 안이다. 같은 decoy 되풀이는 `than last week` 2회·`and sing` 2회뿐이다.
- 뉘앙스 충돌: 상황 16 slider·context·swap에 "간호사가 양압 환기를 적용한다"는 뜻이 남아 있지 않고, 상황 17 slider example이 새 17.2와 같다.

## 종합 판정

조건부 통과 — HIGH 1건(16.0 decoy)과 MEDIUM 6건(16.4 셋, 10.4 ①, 11.4 decoy, order 12)을 고친 뒤 합치기를 권한다. LOW·NIT은 같은 손질에서 함께 처리할 수 있는 수준이다.

## 재확인 (2026-12-02, 같은 리뷰어)
- 반영: 반박 1건(20.0 ko 「수술실」 — 상황 20 room이 OR 4)을 빼고 제안 값 그대로(`or/_fable_or-preop-special-age.py`). 리뷰어가 반박을 받아들이고 NIT 철회.
- 제안과 다르게 넣은 값: 12.4 오답① `체온을 재기 전에 체온계부터 붙여 둘 거예요.`(제안 값은 V20 길이 초과) → **통과**(공백 뺀 19자 대 정답 16자, 체온 재기 바로 앞 단계, 감시 대상·주체 그대로, 정답 둘 아님, 행동 모양).
