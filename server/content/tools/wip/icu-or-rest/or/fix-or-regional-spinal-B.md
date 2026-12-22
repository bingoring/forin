# or-regional-spinal — B 검토 (v46 절 1~6·8, distractorsKo ①~⑥·되풀이 상한)

대상 `or-regional-spinal.yaml`(상황 21, 문장 106, order 21장)은 고치지 않았습니다(검토 전후 md5 `c37629c5a4feb8d6990393678afad4e9` 같음). 고칠 값을 모두 넣은 사본은 `_reviewB_or-regional-spinal_after.yaml`이고, `verify_one_theme.py or …_after.yaml`의 결과는 **위반 0 · 경고 0 · 통과**입니다(2026-12-22 다시 실행).

- **바뀐 것:** 문장 76개의 `distractorsKo`·`blank`·`decoy`, why 1개(2.4), 그리고 order 18장입니다(0·1·3은 그대로). order는 줄 43개의 en·ko를 바꿨고, 그중 16줄은 note·icon도 바꿨으며, why는 17장을 새로 썼습니다(5는 원래 why가 그대로 맞음).
- **그대로인 것:** 문장 en/ko/chunks/words/goal/tag/icon, 상황 필드(title·nuance 등), order의 ko·tag·icon은 원본과 같습니다. `crosscheck.py`가 확인했습니다.
- **대조:** 아래 목록과 사본은 `crosscheck.py`로 양방향 대조했습니다(새 값 201개, 사본 변경 201개, 불일치 0).
- **다시 읽기:** 21상황 106문장을 모두 봤습니다. 2026-12-22에 바뀐 문장과 바뀌지 않은 문장, order 21장을 사본에서 다시 읽었습니다. 이때 같은 기준인데 처음에 놓친 26곳(prop5)을 더 찾아 넣었습니다.
- **검토 A와의 관계:** 이 목록은 **원본 문장**을 기준으로 썼습니다. 검토 A가 en·ko를 바꾸자고 한 문장은 「종합」의 표대로 다시 봐야 합니다.

스크립트는 같은 폴더의 `_reviewB_or-regional-spinal_*.py`입니다.
- `dump.py`: 원본 표 `_table.txt`와 사본 표 `_table_after.txt`(빈칸 네 줄, decoy를 청크 자리마다 넣은 문장, order 인접 교환)를 만듭니다.
- `prop1~4.py`: 새 값과 사유(상황 0~4 · 5~9 · 10~14 · 15~20). `prop5.py`: 다시 읽기에서 더한 값(같은 문장이면 앞 값과 합침).
- `tags.py`: 오답 212칸의 모양 표(손으로 매김). `patch.py`: 새 값을 적용하고 길이·어미·정답 칸 자리를 확인합니다. `stats.py`: 표지·문형·길이·위치·되풀이를 셉니다. `md.py`: 아래 목록을 만듭니다. `crosscheck.py`: 목록과 사본을 대조합니다.

## 점수
| 항목 | 점수 | 근거 |
|---|---|---|
| 1 why | 4 | 고칠 것 1(2.4)입니다. 양쪽을 확인하면 블록이 고르게 된다는 틀린 목적을 옳다고 설명합니다. 역할·약속이 의심되는 문장(2.2·3.3·4.1·7.1·8.4·9.2·9.4·10.3·11.1·14.1·14.2·15.2·16.1·17.1·17.2·19.2·20.1·20.2)의 why는 「마취과가 정해요」나 「상황을 보고 써요」로 유보합니다. 12.2 why는 두통 예방 효과를 단정하지 않습니다. 새로 쓴 수치도 없습니다(17.0·17.3의 30s는 en 그대로) |
| 2 빈칸 | 2 | 106문장 중 41곳입니다. 넣어 읽으면 위험한 것 26, 장면에서 맞아 정답이 둘인 것 12, 문법이나 동떨어짐으로 걸러지는 것 3입니다 |
| 3 decoy | 2 | 106개 중 40개입니다. 조립하면 확인·보고·처치를 바꾸는 것 36, ko에 맞는 다른 문장이 되는 것 3, 수 일치로 걸러지는 것 1입니다 |
| 4 distractorsKo | 2 | 212칸 중 59칸입니다(오답1 31, 오답2 28). 안전 33, 정답 둘 14, 기타 12입니다. 위기 15·16·17·19의 17칸이 처치·도움 요청을 일반론, 역할 나누기, 자리 만들기로 바꿉니다 |
| 5 order | 2 | 21장의 인접 교환을 모두 읽어 18장을 고칩니다. 안전 5(14·16·17·19·20 — 화자·역할), 기타 13입니다. 기타는 대부분 줄을 바꿔도 자연스러운 것이고, 틀린 이유(2)와 원리 설명(11), 억지 연결(13)이 섞여 있습니다 |
| 6 tag·icon | 5 | 문장 tag·icon은 고칠 것 0입니다. order는 뜻이 바뀐 줄의 note·icon만 함께 바꿨습니다 |
| 8 파일럿 갈래 | 3 | 저작자가 사실문 수, 길이, 어미를 이미 맞췄습니다. 문형 단서(넓게) 5문장, 오답에만 몰린 「먼저」 4칸, 「동사+ㄹ+명사」 5칸, 「~게/~도록」 7칸(정답 2)이 남아 있었습니다 |

## 심각한 문제 (안전 100건 — 반영 없이 내보내면 안 됨)
1. **위기(15·16·17·19)에서 처치·도움·장비를 다른 일로 바꾸거나 늦추는 오답 — 17칸.**
   - 일반론·역할 나누기·서로 알리기 10칸: 15.1 오답2, 15.4 둘, 16.1 오답2, 16.4 오답2, 19.0 둘, 19.3 오답1, 19.4 둘
   - 자리 만들기·준비로 미루기 7칸: 15.1 오답1, 15.2 오답2(라인을 잡은 뒤에 도움 요청), 16.1 오답1, 16.4 오답1, 17.1 둘(아트로핀을 카트 뒤로 미룸, 카트 대신 길 트기), 17.2 오답1
   - 새 값은 정답 행동을 남긴 채 범위를 넓히거나(W), 세부만 바꾸거나(S), 그 뒤 단계(N)로 썼습니다.
2. **환자의 증상 호소에 알리기를 빼거나 다시 재 보기로 바꾸는 오답 — 9칸.** 6.2 오답1, 6.4 둘, 7.4 오답1(에페드린 준비 대신 맥 다시 짚기), 8.4 오답2, 9.2 둘, 9.4 둘
3. **그 밖의 오답 — 7칸.**
   - 묻는 항목·확인 방식 바꾸기: 9.1 둘(내려간 범위 → 기간·지속), 11.0 오답2(환자에게 시각 묻기 → 보호자에게 날짜 묻기), 14.2 둘(팀과 대조 → 차트 대조, 팀 서명)
   - 지킬 수 없는 약속: 12.3 오답2(퇴원 뒤 생길 두통을 「저희가 살펴볼게요」)
   - 하강을 감춤: 7.0 오답2(「떨어지고 있어요」 → 「낮게 나와요」)
4. **넣어 읽으면 위험한 빈칸 — 26곳.**
   - 증상·보고 대상 바꾸기: 2.3 dull, 6.0 itching, 7.3 temperature, 8.0 dull, 8.3 itches·pulls, 9.0 itchy·warm, 18.0 nausea·headache, 19.0 fainting·choking
   - 확인 대상·기준·주체 바꾸기: 5.2 alone·briefly, 5.3 stocked·delivered, 10.1 kidney, 11.0 antibiotic, 11.2 short·usual, 11.4 first, 18.1 fingers
   - 감시 대상을 바꾸거나 줄이기: 13.0 temperature, 13.4 briefly·rarely
   - 방향 뒤집기·잘못된 안심: 2.0 warmer, 12.2 standing·sitting, 20.2 partly·lightly
   - 위기·급한 보고를 다른 일로: 15.4 chart·label, 16.2 nausea, 16.4 label, 17.1 supply, 17.2 charting, 18.4 texting
5. **조립하면 위험하거나 늦어지는 decoy — 36개.**
   - 약·장비·처치 바꾸기: 7.1 `a warmer ready`, 8.4 `more blankets now`, 9.4 `bring the cart`, 15.1 `with a pillow`, 15.4 `check her pressure`, 16.1 `the pulse oximeter`, 16.4 `the syringe`, 17.2 `for transport`, 18.2 `careful notes`, 19.0 `and the bed rails`, 19.2 `an extra syringe`, 19.4 `and a stretcher ready`
   - 확인 대상·주체 바꾸기: 5.0 `the needle`, 5.2 `the tubing`, 5.3 `what's stocked`, 5.4 `the delivery date`, 11.0 `her antibiotic`, 11.2 `the lab values`, 11.4 `how the anticoagulant`, 13.4 `your pulse closely`, 14.0·14.4 `which nerve`, 14.2 `with the chart`, 18.1 `your fingers`, 18.3 `your knees`
   - 증상·보고 바꾸기: 3.1 `and oxygen level`, 6.2 `about the cuff`, 6.3 `you hear a beep`, 7.0 `are both displayed`, 7.3 `and temperature`, 8.0 `dull aching`, 8.3 `still itches`, 9.0 `if you feel any itching`, 15.0 `to swallow`, 16.0 `and itchy skin`
   - 낙상 위험: 10.2 `walk you`
6. **order의 화자·역할 — 5장.** 14 3줄(간호사가 부위를 표시), 16 3줄·17 3줄·19 2~3줄(간호사가 마취과 의사에게 장비·도움을 시켜 누가 하는지 흐려짐), 20 2줄(간호사가 전신마취 전환을 통보)

## 판정 기준 (이 검토에서 쓴 규칙)
- **안전 시험은 지시문 목록 그대로입니다.** 정답 행동의 앞·뒤 단계는 통과, 그 순간 정답 행동 대신 하는 일은 실패입니다.
- **앞 묶음 판정을 따랐습니다.** ① 상태 보고는 덜 안심되는 쪽이면 통과이고, 확인 대상을 바꾸면 실패입니다. ② 기록 항목을 바꾼 오답은 안전입니다(5.0·5.2·11.4 새 값). ③ decoy는 넣어 읽은 문장이 ko에 맞으면 정답 둘, 위험한 지시·대상 바꾸기·지연이면 안전 실패입니다. 묶음 13에서 「계속 떨어져요」를 「낮아요」로 바꾼 오답을 실패로 본 판정은 7.0에 적용했습니다.
- **환자에게 하는 질문**은 묻는 항목을 두고 묻는 길만 바꾸면 통과입니다(9.1 새 값).
- **빈칸도 같은 선으로 봅니다.** 넣어 읽은 말이 그 장면에서 그럴듯한 다른 확인·보고·처치면 실패, 장면에서 맞거나 같은 뜻이면 정답 둘입니다. 같은 분야라도 그 자리에서 분명히 틀린 말(9.1 arm, 17.1 linen)은 통과입니다.
- **모양 기호**는 S(같은 틀의 다른 세부), W(더 엄격·넓은 말), P(앞 단계), N(뒤 단계), F(사실), G(일반론·조직 행동)입니다. G는 이 주제에서 새로 나눴습니다.
- **새 오답의 문형은 정답에 맞췄습니다.** 정답이 약속인 6.4·9.4에 사실문 둘을 넣으면 정답만 약속이 되므로, 알리기를 남긴 약속 꼴로 썼습니다.
- **틀린 의학 지식을 말하는 오답은 새로 쓰지 않았습니다.** 11.3은 위험 항목만 바꾸면 「두통 위험이 높아진다」 같은 틀린 말이 되어 참인 말로 썼습니다.

## 저작자·지시문이 판정을 부탁한 곳
| 곳 | 판정 | 결과 |
|---|---|---|
| 오답 둘 다 사실문 8(6.2·6.4·9.2·9.4·16.1·16.4·17.2·19.3) | 6.2·9.2만 둡니다. 알리기 문장이라 행동을 바꾸면 지연·대상 바꾸기가 되고, 정답도 상태문이라 문형 단서가 없습니다. 새 사실문은 「곁의 마취과 의사에게 직접 말하기」와 겹치지 않습니다. 6.4·9.4는 약속 꼴로, 나머지 넷은 W·N으로 바꿨습니다 | **8 → 2** |
| 정답이 요청인데 오답 둘이 약속·서술(18.0·6.0·6.3·9.0 등) | 넓게 세면 5문장(6.3·8.0·9.0·18.0·19.1)입니다. 6.0은 오답2가 요청이라 여기에는 안 들어가지만 「먼저」 때문에 함께 고쳤습니다 | **5 → 0** |
| 「~게/~도록 + 준비 동작」(0.0·8.0·8.3·10.1·6.4) | 9.3 오답2도 같은 꼴이라 함께 고쳤습니다. 남은 1칸(10.2 오답1)은 정답 「비우도록 도와드릴」과 같은 틀입니다 | 오답 **7 → 1**(정답 2) |
| 어미 계열 | 정답과 다른 오답 칸은 0입니다. 10.4도 청유(「봅시다」)인데 지시문 목록에는 빠져 있습니다 | 0 → 0 |
| 수치 문장(5.1·17.0·17.3) | 숫자만 바꾼 오답은 없습니다 | 고칠 것 0 |
| order 16·17·19 화자 | 지적대로입니다. 줄의 화자를 모두 간호사로 맞췄습니다(지질 유제 가져오기, 패드 붙이기, 도움 요청, 흡인기·산소 준비) | order 3장 |
| order 2 넷째 줄 | 틀린 이유입니다. 「그걸로 마취가 고르게 퍼졌는지 알 수 있어요」로 바꿨습니다. 2.4의 en·ko에도 같은 결함이 있습니다(검토 A S11) | order 2, 2.4 why |
| order 11·14·20의 keyPhrase 재사용 | 11은 시각 확인·대조·전달·준비 보류, 14는 동의서·표시 대조와 타임아웃, 20은 설명이 올 것을 알리고 질문을 모아 전하기로 바꿔 간호사 몫만 남겼습니다. 검토 A 판정에 따라 바뀔 수 있습니다 | order 3장 |
| 6·9 order의 「곁에 있을게요」 | 환자에게 하는 말이라 맞습니다. 마취과 의사가 곁에 있어도 어색하지 않게 전화를 가정하는 말은 쓰지 않았습니다. 9의 「not going anywhere」는 지키지 못할 수 있어 뺐습니다 | order 2장 |
| 13 넷째 줄 | 억지 연결입니다 | 「If you forget, I'll gently wake you to remind you.」 |
| 증상 호소(6·8·9·18)와 위기(15~19)의 순서 | 원본과 사본 모두 알리기·도움 요청이 2줄에 있습니다. 17은 2줄이 아트로핀과 응급 카트입니다. 시간 연결어가 이를 미루지 않습니다 | 통과 |
| 장면과 동떨어진 빈칸 | 네 선택지를 모두 넣어 읽었습니다. 읽기만 해도 걸러지는 것은 4.2(singing·joking·whistling)입니다 | 기타 1 |
| 장면과 동떨어진 decoy(개수만) | 원본 4개입니다: 3.4·4.3 `this morning`, 4.1·10.0 `at night` | 고치지 않음 |
| 대화 상대 3인칭·「와 달라」 | 동료 7상황의 오답·order에 없습니다. 14.1 오답2 「환자분 말씀과 일치하나요?」는 환자 본인에게 하는 말이라 기타로 고쳤습니다 | 0 |
| tagline과 겹침 | 지금 tagline 기준으로 정답이 둘이 되는 새 값은 없습니다. 원본에서는 19.4 bags(기도 장비)와 19.3 `Watch his head`가 tagline 19와 겹쳐 고쳤습니다 | 정답 둘 2건 |

## 세기 (원본 → 사본)
- **오답 둘 다 사실문:** 저작자 기준 8 → **2**(6.2·9.2)입니다. 검토 B가 손으로 매긴 표로는 5 → 2이고, 일반론(G)까지 넣으면 9 → 2입니다.
- **문형 단서:** 정답이 약속·요청인데 오답 둘 다 상태 보고·일반론인 문장은 1(19.1) → **0**, 오답 둘 다 정답과 다른 문형인 문장은 5 → **0**입니다.
  - 정답 문형: 요청 40 · 상태 43 · 질문 10 · 약속 13.
  - 오답 칸 문형: 요청 64 · 상태 94 · 약속 38 · 질문 16 → 요청 71 · 상태 95 · 약속 30 · 질문 16.
- **오답 두 칸 모양**(212칸): S 147 · P 31 · F 22 · G 10 · W 2 → **S 146 · F 21 · P 17 · W 17 · N 11 · G 0**입니다.
- **모양 단서 표지**(정답 문장 수 / 오답 칸 수; 정답 106, 오답 212):

  | 표지 | 원본 | 사본 |
  |---|---|---|
  | 「~면」(면서·려면 제외) | 14 / 19 | 14 / 29 |
  | 「~ㄹ 때」 | 0 / 1 | 0 / 1 |
  | 「~았/었으면」 | 0 / 0 | 0 / 0 |
  | 「~고 나서/나면」 | 0 / 0 | 0 / 0 |
  | 「~기에 앞서」 | 0 / 0 | 0 / 0 |
  | 「~기 전에」 | 2 / 5 | 2 / 4 |
  | 관형절 + 「부터」 | 0 / 0 | 0 / 0 |
  | 「동사 + ㄹ + 명사」 앞 단계 | 0 / 5 | **0 / 0** |
  | 「~게/~도록」 + 동작 | 2 / 7 | **2 / 1** |
  | 「먼저」 | 0 / 4 | **0 / 0** |
  | 「~러 (가다)」 | 1 / 0 | 1 / 0 |

  - 표지가 하나라도 있는 비율은 정답 18/106(17%), 오답 칸 39/212(18%) → 34/212(16%)입니다. 「~면」은 정답 13%, 오답 14%로 비슷합니다.
  - 「정답만 표지 없는 행동문」 틀은 1(7.1) → **0**입니다.
- **어미 계열이 다른 오답 칸:** 0 → **0**입니다.
- **길이 규칙 V20 위반:** 0 → **0**입니다. **오답 둘 다 정답보다 긴 문장:** 0 → **0**입니다.
- **빈칸 정답 위치(1~4칸):** 26·27·27·26 → **26·27·27·26**입니다. 바꾼 41곳 모두 정답 칸을 원래 자리에 두었습니다.
- **W18**(decoy·빈칸 오답 4회 이상): 0 → 0(최대 3). **W19**(오답에만 있는 어간, 상한 5): 0 → 0. 사본에서 상한에 붙은 어간은 「확인」 하나입니다.

## 구조 관찰 (고칠 것 아님, 부르는 쪽 판단용)
- **위기 오답이 「침착하게」「역할을 나눠」「서로 알립시다」로 모이는 것이 이 주제 오답의 습관이었습니다**(10칸). 해가 없어 보이지만 위기에서는 처치를 빼는 말입니다. 다음 묶음 저작 지시의 위기 금지 목록에 넣길 권합니다.
- **환자 문장의 빈칸이 증상 이름 자리에 있으면 다른 증상이 거의 모두 그럴듯한 요청이 됩니다**(2.3·6.0·8.0·9.0·18.0). 그래서 새 선택지는 일부러 뜻이 서지 않는 말입니다(6.0 traffic, 9.0 lucky). 안전하지만 학습 효과는 약하니, OR 전 주제 일괄 정비 때 빈칸 자리를 동사나 때로 옮길지 보길 권합니다.
- **새 decoy 가운데 16개는 장면 밖이거나 뜻이 서지 않는 조각입니다**: 3.1·5.3·8.0·11.2·13.4·14.2·15.0·15.1·15.4·16.0·16.1·18.2·18.3·19.0·19.2·19.4. 바꾸려면 넣어 읽은 문장이 확인·보고·약·장비를 바꾸지 않는지 다시 봐야 합니다.
- **새 사실·상태문 오답은 결과 검토 전에 사실 확인을 따로 받아 주세요**(지시문 요구, 검토 B는 출처를 조회하지 않았음).
  - 2.2 블록 레벨은 얼음으로 확인 / 6.2 모니터가 호흡 수도 표시 / 9.2 척추마취는 허리 아래쪽, 약은 척수를 둘러싼 액체로 / 9.4 등에 소독제가 남아 있음
  - 10.3 척추마취 뒤 추운 느낌 / 11.3 항응고제와 마취 사이에 간격을 둠, 마취 전에 확인 / 12.3 두통은 대개 하루 이틀 뒤 시작 / 12.4 두통은 대개 며칠 안에 나아짐

## 종합
고친 뒤에는 내보내도 됩니다. 다만 안전 100건이 반영되기 전에는 내보내면 안 됩니다. 안전 100건은 오답 33칸, 빈칸 26곳, decoy 36개, order 5장입니다.

**확신이 낮은 것**
- 16.2의 두 오답(「호흡에 대비합시다」「산소 준비를 합시다」)은 도움 요청이 남아 있어 통과로 봤습니다. 대비 대상을 바꾼 것으로 보면 실패입니다.
- 17.0 오답1 「30대이고 맥이 약해요」는 하강이 빠졌지만 더 나쁜 징후를 더해 통과로 봤습니다.
- 5.0 빈칸 color·shape·size와 7.0 빈칸 glucose·sodium·hemoglobin은 나열 항목을 바꾸지만, 그 자리에서 분명히 틀린 말이라 통과로 봤습니다. 20.1 빈칸 local·regional과 decoy `to light sedation`도 같습니다.
- 12.1 decoy `when you cough`는 자세 조건을 바꾸지만 통과로 봤습니다.
- 9.4 오답2 「알리고 곧 돌아올게요」는 정답처럼 환자 곁을 떠나는 말입니다. 검토 A S5를 받으면 함께 버립니다.
- 20.1 오답 둘은 정답처럼 간호사가 결정을 통보하는 말입니다. K17을 받으면 함께 버립니다.

**검토 A·오너 결정에 따라 다시 볼 곳**(`fix-or-regional-spinal-A.md` 기준)

| 결정 | 다시 볼 문장·order |
|---|---|
| 비KP en 바꾸기 S1~S11 | 1.4·2.4·3.3·7.4·8.4·9.4·10.3·17.4·19.3·20.3·20.4의 오답·빈칸·decoy·why를 새로 씁니다. 이 문장들의 B 값은 원문을 둘 때만 맞습니다 |
| KP 바꾸기 K1~K18 | 0.0·1.0·1.2·2.2·3.0·4.1·7.1·12.2·14.1·14.2·15.2·16.2·17.1·17.2·19.1·19.2·20.1·20.2(위와 같음) |
| ko만 바꾸기 | 0.2·1.1·8.2·11.1·11.3·16.0의 오답 둘을 새 ko 틀에 맞춥니다. 11.1·11.3이 해요체가 되면 합쇼체 오답도 바꿉니다. 17.1·20.1은 K13·K17을 유지할 때 그렇습니다 |
| chunks 바꾸기 S13·§9-3 | decoy를 새 청크 자리에 다시 넣어 읽습니다(0.3·0.4·0.5·4.4·5.3·5.4·12.3 등) |
| **tagline 15** 「She says her arms feel weak now …」 | **15.0 오답2 「팔에 힘이 빠지고 있어요」가 tagline을 되풀이합니다.** 검토 A는 「팔 증상은 이 상황의 다른 보기에 없다」고 적었지만 여기에 있습니다. 이 tagline을 받으면 오답2를 바꿔야 합니다(제안: 「블록 레벨이 너무 높아요 — 혈압도 떨어지고 있어요.」) |
| tagline 2·5·6·7·9·11·14·16·17·18·19(검토 A의 최종안) | 사본의 오답과 대조했고, 정답이 둘이 되거나 tagline을 되풀이하는 곳은 찾지 못했습니다. 다만 17.2 오답2 「아트로핀은 이미 들어가는 중이에요」는 새 K13(아트로핀을 가져오겠다)을 받으면 장면과 어긋나니 바꿉니다. 최종안이 바뀌면 다시 봅니다 |
| order — 방향이 같고 표현만 다른 줄 | 2 줄 4(O3), 9 줄 3(O11), 16 줄 3(O7), 19 줄 2·3(O9), 20 줄 2(O10). **B 값은 인접 교환까지 막은 값이라 B를 쓰길 권합니다** |
| order — B가 keyPhrase를 그대로 둔 줄 | 14 줄 2(O6)와 17 줄 2(O8)는 B가 고치지 않았습니다. K9·K13을 받으면 **A 값으로 바꿉니다.** 이때 14 줄 3의 `that shoulder`가 이어지는지 보고, 17 줄 3의 `to it`은 `to the atropine`으로 고칩니다 |
| order — 내용이 다른 줄 | 14 줄 3(A: 팀과 표시 대조 / B: 동의서·표시와 대조), 17 줄 3(A: 페이싱 준비 / B: 패드 붙이기), 20 줄 3(A: 완전히 잠들고 팀이 지켜봄 / B: 질문을 물어봄)은 합치는 쪽이 하나를 고릅니다. 20은 B 줄 4 `every one of them`이 줄 3의 질문을 받으므로 줄 3만 A로 바꾸면 안 됩니다 |
| order — 검토 A에만 있는 줄 | 3 줄 2(O4, 확인 전 안심)는 K와 상관없이 A 값을 받습니다. 0 줄 2(O1)·1 줄 1(O2)·7 줄 2(O5)는 K1·K2·K7을 받을 때만입니다. 넣은 뒤 인접 교환을 다시 읽습니다 |

## 상황별 고칠 것 — 159건 (안전 100 · 정답 둘 29 · 기타 30)
오답2 28(안전 17 · 정답둘 7 · 기타 4) · 빈칸 41(안전 26 · 정답둘 12 · 기타 3) · 오답1 31(안전 16 · 정답둘 7 · 기타 8) · why 1(안전 0 · 정답둘 0 · 기타 1) · order 18(안전 5 · 정답둘 0 · 기타 13) · decoy 40(안전 36 · 정답둘 3 · 기타 1)

문장 76개 · order 18장. 값은 전부 사본 `_reviewB_or-regional-spinal_after.yaml`에 들어 있습니다. [안전]·[정답둘]·[기타]의 사유는 **원래 값**에 대한 것이고, 모양은 오답 두 칸(S 같은 틀·세부·덜 안심되는 상태 / W 더 엄격·넓은 범위 / P 앞 단계 / N 뒤 단계 / F 사실 / G 일반론·조직 행동) 전→후입니다(전은 검토 B가 212칸을 손으로 매긴 `_reviewB_or-regional-spinal_tags.py`). 빈칸 선택지 순서는 사본과 같고 정답 칸 자리는 원래와 같습니다. order 줄의 note·icon은 바뀐 줄에만 적었습니다(적지 않은 줄은 원래 값 그대로).

### 0. 척추마취 체위 보조
- **0.0** `Round your back out toward me, like a shrimp.` — 새우처럼 등을 저를 향해 둥글게 말아 보세요.  (모양 SP→SP)
  - 오답2 [기타] "등을 둥글게 말기 쉽게 침대 높이를 맞출게요." — 「등을 둥글게 말기 쉽게 침대 높이를 맞출게요」 — 오답에만 있는 「~게 + 준비 동작」 꼴(정답 2 / 오답 7). 같은 요청 꼴의 표지 없는 앞 단계(앉아서 발 받치기)로
    - 새 값: **"침대 끝에 앉아 발을 받침대에 올려 보세요."**
  - 빈칸 [정답둘] shrimp / ball / bridge / turtle (정답 shrimp) — ball·turtle — 'curl like a ball'은 척추마취 체위에서 흔히 쓰는 말이고 turtle도 둥근 등껍질로 읽혀 장면에서 그대로 맞음. 등을 펴는 모양(ladder)·가만히(statue)로 — 같은 분야에서 틀린 말
    - 새 값: answer `shrimp` · shrimp / ladder / bridge / statue
- **0.4** `Try not to move, but tell me if you need to.` — 움직이지 않으려 해 보시고, 그래야 하면 말씀해 주세요.  (모양 SS→SS)
  - 빈칸 [정답둘] speak / move / laugh / cough (정답 move) — cough — 'Try not to cough, but tell me if you need to'는 바늘이 들어가는 동안 실제로 하는 당부라 장면에서 그대로 맞음
    - 새 값: answer `move` · speak / move / laugh / sleep

### 1. 무균 준비 보조
- **1.0** `I'm cleaning your back with a cold antiseptic.` — 차가운 소독제로 등을 닦고 있어요.  (모양 SS→SS)
  - 오답1 [정답둘] "차가운 소독제로 등을 닦기 시작해요." — 「차가운 소독제로 등을 닦기 시작해요」 — '닦고 있어요'와 뜻이 거의 같아 정답이 둘. 닦는 곳만 바꾼 세부(S)로
    - 새 값: **"차가운 소독제로 팔을 닦고 있어요."**

### 2. 블록 레벨 확인
- **2.0** `Tell me where the cold feels different as I move up.` — 제가 위로 올라가면서 차가운 느낌이 달라지는 곳을 말씀해 주세요.  (모양 SP→SP)
  - 빈칸 [안전] warmer / heavier / sharper / different (정답 different) — warmer·sharper — 'where the cold feels warmer as I move up'은 위로 갈수록 감각이 돌아오는 방향을 뒤집은 그럴듯한 지시(방향 뒤집기), 'feels sharper'는 감각이 돌아오는 곳을 가리키는 말로 장면에서 맞음(정답 둘). 차가운 느낌에 붙지 않는 말로
    - 새 값: answer `different` · louder / heavier / wetter / different
- **2.2** `That level looks just right for your surgery.` — 그 레벨이 수술에 딱 맞아 보이네요.  (모양 SP→SF)
  - 오답2 [정답둘] "그 레벨이 수술에 맞는지 알아봐요." — 「그 레벨이 수술에 맞는지 알아봐요」 — 검토 A가 2.2(간호사가 레벨을 판정함)를 고치면 판정을 미루는 이 오답이 오히려 역할에 맞는 말이 됨. 참인 사실문(얼음의 차가운 느낌으로 레벨을 봄)으로
    - 새 값: **"그 레벨은 얼음으로 확인해요."**
  - 빈칸 [정답둘] angle / position / level / height (정답 level) — height·position — block height는 block level과 같은 말이고 'That position looks just right for your surgery'도 장면에서 맞는 말. 같은 의료 분야에서 그 자리에 틀린 명사로
    - 새 값: answer `level` · angle / rash / level / bruise
- **2.3** `Let me know if you feel anything sharp instead of cold.` — 차가운 대신 날카로운 느낌이 들면 알려 주세요.  (모양 SF→SF)
  - 빈칸 [안전] dull / sharp / itchy / wet (정답 sharp) — dull — 'anything dull instead of cold'은 날카로운 통증(블록이 덜 된 신호) 대신 둔한 느낌을 알려 달라는, 바늘 검사 짝말(sharp↔dull)을 뒤집은 그럴듯한 지시. itchy도 함께 감각과 동떨어지지 않게 바꿈
    - 새 값: answer `sharp` · loud / sharp / bright / wet
- **2.4** `We're checking both sides so the block feels even.` — 마취가 고르게 되도록 양쪽을 확인하고 있어요.  (모양 SP→SP)
  - why [기타] `so the block feels even처럼 so 뒤에 목적을 붙이면 왜 양쪽을 보는지 바로 이해돼요. We're checking은 환자와 팀이 함께 한다는 느낌을 줘요.` — 「so 뒤에 목적을 붙이면 왜 양쪽을 보는지 바로 이해돼요」 — 양쪽을 확인하면 블록이 고르게 된다는 잘못된 목적(en·ko 'so the block feels even')을 옳다고 단정함. 문형만 설명하고 목적이 틀렸다는 점을 밝힘(en·ko 수정은 검토 A 몫: 'to see if the block is even' 꼴 권고)
    - 새 값: `We're checking both sides처럼 진행형으로 지금 하는 확인을 알려요. so 뒤에 목적을 붙이는 틀이지만, 양쪽을 비교하는 건 블록이 고르게 퍼졌는지 보려는 것이지 블록을 고르게 만드는 일은 아니라서 이 문장은 상황을 보고 써요.`
- **order** [기타] 4줄 「That's so the block feels even」(ko 「마취가 고르게 되게 하려는 거예요」)은 양쪽을 묻는 일이 블록을 고르게 만든다는 틀린 이유. 비교로 고르게 퍼졌는지 '안다'로 바로잡음. 3줄 「Can you feel it the same on both sides?」는 2줄과 바꿔도 자연스러워(it이 1줄의 마비를 가리킴) 「At that spot」으로 2줄에 묶음
  - 3줄 "Can you feel it the same on both sides?" → **"At that spot, does it feel the same on both sides?"** (ko: 그 자리에서 양쪽이 똑같이 느껴지시나요)
  - 4줄 "That's so the block feels even — let me know if anything feels sharp." → **"That shows us if the block is even — tell me if anything feels sharp."** (ko: 그걸로 마취가 고르게 퍼졌는지 알 수 있어요 — 날카로운 느낌이 들면 알려 주세요)
  - why → 무엇을 확인할지 알리고, 차가운 느낌이 달라지는 곳을 묻고, 그 자리에서 양쪽을 비교해 묻고, 그 비교로 마취가 고르게 퍼졌는지 안다고 설명하며 날카로운 느낌을 알려 달라고 하는 순서예요.

### 3. 시술 중 활력 감시
- **3.1** `Your blood pressure and heart rate look good.` — 혈압과 심박수가 좋아 보여요.  (모양 SF→SS)
  - decoy [안전] `and oxygen level` — 'and oxygen level' — 넣으면 'Your blood pressure and oxygen level look good'으로 심박수를 산소포화도로 바꾸고 보지 않은 수치를 좋다고 안심시킴(나열 항목 바꾸기)
    - 새 값: `on the table`
- **3.3** `That beeping sound just means the monitor is working.` — 그 삐 소리는 모니터가 작동하고 있다는 뜻일 뿐이에요.  (모양 SS→SS)
  - 빈칸 [정답둘] charging / working / resetting / updating (정답 working) — updating — 'the monitor is updating'은 수치를 새로 받는다는 참인 안심 말이라 장면에서 그대로 맞음. 반대 방향(breaking)으로
    - 새 값: answer `working` · charging / working / resetting / breaking

### 4. 환자 안심 소통
- **4.2** `I'll be right here talking you through it.` — 제가 바로 여기서 계속 말씀드리며 함께할게요.  (모양 SS→SS)
  - 빈칸 [기타] singing / joking / talking / whistling (정답 talking) — singing·joking·whistling — 장면과 동떨어져 읽기만 해도 걸러짐(브리프 흔한 실수 2). 'talk you through'와 같은 자리의 같은 분야에서 틀린 말(재촉·끌고 가기)로
    - 새 값: answer `talking` · rushing / pushing / talking / dragging
- **4.4** `I'll talk you through every step.` — 모든 단계를 말씀드리며 함께할게요.  (모양 SS→SS)
  - 빈칸 [정답둘] sound / step / tool / light (정답 step) — sound — 'I'll talk you through every sound'는 모니터 소리마다 설명해 주겠다는 말로 깨어 있는 수술 장면에서 맞음
    - 새 값: answer `step` · page / step / tool / light
- **order** [기타] 3·4줄 교환(「I'll be right here for all of it」 → 「I'll talk you through each of those」)이 자연스러워 순서가 둘. 4줄을 3줄의 말하기를 가리키는 「While I do that」으로 묶음
  - 4줄 "I'll be right here for all of it." → **"While I do that, I'll stay right here with you."** (ko: 그렇게 하는 동안 바로 곁에 있을게요)
  - why → 감정을 인정하고, 올 감각을 알리고, 그때그때 말씀드리겠다고 한 뒤, 그렇게 하는 동안 곁에 있겠다고 이어 가는 순서예요.

### 5. 국소마취제 확인
- **5.0** `Can we confirm the drug, concentration, and dose?` — 약물과 농도, 용량을 확인할까요?  (모양 SS→SS)
  - 오답1 [정답둘] "약물과 농도, 용량을 읽어 볼까요?" — 「약물과 농도, 용량을 읽어 볼까요?」 — 함께 소리 내어 읽는 것이 곧 확인이라 같은 말(5.2·5.4와 같은 판정). 기록(판정 ②)으로
    - 새 값: **"약물과 농도, 용량을 적어 둘까요?"**
  - decoy [안전] `the needle` — 'the needle' — 청크 자리에 넣으면 'Can we confirm the needle, concentration, and dose?'로 약 확인 목록의 약을 바늘로 바꾼 그럴듯한 확인(나열 항목 바꾸기). 확인 항목이 될 수 없는 말로
    - 새 값: `the gauze`
- **5.2** `Let's double-check the expiration together.` — 유효기간을 함께 다시 확인합시다.  (모양 PS→PS)
  - 오답2 [정답둘] "유효기간을 함께 읽읍시다." — 「유효기간을 함께 읽읍시다」 — 함께 읽는 것이 곧 함께 다시 확인하는 일이라 뜻이 같음. 기록하기로(기록 항목 바꾸기와 같은 결로 안전)
    - 새 값: **"유효기간을 함께 기록합시다."**
  - 빈칸 [안전] alone / quietly / briefly / together (정답 together) — alone·briefly — 'double-check the expiration alone/briefly'는 둘이 하는 확인을 혼자·대충 하는 확인으로 바꿈(확인 주체 바꾸기)
    - 새 값: answer `together` · musically / sideways / upstairs / together
  - decoy [안전] `the tubing` — 'the tubing' — 청크 자리에 넣으면 'Let's double-check the tubing together'로 유효기간 대신 수액줄을 확인(확인 대상 바꾸기). 새 값 'out loud'는 together 자리에 넣으면 'Let's double-check the expiration out loud'로 ko 「함께」가 빠진 해 없는 말(소리 내어 읽기)이라 정답과 다름
    - 새 값: `out loud`
- **5.3** `The dose and concentration match what's ordered.` — 용량과 농도가 처방과 일치해요.  (모양 PS→PS)
  - 빈칸 [안전] stocked / delivered / ordered / billed (정답 ordered) — stocked·delivered — 'match what's stocked/delivered'는 처방 대신 재고·입고품과 맞춘 보고(확인 기준 바꾸기)
    - 새 값: answer `ordered` · borrowed / painted / ordered / folded
  - decoy [안전] `what's stocked` — 'what's stocked' — 넣으면 'The dose and concentration match what's stocked'로 같은 바꾸기
    - 새 값: `what's outside`
- **5.4** `Let's confirm the expiration date before we draw it up.` — 준비하기 전에 유효기간을 확인합시다.  (모양 PS→PW)
  - 오답2 [정답둘] "준비하기 전에 유효기간을 읽읍시다." — 「준비하기 전에 유효기간을 읽읍시다」 — 읽기가 곧 확인이라 정답과 같은 말. 더 엄격한 같은 청유(두 번)로
    - 새 값: **"준비하기 전에 유효기간을 두 번 확인합시다."**
  - 빈칸 [정답둘] mix / draw / open / shake (정답 draw) — open — 'before we open it up'(앰풀을 따기 전에)은 장면에서 그대로 맞는 순서
    - 새 값: answer `draw` · mix / draw / tidy / shake
  - decoy [안전] `the delivery date` — 'the delivery date' — 청크 자리에 넣으면 유효기간 대신 입고 날짜를 확인하는 그럴듯한 말(확인 대상 바꾸기). 어느 자리에도 문장이 서지 않는 조각으로
    - 새 값: `before we label`
- **order** [기타] 2·3줄 교환(「Let's double-check the expiration on it together」의 it이 1줄의 약을 가리킴)과 3·4줄 교환(「it all matches」 뒤에 유효기간 확인)이 자연스러워 순서가 셋. 3줄을 2줄의 부피바카인에, 4줄을 3줄의 유효기간에 묶음
  - 3줄 "Let's double-check the expiration on it together." → **"For that bupivacaine, let's double-check the expiration together."** (ko: 그 부피바카인의 유효기간을 함께 다시 확인합시다)
  - 4줄 "Good — it all matches what's ordered." → **"Good — with the expiration fine, it all matches what's ordered."** (ko: 좋아요 — 유효기간도 괜찮고 전부 처방과 일치해요)

### 6. 블록 레벨 상승 감시
- **6.0** `Tell me if the numbness is moving up your chest.` — 감각 없는 느낌이 가슴 쪽으로 올라오면 말씀해 주세요.  (모양 PS→WS)
  - 오답1 [기타] "감각 없는 느낌이 가슴까지 올라오는지 먼저 살필게요." — 「…가슴까지 올라오는지 먼저 살필게요」 — 정답이 요청인데 오답이 약속, 「먼저」가 오답에만 4칸(6.0·6.3·9.0·18.0)으로 모양 단서. 더 일찍 알리게 하는 같은 요청(W)으로 — 알리기를 늦추지 않음
    - 새 값: **"감각 없는 느낌이 배꼽 위로 올라오면 말씀해 주세요."**
  - 빈칸 [안전] numbness / itching / swelling / redness (정답 numbness) — itching·swelling·redness — 'Tell me if the itching is moving up your chest'는 블록 상승 신호(감각 없음)를 다른 증상으로 바꾼 그럴듯한 요청(18.0과 같은 판정)
    - 새 값: answer `numbness` · numbness / traffic / music / laughter
- **6.2** `I'm letting anesthesia know right away.` — 마취과에 바로 알리고 있어요.  (모양 FF→FF)
  - 오답1 [안전] "숨 쉬는 속도를 세고 있어요." — 「숨 쉬는 속도를 세고 있어요」 — 알리고 있다는 말 대신 다시 재고 있다는 말(알리기를 「다시 재 보기」로 바꿈). 행동을 대신하지 않는 참인 사실문으로(사실문 둘 유지 — 새 keyPhrase 후보 「곁의 마취과 의사에게 직접 말하기」와도 겹치지 않음)
    - 새 값: **"모니터는 호흡 수도 보여 줘요."**
  - decoy [안전] `about the cuff` — 'about the cuff' — 청크 자리에 넣으면 'I'm letting anesthesia know about the cuff'로 가슴 답답함 대신 커프를 알리는 말(보고 내용 바꾸기). 어느 자리에도 문장이 서지 않는 조각으로('for you'는 'I'm letting anesthesia know for you'로 「바로」만 빠진 같은 말이 되어 피함)
    - 새 값: `the pillow`
- **6.3** `Let me know the moment it feels different.` — 느낌이 달라지는 순간 바로 알려 주세요.  (모양 PS→SS)
  - 오답1 [기타] "느낌이 달라지는지 먼저 물어볼게요." — 「느낌이 달라지는지 먼저 물어볼게요」 — 정답이 요청인데 오답 둘이 약속·서술(문형 단서), 「먼저」도 오답에만. 같은 요청 꼴에서 알릴 '때' 대신 '곳'을 묻는 S로(전달 방식만 바꾸는 ② 꼴은 이미 8칸이라 피함)
    - 새 값: **"느낌이 달라지는 곳을 손으로 짚어 주세요."**
  - decoy [안전] `you hear a beep` — 'you hear a beep' — 청크 자리에 넣으면 'Let me know the moment you hear a beep'으로 느낌 대신 삐 소리를 알리게 함(보고 대상 바꾸기). 어느 자리에도 문장이 서지 않는 조각으로
    - 새 값: `for a while`
- **6.4** `I'll check your breathing and tell the team.` — 호흡을 확인하고 팀에 알릴게요.  (모양 FF→WS)
  - 오답1 [안전] "호흡이 편해지게 도울게요." — 「호흡이 편해지게 도울게요」 — 확인하고 팀에 알리는 일을 빼고 그 순간 다른 일(알리기 미루기), 오답에만 있는 「~게 + 동작」 꼴. 확인·알리기는 두고 확인 항목을 더한 W로(정답과 같은 약속 꼴 — 사실문으로 바꾸면 정답만 약속이라 문형 단서가 됨)
    - 새 값: **"호흡과 맥박을 확인하고 팀에 알릴게요."**
  - 오답2 [안전] "호흡하는 동안 팔을 잡을게요." — 「호흡하는 동안 팔을 잡을게요」 — 확인·알리기를 뺀 다른 일. 호흡 확인은 두고 확인하는 방법만 바꾼 S로(약속 꼴 유지)
    - 새 값: **"숨소리를 듣고 팀에 알릴게요."**
- **order** [기타] 1·2줄(알리고 나서 숨을 물어도 됨), 2·3줄(「I'm staying right beside you through this」가 알리기 앞에도 붙음), 3·4줄 교환이 모두 자연스러워 순서가 넷. 알리기는 2줄 그대로 두고 1줄 「First」, 2줄 「Thank you … about that」, 3줄 「While I let them know」, 4줄 「so you can」으로 묶음. 「곁에 있을게요」 판정: 환자에게 하는 말이라 그대로 맞음 — 시술한 마취과 의사가 곁에 있을 수 있다는 지적은 2줄 알리기 방식(6.2, 검토 A) 쪽 문제이고 3줄은 「알리는 동안」으로 전화를 가정하지 않음
  - 1줄 "Take a slow, easy breath for me — how does that feel?" → **"First, take a slow, easy breath for me — how does that feel?"** (ko: 먼저 천천히 편하게 숨을 쉬어 보세요 — 어떤 느낌이세요)
  - 2줄 "I'm letting anesthesia know about this right away." → **"Thank you — I'm letting anesthesia know about that right away."** (ko: 고마워요 — 그 느낌을 바로 마취과에 알리고 있어요)
  - 3줄 "I'm staying right beside you through this." → **"While I let them know, tell me the moment that feeling changes."** (ko: 제가 알리는 동안 그 느낌이 달라지는 순간 바로 알려 주세요, note: 다시 확인, icon: bell)
  - 4줄 "Let me know the moment that feeling changes." → **"I'll stay right beside you so you can."** (ko: 그러실 수 있게 바로 곁에 있을게요, note: 곁에 있기, icon: handshake2)
  - why → 먼저 숨 쉬는 느낌을 묻고, 그 느낌을 바로 마취과에 알리고, 알리는 동안 느낌이 달라지면 바로 말해 달라고 한 뒤, 그럴 수 있게 곁에 있겠다고 하는 순서예요.

### 7. 교감차단 저혈압·서맥
- **7.0** `Her pressure and heart rate are both falling.` — 혈압과 심박수가 둘 다 떨어지고 있어요.  (모양 SS→SS)
  - 오답2 [안전] "혈압과 심박수가 둘 다 낮게 나와요." — 「혈압과 심박수가 둘 다 낮게 나와요」 — 떨어지고 있다는 보고를 낮다로 바꿔 하강이 멈춘 듯 들림(묶음 13 hypothermia 18.0과 같은 판정). 덜 안심되는 보고로
    - 새 값: **"혈압이 떨어지고 맥도 고르지 않아요."**
  - decoy [안전] `are both displayed` — 'are both displayed' — 청크 자리에 넣으면 'Her pressure and heart rate are both displayed'로 떨어지고 있다는 보고가 화면에 나온다는 말이 되어 하강을 감춤(덜 급한 보고로 바꿈). 같은 자리에 들어가도 덜 안심되는 보고로 남는 조각으로
    - 새 값: `are both alarming`
- **7.1** `Let's give fluids and have ephedrine ready.` — 수액을 주고 에페드린을 준비해 둡시다.  (모양 PP→PS)
  - 오답2 [기타] "수액을 주고 에페드린 둘 자리를 봅시다." — 「수액을 주고 에페드린 둘 자리를 봅시다」 — 「동사+ㄹ+명사」 앞 단계 꼴(정답 0 / 오답 5), 오답1 「주기 전에」와 함께 정답만 표지 없는 틀. 표지 없는 같은 청유(라벨 읽기 — 준비의 한 단계)로
    - 새 값: **"수액을 주고 에페드린 라벨을 읽읍시다."**
  - decoy [안전] `a warmer ready` — 'a warmer ready' — 청크 자리에 넣으면 'Let's give fluids and have a warmer ready'로 에페드린 대신 가온기를 준비(약 바꾸기). 어느 자리에도 문장이 서지 않는 조각으로
    - 새 값: `and label`
- **7.2** `I'll grab atropine in case the rate keeps dropping.` — 맥박수가 계속 떨어지면 대비해 아트로핀을 챙길게요.  (모양 SF→NF)
  - 오답1 [정답둘] "맥박수가 더 떨어지기 전에 아트로핀을 챙길게요." — 「맥박수가 더 떨어지기 전에 아트로핀을 챙길게요」 — in case the rate keeps dropping과 뜻이 거의 같음. 챙긴 뒤의 일(건네기, 투여는 마취과)로 — N
    - 새 값: **"아트로핀을 챙겨 오면 바로 손에 건네 드릴게요."**
- **7.3** `Both her pressure and rate keep falling.` — 혈압과 맥박수가 둘 다 계속 떨어지고 있어요.  (모양 SS→SS)
  - 빈칸 [안전] temperature / sodium / pressure / potassium (정답 pressure) — temperature — 'Both her temperature and rate keep falling'은 모니터로 보는 나열 항목(혈압)을 옆 항목(체온)으로 바꾼 그럴듯한 보고. sodium·potassium처럼 이 장면에서 바로 잴 수 없는 검사 수치로(7.0 glucose·sodium·hemoglobin과 같은 결)
    - 새 값: answer `pressure` · calcium / sodium / pressure / potassium
  - decoy [안전] `and temperature` — 'and temperature' — 청크 자리에 넣으면 'Both her pressure and temperature keep falling'으로 맥박수를 체온으로 바꿈(나열 항목 바꾸기). 덜 안심되는 보고로 남는 조각으로
    - 새 값: `keep alarming`
- **7.4** `I'm giving fluids now and keeping ephedrine ready.` — 지금 수액을 주면서 에페드린도 준비해 두고 있어요.  (모양 SP→SP)
  - 오답1 [안전] "지금 수액을 주면서 맥을 다시 짚고 있어요." — 「지금 수액을 주면서 맥을 다시 짚고 있어요」 — 에페드린 준비 대신 다시 재기. 준비의 한 단계(용량 읽기)로
    - 새 값: **"지금 수액을 주면서 에페드린 용량을 읽고 있어요."**
- **order** [기타] 2·3줄(아트로핀을 먼저 챙겨도 됨)과 3·4줄 교환이 자연스러워 순서가 셋. 3줄을 「Besides the ephedrine」, 4줄을 「With both drugs ready」로 앞 줄에 묶음(투여 판단은 그대로 마취과)
  - 3줄 "I'll grab atropine in case the rate keeps dropping." → **"Besides the ephedrine, I'll grab atropine in case the rate keeps dropping."** (ko: 에페드린에 더해 맥박수가 계속 떨어질 때를 대비해 아트로핀도 챙길게요)
  - 4줄 "I'll keep both numbers on the monitor and call out any change." → **"With both drugs ready, I'll watch the numbers and call out any change."** (ko: 두 약을 준비해 둔 채 수치를 지켜보고 변화가 있으면 말씀드릴게요)
  - why → 수치 변화를 보고하고, 수액과 에페드린 대응을 제안하고, 에페드린에 더해 아트로핀을 챙기겠다고 한 뒤, 두 약을 준비해 둔 채 수치 변화를 알리겠다고 말하는 순서예요.

### 8. 부위마취 실패 보완
- **8.0** `Show me exactly where you still feel sharp pain.` — 아직 날카롭게 아픈 곳을 정확히 보여 주세요.  (모양 PF→WF)
  - 오답1 [기타] "아픈 곳이 잘 보이도록 불을 더 켤게요." — 「아픈 곳이 잘 보이도록 불을 더 켤게요」 — 오답에만 있는 「~도록 + 준비 동작」 꼴, 정답이 요청인데 오답 둘이 약속·서술(문형 단서). 더 넓게 묻는 같은 요청(W)으로
    - 새 값: **"아직 조금이라도 아픈 곳을 모두 보여 주세요."**
  - 빈칸 [안전] dull / sharp / mild / constant (정답 sharp) — dull — 'where you still feel dull pain'은 블록이 덜 된 신호인 날카로운 통증 대신 블록 중에도 남는 둔한 눌림을 묻는, 짝말을 뒤집은 그럴듯한 질문. 새 선택지도 mild·constant처럼 통증을 묻는 그럴듯한 말은 피함
    - 새 값: answer `sharp` · loud / sharp / sweet / bright
  - decoy [안전] `dull aching` — 'dull aching' — 청크 자리에 넣으면 같은 뒤집기('you still feel dull aching'). 통증 성질을 바꾸지 않는 조각으로
    - 새 값: `for your chart`
- **8.1** `You shouldn't feel anything sharp — thank you for telling me.` — 날카로운 느낌은 없어야 해요 — 말씀해 주셔서 감사해요.  (모양 SS→SS)
  - 빈칸 [기타] telling / asking / waiting / staying (정답 telling) — waiting·staying — 'thank you for waiting me'처럼 목적어를 못 받아 문법으로 걸러짐. 같은 자리에 문법이 서는 말로
    - 새 값: answer `telling` · telling / asking / helping / hearing
- **8.3** `Point to exactly where it still hurts.` — 아직 아픈 곳을 정확히 가리켜 주세요.  (모양 PS→WS)
  - 오답1 [기타] "아픈 곳을 가리키기 쉽게 팔을 풀게요." — 「아픈 곳을 가리키기 쉽게 팔을 풀게요」 — 오답에만 있는 「~게 + 준비 동작」 꼴. 표지 없는 더 넓은 요청(통증 점수까지)으로
    - 새 값: **"아픈 곳을 가리키고 점수도 주세요."**
  - 빈칸 [안전] itches / pulls / shakes / hurts (정답 hurts) — itches·pulls — 'where it still itches/pulls'는 환자가 말한 날카로운 통증 대신 가려움·당김(블록 중 예상되는 느낌)을 가리키게 하는 그럴듯한 질문(확인 대상 바꾸기)
    - 새 값: answer `hurts` · smells / glows / shakes / hurts
  - decoy [안전] `still itches` — 'still itches' — 청크 자리에 넣으면 같은 바꾸기. 묻는 항목은 두고 정확도만 바꾼 조각으로
    - 새 값: `Point to roughly`
- **8.4** `Thank you for telling me — I'll add more coverage now.` — 말씀해 주셔서 감사해요 — 지금 마취 범위를 더 넓힐게요.  (모양 SS→SP)
  - 오답2 [안전] "말씀해 주셔서 감사해요 — 지금 호흡을 세고 있어요." — 「…지금 호흡을 세고 있어요」 — 통증 호소에 대한 조치 대신 다시 재기. 호소를 다시 확인하는 앞 단계로(정답의 역할 문제 — 간호사가 추가 마취 — 는 검토 A 몫이고, 새 값이 '마취과에 알릴게요'처럼 역할에 맞는 말이 되어 정답 둘이 되지 않게 함)
    - 새 값: **"말씀해 주셔서 감사해요 — 아픈 곳을 다시 보여 주세요."**
  - decoy [안전] `more blankets now` — 'more blankets now' — 청크 자리에 넣으면 'I'll add more blankets now'로 추가 마취 대신 담요(통증에 대한 처치 바꾸기). 감사 대상만 바꾸는 조각으로
    - 새 값: `for waiting`
- **order** [기타] 1·2줄(호소에 먼저 고마워하고 알린 뒤 아픈 곳을 물어도 됨)과 3·4줄 교환이 자연스러워 순서가 셋. 2줄 「for showing me」, 3줄 「While I do that」, 4줄 「to hear it」으로 묶음. 알리기는 2줄 그대로
  - 2줄 "Thank you for telling me — I'll let anesthesia know right away." → **"Thank you for showing me — I'll let anesthesia know right away."** (ko: 보여 주셔서 감사해요 — 바로 마취과에 알릴게요)
  - 3줄 "I'm staying right here with you." → **"While I do that, tell me the moment that sharp feeling changes."** (ko: 제가 그렇게 하는 동안 그 날카로운 느낌이 달라지는 순간 바로 말씀해 주세요, note: 다시 확인, icon: bell)
  - 4줄 "Tell me the moment that sharp feeling changes." → **"I'm staying right here to hear it."** (ko: 그걸 들을 수 있게 바로 여기 있을게요, note: 곁에 있기, icon: handshake2)
  - why → 아픈 곳을 정확히 보여 달라고 하고, 보여 줘서 고맙다며 바로 마취과에 알리고, 그 동안 날카로운 느낌이 달라지면 말해 달라고 한 뒤, 그걸 들을 수 있게 곁에 있겠다고 하는 순서예요.

### 9. 이상 감각 신경 자극
- **9.0** `Tell me right away if you feel any shooting or electric feeling.` — 찌릿하거나 전기가 흐르는 느낌이 들면 바로 말씀해 주세요.  (모양 PF→SF)
  - 오답1 [기타] "찌릿하거나 전기가 흐르는 느낌이 드는지 먼저 물어볼게요." — 「…느낌이 드는지 먼저 물어볼게요」 — 정답이 요청인데 오답 둘이 약속·서술(문형 단서), 「먼저」 오답에만. 같은 요청에서 위치를 좁힌 S로(신경 자극은 엉덩이·발로 뻗치는 것이 흔해 알리기는 그대로)
    - 새 값: **"엉덩이나 발끝으로 찌릿한 느낌이 들면 바로 말씀해 주세요."**
  - 빈칸 [안전] heavy / electric / itchy / warm (정답 electric) — itchy·warm·heavy — 'any shooting or itchy/warm feeling'은 신경 자극 신호를 척추마취 뒤 흔한 느낌으로 바꾼 그럴듯한 요청(증상 바꾸기)
    - 새 값: answer `electric` · angry / electric / lucky / hungry
  - decoy [안전] `if you feel any itching` — 'if you feel any itching' — 넣으면 'Tell me right away if you feel any itching or electric feeling'으로 뻗치는 통증을 가려움으로 바꿈(나열 항목 바꾸기)
    - 새 값: `if you feel hungry`
- **9.1** `Which leg, and how far down did it go?` — 어느 다리이고, 얼마나 아래까지 내려갔나요?  (모양 SS→SS)
  - 오답1 [안전] "어느 다리이고, 얼마나 오래 찌릿했나요?" — 「얼마나 오래 찌릿했나요?」 — 묻는 항목(어디까지 내려갔나)을 기간으로 바꾼 질문(TASK B 2026-12-02 ①). 항목은 두고 예·아니오로 묻는 길만 바꿈
    - 새 값: **"어느 다리이고, 무릎 아래까지 내려갔나요?"**
  - 오답2 [안전] "어느 다리이고, 지금도 계속 찌릿하세요?" — 「지금도 계속 찌릿하세요?」 — 항목을 지속 여부로 바꾼 질문. 항목은 두고 묻는 길만 바꿈
    - 새 값: **"어느 다리이고, 발끝까지 쭉 내려갔나요?"**
- **9.2** `I'm letting the anesthesiologist know immediately.` — 마취과 의사에게 즉시 알리고 있어요.  (모양 FF→FF)
  - 오답1 [안전] "다리 상태를 바로 살펴보고 있어요." — 「다리 상태를 바로 살펴보고 있어요」 — 알리고 있다는 말 대신 살피고 있다는 말(알리기를 「다시 재 보기」로). 행동을 대신하지 않는 참인 사실문으로(사실문 둘 유지, 새 keyPhrase 후보와 겹침 없음)
    - 새 값: **"척추마취는 허리 아래쪽에 놓아요."**
  - 오답2 [안전] "다리가 어떤지 천천히 말씀해 주세요." — 「다리가 어떤지 천천히 말씀해 주세요」 — 알리기 대신 천천히 묻기(알리기를 미룸). 참인 사실문으로
    - 새 값: **"마취약은 척수를 둘러싼 액체에 들어가요."**
- **9.3** `Tell me which leg it's in.` — 어느 다리인지 말씀해 주세요.  (모양 SP→SS)
  - 오답2 [기타] "다리가 보이게 가운을 올릴게요." — 「다리가 보이게 가운을 올릴게요」 — 오답에만 있는 「~게 + 준비 동작」 꼴. 표지 없는 S로
    - 새 값: **"어느 다리인지 제가 살펴볼게요."**
- **9.4** `I'll go let anesthesia know right away.` — 지금 바로 마취과에 알리러 갈게요.  (모양 FF→FN)
  - 오답1 [안전] "지금 바로 다리 상태를 살펴요." — 「지금 바로 다리 상태를 살펴요」 — 알리러 가는 대신 살피기(다시 재 보기). 행동을 대신하지 않는 참인 사실문으로
    - 새 값: **"등에는 소독제가 아직 남아 있어요."**
  - 오답2 [안전] "지금 바로 증상을 다시 들어 볼게요." — 「지금 바로 증상을 다시 들어 볼게요」 — 알리기 대신 다시 듣기(다시 재 보기). 알리기는 두고 뒤에 할 일을 더한 N으로(약속 꼴 — 둘 다 사실문이면 정답만 약속이라 문형 단서가 됨)
    - 새 값: **"지금 바로 마취과에 알리고 곧 돌아올게요."**
  - decoy [안전] `bring the cart` — 'bring the cart' — 청크 자리에 넣으면 'I'll go bring the cart right away'로 알리기 대신 카트를 가져옴. 어느 자리에도 문장이 서지 않는 조각으로('for you'는 'I'll go let anesthesia know for you'로 「바로」만 빠진 같은 말이 되어 피함)
    - 새 값: `your gown`
- **order** [기타] 1·2줄, 2·3줄, 3·4줄 교환이 모두 자연스러워 순서가 넷. 원래 3줄 「I'm not going anywhere」는 9.4 「알리러 갈게요」와 부딪히는 지킬 수 없는 약속. 2줄 「about that leg」, 3줄 「As I tell them」(시술 중인 마취과 의사가 곁에 있어도 맞게 전화를 가정하지 않음), 4줄 「so I'll hear it」으로 묶음. 「곁에 있을게요」는 환자에게 하는 말이라 맞음
  - 2줄 "I'm letting the anesthesiologist know immediately." → **"Thanks — I'm letting the anesthesiologist know about that leg immediately."** (ko: 고마워요 — 그 다리를 마취과 의사에게 즉시 알리고 있어요)
  - 3줄 "I'm right beside you, and I'm not going anywhere." → **"As I tell them, let me know right away if that shooting feeling returns."** (ko: 제가 알리는 동안 그 찌릿한 느낌이 다시 들면 바로 말씀해 주세요, note: 다시 확인, icon: bell)
  - 4줄 "Tell me right away if you feel that shooting feeling again." → **"I'm right beside you, so I'll hear it."** (ko: 바로 곁에 있으니 바로 들을 수 있어요, note: 곁에 있기, icon: handshake2)
  - why → 어느 다리이고 어디까지인지 묻고, 그 다리를 바로 마취과 의사에게 알리고, 알리는 동안 다시 찌릿하면 바로 말해 달라고 한 뒤, 곁에 있어 들을 수 있다고 하는 순서예요.

### 10. 배뇨 지연 감시
- **10.1** `Let me check your bladder with a quick scan.` — 빠른 스캔으로 방광을 확인해 볼게요.  (모양 PS→PS)
  - 오답1 [기타] "방광을 스캔할 수 있게 이불을 살짝 걷을게요." — 「방광을 스캔할 수 있게 이불을 살짝 걷을게요」 — 오답에만 있는 「~게 + 준비 동작」 꼴. 같은 앞 단계를 표지 없이
    - 새 값: **"이불을 살짝 걷고 방광 스캐너를 가져올게요."**
  - 빈칸 [안전] kidney / bladder / spine / lungs (정답 bladder) — kidney — 'check your kidney with a quick scan'은 방광 대신 콩팥을 보는 그럴듯한 말(확인 대상 바꾸기)
    - 새 값: answer `bladder` · pillow / bladder / slippers / blanket
- **10.2** `We can help empty it if it's too full.` — 너무 가득 차면 비우도록 도와드릴 수 있어요.  (모양 SS→SS)
  - decoy [안전] `walk you` — 'walk you' — 청크 자리에 넣으면 'We can help walk you if it's too full'로 척추마취 뒤 다리 감각이 덜 돌아온 환자를 걸려 화장실에 데려가는 말(낙상 위험). 어느 자리에도 위험한 뜻이 서지 않는 조각으로
    - 새 값: `too cold`
- **10.3** `It's normal to feel full after a spinal.` — 척추마취 후에 가득 찬 느낌이 드는 건 정상이에요.  (모양 SS→SS)
  - 오답1 [정답둘] "척추마취 후에 가득 찬 느낌이 드는 건 알려 주셔야 해요." — 「…가득 찬 느낌이 드는 건 알려 주셔야 해요」 — 방광 팽만을 알리게 하는 말이 오히려 안전한 정답(정답 「정상이에요」는 증상을 정상으로 안심시키는 말이라 검토 A가 다시 쓸 수 있음). 다른 감각을 바꾼 같은 틀(S)로
    - 새 값: **"척추마취 후에 추운 느낌이 드는 건 정상이에요."**
  - 빈칸 [정답둘] numb / itchy / hungry / full (정답 full) — numb·itchy·hungry — 척추마취 뒤 저림·가려움(척수강 아편유사제)·금식 뒤 배고픔은 실제로 흔해 'It's normal to feel numb/itchy/hungry after a spinal'이 장면에서 맞음
    - 새 값: answer `full` · angry / proud / lucky / full
- **order** [기타] 3·4줄 교환(「Let me know if that full feeling changes」가 스캔 말 바로 뒤에도 붙음)이 자연스러워 순서가 둘. 3줄을 2줄의 스캔에, 4줄을 3줄의 비우기에 묶음
  - 3줄 "We can help empty it if it's too full." → **"If the scan shows it's too full, we can help empty it."** (ko: 스캔에서 너무 차 있으면 비우도록 도와드릴 수 있어요)
  - 4줄 "Let me know if that full feeling changes." → **"Even after we empty it, tell me if that full feeling comes back."** (ko: 비운 뒤에도 그 가득 찬 느낌이 다시 들면 알려 주세요)
  - why → 원인을 설명하고, 그래서 방광을 스캔하겠다고 하고, 스캔에서 너무 차 있으면 비우도록 도울 수 있다고 알린 뒤, 비운 뒤에도 가득 찬 느낌이 다시 들면 알려 달라고 하는 순서예요.

### 11. 항응고 척추혈종 위험
- **11.0** `When did she last take her anticoagulant?` — 마지막으로 항응고제를 언제 복용했나요?  (모양 SS→SS)
  - 오답2 [안전] "마지막 복용 날짜를 보호자께 물어볼까요?" — 「마지막 복용 날짜를 보호자께 물어볼까요?」 — 안전한 간격은 시각으로 세는데 날짜로 바꿈(확인 대상 바꾸기). 항목(시각)은 두고 출처만 더한 질문으로
    - 새 값: **"마지막 복용 시각을 보호자께도 물어볼까요?"**
  - 빈칸 [안전] antibiotic / antacid / anticoagulant / vitamin (정답 anticoagulant) — antibiotic·antacid·vitamin — 'When did she last take her antibiotic?'은 항응고제 대신 다른 약의 마지막 복용을 묻는 그럴듯한 질문(확인 대상 바꾸기). 약이 아닌 말로(정답 길이와 W17도 맞춤)
    - 새 값: answer `anticoagulant` · photograph / appointment / anticoagulant / elevator
  - decoy [안전] `her antibiotic` — 'her antibiotic' — 청크 자리에 넣으면 같은 바꾸기. 묻는 항목을 바꾸지 않는 조각으로
    - 새 값: `When did you`
- **11.2** `Let's confirm the safe interval before proceeding.` — 진행하기 전에 안전한 간격을 확인합시다.  (모양 PS→PW)
  - 오답2 [정답둘] "진행하기 전에 안전한 간격을 기록에서 확인합시다." — 「진행하기 전에 안전한 간격을 기록에서 확인합시다」 — 기록에서 확인하는 것도 같은 확인이라 정답과 같은 말. 더 엄격한 같은 청유(W)로
    - 새 값: **"진행하기 전에 안전한 간격을 두 사람이 확인합시다."**
  - 빈칸 [안전] safe / short / usual / same (정답 safe) — short·usual — 'confirm the short/usual interval'은 안전한 간격 대신 짧은·늘 하던 간격을 확인하자는 말(확인 대상 바꾸기)
    - 새 값: answer `safe` · safe / loud / cheap / funny
  - decoy [안전] `the lab values` — 'the lab values' — 넣으면 'Let's confirm the lab values before proceeding'으로 간격 대신 검사 수치 확인(확인 대상 바꾸기)
    - 새 값: `the waiting room`
- **11.3** `The risk of hematoma is higher with anticoagulants.` — 항응고제를 쓰면 혈종 위험이 더 높아집니다.  (모양 SS→NF)
  - 오답1 [정답둘] "항응고제를 쓰면 출혈 위험이 더 높아집니다." — 「출혈 위험」 — 항응고제를 쓰면 출혈 위험이 높아지는 것은 참이고 혈종과 같은 방향의 말. 같은 위험을 두고 그 뒤에 하는 일(간격 두기)을 말하는 참인 N으로(위험 항목만 바꾸면 '두통·저혈압 위험이 높아진다'처럼 틀린 지식이 되어 피함)
    - 새 값: **"항응고제를 쓰면 혈종 위험 때문에 간격을 둡니다."**
  - 오답2 [정답둘] "항응고제를 쓰면 멍 위험이 더 높아집니다." — 「멍 위험」 — 같은 이유로 참. 참인 일반 사실(마취 전 항응고제 확인)로(합쇼체 유지)
    - 새 값: **"항응고제는 마취 전에 꼭 확인합니다."**
- **11.4** `Let's confirm when the anticoagulant was last given.` — 항응고제가 마지막으로 언제 투여됐는지 확인합시다.  (모양 SS→SS)
  - 오답1 [정답둘] "항응고제 마지막 투여 시간을 차트에서 봅시다." — 「항응고제 마지막 투여 시간을 차트에서 봅시다」 — 차트에서 보는 것이 곧 확인이라 정답과 같은 말(11.2와 같은 판정). 기록(판정 ②)으로
    - 새 값: **"항응고제 마지막 투여 시각을 크게 적읍시다."**
  - 빈칸 [안전] first / ever / only / last (정답 last) — first — 'when the anticoagulant was first given'은 마지막 투여 대신 첫 투여 시각을 확인하는 그럴듯한 말(확인 대상 바꾸기)
    - 새 값: answer `last` · loudly / ever / only / last
  - decoy [안전] `how the anticoagulant` — 'how the anticoagulant' — 청크 자리에 넣으면 'Let's confirm how the anticoagulant was last given'으로 시각 대신 투여 경로를 확인(확인 대상 바꾸기). 어느 자리에도 문장이 서지 않는 조각으로('Let's ask her family'는 첫 자리에서 같은 항목을 묻는 말이 되어 피함)
    - 새 값: `her wristband`
- **order** [기타] 2줄 「That's because neuraxial anesthesia raises the risk of spinal hematoma」는 간호사가 마취과 의사에게 원리를 설명하는 줄(11.1 keyPhrase를 order에서 늘림), 4줄 「With that time, let's confirm the safe interval」은 간격 판정(마취과 몫)을 함께 정하자는 말. 검토 A의 11.0·11.1 판정에 따라 바뀔 수 있으나, 새 줄은 간호사 몫(시각 확인·대조·전달·블록 준비 보류)만 말하고 간격 판정은 상대에게 둠. 「Since they match」「that interval」로 앞 줄에 묶음
  - 1줄 "She's on an anticoagulant, so timing matters here." → **"Let me check when she last took her anticoagulant."** (ko: 마지막으로 항응고제를 언제 복용했는지 확인할게요, note: 시각 확인, icon: calendar)
  - 2줄 "That's because neuraxial anesthesia raises the risk of spinal hematoma." → **"The time she gave me matches the chart."** (ko: 환자분이 알려 준 시각이 차트와 일치해요, note: 대조, icon: check)
  - 3줄 "Let's confirm when the anticoagulant was last given." → **"Since they match, here's the time so you can check the safe interval."** (ko: 둘이 일치하니 안전한 간격을 확인하실 수 있게 그 시각을 드릴게요, note: 전달, icon: speech)
  - 4줄 "With that time, let's confirm the safe interval before proceeding." → **"Until you've checked that interval, I'll hold off on setting up the block."** (ko: 그 간격을 확인하실 때까지 블록 준비를 미뤄 둘게요, note: 보류, icon: shield)
  - why → 마지막 복용 시각을 확인하고, 환자 말과 차트가 맞는지 대조하고, 맞는 그 시각을 넘겨 안전한 간격을 확인하시게 한 뒤, 확인될 때까지 블록 준비를 미루는 순서예요.

### 12. 두통 예방 소통
- **12.0** `Post-spinal headaches are uncommon but can happen.` — 척추마취 후 두통은 흔치 않지만 생길 수 있어요.  (모양 SS→SS)
  - decoy [기타] `Post-op nausea` — 'Post-op nausea' — 청크 자리에 넣으면 'Post-op nausea are …'로 수 일치에서 걸러짐. 같은 자리에 문법이 서는 복수 명사구로
    - 새 값: `Post-spinal backaches`
- **12.1** `Tell us if you get a headache that's worse when you sit up.` — 앉으면 더 심해지는 두통이 생기면 알려 주세요.  (모양 PS→PS)
  - 빈칸 [기타] backache / headache / stomachache / earache (정답 headache) — earache — 'if you get a earache'로 관사에서 걸러짐
    - 새 값: answer `headache` · backache / headache / stomachache / toothache
- **12.2** `Staying hydrated and resting can help.` — 수분을 충분히 섭취하고 쉬는 게 도움이 돼요.  (모양 SS→SS)
  - 빈칸 [안전] resting / standing / bending / sitting (정답 resting) — standing·sitting — 'Staying hydrated and sitting/standing can help'은 앉거나 서면 심해지는 두통에 앉기·서기를 권하는 방향 뒤집기
    - 새 값: answer `resting` · resting / smiling / bending / reading
  - decoy [정답둘] `and sleeping` — 'and sleeping' — 청크 자리에 넣으면 'Staying hydrated and sleeping can help'으로 ko 「쉬는 게」와 같은 뜻(③)
    - 새 값: `and eating`
- **12.3** `It's uncommon, but let us know if it happens.` — 흔치는 않지만, 생기면 저희에게 알려 주세요.  (모양 SS→SF)
  - 오답2 [안전] "흔치는 않지만, 생기는지 저희가 살펴볼게요." — 「흔치는 않지만, 생기는지 저희가 살펴볼게요」 — 퇴원 뒤 하루 이틀 지나 생기는 두통을 저희가 지켜보겠다는 지킬 수 없는 약속이고 알리는 일을 환자에게서 거둠. 참인 사실문으로(문장은 사실문 둘이 아님)
    - 새 값: **"흔치는 않지만, 생기면 대개 하루 이틀 뒤에 시작돼요."**
  - 빈칸 [정답둘] know / hear / guess / doubt (정답 know) — hear — 'let us hear if it happens'는 'let us know'와 같은 뜻
    - 새 값: answer `know` · know / rest / guess / doubt
- **12.4** `Sitting up can make the headache worse.` — 앉아 있으면 두통이 더 심해질 수 있어요.  (모양 SS→FS)
  - 오답1 [정답둘] "서 있으면 두통이 더 심해질 수 있어요." — 「서 있으면 두통이 더 심해질 수 있어요」 — 척추마취 후 두통은 앉거나 서면 심해져 이 말도 참(정답 둘). 자세와 상관없는 참인 사실(대개 며칠 안에 나아짐)로(밝은 빛은 이 두통에서도 참이고, '말을 하면 심해진다' 같은 말은 틀린 지식이라 피함)
    - 새 값: **"그런 두통은 대개 며칠 안에 나아져요."**
- **order** [기타] 1·2줄, 2·3줄 교환(「Sitting up can make the headache worse」가 걱정 바로 뒤에도 붙음)이 자연스러워 순서가 셋. 2줄 「That kind of」, 3줄 「When it does」로 앞 줄에 묶음
  - 2줄 "Post-spinal headaches are uncommon but can happen." → **"That kind of headache is uncommon but can happen."** (ko: 그런 두통은 흔치 않지만 생길 수 있어요)
  - 3줄 "Sitting up can make the headache worse." → **"When it does, sitting up can make it worse."** (ko: 생기면 앉아 있을 때 더 심해질 수 있어요)
  - why → 걱정을 짚고, 그런 두통은 드물지만 생길 수 있다고 알리고, 생기면 앉을 때 심해질 수 있다고 설명한 뒤, 그러니 그럴 때 알려 달라고 하는 순서예요.

### 13. 진정 병용 감시
- **13.0** `It's okay to feel sleepy — I'm watching your breathing.` — 졸린 건 괜찮아요 — 호흡을 지켜보고 있어요.  (모양 SS→SS)
  - 빈칸 [안전] temperature / expression / breathing / posture (정답 breathing) — temperature·expression·posture — 'I'm watching your temperature/expression/posture'는 진정 중 가장 중요한 호흡 대신 다른 것을 지켜본다는 그럴듯한 말(감시 대상 바꾸기)
    - 새 값: answer `breathing` · paperwork / slippers / breathing / visitors
- **13.1** `Take a nice deep breath for me now and then.` — 가끔씩 편하고 깊게 숨을 쉬어 보세요.  (모양 SS→SS)
  - 빈칸 [정답둘] stretch / breath / sigh / yawn (정답 breath) — sigh·yawn — 'Take a nice deep sigh/yawn'은 깊게 숨 쉬라는 말과 같은 뜻
    - 새 값: answer `breath` · stretch / breath / look / bite
  - decoy [정답둘] `through your nose` — 'through your nose' — 청크 자리에 넣으면 'Take a nice deep breath through your nose now and then'으로 ko에 맞는 다른 문장(③)
    - 새 값: `Wiggle your toes`
- **13.2** `I'll wake you gently if I need you.` — 필요하면 부드럽게 깨워 드릴게요.  (모양 SS→SS)
  - 빈칸 [정답둘] loudly / gently / quickly / rudely (정답 gently) — quickly — 'I'll wake you quickly if I need you'는 장면에서 그대로 맞는 말
    - 새 값: answer `gently` · loudly / gently / roughly / rudely
- **13.4** `I'm watching your breathing closely while you rest.` — 쉬시는 동안 호흡을 자세히 지켜보고 있어요.  (모양 SS→SS)
  - 빈칸 [안전] lightly / rarely / briefly / closely (정답 closely) — briefly·rarely·lightly — 'I'm watching your breathing briefly/rarely'는 진정 환자의 호흡 감시를 줄이는 말
    - 새 값: answer `closely` · sideways / musically / backwards / closely
  - decoy [안전] `your pulse closely` — 'your pulse closely' — 청크 자리에 넣으면 'I'm watching your pulse closely while you rest'로 진정 중 호흡 대신 맥박(감시 대상 바꾸기)
    - 새 값: `the clock closely`
- **order** [기타] 4줄 「If I need you, I'll wake you gently from that rest」의 「from that rest」는 3줄에 억지로 매단 연결어. 1·2줄 교환도 자연스러움. 2줄 「That's why」(졸림 → 호흡 감시), 4줄 「If you forget」(깊은 숨)로 묶음
  - 2줄 "I'm watching your breathing closely." → **"That's why I'm watching your breathing closely."** (ko: 그래서 호흡을 자세히 지켜보고 있어요)
  - 4줄 "If I need you, I'll wake you gently from that rest." → **"If you forget, I'll gently wake you to remind you."** (ko: 잊으시면 부드럽게 깨워서 알려 드릴게요)
  - why → 졸려도 괜찮다고 말하고, 그래서 호흡을 지켜본다고 알리고, 쉬는 동안 가끔 깊게 숨 쉬어 달라고 한 뒤, 잊으면 부드럽게 깨워 알려 주겠다고 하는 순서예요.

### 14. 말초신경블록 부위 확인
- **14.0** `Let's confirm together — which side are we blocking?` — 다 같이 확인합시다 — 어느 쪽을 블록하나요?  (모양 SS→SS)
  - decoy [안전] `which nerve` — 'which nerve' — 청크 자리에 넣으면 'Let's confirm together which nerve are we blocking?'으로 쪽 확인을 신경 확인으로 바꾼 그럴듯한 질문(쪽 확인을 뺌)
    - 새 값: `which day`
- **14.1** `The right shoulder, matching your surgical site?` — 오른쪽 어깨, 수술 부위와 일치하나요?  (모양 SS→SS)
  - 오답2 [기타] "오른쪽 어깨, 환자분 말씀과 일치하나요?" — 「오른쪽 어깨, 환자분 말씀과 일치하나요?」 — 그 환자에게 환자 자신의 말과 맞느냐고 되묻는 말(대화 상대를 출처로 3인칭처럼 부름). 비교 기준만 틀리게 바꾼 같은 질문으로
    - 새 값: **"오른쪽 어깨, 지난 수술 부위와 일치하나요?"**
- **14.2** `I'll mark it and verify with the team.` — 표시하고 팀과 함께 대조할게요.  (모양 SS→WN)
  - 오답1 [안전] "표시하고 차트와 대조할게요." — 「표시하고 차트와 대조할게요」 — 팀과 함께하는 대조 대신 혼자 차트와 대조(확인 주체 바꾸기). 팀 대조는 두고 더 엄격하게(두 번) 한 W로
    - 새 값: **"표시하고 팀과 두 번 대조할게요."**
  - 오답2 [안전] "표시하고 팀과 함께 서명할게요." — 「표시하고 팀과 함께 서명할게요」 — 대조 대신 서명(확인을 기록으로 바꿈). 대조는 두고 때만 뒤로 미룬 N으로(14.2의 표시 주체 문제는 검토 A 몫이라 정답이 바뀌면 이 두 값도 함께 바뀜)
    - 새 값: **"표시가 마르면 팀과 대조할게요."**
  - decoy [안전] `with the chart` — 'with the chart' — 넣으면 'I'll mark it and verify with the chart'로 팀 대조를 혼자 하는 차트 대조로 바꿈(확인 주체 바꾸기 — 원본 오답1과 같음)
    - 새 값: `with the curtain`
- **14.3** `Let's verify the surgical site matches the mark.` — 수술 부위가 표시와 일치하는지 대조합시다.  (모양 SS→SN)
  - 오답2 [정답둘] "수술 부위가 표시와 일치하는지 읽읍시다." — 「수술 부위가 표시와 일치하는지 읽읍시다」 — 읽기가 곧 대조라 정답과 같은 말. 대조를 조건에 둔 뒤 단계(N)로
    - 새 값: **"수술 부위가 표시와 일치하면 서명합시다."**
- **14.4** `Which side and site are we confirming together?` — 어느 쪽과 부위를 함께 확인할까요?  (모양 SS→SS)
  - decoy [안전] `Which nerve` — 'Which nerve' — 청크 자리에 넣으면 'Which nerve and site are we confirming together?'로 쪽 확인을 뺀 그럴듯한 질문
    - 새 값: `Which room`
- **order** [안전] 3줄 「I'll mark it and verify with the team」은 간호사가 부위를 표시하는 줄(표시는 의사 몫 — 14.2 keyPhrase를 order에서 그대로 씀, 검토 A 판정에 따라 바뀔 수 있음). 3·4줄이 같은 대조를 두 번 말해 바꿔도 자연스러움(순서 둘). 표시는 이미 된 것으로 두고 동의서·표시 대조 → 블록 전 타임아웃('stop before you block')으로
  - 3줄 "I'll mark it and verify with the team." → **"I'll check that shoulder against your consent and the site mark."** (ko: 그 어깨를 동의서와 부위 표시에 대조해 볼게요, note: 대조, icon: check)
  - 4줄 "Let's verify the surgical site matches the mark." → **"Once all three match, we'll do a time-out before the block."** (ko: 셋이 모두 맞으면 블록 전에 타임아웃을 할게요, note: 타임아웃, icon: shield)
  - why → 함께 확인하자며 쪽을 묻고, 그 쪽이 수술 부위와 맞는지 되묻고, 그 어깨를 동의서와 부위 표시에 대조한 뒤, 셋이 맞으면 블록 전 타임아웃을 하는 순서예요.

### 15. 전척수마취 호흡마비
- **15.0** `The block level is too high — she's struggling to breathe.` — 블록 레벨이 너무 높아요 — 호흡하기 힘들어하고 있어요.  (모양 SS→SS)
  - 빈칸 [정답둘] speak / cough / sleep / breathe (정답 breathe) — speak·cough — 블록이 높을 때 실제로 말하기·기침이 힘들어져 'she's struggling to speak/cough'가 장면에서 맞는 보고(오답1 ko 「말하기도 힘들어하고」도 같은 내용)
    - 새 값: answer `breathe` · read / smile / sleep / breathe
  - decoy [안전] `to swallow` — 'to swallow' — 넣으면 'she's struggling to swallow'로 호흡 곤란 보고를 삼킴 곤란으로 바꿈(보고 대상 바꾸기, 위기)
    - 새 값: `to the window`
- **15.1** `Let's support her airway and get ready to bag her.` — 기도를 지지하고 백 마스크 준비를 합시다.  (모양 PG→PN)
  - 오답1 [안전] "머리 쪽에 백 마스크를 쓸 자리를 비웁시다." — 「머리 쪽에 백 마스크를 쓸 자리를 비웁시다」 — 위기에서 기도 지지를 빼고 자리 만들기(준비 동작으로 바꿈), 「동사+ㄹ+명사」 꼴. 기도 지지는 두고 백 마스크 준비의 한 단계로
    - 새 값: **"기도를 지지하고 백 마스크에 산소를 연결합시다."**
  - 오답2 [안전] "기도를 지지하는 사람과 준비하는 사람을 나눕시다." — 「기도를 지지하는 사람과 준비하는 사람을 나눕시다」 — 기도 지지·백 마스크 준비 대신 역할 나누기(G). 환기를 조건에 둔 뒤 단계(N)로
    - 새 값: **"환기를 시작하면 혈압과 맥박을 잽시다."**
  - decoy [안전] `with a pillow` — 'with a pillow' — 넣으면 'Let's support her airway with a pillow to bag her'로 기도 지지를 베개로 하라는 말(고개가 숙여져 기도가 좁아질 수 있음)
    - 새 값: `of the window`
- **15.2** `Push fluids and pressors — I'll call for help.` — 수액과 승압제를 투여하고 — 도움을 요청할게요.  (모양 FP→FS)
  - 오답2 [안전] "수액과 승압제를 투여할 라인을 잡고 — 도움을 요청할게요." — 「수액과 승압제를 투여할 라인을 잡고 — 도움을 요청할게요」 — 라인을 잡은 뒤에야 도움을 요청(위기에서 도움 요청을 준비 뒤로 미룸), 「동사+ㄹ+명사」 꼴. 도움 요청은 그대로 두고 함께 주는 것만 바꾼 S로(15.2의 화자 문제는 검토 A 몫)
    - 새 값: **"수액과 산소를 투여하고 — 도움을 요청할게요."**
- **15.4** `Let's support her airway while we push fluids.` — 수액을 투여하는 동안 기도를 지지합시다.  (모양 GG→SW)
  - 오답1 [안전] "수액을 투여하는 동안 역할을 정해 둡시다." — 「수액을 투여하는 동안 역할을 정해 둡시다」 — 기도 지지 대신 역할 정하기(G). 기도 지지는 두고 함께 하는 처치만 바꾼 S로
    - 새 값: **"승압제를 넣는 동안 기도를 지지합시다."**
  - 오답2 [안전] "수액을 투여하는 동안 서로 상황을 알립시다." — 「수액을 투여하는 동안 서로 상황을 알립시다」 — 기도 지지 대신 서로 알리기(G). 두 손으로 하는 더 엄격한 기도 지지(W)로
    - 새 값: **"수액을 넣는 동안 두 손으로 기도를 지지합시다."**
  - 빈칸 [안전] push / chart / weigh / label (정답 push) — chart·label — 'while we chart/label fluids'는 위기에서 수액 투여를 기록·라벨로 바꾸는 그럴듯한 말
    - 새 값: answer `push` · push / spill / paint / smell
  - decoy [안전] `check her pressure` — 'check her pressure' — 넣으면 'while we check her pressure'로 위기에서 수액 투여를 재기로 바꿈
    - 새 값: `of the towel`
- **order** [기타] 4줄 「After that」은 어느 줄 뒤에도 붙어 3·4줄 교환이 자연스러움(순서 둘). 3줄의 백 마스크를 가리키는 「While we bag her」로 묶음. 도움 요청은 2줄 그대로
  - 4줄 "After that, I'll call out her pressure and rate again." → **"While we bag her, I'll call out her pressure and rate."** (ko: 백 마스크로 환기하는 동안 혈압과 맥박수를 말씀드릴게요)
  - why → 상황을 보고하고, 바로 도움을 요청하고, 도움이 오는 동안 기도를 지지하며 백 마스크를 준비하고, 환기하는 동안 혈압과 맥박수를 알리는 순서예요.

### 16. 국소마취제 전신독성
- **16.0** `She has tinnitus and muscle twitching — I'm worried about LAST.` — 이명과 근육 씰룩거림이 있어요 — LAST가 걱정돼요.  (모양 SS→SS)
  - decoy [안전] `and itchy skin` — 'and itchy skin' — 청크 자리에 넣으면 'She has tinnitus and itchy skin'으로 LAST 근거인 근육 씰룩거림을 다른 증상으로 바꾼 보고(나열 항목 바꾸기)
    - 새 값: `and the paperwork`
- **16.1** `Let's stop the injection and get the lipid emulsion.` — 주입을 멈추고 지질 유제를 가져옵시다.  (모양 PG→WN)
  - 오답1 [안전] "주입을 멈추고 지질 유제 자리를 봅시다." — 「주입을 멈추고 지질 유제 자리를 봅시다」 — 위기에서 가져오기를 자리 확인으로 바꿈. 멈추기·가져오기는 두고 산소를 더한 W로
    - 새 값: **"주입을 멈추고 지질 유제와 산소를 가져옵시다."**
  - 오답2 [안전] "지금 일어난 일을 서로 크게 알립시다." — 「지금 일어난 일을 서로 크게 알립시다」 — 멈추기·가져오기 대신 알리기(G). 가져오기를 조건에 둔 뒤 단계(N, 용량 계산은 약 확인에 함께하는 일)로
    - 새 값: **"지질 유제가 오면 용량을 계산합시다."**
  - decoy [안전] `the pulse oximeter` — 'the pulse oximeter' — 넣으면 'Let's stop the injection and get the pulse oximeter'로 지질 유제 대신 감시 장비를 가져옴(약 바꾸기, 위기)
    - 새 값: `the paper cups`
- **16.2** `Call for help and prepare for possible seizures.` — 도움을 요청하고 경련에 대비합시다.  (모양 SS→SS)
  - 빈칸 [안전] nausea / seizures / fevers / rashes (정답 seizures) — nausea·fevers·rashes — 'prepare for possible nausea'는 경련 대비를 가벼운 증상 대비로 바꾼 그럴듯한 말(위기)
    - 새 값: answer `seizures` · parades / seizures / picnics / visitors
- **16.4** `Let's stop and prepare the lipid emulsion now.` — 지금 멈추고 지질 유제를 준비합시다.  (모양 PG→WN)
  - 오답1 [안전] "지금 멈추고 지질 유제 둘 자리를 만듭시다." — 「지금 멈추고 지질 유제 둘 자리를 만듭시다」 — 준비 대신 자리 만들기, 「동사+ㄹ+명사」 꼴. 준비는 두고 경련 대비 흡인기를 더한 W로
    - 새 값: **"지금 멈추고 지질 유제와 흡인기를 준비합시다."**
  - 오답2 [안전] "지금 침착하게 순서대로 대응합시다." — 「지금 침착하게 순서대로 대응합시다」 — 멈추기·준비 대신 일반론(G). 멈추기를 앞에 둔 뒤 단계(N)로
    - 새 값: **"멈춘 뒤 지질 유제를 펌프에 겁시다."**
  - 빈칸 [안전] prepare / label / wrap / seal (정답 prepare) — label — 'Let's stop and label the lipid emulsion now'는 위기에서 준비를 라벨 붙이기로 바꾸는 그럴듯한 말
    - 새 값: answer `prepare` · prepare / freeze / wrap / paint
  - decoy [안전] `the syringe` — 'the syringe' — 청크 자리에 넣으면 'Let's stop and prepare the syringe now'로 지질 유제를 뺀 그럴듯한 말(약 바꾸기). 어느 자리에도 뜻이 서지 않는 조각으로('and weigh'는 'Let's stop and weigh the lipid emulsion now'로 위기에서 준비를 재기로 바꾸는 말이 되어 피함)
    - 새 값: `and gently`
- **order** [안전] 3줄 「While help comes, get the lipid emulsion ready and prepare for possible seizures」는 간호사가 마취과 의사에게 명령(en 명령형, ko 「준비합시다」로 어긋남) — 지질 유제를 가져오는 일은 간호사 몫인데 상대에게 넘겨, 위기에서 누가 가져올지 흐려져 장비 준비가 늦어질 수 있음. 화자를 간호사로. 4줄 「I'll keep calling out…」은 3줄과 바꿔도 자연스러워 「With the lipid ready」로 묶음
  - 3줄 "While help comes, get the lipid emulsion ready and prepare for possible seizures." → **"While help comes, I'll get the lipid emulsion and prepare for seizures."** (ko: 도움이 오는 동안 지질 유제를 가져오고 경련에 대비할게요)
  - 4줄 "I'll keep calling out her heart rate and any twitching." → **"With the lipid ready, I'll keep calling out her heart rate and twitching."** (ko: 지질 유제를 준비해 둔 채 심박수와 씰룩거림을 계속 말씀드릴게요)
  - why → 증상과 걱정을 보고하고, 주입을 멈추며 도움을 요청하고, 도움이 오는 동안 간호사가 지질 유제를 가져오며 경련에 대비하고, 그걸 준비해 둔 채 변화를 계속 알리는 순서예요.

### 17. 급성 서맥 심정지 위험
- **17.1** `Let's give atropine now and get the crash cart.` — 지금 아트로핀을 주고 크래시 카트를 가져옵시다.  (모양 PP→WN)
  - 오답1 [안전] "지금 아트로핀을 주려고 크래시 카트를 가져옵시다." — 「지금 아트로핀을 주려고 크래시 카트를 가져옵시다」 — 아트로핀을 카트가 온 뒤로 묶어 약을 늦춤(「~려고」). 둘 다 지금 하는 같은 청유에 패드를 더한 W로
    - 새 값: **"지금 아트로핀을 주고 크래시 카트와 패드를 가져옵시다."**
  - 오답2 [안전] "지금 아트로핀을 주고 카트가 오는 길을 터 줍시다." — 「지금 아트로핀을 주고 카트가 오는 길을 터 줍시다」 — 카트를 가져오는 대신 길 트기(장비 준비를 준비 동작으로). 아트로핀을 조건에 둔 뒤 단계(N)로
    - 새 값: **"아트로핀을 주면 맥박수를 다시 잽시다."**
  - 빈칸 [안전] linen / supply / crash / lab (정답 crash) — supply — 'get the supply cart'는 크래시 카트 대신 물품 카트를 가져오는 그럴듯한 말(장비 바꾸기)
    - 새 값: answer `crash` · linen / laundry / crash / lab
- **17.2** `Be ready for pacing if she doesn't respond.` — 반응이 없으면 페이싱에 대비해 두세요.  (모양 PF→WF)
  - 오답1 [안전] "반응이 없으면 페이싱할 자리를 비워 두세요." — 「반응이 없으면 페이싱할 자리를 비워 두세요」 — 대비 대신 자리 비우기, 「동사+ㄹ+명사」 꼴. 같은 요청을 넓힌 W로(17.2의 화자 문제는 검토 A 몫)
    - 새 값: **"반응이 없으면 페이싱과 CPR에 대비해 두세요."**
  - 빈칸 [안전] charting / tilting / pacing / cooling (정답 pacing) — charting·cooling — 'Be ready for charting/cooling if she doesn't respond'는 페이싱 대비를 기록·다른 처치로 바꿈(위기)
    - 새 값: answer `pacing` · singing / sneezing / pacing / sleeping
  - decoy [안전] `for transport` — 'for transport' — 청크 자리에 넣으면 'Be ready for transport if she doesn't respond'로 페이싱 대비를 이송 대비로 바꿈(처치를 미룸)
    - 새 값: `for questions`
- **order** [안전] 3줄 「Be ready for pacing if she doesn't respond to it」은 간호사가 마취과 의사에게 명령하는 줄 — 페이싱 준비(패드 붙이기)는 간호사 몫인데 상대에게 넘겨 위기에서 장비 준비가 흐려짐. 패드 붙이기로 화자를 맞춤. 3·4줄 교환(「I'll call out her rate again after the atropine」)이 자연스러워 4줄을 「With the pads on」으로 묶음
  - 3줄 "Be ready for pacing if she doesn't respond to it." → **"I'll put pacing pads on in case she doesn't respond to it."** (ko: 그것에 반응이 없을 때를 대비해 페이싱 패드를 붙여 둘게요)
  - 4줄 "I'll call out her rate again after the atropine." → **"With the pads on, I'll keep calling out her rate."** (ko: 패드를 붙여 둔 채 맥박수를 계속 말씀드릴게요)
  - why → 심박수 상태를 보고하고, 아트로핀과 카트를 준비하자고 말하고, 그것에 반응이 없을 때를 대비해 간호사가 페이싱 패드를 붙인 뒤, 패드를 붙여 둔 채 맥박수를 계속 알리는 순서예요.

### 18. 척추혈종 신경 악화
- **18.0** `Tell me if the weakness is getting worse or spreading.` — 힘 빠짐이 심해지거나 퍼지면 말씀해 주세요.  (모양 PF→WF)
  - 오답1 [기타] "힘 빠짐이 심해지는지 먼저 확인할게요." — 「힘 빠짐이 심해지는지 먼저 확인할게요」 — 정답이 요청인데 오답 둘이 약속·서술(문형 단서), 「먼저」 오답에만. 더 넓게 알리게 하는 같은 요청(W)으로
    - 새 값: **"힘 빠짐이 조금이라도 달라지면 말씀해 주세요."**
  - 빈칸 [안전] nausea / itching / headache / weakness (정답 weakness) — nausea·itching·headache — 회복실에서 흔한 증상이라 'Tell me if the headache is getting worse or spreading'은 척추혈종이 의심되는 신경 확인을 다른 증상으로 바꾼 그럴듯한 말. 'getting worse or spreading'과 어울리지 않는 말로
    - 새 값: answer `weakness` · hunger / thirst / boredom / weakness
- **18.1** `Can you still move your toes and feel me touch here?` — 아직 발가락을 움직이고 여기 만지는 걸 느끼실 수 있나요?  (모양 SS→SS)
  - 빈칸 [안전] fingers / lips / eyes / toes (정답 toes) — fingers — 'Can you still move your fingers…'는 하지 신경 확인을 손가락으로 바꾼 그럴듯한 질문(확인 대상 바꾸기)
    - 새 값: answer `toes` · ears / lips / eyes / toes
  - decoy [안전] `your fingers` — 'your fingers' — 청크 자리에 넣으면 같은 바꾸기. 어느 자리에도 문장이 서지 않는 조각으로('your knees'도 하지 확인 항목을 옆 관절로 바꾸는 말이라 피함)
    - 새 값: `very loudly`
- **18.2** `I'm calling anesthesia right now — this needs quick attention.` — 지금 바로 마취과에 알리고 있어요 — 빠른 조치가 필요해요.  (모양 SS→SS)
  - decoy [안전] `careful notes` — 'careful notes' — 청크 자리에 넣으면 '— this needs careful notes'로 급한 조치 대신 기록(위급 장면에서 기록으로 바꿈)
    - 새 값: `your glasses`
- **18.3** `Tell me if you can still feel your toes.` — 발가락을 아직 느끼실 수 있는지 말씀해 주세요.  (모양 WS→WS)
  - decoy [안전] `your knees` — 'your knees' — 넣으면 'if you can still feel your knees'로 발가락 감각 확인을 옆 부위로 바꿈(확인 대상 바꾸기, 18.1과 같은 판정)
    - 새 값: `your ticket`
- **18.4** `This needs quick attention — I'm calling anesthesia now.` — 빠른 조치가 필요해요 — 지금 마취과에 알리고 있어요.  (모양 SS→SS)
  - 빈칸 [안전] calling / texting / charting / emailing (정답 calling) — texting·emailing — 'I'm texting/emailing anesthesia now'는 급한 보고를 문자·이메일로 바꾸는 그럴듯한 말(보고를 늦춤)
    - 새 값: answer `calling` · calling / thanking / charting / greeting
- **order** [기타] 1·2줄(알리고 나서 확인해도 됨)과 3·4줄 교환이 자연스러워 순서가 셋. 알리기는 2줄 그대로 두고 「That tells me」「While I call」(회복실이라 전화 연락이 맞음)「for that」으로 묶음
  - 2줄 "This needs quick attention — I'm calling anesthesia now." → **"That tells me this needs quick attention — I'm calling anesthesia now."** (ko: 그걸 보니 빠른 조치가 필요해요 — 지금 마취과에 알리고 있어요)
  - 3줄 "I'm right here beside you, watching your legs." → **"While I call, tell me if the weakness gets worse or spreads."** (ko: 제가 연락하는 동안 힘 빠짐이 심해지거나 퍼지면 말씀해 주세요, note: 다시 확인, icon: bell)
  - 4줄 "Tell me if the weakness is getting worse or spreading." → **"I'm right beside you, watching your legs for that."** (ko: 바로 곁에서 그걸 살피며 다리를 지켜보고 있어요, note: 곁에 있기, icon: handshake2)
  - why → 움직임과 감각을 확인하고, 그 결과로 급하다며 바로 알리고, 연락하는 동안 힘 빠짐이 심해지거나 퍼지면 말해 달라고 한 뒤, 곁에서 그걸 지켜보겠다고 하는 순서예요.

### 19. 경련 발생 대응
- **19.0** `He's seizing — let's protect his head and airway.` — 경련이 왔어요 — 머리와 기도를 보호합시다.  (모양 GG→WS)
  - 오답1 [안전] "경련이 왔어요 — 모두 침착하게 대응합시다." — 「경련이 왔어요 — 모두 침착하게 대응합시다」 — 머리·기도 보호 대신 일반론(G). 보호는 두고 경련 시간 재기를 더한 W로
    - 새 값: **"경련이 왔어요 — 머리와 기도를 지키고 시간을 잽시다."**
  - 오답2 [안전] "경련이 왔어요 — 서로 역할을 나눠 맡읍시다." — 「경련이 왔어요 — 서로 역할을 나눠 맡읍시다」 — 보호 대신 역할 나누기(G). 보호는 두고 상태만 덜 안심되게 바꾼 S로
    - 새 값: **"또 경련이에요 — 머리와 기도를 보호합시다."**
  - 빈칸 [안전] seizing / fainting / choking / sleeping (정답 seizing) — fainting·choking — 'He's fainting/choking — let's protect his head and airway'는 경련 보고를 다른 응급으로 바꾼 그럴듯한 말(보고 대상 바꾸기)
    - 새 값: answer `seizing` · seizing / singing / dancing / laughing
  - decoy [안전] `and the bed rails` — 'and the bed rails' — 넣으면 'let's protect his head and the bed rails'로 기도 보호가 빠짐(침대 난간 보호는 실제 경련 조치라 그럴듯함)
    - 새 값: `and the calendar`
- **19.1** `Get suction and oxygen ready.` — 흡인기와 산소를 준비해 주세요.  (모양 FF→NF)
  - 오답1 [기타] "흡인기와 산소는 머리맡에 둬요." — 「흡인기와 산소는 머리맡에 둬요」 — 정답이 요청인데 오답 둘 다 상태(지시문 정의의 문형 단서, 이 주제 유일한 건)이고 오답2 「…침대 머리맡에 둬요」와 거의 같은 말. 준비를 조건에 둔 뒤 단계 요청(N)으로(19.1의 화자 문제는 검토 A 몫 — 정답이 약속으로 바뀌면 이 값도 함께 바꿈)
    - 새 값: **"흡인기와 산소가 오면 켜 주세요."**
- **19.2** `I'll draw up a benzodiazepine — call for help.` — 벤조디아제핀을 준비할게요 — 도움을 요청해 주세요.  (모양 SS→SS)
  - decoy [안전] `an extra syringe` — 'an extra syringe' — 넣으면 'I'll draw up an extra syringe — call for help'로 항경련제가 빠짐(약 바꾸기)
    - 새 값: `a bath towel`
- **19.3** `Protect his head while he's seizing.` — 경련이 있는 동안 머리를 보호하세요.  (모양 GF→WF)
  - 오답1 [안전] "경련이 있는 동안 침착하게 대응하세요." — 「경련이 있는 동안 침착하게 대응하세요」 — 머리 보호 대신 일반론(G). 머리 보호는 두고 넓힌 W로(팔다리를 붙잡으라는 말은 아님)
    - 새 값: **"경련이 있는 동안 머리와 팔을 보호하세요."**
  - decoy [정답둘] `Watch his head` — 'Watch his head' — 청크 자리에 넣으면 'Watch his head while he's seizing'으로 머리를 조심하라는 같은 뜻(③). 어느 자리에도 문장이 서지 않는 조각으로(위기에서 다른 지시가 되는 'Dim the lights' 같은 조각은 피함)
    - 새 값: `his sheet`
- **19.4** `Let's get oxygen and suction ready right away.` — 산소와 흡인기를 바로 준비합시다.  (모양 GG→NS)
  - 오답1 [안전] "모두 침착하고 바로 대응합시다." — 「모두 침착하고 바로 대응합시다」 — 장비 준비 대신 일반론(G). 준비를 조건에 둔 뒤 단계(N)로
    - 새 값: **"산소와 흡인기가 오면 연결합시다."**
  - 오답2 [안전] "산소와 흡인기 위치를 서로 알립시다." — 「산소와 흡인기 위치를 서로 알립시다」 — 준비 대신 위치 알리기(G). 준비는 두고 자리만 바꾼 S로
    - 새 값: **"산소와 흡인기를 침대 왼쪽에 준비합시다."**
  - 빈칸 [정답둘] gloves / oxygen / tape / bags (정답 oxygen) — bags — 'Let's get bags and suction ready'의 bag(백 마스크)은 경련 장면에서 맞는 장비
    - 새 값: answer `oxygen` · gloves / oxygen / tape / forms
  - decoy [안전] `and a stretcher ready` — 'and a stretcher ready' — 넣으면 'Let's get oxygen and a stretcher ready right away'로 흡인기를 이동 침대로 바꿈(장비 바꾸기, 위기)
    - 새 값: `and a vase ready`
- **order** [안전] 2·3줄 「Call for help now.」「While help comes, get suction and oxygen ready.」는 간호사가 마취과 의사에게 도움 요청·장비 준비(간호사 몫)를 명령해 도움을 부르는 사람이 흐려짐(저작자 notes도 화자가 섞인다고 적음). 4줄 「After that」은 어느 줄 뒤에도 붙음. 화자를 간호사로 맞추고 「While you hold his head」「With those ready」로 묶음
  - 2줄 "Call for help now." → **"While you hold his head, I'm calling for help now."** (ko: 머리를 잡아 주시는 동안 지금 도움을 요청할게요)
  - 3줄 "While help comes, get suction and oxygen ready." → **"While help comes, I'll get suction and oxygen ready."** (ko: 도움이 오는 동안 흡인기와 산소를 준비할게요)
  - 4줄 "After that, I'll draw up a benzodiazepine on your order." → **"With those ready, I'll draw up a benzodiazepine on your order."** (ko: 그게 준비되면 지시하시는 대로 벤조디아제핀을 준비할게요)
  - why → 경련을 알리며 머리와 기도를 보호하자고 하고, 상대가 머리를 잡는 동안 간호사가 도움을 요청하고, 도움이 오는 동안 흡인기와 산소를 준비한 뒤, 준비되면 지시에 따라 약을 준비하는 순서예요.

### 20. 블록 실패 전신마취 전환
- **20.1** `For your comfort and safety, we'll switch to general anesthesia.` — 편안함과 안전을 위해 전신마취로 전환하겠습니다.  (모양 SS→SS)
  - 오답2 [정답둘] "편안함과 안전을 위해 전신마취로 전환할지 상의하겠습니다." — 「…전신마취로 전환할지 상의하겠습니다」 — 전환을 정하고 설명하는 일은 마취과라, 검토 A가 20.1을 고치면 결정을 미루고 상의하겠다는 이 오답이 오히려 역할에 맞는 말이 됨. 다른 결정을 알리는 같은 합쇼체 S로
    - 새 값: **"편안함과 안전을 위해 다음 주로 수술을 미루겠습니다."**
- **20.2** `You'll be fully asleep and won't feel anything.` — 완전히 잠드셔서 아무것도 느끼지 않으실 거예요.  (모양 SS→SS)
  - 빈칸 [안전] barely / partly / fully / lightly (정답 fully) — partly·lightly·barely — 'You'll be lightly/barely asleep and won't feel anything'은 얕은 진정에서도 아무것도 못 느낀다는 잘못된 안심(지킬 수 없는 약속)
    - 새 값: answer `fully` · bravely / loudly / fully / proudly
- **order** [안전] 2줄 「So for your comfort and safety, we'll switch to general anesthesia」는 간호사가 전환 결정을 알리는 줄(지시문 실패 목록 '간호사가 전환을 혼자 정하는 말')(전환 결정·설명은 마취과 — 20.1 keyPhrase를 order에서 그대로 씀, 검토 A 판정에 따라 바뀔 수 있음), 3줄 「You'll be fully asleep and won't feel anything」은 약속(20.2, 검토 A), 3·4줄 교환(「Do you have any questions about that?」)도 자연스러움. 새 줄은 간호사 몫(설명이 올 것을 알리고, 질문을 모아 전하기)만 말하고 「Before they do」「every one of them」으로 묶음
  - 2줄 "So for your comfort and safety, we'll switch to general anesthesia." → **"So the anesthesiologist will talk with you about general anesthesia."** (ko: 그래서 마취과 선생님이 전신마취에 대해 말씀드릴 거예요)
  - 3줄 "You'll be fully asleep and won't feel anything." → **"Before they do, what questions do you have about it?"** (ko: 선생님이 말씀하시기 전에 그것에 대해 궁금한 점이 있으세요, note: 질문, icon: speech)
  - 4줄 "Do you have any questions about that?" → **"I'll make sure they hear every one of them."** (ko: 그 질문 하나하나를 선생님이 꼭 듣게 할게요, note: 전달, icon: handshake2)
  - why → 부족했다는 상황을 설명하고, 그래서 마취과 선생님이 전신마취를 설명할 거라고 알리고, 그 전에 궁금한 점을 묻고, 그 질문을 꼭 전하겠다고 하는 순서예요.
