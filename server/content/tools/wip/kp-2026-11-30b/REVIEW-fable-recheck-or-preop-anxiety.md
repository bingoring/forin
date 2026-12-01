# or-preop-anxiety — 재확인 (리뷰 뒤에 바뀐 값)

대상: `REVIEW-recheck-input-or-preop-anxiety.md`의 문장 15개(0.4·0.5·1.4·3.5·4.2·6.4·7.2·7.3·8.2·13.0·13.3·15.4·17.2·18.4·19.3)의 바뀐 필드와 order 7·13·18·19, 단어 exKo 둘. 지금 값만 앞의 기준으로 판정했다.

## 새로 생긴 결함

- **[MEDIUM] order 7** — 3↔4 교환(2 → 4 → 3)이 막히지 않는다.
  - 2 → 4 → 3으로 읽으면 "They're always watching your heart and your breathing. / I can ask them to come explain that to you now. / They can explain how watching those two keeps you safe."다.
  - 줄 4의 `that`이 줄 2의 "심장과 호흡을 지켜본다"를 받아도 말이 되고, 줄 3의 `those two`는 한 줄 건너서도 줄 2를 가리킨다. 부르겠다고 한 뒤 무엇을 설명해 줄지 덧붙이는 흐름이라 어색하지 않다. 정답 순서가 더 매끄럽지만 하나로 정해지지는 않는다.
  - 1↔2(`They`)와 2↔3(`those two`)은 막힌다.
  - 제안: 줄 4를 `I can ask them to come give you that explanation now.` | 지금 와서 그 설명을 해 드리도록 부탁할 수 있어요. `that explanation`은 줄 3의 `explain`이 앞에 있어야만 가리킬 것이 생긴다. 2 → 4 → 3에서는 설명이 아직 나오지 않아 막힌다. 11단어. why는 그대로 맞는다.

- **[LOW] order 19** — 3↔4 교환이 약하게만 막힌다.
  - 2 → 4 → 3으로 읽으면 "…you don't want the mask. / Whatever that fear is, we're staying right beside you. / While they sort that out, tell me what's scaring you."다. 환자가 눈앞에서 겁에 질려 있어 `that fear`가 앞 줄 없이도 통하고, 곁에 있겠다고 한 뒤 무엇이 무서운지 묻는 흐름도 자연스럽다.
  - 1↔2(`Keep looking`)와 2↔3(`they`·`that`)은 막힌다. 알림이 먼저라 안전 쪽 문제는 없다.
  - 제안: 줄 4를 `Whatever you tell me, we're staying right beside you.` | 무슨 말씀을 하시든 저희가 바로 곁에 있을게요. 줄 3의 `tell me`가 앞에 있어야 말이 되고, 환자가 이미 답했다고 전제하지도 않는다. why의 끝은 "무슨 말을 하든 곁에 있겠다고 맺어요"로 맞춘다.

## 문제없던 값

- **order 18:** 1↔2는 `I'm here —`로 여는 줄이, 2↔3은 `Counting like that`이, 3↔4는 `As it slows`·`with it`이 막는다. 2 → 4 → 3으로 읽으면 `it`이 가리킬 명사가 바로 앞 줄에 없고 `Counting like that`도 줄 2에서 떨어진다. 원인을 단정하지 않고, why가 줄과 맞는다.
- **order 13, 13.3 ko·오답, 단어 exKo 둘:** "환자님"으로 통일됐고 다른 값은 그대로다.
- **distractorsKo(0.4·4.2·7.3·8.2·17.2·19.3):** 틀을 지키고, 바꾼 자리가 en에서 들리며, 뜻이 다르고 안전하다. 7.3은 공백 뺀 글자 수가 정답 26, 오답 25·27로 하나가 정답 이하다. 지킬 수 없는 약속, 환자를 빼놓는 말, 높임 불일치가 없어졌다.
- **decoy(0.5·1.4·3.5·6.4·7.2·15.4·18.4):** 모두 새 조각 하나와 같은 모양의 자리가 있고, 조립한 문장이 문법에 맞으며 ko와 뜻이 다르다. 위험한 지시가 되는 것은 없다.
- **blank(7.3·13.0·19.3):** 선택지가 같은 품사이고 넣어 읽으면 문법은 맞되 장면에서 틀리다. 정답이 둘인 것은 없다.

## 종합 판정

order 7 줄 4 하나를 고치면 내보낼 수 있고, order 19 줄 4는 고치면 더 단단해진다. 그 밖은 지적 없음.
