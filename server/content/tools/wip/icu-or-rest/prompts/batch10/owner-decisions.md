# OR 묶음 10 — 오너 결정 요청 (2026-12-03)

근거 원문은 검토 A 결과에 있다: `../../or/fix-or-sterile-field-A.md` §9, `../../or/fix-or-scrub-gowning-A.md` §0(원문 대조 표)·§9.
결정 1·2·3·4는 서로 독립이다. 다만 결정 1의 K4~K7은 결정 2(scrub-gowning seed)를 받는다고 보고 쓴 대안이다.

## 결정 1 — or-scrub-gowning keyPhrase en (fix-or-scrub-gowning-A.md §9-2)

| # | 문장 | 지금 en | 대안 en | 근거와 확인 수준 | 권고 |
|---|---|---|---|---|---|
| K1 | 17.1 | Sharps injury, I'm bleeding it out under water now. | Sharps injury, I'm washing it with soap and water now. | CDC: 비누와 물로 씻기, 짜내기가 위험을 줄인다는 근거 없음(원문 확인). 같은 상황 뉘앙스와도 어긋남 | 바꾸기(강) |
| K2 | 6.2 | Open me a new glove and I'll reglove closed. | Open me a new glove so someone sterile can glove me. | 수술 중에는 가운 소맷부리가 멸균이 아니어서 멸균 동료가 끼워 줌. AST 원문 확인, AORN은 2차 자료 | 바꾸기(중) |
| K3 | 13.2 | I'll open a fresh pair and you reglove closed. | I'll open a fresh pair, and someone sterile can glove you. | K2와 같음 | 바꾸기(중) |
| K4 | 12.2 | Cover it, or you may need to sit this case out. | With an open cut, you may need to sit this case out. | 덮으면 스크럽해도 되는 것처럼 들림. 참여 여부는 정책·담당자 판단(원문 확인) | 바꾸기(약) |
| K5 | 17.3 | Page occupational health and pull the source labs. | Page occupational health about testing the source patient. | 노출원 검사는 동의를 받아 직원 건강팀이 진행(OSHA 원문 확인). 받으면 seed goals 17도 「후속 검사는 직원 건강팀에 연결」로 | 바꾸기(약) |
| K6 | 15.2 | Step back from the wound while I change. | I'll step back from the wound while I change. | 물러나야 하는 사람은 장갑을 갈아 끼는 본인(같은 상황 swap·slider 정답과 맞춤) | 바꾸기(약) |
| K7 | 19.3 | I'm gloved, hand me the blade. | I'm gloved, ready to pass the blade. | 메스를 받아 쓰는 사람은 집도의. 대안은 일반 관행이고 원문 확인 못 함. seed 결정과 상관없이 맞음 | 바꾸기(약) |
| K8 | 16.2 | We need source patient labs and the exposure form. | — | 필요한 것을 말하는 꼴이라 간호사가 검사를 지시하는 말은 아님 | 유지(약), ko만 고침 |

나머지 keyPhrase는 모두 유지를 권한다(9.2 안쪽 장갑 크기·7.2·3.1·8.3은 근거도 반대 근거도 못 찾음).
K1과 문장 고침 S1(17.4)을 함께 받으면 w-bleed가 어느 문장에도 남지 않아 단어 카드를 지운다.

## 결정 2 — or-scrub-gowning seed(persona·tagline·brief·goals) (fix-or-scrub-gowning-A.md §9-1)

**사실:** 이 주제는 21상황 중 19상황에서 tagline(상대가 먼저 하는 말)이 학습자의 첫 문장 X.0과 같은 문자열이다. OR 35주제 가운데 이런 주제는 이것 하나다(다른 34주제는 0). 그래서 롤플레이에서 상대 AI가 학습자의 대사를 말하게 된다. 결함이 이 주제에만 있다.

- **(가) 1·2·3·5·12:** keyPhrase 세 문장이 모두 상대(persona)의 목소리이고, brief·goals는 학습자를 반대 역할로 둔다.
  - 선택 A(검토 A 권고): keyPhrase는 그대로 두고, seed에서 학습자 역할을 뒤집는다(persona.sub·tagline·brief·goals). 5는 학습자가 장갑을 받는 쪽이 되므로 제목 「두 번째 착용자 보조」도 맞춰야 한다.
  - 선택 B: keyPhrase 15문장을 학습자 목소리로 다시 쓴다. 그 문장들의 카드 필드·예문·뉘앙스·order가 모두 바뀌어 훨씬 무겁다.
- **(나) 0·4·6·7·11·15·16·17·19·20:** keyPhrase와 brief는 맞고 tagline만 학습자의 말이다. tagline을 상대의 말로 바꾼다. 6·7·15·16·17·19는 persona의 성격·기분도 학습자를 묘사하고 있어(16 anxious, 17 pain 등) persona.sub(대개 순회간호사)·personality·mood도 함께 바꾼다.
- **(약) 9:** goals 「수술 위험도에 따라 이중 장갑을 결정한다」 → 「이중 장갑을 기본으로 하고, 위험이 큰 수술에서 빠뜨리지 않는다」.
- **영향:** 학습 카드는 위에 적은 곳 말고는 바뀌지 않는다. gencontent가 롤플레이 시나리오(`scenarios/gen-or.yaml`의 persona·tagline·제목)를 다시 만든다. 앞 묶음들은 tagline·brief·goals·skills만 고쳤고, persona를 바꾸는 것은 이번이 처음이다. X.0 문장은 학습자의 말로 그대로 둔다.
- **권고:** (가)는 선택 A, (나)는 tagline과 persona를 함께 바꾸기, 9는 (약)으로 바꾸기. 상황마다 새 값은 §9-1에 있다.

## 결정 3 — or-sterile-field (fix-or-sterile-field-A.md §9)

- **keyPhrase:** 63문장 모두 간호사의 말이다. 따로 검토한 9문장도 모두 유지를 권한다. 14.2 「…cover it if there's a delay」는 AORN 원문과 같아 유지(강)이다. 11.1 「chest to waist」, 2.1 「Drop it onto…」, 7.2 「re-check that section」은 대안이 있지만 유지(약)를 권한다. 10.1 「at least a foot」는 바꾸면 카드 3장이 고아가 된다.
- **U1 상황 17 tagline:** `…can we flash-sterilize it, or do we open a new set?` → `…can we use immediate-use steam sterilization, or do we open a new set?`. CMS는 flash를 낡은 말로 정했다. 권고: 바꾸기(중).
- **U2 persona.sub가 keyPhrase 화자와 어긋남:**
  - 바꾸기: 0·4 → 순회간호사, 11·12 → 소독간호사
  - 약하게 바꾸기: 2 → 소독간호사(2.1은 그래도 어긋남), 10 → 방문자·견학자
  - 보고만: 16·18·15.4
  - 권고: 바꾸기 4곳과 약하게 바꾸기 2곳을 모두 바꾸기.

## 결정 4 — keyPhrase chunks 다시 자르기

- sterile-field 11문장: 그중 5.0·18.1은 어느 쪽으로 잘라도 구가 끊긴다. 검토자가 고른 안을 쓴다.
- scrub-gowning 14문장: 그중 14.2는 en을 바꾸지 않으면 고칠 수 없어 그대로 둔다.
- 권고: 목록대로 모두 다시 자르기(앞 묶음과 같은 처리).
