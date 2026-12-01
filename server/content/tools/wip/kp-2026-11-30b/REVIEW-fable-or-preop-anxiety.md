# or-preop-anxiety — 독립 리뷰 (검토 B 뒤에 바뀐 값)

대상: `REVIEW-input-or-preop-anxiety.md`의 문장 46개와 order 10장. 최종 파일 `or/or-preop-anxiety.yaml`로 상황 0·4·7·13·15·18·19의 문장·뉘앙스 전체를 함께 읽었다.
판정 범위는 항목마다 적힌 "바뀐 필드"다. chunks만 바뀐 문장은 decoy와 빈칸이 새 조각에 맞는지만 봤다.
제안 값은 리뷰어 안이다. 반영 전에 검사기(V18~V20, W18·W19)와 인접 교환 시험을 다시 돌려야 한다.

## 고칠 것

### HIGH

- **[HIGH] order 19** — 순서가 하나로 정해지지 않고, 정답 순서가 마취팀 알림을 뒤로 미룬다.
  - 2↔3 교환이 자연스럽다. 환자는 tagline에서 이미 "take it off, I don't want the mask"라고 거부를 말했다. 그래서 줄 3 `Thank you for telling me — I'll let the anesthesia team know right now.`가 줄 1 바로 뒤에 와도 말이 된다. 줄 2의 `Keep looking at me`도 줄 1의 `look at me`를 그대로 받는다.
  - 줄 3은 환자가 줄 2에 답했다고 전제한다(브리프 "앞 질문의 답을 전제한 order 줄").
  - 지금 정답은 거부가 이미 나온 장면에서 두려움을 먼저 캐묻고 그 뒤에 마취팀에 알린다. 마스크는 그동안 얼굴에 있다. 알림을 먼저 고른 학습자가 틀린다.
  - **오너 확인:** 새 seed가 순서를 두 가지로 적었다. brief는 "두려움을 듣고, 거부 의사를 마취팀에 알리세요"(듣기 → 알림)이고 goals[1]은 "거부 의사를 마취팀에 알리고 곁에서 두려움을 듣는다"(알림 → 듣기)다. 어느 쪽이든 지금 카드는 둘 다 자연스러워 순서가 하나로 정해지지 않는다. 아래 제안은 알림을 먼저 두는 쪽으로 썼다.
  - 제안:
    1. `I've got you — you're safe, just look at me.` (그대로)
    2. `Keep looking at me — I'm telling the anesthesia team you don't want the mask.` | 저를 계속 보세요 — 마스크를 원치 않으신다고 마취팀에 알릴게요 | 알림
    3. `While they sort that out, tell me what's scaring you.` | 마취팀이 살피는 동안, 뭐가 무서운지 말씀해 주세요 | 듣기
    4. `Whatever that fear is, we're staying right beside you.` | 그 두려움이 무엇이든 저희가 바로 곁에 있을게요 | 곁에
  - 제안의 인접 교환: 1↔2는 `Keep looking`이, 2↔3은 `they`·`that`이, 3↔4는 `that fear`가 막는다. 알림이 먼저라 줄 3의 `While`이 행동을 미루지 않고, 어느 줄도 환자의 답을 전제하지 않는다.

### MEDIUM

- **[MEDIUM] order 19 why** — 학습자에게 보이는 해설에 두 가지가 남았다.
  - 끝 문장 "Keep looking, telling me, they가 앞 줄을 가리켜 순서가 하나로 정해져요."는 저작자가 검토자에게 쓴 메모다. 다른 order 9장에는 이런 문장이 없다.
  - "붙잡아 주며"는 마스크를 거부하는 환자를 손으로 붙드는 말로 읽힌다. slider 19("팔을 누르면 환자가 더 저항하고 다칠 수 있어요")와 19.0 why("곁에서 받쳐 드릴게요")에 어긋난다.
  - 제안(위 줄 제안과 함께): "곁에서 받쳐 주겠다고 말하며 눈을 맞추게 하고, 마스크를 원치 않는다는 뜻을 마취팀에 바로 알린 뒤, 마취팀이 살피는 동안 무엇이 무서운지 듣고, 어떤 두려움이든 곁에 있겠다고 맺어요."

- **[MEDIUM] order 18** — 3↔4 교환이 막히지 않고, 새 줄 3이 모호하다.
  - 줄 4 `The tingling will ease…`의 `The tingling`은 환자가 tagline에서 말한 저림을 가리킬 수 있다. 2 → 4 → 3으로 읽어도 자연스럽다.
  - 줄 3 `Counting like that can slow fast breathing, which may be why your fingers tingle.`의 `which`가 앞 절 전체에 걸려 "세어서 숨이 느려지는 것이 저림의 이유"로도 읽힌다. ko의 "그 때문"도 같다.
  - 제안: 줄 3 `Counting like that can slow your fast breathing.` | 그렇게 세면 빠른 숨이 느려질 수 있어요 | 방법. 줄 4 `As it slows, the tingling in your fingers should ease with it.` | 숨이 느려지면 손가락 저림도 함께 가라앉을 거예요 | 전망. `it`이 줄 3의 빠른 숨을 받아 3 → 4가 고정되고, 원인을 단정하지 않는다. why의 뒷부분도 맞춰 고친다.

- **[MEDIUM] 0.4 distractorsKo[1]** `수술 끝날 때까지 제가 바로 옆에 있을게요.` — 지킬 수 없는 약속이다. 수정 단계가 en에서 `the whole time`을 뺀 이유가 바로 이것이고, 이 문장의 why도 "지킬 수 있는 약속"을 말한다. 제안: `마취팀이 올 때까지 제가 바로 옆에 있을게요.`(공백 뺀 19자, 정답 18자, `until we go back`에서 들림).

- **[MEDIUM] 4.2 distractorsKo[1]** `회복실 면회 시간은 병원마다 달라요.` — 정답과 틀이 다른 사실문이라 듣지 않고 걸러진다(①). 위기 문장이 아니고 안전하게 바꿀 세부가 있다. 제안: `회복실에서 안정되시면 남편분께 전화드릴게요.`(21자, 정답 20자, `bring him`에서 들림).

- **[MEDIUM] 7.3 distractorsKo** — 두 가지.
  - 공백 뺀 글자 수가 정답 26, 오답 27·29다. "오답 둘 중 하나는 정답 길이 이하"를 어긴다.
  - [1] `…그 이야기를 가족분께 해 드리도록…`은 위험을 묻는 환자 대신 가족에게 설명을 돌려 환자를 대화에서 뺀다.
  - 제안: [1]을 `마취팀이 곧 그 이야기를 직접 해 드리도록 부탁할 수 있어요.`(25자, 부탁하는 행동은 그대로 두고 `come` 자리만 바꿈)로.

- **[MEDIUM] 7.2 decoy** `woke up` — 어느 자리에 넣어도 문법이 깨진다(`to help you woke up`). 시제만 보고 걸러진다. 제안: `fall asleep` → "They're trained to help you fall asleep as smoothly as possible."(문법이 맞고 ko와 뜻이 다르다).

- **[MEDIUM] 6.4 decoy** `to itch` — 옛 조각 `to hurt`의 자리였는데 새 조각은 `starts to hurt`다. 맞는 자리가 없어 모양으로 걸러진다. 제안: `starts to itch`.

- **[MEDIUM] 15.4 decoy** `breath in` — 옛 조각 `breath out`의 자리였는데 새 조각은 `with each breath out`이다. 맞는 자리가 없다. 제안: `with each breath in`(조립해도 해가 없고 ko와 뜻이 다르다).

- **[MEDIUM] 18.4 decoy** `the music down` — 옛 조각 `everything down`의 자리였는데 새 조각은 `slow everything down`이다. 맞는 자리가 없다. 고를 때 주의할 점: 이 문장 ko("한 번에 하나씩, 천천히 가라앉혀 봐요")에는 "숨"도 목적어도 없다. `, one step`이나 `slow your hands down` 같은 decoy는 조립한 문장이 ko에 그대로 맞아 정답이 둘이 된다. 동사가 다른 같은 모양이어야 한다. 제안: `write everything down`(이것도 장면에 딱 맞는 말은 아니다. 더 나은 안이 없으면 ko에 "숨"을 넣고 `, one step`을 쓰는 길도 있다).

- **[MEDIUM] 13.0 blank** `clearly ← barely / rarely / loudly` — 셋 다 읽기만 해도 걸러진다. `barely`·`rarely`는 문장 끝에 오지 않고 통역사를 부르는 목적과 반대이며, `understand … loudly`는 말이 안 된다. 빈칸 낱말 자체가 문제다. 긍정 부사(`quickly`·`easily`·`fully`)는 장면에서 모두 맞아 정답이 둘이 되고, 부정 쪽 부사만 모으면 하나 남은 긍정어가 정답으로 드러난다. 제안: 빈칸을 base 자리인 `interpreter`로 되돌리고 같은 분야의 틀린 사람으로 채운다 — `interpreter / attendant / escort / orderly`(모두 모음으로 시작해 `an`으로 걸러지지 않고, 누구도 통역 자격이 없다). 정답 칸 번호는 지금 자리를 지킨다.

### LOW

- **[LOW] 1.4 decoy** `the best part` — 새 조각이 `is the hardest part`라 맞는 자리가 없다. 제안: `fasting`(`waiting` 자리) → "I know fasting is the hardest part."
- **[LOW] 3.5 decoy** `your hands` — 옛 조각 `your body`가 `will help your body`로 합쳐져 같은 모양의 자리가 없다. 제안: `will help your hands`.
- **[LOW] 7.2 blank** `trained ← late / afraid` — 새로 넣은 둘이 장면 밖 말이다. `afraid`는 깨어나지 못할까 두려운 환자에게 우스운 문장이 된다. `ready`·`here`는 장면에서 맞아 정답 둘. 제안: `trained / paid / allowed / reminded`.
- **[LOW] 7.3 blank** `ask ← force / forbid / require` — `forbid`는 연결을 막는 반대말이고 `force`는 아무도 하지 않을 말이라 읽기만 해도 걸러진다. `tell`·`get`·`remind`는 장면에서 맞아 쓸 수 없다. 제안: 두 낱말만 역할이 어긋난 동사로 바꾼다 — `ask / allow / teach / require`.
- **[LOW] 13.3 호칭** 13.3 ko와 오답 둘, order 13 줄 2 ko가 환자를 "환자분"으로 부른다. 주제의 문장 ko에서 "환자분"은 이 한 문장뿐이고 "환자님"은 11문장이다(스크립트로 셈). 상황 13 뉘앙스가 가르치는 것이 "환자를 3인칭으로 빼놓지 말기"다. 제안: "환자님 언어로"로 통일(네 곳).
- **[LOW] 8.2 distractorsKo[0]** `귀 기울여 잘 지켜보고, …` — "귀 기울여"와 "지켜보고"가 맞지 않아 듣지 않고 걸러진다. 제안: `곁에서 잘 지켜보고, 이번에는 통증이 심해지기 전에 미리 대비할게요.`
- **[LOW] 17.2 distractorsKo** — 오답 둘이 모두 정답과 틀이 다른 사실문이고, 둘 다 "지금 … 충분히"로 짜여 있어 "제가"로 시작하는 정답이 모양으로 드러난다. 곁을 떠나거나 부를 사람을 바꾸는 오답은 쓸 수 없으니 둘 다 사실문인 것은 허용 범위다. 겹치는 틀만 풀면 된다. 제안: [1]을 `말씀해 주신 덕분에, 어떻게 도울지 함께 찾을 수 있어요.`(24자, 정답과 같음)로.
- **[LOW] 19.3 distractorsKo[1]** `울어도 괜찮아요 — …` — 정답 "무서우셔도"와 높임이 달라 모양으로 걸러진다. 제안: `우셔도 괜찮아요 — 뭐가 무서운지 말씀해 주세요.`
- **[LOW] order 7 줄 3** `Watching that closely is how they keep you safe.` — 새 7.1은 "어떻게 안전하게 지키는지"를 마취팀이 설명하게 넘기는데, 이 줄은 간호사가 그 설명을 직접 한다. slider 7 why("지켜본다는 사실만 말해요")보다 한 걸음 나간다. 제안: 줄 3 `They can explain how watching those two keeps you safe.`, 줄 4 `I can ask them to come explain that to you now.`(새 seed '마취팀 연결'과 7.1·7.3에 맞춤). 인접 교환: 2↔3은 `those two`(줄 2의 심장과 호흡)가, 3↔4는 `explain that`(줄 3의 설명)이 막는다. why의 뒷부분도 맞춰 고친다.

### NIT

- **[NIT] 0.5 decoy** `one day` — 새 조각 `one step at a time`과 모양이 다르다. 제안: `one day at a time`.
- **[NIT] 18.3 decoy** `Cold water` — 조립하면 참인 문장이지만 장면과 동떨어진 말이다. 제안: `Feeling nervous`.
- **[NIT] 19.3 blank** `scared` — 뒤 절의 `scaring`이 정답을 그대로 알려 준다. `late`는 장면 밖 말이다. 문장 구조상 옮길 자리가 마땅치 않아 `late`만 `sleepy`로 바꾸기를 제안한다.
- **[NIT] 7.1 blank** `busy`·`moving` — 장면 밖 말이다. `warm`·`still`·`asleep`은 장면에서 맞아 쓸 수 없으니 그대로 둬도 된다.
- **[NIT] 7.2 goal 1** — "훈련받았다"는 말은 goals[0](계속 지켜본다는 사실)에도 goals[1](마취팀 연결)에도 딱 맞지 않는다. 둘 중에서는 1이 가깝다.
- **[NIT] 상황 19 goals[1]** — "거부 의사를 마취팀에 알린다"를 말하는 문장이 다섯 문장에 없다(19.3 why와 order에만 있다). 오너 확인 거리로 남긴다.

## 찾아봤지만 문제없던 부류

- **goal 번호(상황 7·19):** 7.0=1, 7.1=2, 7.3=2, 7.4=1, 19.0~19.2=1, 19.3·19.4=2로 새 goals와 맞는다.
- **3인칭 호칭:** 환자를 앞에 두고 he/she로 부르는 문장과 order 줄은 없다. 7.0 ko의 "환자님이 잠든"도 고쳐졌다.
- **옛 문자열 잔재:** `Modern anesthesia`·`extremely rare`·`As soon as you're`·`pass soon`·`fight it`·`지지팀`·`졸린 공기`·`가까이서`가 최종 파일에 없다.
- **뉘앙스 충돌:** 상황 4·7·13·15·18·19의 slider·context·swap은 새 문장과 정면으로 부딪히지 않는다. 18의 slider·context는 새 18.3의 `can`과 같은 말투다.
- **안전(새 값):** 7.1·7.2·7.3·18.3·19.3의 오답·빈칸·decoy에 결과 보장, 원인 단정, 간호사가 마취 위험을 설명하는 말은 없다. 호출 대상을 바꾼 오답도 없다.
- **why(새로 쓴 7.1·7.2·7.3·4.2·0.4·13.3·15.3·18.3·19.3):** 사실에 맞고 ko를 되풀이하지 않는다. 15.3·18.3·19.3은 "단정하지 말고 팀에 알린다"를 덧붙였다.
- **decoy가 새 조각에 맞는 문장:** 0.1·0.2·0.4·2.0·2.2·3.0·3.1·3.2·4.2·5.1·5.4·7.1·7.3·7.4·8.0·8.4·10.1·10.2·11.2·12.0·12.1·13.1·13.2·13.3·14.4·15.3·16.0·16.2·17.0·18.2·19.3은 맞는 자리가 있고, 조립한 문장이 ko와 뜻이 다르며 위험한 지시가 되지 않는다.
- **tag·icon(새로 쓴 7.1·7.3·13.3·18.3·19.3):** 태그가 문장의 역할을 말하고 10자 이하이며, 아이콘이 뜻과 어울린다.
- **빈칸(4.2·18.3):** 4.2 `recovery ← surgery / triage / radiology`, 18.3 `fast ← slowly / quietly / gently`는 품사가 같고 같은 분야의 틀린 말이며, 관사·문법으로 걸러지지 않는다. 다시 자른 문장의 빈칸 정답은 모두 en에 한 번만 나온다.
- **order 4·5·8·9·12·13·20:** 인접 교환 셋이 모두 `After that`·`there`·`those steps`·`That means`·`For example`·`that`·`those questions`·`To make sure of that`·`with them`으로 막힌다. And·Also·Then은 없다. 줄 길이는 모두 15단어 이하다.
- **기계·손 확인:** chunks를 이으면 46문장 모두 en과 같다(스크립트 43문장, 줄표가 든 3.2·13.1·19.3은 눈으로 확인). distractorsKo 길이(V20, 공백 뺀 글자 수)는 넘는 문장이 없다. "하나는 정답 길이 이하"는 7.3만 어긴다. 같은 decoy를 4번 이상 쓴 것은 없다.

## 범위 밖 참고 (바뀌지 않은 값, 판정하지 않음)

- 5.1·7.0·14.4의 "지켜보다 → 기록하다" 오답, 7.4·8.4·15.3·18.3의 틀이 다른 사실문 오답은 검토 B가 본 값을 그대로 옮긴 것이다.
- 19.1 en(`only oxygen to help you rest`)은 오너가 유지하기로 한 문장이고 why가 쓸 수 있는 때를 한정한다.
- 오답 전용 낱말 되풀이(W19)는 다시 세지 않았다.

## 종합 판정

고친 뒤 내보낼 것: HIGH 1건(order 19)과 MEDIUM 10건을 반영해야 하고, 그 밖은 LOW 9건·NIT 6건이다. CRITICAL은 없다.
