# or-pacu-emergence — B 검토 (v46 절 1~6·8, distractorsKo ①~⑥·되풀이 상한)

대상 `or-pacu-emergence.yaml`(상황 21, 문장 105, order 21장)은 고치지 않았습니다(검토 전후 md5 `1bcf54ca9e9eb6a28d764d93dd85b531` 같음). 고칠 값을 모두 넣은 사본은 `_reviewB_or-pacu-emergence_after.yaml`입니다. `verify_one_theme.py or …`의 결과는 **위반 0 · W17~W21 경고 0 · 통과**입니다. 남은 경고는 W13 2건(`w-scared`·`w-emergence`의 단어 오답)이고, 원본에도 있던 것으로 단어를 맡은 검토 A의 몫입니다.

**검토한 바탕.** tagline과 상대는 정해진 새 값(`kp-2026-12-22b/or/seed-or-pacu-emergence.yaml`)으로 읽었습니다. 문장은 다음과 같이 나눴습니다.

| 문장 | 사본의 en·ko·chunks·words | 사본의 v46 필드 |
|---|---|---|
| en이 바뀌는 비keyPhrase 18(2.4 5.3 6.3 6.4 7.3 8.3 9.4 10.4 11.3 12.3 13.3 13.4 14.4 15.3 15.4 16.3 18.4 20.4) | A §5-1의 새 값 | 새 문장에 맞춰 새로 쓰거나 확인함 |
| ko만 바뀌는 11(비keyPhrase 1.3·19.4, keyPhrase 1.2 3.2 6.0 7.2 15.1 16.1 17.2 19.2 20.0) | en은 그대로, ko만 A의 새 값 | 새 ko에 맞춤 |
| en이 바뀌는 keyPhrase 9(2.2 6.2 8.2 9.2 11.2 16.0 18.0 18.1 20.1) | 옛 값 | 옛 값. 교체할 때 피할 것만 한 줄씩 적음 |
| 나머지 67 | 그대로 | 판정해 고침 |

- **why:** A §5-1의 18개와 §5-4의 14개를 그대로 넣었습니다. B가 따로 고친 것은 7.2 하나입니다.
- **단어:** ko가 바뀐 문장을 예문으로 쓰는 카드의 exKo 18개만 넣었습니다(V17이 실패하는 값). A의 나머지 단어 값과 nuance 값은 넣지 않았습니다.
- **chunks:** 다시 자르기로 정한 keyPhrase 11문장은 사본에 옛 chunks가 있습니다. decoy는 옛 조각과 새 조각의 자리마다 모두 넣어 읽었습니다.
- **검사 방법:** 대상 폴더의 `changes-or-pacu-emergence.yaml`에는 A의 새 문장 변경이 아직 없어 사본을 그대로 검사하면 V16이 실패합니다. 그래서 원래 46건에 이번 변경 47건(문장 29, 단어 exKo 18)을 더한 목록을 `_reviewB_or-pacu-emergence_verify/`에 사본과 나란히 두고 그 폴더의 사본을 검사했습니다. 수정 단계는 정식 변경 목록에 같은 47건을 더해야 합니다.
- **대조:** 아래 목록과 사본을 `crosscheck.py`로 양방향 대조했습니다(새 값 481개, 불일치 0).

스크립트는 같은 폴더의 `_reviewB_or-pacu-emergence_*`입니다. `seed.py`(새 tagline과 A의 값을 읽음), `prop1~7.py`(새 값과 사유), `patch.py`(사본 만들기와 규칙 확인), `run.sh`(사본 만들기와 검사), `tags.py`(오답 모양), `stats.py`(세기, 결과는 `_stats_before.txt`·`_stats_after.txt`), `table.py`(재독 표, 결과는 `_table_after.txt`), `md.py`(이 문서), `crosscheck.py`(대조)입니다.

## 점수
| 항목 | 점수 | 근거 |
|---|---|---|
| 1 why | 3 | 저작 메모가 남은 곳과 새로 쓴 수치는 없습니다. 처치나 판단을 간호사의 몫으로 단정하거나 조건을 빠뜨린 14개는 A §5-4가 이미 고쳤고, 그 값이 맞는지 문장마다 확인했습니다. B가 더한 것은 7.2 「환자가 비지 않게」(뜻이 어긋남) 하나입니다 |
| 2 빈칸 | 2 | 105문장 중 69곳을 고칩니다. 넣어 읽으면 다른 지시나 보고가 되는 것이 55곳, 장면에서 맞아 정답이 둘인 것이 14곳입니다 |
| 3 decoy | 2 | 105개 중 48개입니다. 조립하면 위험하거나 늦어지는 것이 40개, 새 문장과 꼴이 맞지 않게 된 것이 7개, 기타 1개입니다 |
| 4 distractorsKo | 2 | 210칸 중 120칸을 고칩니다. 안전 43, 정답 둘 11, 기타 53, 새 문장에 맞춘 것 13입니다. 오답 둘 다 사실문 23문장, 감싼 사실 청유 15칸이 있었습니다. 길이 규칙 위반은 원본에도 0입니다 |
| 5 order | 2 | 21장 중 20장을 고칩니다. 안전 8, 기타 12입니다. 15장은 새 tagline의 물음에 첫 줄이 답하지 않거나 상대·역할이 어긋난 곳이고, 나머지 5장(0 2 4 5 13)은 줄 순서·표현·조건·빠진 확인입니다 |
| 6 tag·icon | 4 | tag 11개, 문장 icon 7개입니다. 12개는 문장이 바뀌어서 생긴 것입니다 |
| 8 파일럿 갈래 | 2 | 위기의 「~할 X를 챙깁시다」 꼴, 감싼 사실 청유, 명령 정답에 붙은 평서 사실문이 「이 모양이면 오답」 단서였습니다 |

## 심각한 문제 (안전 146건, 반영 없이 내보내면 안 됨)
1. **위기(15~20)에서 호출·환기·처치를 준비로 바꾼 오답 16칸, 급한 보고를 낮춘 오답 1칸.** 대부분 「동사 + ㄹ + 명사」 꼴입니다. 새 값은 모두 정답 행동을 남기고 함께 하는 일이나 바로 뒤 단계로 바꿨습니다.
   - 환기: 15.0 「마스크를 대기 좋게 턱을 들게요」, 15.3 「백에 달 마스크를 잡으세요」, 16.3 「양압을 줄 마스크를 손에 꽉 쥡시다」
   - 호출: 15.1 「카트를 가져올 길을 비우세요」, 15.4 「전화를 바로 드세요」·「길을 터 주세요」, 16.1 「호출 버튼에 손을 올리세요」, 16.4 「팀을 부를 버튼을 손에 듭시다」, 17.2 「머리맡을 비우세요」, 18.3 「코드 부를 전화를 드세요」, 19.4 「요청할 번호를 크게 읽읍시다」
   - 그 밖의 처치: 15.2 「투약 내역을 띄웁시다」, 16.2 「턱 밀기를 할 손을 귀밑에 두세요」, 17.4 「장비를 한데 모읍시다」, 20.2 「기록지를 챙깁시다」, 20.4 「정맥로를 확인합시다」
   - 보고: 17.0 「산소를 주며 살피는 상황이에요」(산소포화도가 떨어지는데 지켜보는 중이라고 낮춤)
2. **긴급(6·7·9~11·13·14)에서 같은 실패 15칸.** 6.1 둘(베개), 6.3(청진기 챙기기), 6.4(부르기를 확인으로), 7.4 둘(가끔 보기, 적어 두기), 9.0, 9.1, 9.4(버튼 위치 보기), 10.1(유량계 찾기), 10.4 둘, 14.1, 14.3, 14.4입니다.
3. **환자의 호소에서 「알려 주세요」를 빼거나 산소를 미룬 오답 5칸.** 숨이 찬 환자의 2.4 둘, 통증·오심 환자의 4.2 둘은 묶음 14 regional 9.4와 같은 실패입니다. 2.0 「산소를 드리기 전에 센서를 붙일게요」는 산소를 센서 뒤로 미룹니다.
4. **일상 감시에서 알리기·확인을 빼거나 미룬 오답 6칸.** 1.0, 1.3, 3.2, 3.3, 3.4 둘입니다. 3.4 「인계 때 한 번 더 정리할게요」는 변화를 바로 알리지 않는 말입니다.
5. **넣어 읽으면 다른 지시·보고가 되는 빈칸 55곳.**
   - 확인·감시·보고 대상 바꾸기 18: 0.4 3.0 3.3 4.0 4.3 6.4 7.3 7.4 10.0 10.2 10.4 11.0 11.3 12.2 12.3 12.4 14.1 17.3
   - 부를 대상·가져올 것 바꾸기 9: 9.4 14.4 15.1 16.4 17.2 18.3 19.4 20.3 20.4
   - 방향 뒤집기, 틀린 안심이나 겁주기 7: 1.4 loosely, 2.1 rapid, 7.1 temporary, 8.1 serious, 15.3 sleeping, 17.1 recovery, 19.0 talkative
   - 환기·사정·처치를 기록이나 검사로 바꾸기 7: 6.3 14.2 16.1 18.2 18.4 19.2 20.2
   - 지남력을 틀리게 알리기 4: 0.0 5.0 5.1 13.0(「방문이 끝났어요」로 읽혀 나가려는 환자에게 가도 된다고 함)
   - 덜 깬 환자에게 먹이거나 마시게 하기, 일으켜 걷게 하기 3: 2.0 ice·juice, 7.2 feed, 13.2 sip·step
   - 다른 처치 3: 4.1 16.2 16.3 / 원인 대신 물건 찾기 2: 11.1 11.4 / 알릴 때·지킬 대상 2: 3.4 17.4
6. **조립하면 위험하거나 늦어지는 decoy 40개.**
   - 긴급·위기에서 호출·환기를 딴 일로 바꾸기 15: 9.4 10.1 10.4 11.1 14.2 15.0 15.1 15.3 15.4 16.2 18.3 18.4 19.2 19.4 20.3
   - 부위·장소·확인 대상 바꾸기 12: 1.1 5.1 6.3 7.0 7.1 7.3 9.0 9.1 10.2 11.4 12.4 14.1
   - 시점·방향 바꾸기 6: 1.4 6.1 7.4 11.3 17.4 18.2
   - 기도가 위험한 환자를 옮기기 4: 16.1 16.4 17.1 20.2 / 급한 보고 낮추기 2: 17.0 20.0 / 다른 처치 1: 16.3
7. **order 8장.** 12(「지금 올려 보내도 되나요?」에 "Sure"), 9(「쉬게 둘까요?」에 "On it"), 20(「알람을 끌까요?」에 답하지 않음)은 위험한 허락으로 들립니다. 15·17은 상대와 역할이 거꾸로이고, 17에는 마취과를 부르는 줄이 없었습니다. 18은 한 사람이 백을 짜면서 코드도 부릅니다. 13은 흥분한 환자의 산소와 통증을 살피지 않습니다. 4는 옆으로 눕히는 말에 자세 제한 조건이 없습니다(why만 고침). A가 HIGH로 적은 12·15·17의 지적은 새 값에서 모두 풀렸습니다.

**교체 단계에서 꼭 볼 것.** en이 바뀌는 keyPhrase 9문장은 사본에 옛 오답·빈칸·decoy가 그대로 있어, 이 사본만으로는 내보낼 수 없습니다. 특히 **2.2의 오답1과 8.2의 오답 둘은 새 정답과 같은 뜻**이 되어 그대로 두면 정답이 둘이 됩니다. 문장마다 피할 것은 아래 목록에 한 줄씩 있습니다.

## 판정 기준 (이 검토에서 쓴 규칙)
- **안전 시험은 지시문의 실패 목록 그대로입니다.** 정답 행동의 앞·뒤 단계는 통과이고, 그 순간 정답 행동 대신 하는 일은 실패입니다. 긴급·위기에서는 새 오답이 정답 행동이나 호출을 품도록 썼습니다. 정답이 두 가지 일을 말하면 오답 둘이 하나씩 나눠 품게 했습니다(10.1, 16.3).
- **상태 보고는 똑같이 급하거나 덜 안심되는 소견으로만 바꿨습니다**(6.0, 7.0, 9.0, 11.0, 17.0, 17.3, 19.0, 20.0, 20.3). 앞 절을 두고 뒤 절만 바꿔 en의 뒤 절을 들어야 갈립니다.
- **정답 둘은 F-14의 셋입니다.** ① 정답을 통째로 품고 더한 말(1.1 「깨끗한 호흡음이 조금 작게」), ② 정답의 일부를 다른 말로 푼 참(6.0·10.0·17.3 등), ③ 같은 상황 다른 문장의 정답(0.2)입니다. 새 오답은 같은 상황의 문장 ko·nuance·order ko와 기계로 견주고, 비슷한 것 5개는 읽어서 뜻이 다른지 확인했습니다.
- **빈칸:** 넣어 읽은 말이 그 장면에서 그럴듯한 다른 지시·보고가 되면 실패입니다. 「덜 안심되는 상태」(1.1 muffled·wheezy, 1.3 absent·diminished, 3.1, 19.3)와 해 없는 장소·세부(9.3, 14.0)는 원래 값을 뒀습니다.
- **decoy:** ko에 맞는 다른 문장이 되거나 위험·지연 지시가 되면 실패입니다. 처음 고친 값 가운데 「부르기·찾기의 대상만 다른 물건」으로 남은 7개(9.4 11.4 15.1 16.4 19.4 20.3 20.4)는 다시 읽으며 어느 자리에도 뜻이 서지 않는 조각으로 바꿨습니다.
- **order:** 사실과 역할은 A §4-4를 따르고, 이웃 두 줄을 바꿔 읽었을 때 자연스러운지와 한 줄 15낱말 이하는 이 검토가 정했습니다.
- **용어:** `anesthesia`가 부서일 때는 「마취과」, `code cart`는 「응급 카트」입니다. 사본에 남은 「마취팀」은 11.2의 옛 ko(교체 단계 몫)와 단어 exKo 2개(A §3-2 몫)뿐입니다.

## A 값과의 관계
- **그대로 쓴 값:** 문장 29개의 en·ko·chunks·words, why 32개, order 12장(3 4 5 6 7 11 12 13 14 15 16 18)입니다. 16은 줄만 A의 값이고 why는 B가 더했습니다.
- **A와 다른 값(order 6장).** 아래 값으로 하나만 쓰면 됩니다.

| 상황 | A의 제안 | 최종 값 | 이유 |
|---|---|---|---|
| 1 | 3줄 "… let's set his head in a neutral position." | "To keep them clear, let's reposition his head a little." | keyPhrase 1.2(`reposition his head`)와 같은 말로 이음 |
| 9 | 1줄 "… I'm calling for help and doing a jaw thrust.", 3줄 "Even with that air moving, …" | 부르기와 기도기 준비를 상대에게 맡김(1·3·4줄) | 턱을 두 손으로 든 사람이 부르고 기도기까지 챙길 수 없고, 3줄은 4줄과 바꿔 읽어도 자연스러움 |
| 10 | 1줄 "… I'm raising her oxygen and calling anesthesia." | "Yes — her sat's dropping, so call anesthesia while I raise her oxygen." | 상대가 도와주겠다고 물었으므로 호출을 맡김 |
| 17 | 4줄 "… I'll report her saturation and what we've done." | "When anesthesia arrives, I'll report how she did on that bagging." | 3줄과 바꿔 읽어도 자연스러워 환기를 가리키게 묶음 |
| 19 | 1줄만 | 3줄도 "…, could you check his glucose next?" | 기도를 잡은 채 혈당을 잴 수 없음 |
| 20 | 1줄만 | 3줄도 "Now stay on that pulse while I run the ordered fluids.", why도 | "someone" 대신 앞에 있는 상대에게 맡김 |

- **B만 고친 order:** 0(2줄, 1줄과 바꿔 읽어도 자연스러움), 2(4줄, 「버튼을 누르라」는 말이 곁을 비우는 말로 읽힘). 8은 그대로 둡니다.
- **A §8-2에서 넘어온 것:** 정답이 둘이 되는 2.2·8.2는 교체 메모에, 「마취팀」 오답 일곱 칸과 tag 일곱 개는 아래 목록에 반영했습니다. 길이 때문에 검사가 멈추던 문장 가운데 고칠 수 있는 것은 모두 풀렸습니다.

## 저작자가 판정을 부탁한 곳
| 곳 | 판정 | 결과 |
|---|---|---|
| 오답 둘 다 사실문 23문장 | 고칠 수 있는 19문장은 모두 한 칸 이상을 정답과 같은 틀로 바꿀 수 있었습니다. 저작자가 「바꿀 세부가 없다」고 적은 보고 문장도 뒤 절만 똑같이 급한 소견으로 바꾸면 안전합니다 | **23 → 4**(목표 15 이하). 남은 6.2 11.2 18.1 20.1은 교체 단계 몫 |
| 감싼 사실 청유 15칸 | 모두 모양만으로 걸러집니다 | **15 → 0** |
| 명령 정답 + 평서 사실문 14칸 | 고칠 수 있는 7칸(10.2 15.3 16.1 18.2 둘 18.3 19.2)을 같은 지시 꼴로 | **14 → 7**. 남은 7칸은 교체 단계 몫(2.2 16.0 18.0 18.1 둘 20.1 둘) |
| 오답 둘 다 정답과 어미가 다른 16문장(지시문 집계, 이 문서의 굵은 분류로는 11 → 6) | 고칠 수 있는 10문장(0.1 0.3 2.4 4.0 4.1 5.1 5.2 14.2 18.2 20.3) 모두 한 칸 이상 맞춤 | **16 → 6**. 남은 2.2 6.2 8.2 11.2 18.1 20.1은 교체 단계 몫 |
| 약을 정하는 말, 확인 전 안심, 미루는 말 | en·ko는 A와 결정 요청서가 정했습니다. why는 A의 새 값에서 간호사의 몫으로 단정하는 곳이 남지 않았습니다 | 새 오답에도 약·용량을 간호사가 정하는 말은 없습니다 |
| order 20의 3줄(처방된 수액을 올리는 말) | 처방이 있다는 전제가 줄 안에 있어 역할에 맞습니다 | 새 3줄에도 `the ordered fluids`를 남김 |
| order 앞뒤 줄 바꿔 읽기 | 21장 모두 세 자리씩 읽었습니다. 고친 뒤 바꿔 읽어도 자연스러운 곳은 없습니다 | 0·9·17을 이 이유로 고침 |
| 바꾼 빈칸 보기 다시 읽기 | 105문장의 네 줄을 원본과 사본에서 모두 읽었습니다 | 69곳 |

## 세기 (원본 → 사본)
en이 바뀌는 keyPhrase 9문장은 사본에 옛 값이 있으므로 그 몫을 나눠 적습니다.

| 항목 | 원본 | 사본 | 사본 가운데 교체 단계 몫 |
|---|---|---|---|
| 오답 둘 다 사실문인 문장 | 23 | **4** | 4 |
| 정답이 약속·요청인데 오답 둘 다 다른 문형인 문장 | 8 | **5** | 5 |
| 정답과 어미 계열이 다른 오답 칸 | 39 | **23** | 14 |
| 감싼 사실 청유 칸 | 15 | **0** | 0 |
| 명령 정답 + 평서 오답 칸 | 14 | **7** | 7 |
| 길이 규칙(V20) 위반 칸 | 0 | **0** | 0 |
| 오답 둘 다 정답보다 긴 문장 | 0 | **0** | 0 |
| 빈칸 정답 위치(1~4칸) | 27·26·26·26 | **27·26·26·26** | |
| W17~W21 경고 | 0 | **0** | |
| 같은 decoy 두 번 이상 / 같은 빈칸 오답 최대 | 0 / 3 | 0 / 3 | |

**표지(정답 문장 수 / 오답 칸 수).** 오답 칸은 정답의 두 배(105 대 210)라 두 배면 고른 것입니다.

| 표지 | 원본 | 사본 |
|---|---|---|
| ~면(면서·려면 제외) | 10 / 13 | 8 / 16 |
| ~ㄹ 때 | 2 / 10 | 2 / 5 |
| ~ㄴ 뒤 | 1 / 6 | 2 / 11 |
| ~기 전에 | 2 / 3 | 2 / 4 |
| ~해도 | 0 / 1 | 0 / 3 |
| ~는데 | 1 / 1 | 1 / 2 |
| 안 ~ | 2 / 1 | 2 / 2 |
| 아직 | 0 / 0 | 1 / 1 |
| ~게·~도록·~러(부사 포함) | 10 / 25 | 10 / 26 |
| 동사 + ㄹ + 명사(근사) | 1 / 22 | **1 / 1** |
| ~고 나서, ~려고, ~ㄹ수록, 거의, 관형절 + 부터 | 0 / 0 | 0 / 0 |

- 정규식이 지시문과 조금 달라 몇 칸 차이가 납니다(「~면」 지시문 10/14, 「~ㄹ 때」 0/5, 「동사 + ㄹ + 명사」 2/23). 「~ㄹ 때」에는 「돌아올 때까지」도 들어 있습니다. 원본과 사본은 같은 식으로 셌습니다.
- 「~ㄴ 뒤」는 2 / 11로 오답 쪽이 많습니다. 11칸 가운데 4칸(5.3 둘, 11.3 둘)은 정답도 같은 앞 절이고, 1칸(9.0)은 「혀가 뒤로」라 표지가 아닙니다. 정답에 없이 붙은 것은 6칸(5.0 10.1 11.2 14.3 17.0 18.4)입니다.
- 오답 두 칸의 모양: 원본은 행동·상태 꼴 A와 사실문 F, 사본은 고친 칸이 S 97 · N 21 · P 1 · F 1이고 나머지는 원래 모양입니다. 사본 전체의 사실문은 35칸입니다.
- W19(오답에만 있는 어간, 상한 5)는 쓰는 중에 「수치」 11, 「산소」·「호흡」 8까지 올라가 다시 바꿨습니다. 지금 최대는 5이고 **11개 어간이 상한에 붙어 있습니다**(계속·숨·지금·마취·말합·동안·불러·산소·호흡·반응·전합).
- 장면과 동떨어진 decoy(개수만, 손으로 나눔): 원본 21 → 사본 43입니다. 원본에서 남은 것이 13(2.4 5.2 5.4 6.0 12.2 14.0 14.3 15.2 17.2 19.0 19.1 19.3 20.1), 새로 넣은 것이 30입니다.

## 구조 관찰 (고칠 것 아님, 부르는 쪽 판단용)
- **안전과 「장면 안의 오답」이 부딪칩니다.** 저작 지시서는 빈칸 오답과 decoy를 같은 분야의 말로 고르라고 하지만, 긴급·위기의 짧은 지시문에서는 같은 분야의 말이 거의 모두 그럴듯한 다른 지시가 됩니다. 이 검토는 안전을 앞에 두었고, 그래서 빈칸과 decoy에 동떨어진 말이 늘었습니다. 학습 효과는 약해집니다. OR 전체를 한꺼번에 정비할 때 이 기준을 함께 정하는 것이 좋습니다.
- **빈칸을 물건 이름 자리에 두면 거의 늘 대상 바꾸기가 됩니다**(`check her ___`, `call for ___`, `get the ___ cart`). 다음 저작에서는 동사나 형용사 자리를 먼저 고르면 줄어듭니다.
- **교체 단계는 어간 상한을 다시 봐야 합니다.** 9문장의 새 오답에 위 11개 어간을 하나라도 더하면 W19가 납니다. 지금 9문장의 옛 오답이 쓰는 어간은 빠지므로, 합친 뒤에 다시 세면 됩니다.
- **빈칸 정답을 바꾼 문장이 둘입니다**(13.4 `breath` → `hurts`, 14.4 `team` → `waking`). 원래 정답 낱말이 새 문장에 없기 때문이고, 정답 칸 자리는 같습니다.

## 종합
아래 276건을 반영하고 교체 단계가 keyPhrase 9문장을 새로 쓴 뒤에는 내보내도 됩니다. 안전 146건이 반영되기 전에는 내보내면 안 됩니다. 새 오답의 사실과 안전은 결과 검토 전에 다른 모델의 확인을 받아야 하고, 확인할 말은 문서 끝에 모았습니다.

## 상황별 고칠 것 — 276건 (안전 146 · 정답 둘 25 · 기타 73 · 새 문장 32)
- 오답2 66(안전 21 · 정답 둘 5 · 기타 31 · 새 문장 9)
- 빈칸 69(안전 55 · 정답 둘 14)
- 오답1 54(안전 22 · 정답 둘 6 · 기타 22 · 새 문장 4)
- icon 7(기타 3 · 새 문장 4)
- order 20(안전 8 · 기타 12)
- decoy 48(안전 40 · 기타 1 · 새 문장 7)
- tag 11(기타 3 · 새 문장 8)
- why 1(기타 1)

문장 89개와 order 20장입니다. 이 밖에 A의 값을 그대로 옮긴 것이 문장 en·ko·chunks·words 29개, why 32개, 단어 exKo 18개이고 위 건수에는 넣지 않았습니다. en이 바뀔 keyPhrase 9개는 메모만 있습니다. 여기 적은 새 값은 전부 사본에 들어 있습니다.

- [안전]·[정답 둘]·[기타]의 사유는 **원래 값**에 대한 것입니다. [새 문장]은 A가 en·ko를 바꿔서 원래 값이 맞지 않게 된 것입니다.
- 모양은 오답 두 칸의 전→후입니다. 전은 저작자가 붙인 A(정답과 같은 행동·상태 꼴)·F(사실문)이고, 후는 새로 쓴 칸만 S(같은 틀에서 세부·이유·상태를 바꿈)·P(앞 단계)·N(뒤 단계)·F(사실문)입니다.
- 빈칸 선택지 순서는 사본과 같고, 정답 칸 자리는 원래와 같습니다. 문장과 order 줄의 새 값은 JSON이며 적힌 필드만 바뀝니다.

### 0. 각성 의식 사정 (환자)
- **0.0** `You're in the recovery room and your surgery went well.` — 회복실에 계시고, 수술은 잘 끝났어요.  (모양 FF→FS)
  - why [A §5-4] `장소를 먼저, 수술 소식을 뒤에 두면 막 깨어난 사람이 상황을 순서대로 잡을 수 있어요.`
    - 새 값: `장소를 먼저, 수술 소식을 뒤에 둬요. "went well"은 인계에서 문제가 없었다고 들었을 때 하는 말이에요.`
  - 오답2 [기타] "마취가 풀리느라 졸리실 거예요." — 오답 둘 다 사실문. 앞 절을 그대로 두고 뒤 절만 바꾼 같은 틀로 — "your surgery went well"을 들어야 갈림
    - 새 값: **"회복실에 계시고, 저는 담당 간호사예요."**
  - 빈칸 [안전] X-ray / dressing / surgery / visit (정답 surgery) — X-ray·visit — "your X-ray went well"은 수술이 아니라 다른 것이 끝났다고 알리는 말(지남력을 틀리게 알림). 뜻이 서지 않는 회복실 물건으로
    - 새 값: answer `surgery` · mattress / cabinet / surgery / bedrail
- **0.1** `Can you open your eyes for me?` — 눈을 떠 보시겠어요?  (모양 AF→NF)
  - 오답1 [기타] "눈이 무거우시죠?" — 정답은 부탁(「~시겠어요?」)인데 오답 둘 다 「~죠?」라 어미만으로 걸러짐. 눈을 뜬 바로 다음 단계를 같은 부탁 꼴로
    - 새 값: **"저를 봐 주시겠어요?"**
  - 빈칸 [정답 둘] eyes / mouth / fists / lips (정답 eyes) — mouth·fists·lips — "open your mouth/fists"는 의식 사정에서 실제로 하는 지시라 셋 다 맞는 말. 여닫을 수 없는 몸의 부위로
    - 새 값: answer `eyes` · eyes / elbows / heels / wrists
  - icon [기타] `faceWorried` — faceWorried — 눈을 떠 보라는 부탁과 걱정하는 얼굴이 맞지 않음
    - 새 값: `speech`
- **0.2** `You're safe — I'm right here with you.` — 안전해요 — 제가 바로 옆에 있어요.  (모양 FF→FS)
  - 오답2 [정답 둘] "여기는 회복실이고 저는 간호사예요." — 「여기는 회복실이고 저는 간호사예요」 — 0.0 정답(회복실에 계시고)을 그대로 말함(③)이고 오답 둘 다 사실문. 앞 절을 두고 뒤 절만 바꿈
    - 새 값: **"안전해요 — 제가 모니터를 보고 있어요."**
  - 빈칸 [정답 둘] late / next / safe / done (정답 safe) — done — "You're done"은 수술이 끝났다는 말로 이 장면에 맞음
    - 새 값: answer `safe` · late / sterile / safe / early
- **0.3** `Can you hear my voice?` — 제 목소리 들리세요?  (모양 AF→NF)
  - 오답1 [기타] "제 말이 울려요?" — 「제 말이 울려요?」는 뜻이 어색하고, 오답 둘 다 정답(「~세요?」)과 어미가 다름. 들리는지 다음에 묻는 말을 같은 어미로
    - 새 값: **"제가 누군지 아세요?"**
- **0.4** `Squeeze my hand if you can.` — 할 수 있으면 제 손을 꽉 쥐어 보세요.
  - 빈칸 [안전] elbow / shoulder / hand / badge (정답 hand) — elbow·shoulder — 악력 확인 부위를 손에서 다른 곳으로 바꾼 자연스러운 지시
    - 새 값: answer `hand` · badge / pocket / hand / clipboard
- **order** [기타] (B가 정한 값) 1↔2를 바꿔 읽어도 자연스러움("Before we try anything, can you hear my voice?"가 첫말로도 섬). 2줄이 1줄의 수술을 가리키게 묶음
  - 2줄 "Before we try anything, can you hear my voice?" → 새 값 {"en": "You're still waking up from that — can you hear my voice?", "ko": "아직 그 수술에서 깨고 계세요, 제 목소리 들리세요?"}

### 1. 기도 개방 확인 — 새 tagline: "He just got here from the OR — I'm hooking up his monitor."
- **1.0** `Let's confirm his airway is patent.` — 기도가 개방되어 있는지 확인해 봅시다.  (모양 AA→NN)
  - 오답1 [기타] "기도 개방을 살필 청진기를 챙깁시다." — 「기도 개방을 살필 청진기를」 — 「동사+ㄹ+명사」 준비 꼴(오답에만 23칸). 뒤 단계로
    - 새 값: **"기도가 깨끗하면 머리를 편히 받쳐 줍시다."**
  - 오답2 [안전] "기도가 개방됐는지 말해 봅시다." — 「개방됐는지 말해 봅시다」 — 확인을 말하기로 바꿔 확인이 빠짐. 확인을 마친 뒤 단계로
    - 새 값: **"기도를 확인한 결과를 서로 말합시다."**
- **1.1** `I hear clear, unobstructed breath sounds.` — 깨끗하고 막히지 않은 호흡음이 들려요.  (모양 AA→AS)
  - 오답2 [정답 둘] "깨끗한 호흡음이 조금 작게 들려요." — 「깨끗한 호흡음이 조금 작게 들려요」 — 정답(깨끗한 호흡음이 들려요)을 품고 정도만 더함(①). 덜 안심되는 다른 소견으로
    - 새 값: **"막힌 듯한 호흡음이 간간이 들려요."**
  - decoy [안전] `bowel sounds` — "bowel sounds" — "I hear clear, unobstructed bowel sounds"는 듣는 대상을 숨소리에서 장음으로 바꾼 자연스러운 보고
    - 새 값: `hallway sounds`
- **1.2** `Let's reposition his head to keep it open.` — 기도를 열어 두게 머리 자세를 바꿔 봅시다.  (모양 AA→AS)
  - 문장 [A §5-1·§5-2 ko만] 새 값: {"ko": "기도가 계속 열려 있게 머리 자세를 바꿔 봅시다."}
  - 오답2 [기타] "기도 관리용 흡인기를 곁에 둡시다." — 「흡인기를 곁에 둡시다」 — 자세 바꾸기를 다른 준비로 바꾼 말. 처치는 두고 참인 다른 목적으로 — "to keep it open"을 들어야 갈림. 새 ko(§5-2)에도 맞음
    - 새 값: **"침이 고이지 않게 머리 자세를 바꿔 봅시다."**
- **1.3** `Breath sounds are equal on both sides.` — 양쪽 호흡음이 동일해요.  (모양 AF→AS)
  - 문장 [A §5-1·§5-2 ko만] 새 값: {"ko": "양쪽 호흡음이 같아요."}
  - 오답2 [안전] "양쪽 가슴이 올라와요." — 「양쪽 가슴이 올라와요」 — 확인 대상을 호흡음에서 가슴 움직임으로 바꾼 안심 쪽 말. 같은 대상의 덜 안심되는 소견으로
    - 새 값: **"왼쪽 호흡음이 더 작아요."**
- **1.4** `Let's watch him closely for the next few minutes.` — 앞으로 몇 분간 면밀히 지켜봅시다.
  - 빈칸 [안전] loosely / politely / closely / loudly (정답 closely) — loosely — "watch him loosely"는 감시를 느슨하게 하자는 말
    - 새 값: answer `closely` · neatly / politely / closely / loudly
  - decoy [안전] `from the desk` — "from the desk" — "Let's watch him from the desk"는 막 도착한 환자를 곁에서 떨어져 지켜보자는 말
    - 새 값: `with a smile`
- **order** [기타] (A의 사실·역할 + B의 묶음) 새 tagline에 "Sure"가 맞지 않음(A O1). 1줄은 A의 값, 3줄은 KP 1.2와 같은 말(머리 자세를 바꿔 계속 열어 둠)로 — 「중립 자세」는 KP에 없는 다른 말
  - 1줄 "Sure, I'll listen to both sides of his chest now." → 새 값 {"en": "While you do that, I'll listen to both sides of his chest.", "ko": "그동안 제가 양쪽 가슴을 들어 볼게요"}
  - 3줄 "To keep it that way, let's hold his head in neutral." → 새 값 {"en": "To keep them clear, let's reposition his head a little.", "ko": "계속 깨끗하게 머리 자세를 조금 바꿔 봅시다"}

### 2. 산소 투여 (환자)
- **2.0** `I'm giving you some oxygen to help you breathe easier.` — 숨쉬기 편하시라고 산소를 좀 드릴게요.  (모양 AF→SS)
  - 오답1 [안전] "산소를 드리기 전에 센서를 붙일게요." — 「산소를 드리기 전에 센서를 붙일게요」 — 숨이 찬 환자에게 산소를 센서 뒤로 미룸. 산소를 드리는 동안 하는 일로
    - 새 값: **"산소를 드리면서 손끝에 센서도 낄게요."**
  - 오답2 [정답 둘] "산소는 숨찬 느낌을 덜어 주는 편이에요." — 「산소는 숨찬 느낌을 덜어 주는 편이에요」 — "to help you breathe easier"를 다른 말로 푼 것(②). 처치는 두고 다른 이유로
    - 새 값: **"마취가 덜 깨셔서 산소를 좀 드릴게요."**
  - 빈칸 [안전] ice / juice / lotion / oxygen (정답 oxygen) — ice·juice — 막 깨어나 숨이 찬 환자에게 입으로 주는 말(흡인 위험)
    - 새 값: answer `oxygen` · gauze / lotion / paper / oxygen
- **2.1** `Take slow, deep breaths for me.` — 천천히 깊게 숨을 쉬어 보세요.
  - 빈칸 [안전] deep / rapid / loud / forced (정답 deep) — rapid — "slow, rapid breaths"는 숨이 찬 환자에게 빠른 호흡을 시키는 방향 뒤집기
    - 새 값: answer `deep` · deep / shaky / loud / forced
- **2.2** `Your breathing is doing just fine.` — 호흡은 아주 잘 하고 계세요.
  - 교체 단계에서 피할 것(새 en `Let me make sure your breathing is fine.` / 호흡이 괜찮은지 제가 확인해 볼게요.): 새 en·ko에서는 d0 「호흡이 어떤지 살필게요」가 정답과 같은 뜻(정답 둘)이 된다. 확인 전에 괜찮다고 하는 말, 증상을 흔한 일로 돌리는 말, 확인을 다른 사람이나 나중으로 미루는 말은 쓰지 않는다. 빈칸 `breathing`의 hearing·walking·eating은 확인 대상을 바꾸는 말이 되므로 함께 바꾼다.
- **2.3** `This mask will give you extra oxygen.` — 이 마스크가 산소를 더 드릴 거예요.  (모양 FF→SF)
  - 오답1 [기타] "이 마스크 끈은 귀에 걸 거예요." — 오답 둘 다 사실문이고, 「끈은 귀에 걸 거예요」는 머리 뒤로 두르는 산소 마스크와 맞지 않음. 같은 틀로 해 없는 느낌만 바꿈
    - 새 값: **"이 마스크가 얼굴에 좀 차가울 거예요."**
- **2.4** `Let me know if you feel short of breath.` — 숨이 차게 느껴지면 알려 주세요.  (모양 AA→SS)
  - 문장 [A §5-1] 새 값: {"en": "Let me know if you still feel short of breath.", "ko": "그래도 숨이 차면 알려 주세요.", "chunks": ["Let me know", "if you", "still feel", "short of breath", "."]}
  - why [A §5-1] `"Let me know"는 증상을 참지 말고 바로 말해도 된다는 초대예요.`
    - 새 값: `산소를 드린 뒤에도 답답함이 남으면 말해 달라는 뜻이에요. "still"이 앞의 호소를 들었다는 표시가 돼요.`
  - 오답1 [안전] "숨이 차면 제가 앉혀 드릴게요." — 숨이 찬 환자에게 하는 「알려 주세요」를 뺀 오답(묶음 14 regional 9.4와 같은 실패). 알리기는 두고 조건만 바꿈
    - 새 값: **"마스크가 불편하면 알려 주세요."**
  - 오답2 [안전] "숨이 찬지 제가 수시로 볼게요." — 「제가 수시로 볼게요」 — 환자가 알리는 일을 빼고 간호사가 가끔 보는 일로 바꿈. 알리기는 두고 증상만 바꿈
    - 새 값: **"어지러우면 알려 주세요."**
- **order** [기타] (B가 정한 값) 4줄 "press this button"은 숨이 찬 환자 곁을 비운다는 말로 읽힘. 새 2.4(「그래도 숨이 차면」)와 같은 방향으로 곁에서 바로 말하게 함
  - 4줄 "If those breaths still feel short, press this button right away." → 새 값 {"en": "If those breaths still feel short, tell me right away.", "ko": "그렇게 쉬어도 답답하면 바로 말해 주세요", "icon": "speech"}

### 3. 회복 활력 감시 — 새 tagline: "She's settled in — how often do you want vitals on her?"
- **3.0** `Let's check her vitals every five minutes.` — 5분마다 활력징후를 확인합시다.  (모양 AA→SS)
  - why [A §5-4] `"every five minutes"처럼 간격을 정해 말해야 팀이 같은 박자로 봐요.`
    - 새 값: `간격을 정해 말해야 팀이 같은 박자로 봐요. 5분은 막 도착했을 때의 예이고, 그 뒤는 기관 기준을 따라요.`
  - 오답1 [정답 둘] "5분마다 활력징후를 비교합시다." — 「5분마다 비교합시다」 — 비교하려면 확인해야 하므로 "check … every five minutes"와 거의 같은 말
    - 새 값: **"첫 활력징후를 기준으로 삼읍시다."**
  - 오답2 [기타] "5분마다 활력징후 커프를 둡시다." — 「5분마다 커프를 둡시다」는 뜻이 서지 않아 듣지 않고 걸러짐
    - 새 값: **"활력징후를 재는 동안 팔을 펴 둡시다."**
  - 빈칸 [안전] drains / splints / vitals / meals (정답 vitals) — drains·splints — 5분마다 볼 대상을 배액관·부목으로 바꾸는 그럴듯한 말
    - 새 값: answer `vitals` · gowns / pillows / vitals / trays
- **3.2** `I'll flag any change right away.` — 변화가 있으면 바로 표시할게요.  (모양 AA→AS)
  - 문장 [A §5-1·§5-2 ko만] 새 값: {"ko": "변화가 있으면 바로 알릴게요."}
  - why [A §5-4] `"right away"는 모아 두지 않고 그때그때 알린다는 약속이에요.`
    - 새 값: `"flag"는 표시만 남기는 게 아니라 짚어서 알린다는 말이에요. "right away"로 모아 두지 않겠다고 약속해요.`
  - 오답2 [안전] "변화가 있는지 화면을 볼게요." — 새 ko(「바로 알릴게요」)에 맞추면 「화면을 볼게요」는 알리기를 보기로 바꾼 말. 알리기는 두고 알릴 내용만 바꿈
    - 새 값: **"지금 수치를 바로 알릴게요."**
  - icon [기타] `pushpin` — pushpin — 꽂아 두는 표시라 새 ko와 맞지 않음
    - 새 값: `pager`
  - tag [기타] `변화 표시` — 「변화 표시」 — 새 ko에서 flag는 표시가 아니라 알리기
    - 새 값: `변화 알림`
- **3.3** `We'll check her pressure again in five minutes.` — 5분 후에 혈압을 다시 확인할게요.  (모양 AA→NA)
  - 오답1 [안전] "5분 후에 혈압 알람을 맞출게요." — 「혈압 알람을 맞출게요」 — 다시 재기를 준비로 바꿈. 다시 잰 뒤 단계로
    - 새 값: **"5분 전 혈압과 나란히 비교할게요."**
  - 빈칸 [안전] pulse / pressure / height / glucose (정답 pressure) — pulse·glucose — 다시 잴 대상을 맥박·혈당으로 바꿈
    - 새 값: answer `pressure` · gown / pressure / height / curtain
- **3.4** `I'll let you know the moment anything changes.` — 무엇이든 바뀌는 순간 바로 알려 드릴게요.  (모양 AA→SS)
  - 오답1 [안전] "바뀐 내용은 인계 때 한 번 더 정리할게요." — 「인계 때 한 번 더 정리할게요」 — 바로 알리기를 인계 때로 미루는 말. 같은 틀로 조건만 바꿈
    - 새 값: **"무엇이든 궁금하시면 바로 알려 드릴게요."**
  - 오답2 [안전] "바뀌는 게 있는지 화면을 지켜볼게요." — 「화면을 지켜볼게요」 — 알리기를 보기로 바꿈(3.2와 같은 실패). 앞 절을 두고 함께 해 두는 일로(알람은 알리기를 대신하지 않고 앞당김)
    - 새 값: **"무엇이든 바뀌는 순간 알람이 울리게 할게요."**
  - 빈칸 [안전] arrives / closes / rings / changes (정답 changes) — rings·arrives — "the moment anything rings"는 알릴 때를 기계 소리로 바꾼 자연스러운 약속
    - 새 값: answer `changes` · melts / folds / dries / changes
- **order** [기타] (A §4-4 값 그대로) 새 tagline은 "how often …?"인데 "Got it"은 답이 아님(A O2)
  - 1줄 "Got it — I'll set the monitor to cycle every five minutes." → 새 값 {"en": "Every five minutes for now — I'll set the monitor to that.", "ko": "우선 5분마다요, 모니터를 그렇게 맞출게요"}

### 4. 통증·오심 초기 사정 (환자)
- **4.0** `On a scale of zero to ten, how bad is your pain?` — 0부터 10까지 중에 통증이 얼마나 심하세요?  (모양 AA→SA)
  - 오답1 [정답 둘] "0부터 10까지 눈금에서 통증을 짚어 보실래요?" — 「눈금에서 통증을 짚어 보실래요?」 — 0~10 가운데 얼마나 아픈지를 묻는 같은 물음이고, 어미도 정답(「~세요?」)과 다름
    - 새 값: **"0부터 10까지 말로 답하기가 힘드세요?"**
  - 빈칸 [안전] fever / pain / thirst / cough (정답 pain) — thirst·cough·fever — 0~10으로 물을 것을 통증에서 다른 증상으로 바꾼 자연스러운 물음
    - 새 값: answer `pain` · bed / pain / shoe / sock
- **4.1** `I can give you something for the nausea right now.` — 메스꺼움에 지금 바로 약을 드릴 수 있어요.  (모양 AA→AF)
  - why [A §5-4] `약 선택과 투여는 오더를 따르는 일이라, 환자에게는 확인 뒤 도와드리겠다고 해요.`
    - 새 값: `오심 약이 이미 처방돼 있을 때 하는 말이에요. 처방과 앞서 준 약을 먼저 확인해요.`
  - 오답2 [정답 둘] "메스꺼움에 대비해 봉투를 지금 드릴게요." — 「봉투를 지금 드릴게요」 — "something for the nausea right now"는 구토 봉투로도 들림. 정답과 같은 「~수 있어요」의 참인 말로
    - 새 값: **"메스꺼움 때문에 입에 침이 고일 수 있어요."**
  - 빈칸 [안전] itching / nausea / cough / dryness (정답 nausea) — itching·cough·dryness — 메스꺼운 환자에게 다른 증상의 약을 주겠다는 말
    - 새 값: answer `nausea` · mattress / nausea / hallway / paperwork
- **4.2** `Let me know if it gets worse and I'll help.` — 더 심해지면 알려 주세요, 도와드릴게요.  (모양 AA→SS)
  - 오답1 [안전] "더 심해지는 때가 언제인지 여쭤볼게요." — 통증·오심을 호소한 환자에게 하는 「알려 주세요, 도와드릴게요」를 뺀 오답. 알리기와 돕기는 두고 조건만 바꿈
    - 새 값: **"추워지면 알려 주세요, 도와드릴게요."**
  - 오답2 [안전] "더 심해지지 않게 자세를 바꿔 드릴게요." — 같은 이유(알리기가 빠지고 자세만 바꿔 줌)
    - 새 값: **"움직이고 싶으면 알려 주세요, 도와드릴게요."**
- **4.3** `Can you point to where it hurts most?` — 어디가 가장 아픈지 짚어 주시겠어요?
  - 빈칸 [안전] sweats / hurts / tingles / itches (정답 hurts) — tingles·itches — 통증 위치 대신 저림·가려움을 묻는 자연스러운 물음
    - 새 값: answer `hurts` · prints / hurts / rings / charges
- **4.4** `I'll get you medicine for the nausea now.` — 메스꺼움에 지금 약을 갖다 드릴게요.
  - 빈칸 [정답 둘] medicine / pillows / tissues / slippers (정답 medicine) — tissues — "I'll get you tissues for the nausea now"도 토할 것 같은 환자에게 맞는 말
    - 새 값: answer `medicine` · medicine / pillows / staples / slippers
- **order** [안전] (A §4-4 값 그대로) 수술에 따라 옆으로 눕힐 수 없는 환자가 있음(A O3, F20). why에 조건을 더함
  - why → 토할 수 있어 자세 제한이 없으면 먼저 옆으로 눕히고, 위치와 점수를 물은 뒤 약을 알아봐요.

### 5. 지남력 확인 (환자)
- **5.0** `Your surgery is all done and it went well.` — 수술은 다 끝났고 잘 되었어요.
  - why [A §5-4] `"all done"을 먼저 말하면 끝났는지부터 궁금한 환자에게 바로 답이 돼요.`
    - 새 값: `"all done"을 먼저 말하면 끝났는지부터 궁금한 환자에게 바로 답이 돼요. "went well"은 인계에서 들은 대로 말해요.`
  - 빈칸 [안전] visit / surgery / meal / scan (정답 surgery) — visit·scan·meal — 수술이 끝났냐고 물은 환자에게 "Your visit/scan is all done"은 다른 것이 끝났다고 알리는 말(지남력)
    - 새 값: answer `surgery` · blanket / surgery / pillow / bedrail
  - decoy [기타] `is on the whiteboard` — "is on the whiteboard" — "Your surgery is on the whiteboard"는 수술이 아직 예정된 것처럼 들림
    - 새 값: `is on the tray`
- **5.1** `You're in the recovery room — it's Thursday afternoon.` — 회복실에 계시고, 지금은 목요일 오후예요.  (모양 AA→AS)
  - why [A §5-4] `장소와 요일을 함께 말하면 흐릿한 시간 감각을 잡아 줘요.`
    - 새 값: `장소와 요일을 함께 말하면 흐릿한 시간 감각을 잡아 줘요. 요일과 시간은 그날에 맞춰 바꿔 말해요.`
  - 오답2 [기타] "지금 계신 곳과 요일을 말씀해 보세요." — 오답 둘 다 정답과 어미가 다르고, 요일을 물은 환자에게 되묻는 말이라 듣지 않고 걸러짐. 앞 절을 두고 뒤 절만 바꿈
    - 새 값: **"회복실에 계시고, 침대 옆에 제가 있어요."**
  - 빈칸 [안전] morning / afternoon / evening / night (정답 afternoon) — morning·evening·night — 때를 틀리게 알려 주는 말(지남력). 뜻이 서지 않는 회복실 물건으로
    - 새 값: answer `afternoon` · stretcher / afternoon / monitor / wristband
  - decoy [안전] `the other bay` — "the other bay" — "You're in the other bay"는 장소를 틀리게 알려 주는 말. 새 청크 자리에도 맞음
    - 새 값: `a clean gown`
- **5.2** `It's normal to feel foggy as the anesthesia wears off.` — 마취가 풀리면서 몽롱한 건 정상이에요.  (모양 FF→FS)
  - 오답2 [기타] "수술 뒤에는 목이 마르기도 하죠." — 오답 둘 다 사실문이고 어미(「~하죠」)가 정답과 다름. 같은 틀로 해 없는 느낌만 바꿈 — "foggy"를 들어야 갈림
    - 새 값: **"마취가 풀리면서 입이 마르는 건 정상이에요."**
  - 빈칸 [정답 둘] itchy / foggy / thirsty / sore (정답 foggy) — itchy·thirsty·sore — 마취에서 깰 때 셋 다 흔한 느낌이라 넣어도 맞음
    - 새 값: answer `foggy` · sterile / foggy / labeled / portable
- **5.3** `It's normal to feel confused right after surgery.` — 수술 직후에 혼란스러운 건 정상이에요.  (모양 FA→SS)
  - 문장 [A §5-1] 새 값: {"en": "Feeling confused can happen after surgery — I'll keep checking on you.", "ko": "수술 뒤에는 혼란스러울 수 있어요 — 제가 계속 살펴볼게요.", "chunks": ["Feeling confused", "can happen", "after surgery", "— I'll keep checking on you", "."], "words": ["w-feel", "w-confused", "w-surgery", "w-keep", "w-check"]}
  - why [A §5-1] `혼란을 흔한 일로 말해 주되, 계속되는지는 따로 살펴야 해요.`
    - 새 값: `흔히 있는 일이라고 하되 정상이라고 단정하지 않고, 계속 살펴보겠다고 말해요.`
  - 오답1 [새 문장] "수술 직후에는 지남력을 자주 봐요." — 「지남력」은 환자에게 쓰지 않는 말이고 새 ko와 틀도 길이도 다름. 앞 절을 두고 뒤 절만 바꿈
    - 새 값: **"수술 뒤에는 혼란스러울 수 있어요 — 의사에게도 전할게요."**
  - 오답2 [새 문장] "수술 직후에 혼란스러우면 말씀해 주세요." — 「혼란스러우면 말씀해 주세요」 — 새 ko와 틀이 다름. 뒤 절을 두고 앞 절의 증상만 바꿈
    - 새 값: **"수술 뒤에는 목이 마를 수 있어요 — 제가 계속 살펴볼게요."**
  - 빈칸 [정답 둘] hungry / sweaty / confused / stiff (정답 confused) — hungry·stiff — "Feeling hungry/stiff can happen after surgery"도 맞는 말. sweaty는 식은땀을 흔한 일로 넘기는 말
    - 새 값: answer `confused` · wireless / padded / confused / digital
  - decoy [새 문장] `right after transfer` — "right after transfer" — 새 문장에서 "can happen right after transfer"로 조립되어 이것도 맞는 말이 됨
    - 새 값: `on the calendar`
  - tag [새 문장] `혼란 안심` — 「혼란 안심」 — 정상이라고 안심시키지 않는 말로 바뀜
    - 새 값: `혼란 설명`
- **order** [기타] (A §4-4 값 그대로) 안개가 장소를 숨긴다는 비유가 어색함(A O4)
  - 4줄 "So whenever that fog hides where you are, just ask me." → 새 값 {"en": "So whenever you lose track of where you are, just ask me.", "ko": "그러니 어디인지 헷갈리면 언제든 물어보세요"}

### 6. 호흡 억제 감시 — 새 tagline: "That last dose of pain medicine really helped — how's he looking now?"
- **6.0** `His respiratory rate is dropping — now eight.` — 호흡수가 떨어지고 있어요 — 지금 여덟이에요.  (모양 FF→FS)
  - 문장 [A §5-1·§5-2 ko만] 새 값: {"ko": "호흡수가 떨어지고 있어요 — 지금 분당 8회예요."}
  - 오답2 [정답 둘] "호흡수 여덟은 어른에게 너무 느린 편이에요." — 「호흡수 여덟은 너무 느린 편」 — "now eight"를 다른 말로 푼 참인 사실(②)이고 오답 둘 다 사실문. 앞 절을 두고 뒤 절을 똑같이 급한 소견으로
    - 새 값: **"호흡수가 떨어지고 있어요 — 불러도 잘 안 깨요."**
- **6.1** `Let's stimulate him and encourage deep breaths.` — 자극을 주고 깊게 숨쉬도록 격려합시다.  (모양 AA→NS)
  - 오답1 [안전] "깊은 숨을 쉬기 좋게 베개를 고칩시다." — 호흡수가 떨어지는데 자극 대신 베개를 고치는 말. 깊은 숨을 유도한 뒤 단계로
    - 새 값: **"깊게 숨쉬면 잘했다고 말해 줍시다."**
  - 오답2 [안전] "상체를 조금 세우고 베개를 받칩시다." — 자극 대신 상체·베개를 만지는 말. 자극은 두고 함께 하는 기도 도움으로
    - 새 값: **"자극을 주는 동안 턱도 살짝 받쳐 줍시다."**
  - decoy [안전] `and lower` — "and lower" — 깊은 호흡을 낮추는 말로 조립됨
    - 새 값: `and borrow`
- **6.2** `I'll have naloxone ready if it worsens.` — 악화되면 대비해 날록손을 준비해 둘게요.
  - 교체 단계에서 피할 것(새 en `I'll have naloxone ready in case it worsens.` / 악화될 수 있으니 날록손을 준비해 둘게요.): 날록손을 쓸지·얼마나 쓸지를 간호사가 정하는 말, 준비를 「나빠지면 그때」로 되돌리는 말, 다른 약을 준비하는 말은 쓰지 않는다. 빈칸 `worsens`의 improves·settles·resolves는 방향 뒤집기, decoy `if he talks`는 조건으로 되돌리는 말이므로 바꾼다. why에는 PRN 오더와 「마취과에는 지금 알린다」를 함께 적는다.
- **6.3** `Let's give him a moment and reassess his breathing.` — 잠시 지켜본 뒤 호흡을 다시 사정합시다.  (모양 AA→SN)
  - 문장 [A §5-1] 새 값: {"en": "Let's open his airway and reassess his breathing.", "ko": "기도를 열어 주고 호흡을 다시 사정합시다.", "chunks": ["Let's open", "his airway", "and reassess", "his breathing", "."], "words": ["w-airway", "w-breathe"]}
  - why [A §5-1] `지켜보는 동안에도 호흡은 계속 보고, 나빠지면 기다리지 않고 알려요.`
    - 새 값: `느린 숨은 기다려 보지 않고 기도부터 열어 준 뒤 바로 다시 봐요.`
  - 오답1 [안전] "잠시 뒤를 위해 청진기를 챙깁시다." — 「청진기를 챙깁시다」 — 호흡 사정을 준비로 바꿈. 새 ko의 기도 열기를 두고 함께 하는 일로
    - 새 값: **"기도를 열어 주면서 이름도 크게 부릅시다."**
  - 오답2 [새 문장] "잠시 그의 머리 자세를 바로잡읍시다." — 「잠시 그의 머리 자세를」 — 번역 투이고 새 ko에는 「잠시」가 없음. 다시 사정한 뒤 단계로
    - 새 값: **"호흡을 다시 사정하고 수치를 말합시다."**
  - 빈칸 [안전] reassess / reorder / repeat / record (정답 reassess) — record — 호흡 사정을 기록으로 바꿈
    - 새 값: answer `reassess` · reassess / reorder / repeat / reserve
  - decoy [안전] `his feet` — "his feet" — 호흡 대신 발을 다시 사정하는 말로 조립됨
    - 새 값: `his slippers`
  - tag [새 문장] `재사정` — 기도 열기가 문장에 들어옴
    - 새 값: `기도·재사정`
- **6.4** `Call me right away if his rate drops below eight.` — 수치가 여덟 아래로 떨어지면 바로 불러 주세요.  (모양 AA→SS)
  - 문장 [A §5-1] 새 값: {"en": "Call anesthesia now — his rate is down to eight.", "ko": "지금 마취과를 불러 주세요 — 호흡수가 분당 8회까지 떨어졌어요.", "chunks": ["Call anesthesia", "now", "— his rate", "is down to eight", "."], "words": ["w-call", "w-anesthesia", "w-rate"]}
  - why [A §5-1] `기준 수치를 먼저 정해 두는 말이지만, 이미 낮으면 바로 불러요.`
    - 새 값: `이미 낮은 호흡수는 더 떨어지기를 기다리지 않고 지금 불러요. 부르는 까닭을 한마디로 붙여요.`
  - 오답1 [안전] "수치가 여덟 아래인지 함께 봐 주세요." — 「여덟 아래인지 함께 봐 주세요」 — 부르기를 확인으로 바꿈. 부르기는 두고 참인 다른 이유로
    - 새 값: **"지금 마취과를 불러 주세요 — 산소포화도도 같이 내려가요."**
  - 오답2 [새 문장] "수치를 불러 드리니 곁에 계셔 주세요." — 「수치를 불러 드리니 곁에 계셔 주세요」 — 새 ko(지금 마취과를 불러 주세요)에 대면 부르기가 빠짐. 부르기는 두고 참인 다른 이유로
    - 새 값: **"지금 마취과를 불러 주세요 — 호흡이 얕고 자주 끊겨요."**
  - 빈칸 [안전] rate / glucose / volume / dose (정답 rate) — glucose·dose — 부르는 까닭을 호흡수에서 혈당·용량으로 바꿈
    - 새 값: answer `rate` · rate / age / bed / shoe
  - decoy [새 문장] `drops the cuff` — "drops the cuff" — 새 문장에는 drops가 없어 꼴이 맞지 않음
    - 새 값: `— his blanket`
- **order** [기타] (A §4-4 값 그대로) 새 tagline은 "how's he looking now?"인데 "I see it too"는 답이 아님(A O5)
  - 1줄 "I see it too — I'm calling anesthesia right now." → 새 값 {"en": "His breathing is slow and shallow — I'm calling anesthesia right now.", "ko": "숨이 느리고 얕아요, 지금 마취과를 부를게요"}

### 7. 잔류 근이완 감시 — 새 tagline: "I'm about to chart on her — did you get to check her strength?"
- **7.0** `Her grip strength is weak and head lift is poor.` — 쥐는 힘이 약하고 머리 들기도 좋지 않아요.  (모양 FF→SS)
  - 오답1 [정답 둘] "근이완이 남으면 손힘도 약해지곤 하죠." — 「근이완이 남으면 손힘도 약해지곤 하죠」 — "grip strength is weak"를 다른 말로 푼 참인 사실(②)이고 오답 둘 다 사실문. 앞 절을 두고 뒤 절만 똑같이 걱정되는 소견으로
    - 새 값: **"쥐는 힘이 약하고 눈도 겹쳐 보인대요."**
  - 오답2 [기타] "머리 들기는 근력 회복을 보는 검사예요." — 오답 둘 다 사실문. 머리 들기는 두고 다른 한 소견만 똑같이 걱정되는 것으로
    - 새 값: **"머리 들기가 좋지 않고 침도 잘 못 삼켜요."**
  - decoy [안전] `and leg lift` — "and leg lift" — "…and leg lift is poor"는 검사 항목을 머리 들기에서 다리 들기로 바꾼 자연스러운 보고
    - 새 값: `and bed number`
- **7.1** `This may be residual neuromuscular blockade.` — 잔류 신경근 차단일 수 있어요.  (모양 FF→FS)
  - why [A §5-4] `"may be"는 진단을 단정하지 않고 가능성을 마취과에 넘기는 말이에요.`
    - 새 값: `"may be"는 진단을 단정하지 않고 가능성을 전하는 말이에요. 확인과 처치는 마취과가 정해요.`
  - 오답2 [기타] "차단이 남으면 숨도 약해져요." — 오답 둘 다 사실문. 정답과 같은 「~수 있어요」의 덜 안심되는 말로
    - 새 값: **"숨 쉬는 근육도 약할 수 있어요."**
  - 빈칸 [안전] temporary / complete / residual / local (정답 residual) — temporary — "temporary blockade"는 곧 풀린다고 안심시키는 말이고 잔류 차단에도 들어맞음
    - 새 값: answer `residual` · portable / complete / residual / local
  - decoy [안전] `a muscle cramp` — "a muscle cramp" — 새 청크에서 "This may be a muscle cramp"가 되어 근력 저하를 쥐로 돌림
    - 새 값: `a billing code`
- **7.2** `Let's notify anesthesia and monitor her closely.` — 마취팀에 알리고 면밀히 관찰합시다.  (모양 AA→SS)
  - 문장 [A §5-1·§5-2 ko만] 새 값: {"ko": "마취과에 알리고 면밀히 관찰합시다."}
  - 오답1 [기타] "마취팀이 올 때까지 호흡을 살핍시다." — 「마취팀」 — 새 ko가 「마취과」라 낱말만 보고 걸러짐(용어만 맞춤)
    - 새 값: **"마취과가 올 때까지 호흡을 살핍시다."**
  - 오답2 [기타] "마취팀에 알릴 때 호흡음도 전합시다." — 오답 둘 다 「~ㄹ 때」가 붙고 정답에는 없음. 표지 없는 같은 틀로
    - 새 값: **"마취과에 알리고 환자도 안심시킵시다."**
  - 빈칸 [안전] weigh / bathe / monitor / feed (정답 monitor) — feed — 근력이 약해 삼키기 어려운 환자에게 먹이는 말(흡인 위험)
    - 새 값: answer `monitor` · weigh / bathe / monitor / label
  - why [기타] `알리는 일과 지켜보는 일을 함께 말해 환자가 비지 않게 해요.` — 「환자가 비지 않게」는 뜻이 어긋남 → 「환자 곁이 비지 않게」
    - 새 값: `알리는 일과 지켜보는 일을 함께 말해, 부르는 사이에도 환자 곁이 비지 않게 해요.`
- **7.3** `Can you squeeze my hand and lift your head for me?` — 제 손을 쥐고 머리를 들어 보시겠어요?  (모양 AA→SS)
  - 문장 [A §5-1] 새 값: {"en": "I asked her to squeeze my hand and lift her head.", "ko": "제 손을 쥐고 머리를 들어 보시라고 했어요.", "chunks": ["I asked her", "to squeeze my hand", "and lift", "her head", "."]}
  - why [A §5-1] `두 동작을 한 번에 부탁하면 손과 목의 근력을 함께 볼 수 있어요.`
    - 새 값: `무엇을 해 보게 했는지 말하면, 기록하는 동료가 근력을 어떻게 확인했는지 바로 알아요.`
  - 오답1 [새 문장] "제 손을 쥐고 머리 드는 게 힘드세요?" — 「머리 드는 게 힘드세요?」 — 환자에게 묻는 말. 새 문장은 동료에게 무엇을 해 보게 했는지 알리는 말이라 같은 틀로
    - 새 값: **"제 손을 쥐고 머리를 드는 동안 시간도 쟀어요."**
  - 오답2 [새 문장] "머리를 들 때 어지러우면 말씀해 주시겠어요?" — 같은 이유. 손 쥐기는 두고 덧붙인 일만 바꿈
    - 새 값: **"손을 쥐어 보시라고 하고 통증도 물었어요."**
  - 빈칸 [안전] head / knee / foot / elbow (정답 head) — knee·foot·elbow — 근력 검사 부위를 머리에서 다른 곳으로 바꾼 자연스러운 말
    - 새 값: answer `head` · head / clipboard / badge / tray
  - decoy [안전] `and lift your leg` — "and lift your leg" — 머리 들기를 다리 들기로 바꾼 말로 조립됨
    - 새 값: `with the stapler`
- **7.4** `I'll keep monitoring her strength until it returns.` — 힘이 돌아올 때까지 계속 관찰할게요.  (모양 AA→SS)
  - 오답1 [안전] "힘이 돌아오는지 가끔 쥐게 할게요." — 「가끔 쥐게 할게요」 — 계속 보는 일을 가끔으로 줄임. 같은 틀로 안전한 다른 일로
    - 새 값: **"힘이 돌아올 때까지 침대에 계시게 할게요."**
  - 오답2 [안전] "힘이 돌아오는 정도를 적어 둘게요." — 「정도를 적어 둘게요」 — 관찰을 기록으로 바꿈. 앞 절을 두고 함께 하는 일로
    - 새 값: **"힘이 돌아올 때까지 보온을 해 둘게요."**
  - 빈칸 [안전] weight / appetite / vision / strength (정답 strength) — weight·appetite·vision — 지켜볼 대상을 근력에서 다른 것으로 바꿈
    - 새 값: answer `strength` · stretcher / curtain / locker / strength
  - decoy [안전] `until it beeps` — "until it beeps" — 지켜보기를 끝낼 때를 기계 소리로 바꿈
    - 새 값: `with a clean tray`
- **order** [기타] (A §4-4 값 그대로) 새 tagline은 "did you get to check her strength?"인데 상대가 말한 적 없는 걱정에 "I'm worried too"라고 답함(A O6)
  - 1줄 "I'm worried too, so I'm notifying anesthesia about that weakness." → 새 값 {"en": "Yes, and it's weak — I'm notifying anesthesia right now.", "ko": "네, 힘이 약해요, 지금 마취과에 알릴게요"}
  - why → 물은 것에 답하며 바로 알리고, 호흡을 본 뒤 힘이 돌아오는지 이어서 지켜봐요.

### 8. shivering 대응 (환자)
- **8.0** `I'm bringing you warm blankets right now.` — 지금 바로 따뜻한 담요를 갖다 드릴게요.  (모양 FA→NA)
  - 오답1 [기타] "따뜻한 담요는 떨림을 덜어 주는 법이에요." — 「덜어 주는 법이에요」 — 정답(「드릴게요」)과 어미가 다르고 말투가 어색함. 뒤 단계를 같은 약속 꼴로
    - 새 값: **"담요가 식으면 따뜻한 것으로 바꿔 드릴게요."**
  - 빈칸 [정답 둘] towels / blankets / gowns / socks (정답 blankets) — towels·gowns·socks — "warm socks/gowns/towels"도 떠는 환자에게 실제로 가져다주는 것
    - 새 값: answer `blankets` · clipboards / blankets / monitors / labels
- **8.1** `The shivering is common as you wake up.` — 깨어나면서 떨리는 건 흔한 일이에요.  (모양 FF→FS)
  - 오답2 [기타] "깨어날 때에는 체온도 같이 재요." — 오답 둘 다 사실문. 같은 틀로 해 없는 느낌만 바꿈 — "shivering"을 들어야 갈림
    - 새 값: **"깨어나면서 목이 칼칼한 건 흔한 일이에요."**
  - 빈칸 [안전] common / rare / serious / painful (정답 common) — serious·painful·rare — "The shivering is serious as you wake up"은 놀란 환자를 겁주는 틀린 설명
    - 새 값: answer `common` · common / portable / sterile / labeled
- **8.2** `I can give you medication to help it settle.` — 가라앉게 도와줄 약을 드릴 수 있어요.
  - 교체 단계에서 피할 것(새 en `I can ask the doctor about medication to help it settle.` / 가라앉게 도와줄 약이 있는지 의사 선생님께 여쭤볼게요.): 지금 오답 둘(「약이 있는지 물어볼게요」·「마취과에 물을게요」)은 새 정답과 같은 말이 된다(정답 둘). 약을 주겠다고 약속하는 말, 확인 없이 괜찮다고 하는 말은 쓰지 않는다. 빈칸 `settle`의 spread·start·double과 decoy `to help it spread`는 떨림을 키우는 방향 뒤집기이므로 바꾼다. why는 가온과 체온 확인이 먼저임을 적는다.
- **8.3** `I know it's uncomfortable, but the shivering will pass.` — 불편하신 거 알아요, 하지만 떨림은 지나갈 거예요.
  - 문장 [A §5-1] 새 값: {"en": "I know it's uncomfortable, but we're working on the shivering.", "ko": "불편하신 거 알아요, 떨림이 덜하도록 돕고 있어요.", "chunks": ["I know", "it's uncomfortable", ", but we're working", "on the shivering", "."]}
  - why [A §5-1] `불편을 먼저 인정하고 나서 전망을 말해야 빈말로 들리지 않아요.`
    - 새 값: `불편을 먼저 인정하고, 지나갈 거라는 예측 대신 지금 하고 있는 일을 말해요.`
  - 빈칸 [정답 둘] embarrassing / uncomfortable / convenient / entertaining (정답 uncomfortable) — embarrassing — "I know it's embarrassing"도 떠는 환자에게 하는 공감으로 맞음
    - 새 값: answer `uncomfortable` · disposable / uncomfortable / convenient / entertaining
- **8.4** `Let's warm you up and check your temperature.` — 몸을 데우고 체온을 확인합시다.  (모양 AA→PN)
  - 오답1 [기타] "몸을 데울 담요를 꺼내 옵시다." — 「데울 담요를 꺼내」 — 「동사+ㄹ+명사」 준비 꼴이고 체온 확인이 빠짐. 체온 확인의 바로 앞 단계로
    - 새 값: **"체온을 재게 고개를 돌립시다."**
  - 오답2 [기타] "몸을 데우기 전에 시트를 걷읍시다." — 「몸을 데우기 전에 시트를 걷읍시다」 — 추워 떠는 환자를 먼저 벗기는 말로 읽힘. 뒤 단계로
    - 새 값: **"체온이 오르면 담요를 한 겹 걷읍시다."**

### 9. 기도 폐쇄 조기 인지 — 새 tagline: "He's finally sleeping soundly — should I just let him rest?"
- **9.0** `I hear snoring — his airway is partially obstructed.` — 코골이가 들려요 — 기도가 부분적으로 막혔어요.  (모양 FA→SA)
  - 오답1 [안전] "코골이가 커져요 — 기도 쪽을 보고 있어요." — 「기도 쪽을 보고 있어요」 — 막혔다는 판단을 지켜보기로 바꿔 덜 급하게 들림. 똑같이 급한 소견으로
    - 새 값: **"코골이가 들려요 — 숨이 중간에 끊겨요."**
  - 빈칸 [정답 둘] snoring / coughing / sneezing / humming (정답 snoring) — coughing — 부분 폐쇄에서는 기침 소리도 들려 넣어도 맞음
    - 새 값: answer `snoring` · snoring / typing / sneezing / humming
  - decoy [안전] `— his stomach` — "— his stomach" — 막힌 곳을 기도에서 위로 바꾼 보고로 조립됨
    - 새 값: `— the hallway`
- **9.1** `Let's do a jaw thrust and reposition his head.` — 턱을 밀어 올리고 머리 자세를 바꿔 봅시다.  (모양 AF→SN)
  - 오답1 [안전] "머리맡에 서서 손 위치를 잡읍시다." — 「손 위치를 잡읍시다」 — 턱 밀어 올리기를 준비로 미룸. 처치를 하면서 함께 보는 일로
    - 새 값: **"턱을 밀어 올린 채 입 안도 살펴봅시다."**
  - 오답2 [기타] "턱이 처지면 혀가 기도를 막는 걸 잊지 맙시다." — 감싼 사실 청유(「~걸 잊지 맙시다」). 처치를 한 뒤 단계로
    - 새 값: **"턱을 밀어 올리고 공기가 통하는지 들읍시다."**
  - decoy [안전] `a leg raise` — "a leg raise" — 턱 밀어 올리기를 다리 올리기로 바꾼 지시로 조립됨
    - 새 값: `his locker`
- **9.2** `Get an oral airway ready if needed.` — 필요하면 구강 기도기를 준비해 주세요.
  - 교체 단계에서 피할 것(새 en `Get an oral airway ready in case he needs it.` / 필요할 수 있으니 구강 기도기를 준비해 주세요.): 필요해진 다음에 준비하라는 말(「필요하면」·크기부터 재기·서랍 열기), 지금 바로 넣으라는 말, 다른 기구로 바꾸는 말은 쓰지 않는다. decoy `a nasal cannula`는 다른 기구를 준비하는 말로 조립되므로 바꾼다. why에는 구역반사가 있으면 넣지 않는다는 조건을 적는다.
- **9.3** `I can hear him snoring from the doorway.` — 문가에서도 코고는 소리가 들려요.  (모양 AA→SA)
  - 오답1 [기타] "문가의 코골이가 지금은 거칠어요." — 「문가의 코골이가 거칠어요」는 어색해 듣지 않고 걸러짐. 같은 자리에서 본 똑같이 급한 소견으로
    - 새 값: **"문가에서도 숨 쉬는 게 힘들어 보여요."**
- **9.4** `Let's call for help if the obstruction doesn't clear.` — 폐쇄가 풀리지 않으면 도움을 요청합시다.  (모양 FA→NS)
  - 문장 [A §5-1] 새 값: {"en": "Let's call for help while we clear the obstruction.", "ko": "폐쇄를 풀면서 도움을 요청합시다.", "chunks": ["Let's call", "for help", "while we clear", "the obstruction", "."]}
  - why [A §5-1] `폐쇄가 남으면 바로 도움을 부른다는 기준을 팀이 함께 알아 둬요.`
    - 새 값: `"while"로 부르는 일과 기도를 여는 일을 함께 해요. 풀리는지 보고 나서 부르면 늦어요.`
  - 오답1 [기타] "이어진 폐쇄는 산소를 낮춘다는 데 유의합시다." — 감싼 사실 청유(「~데 유의합시다」). 도움을 부른 뒤 단계로
    - 새 값: **"도움이 오면 본 것을 차례로 전합시다."**
  - 오답2 [안전] "도움을 요청할 버튼 위치를 봅시다." — 「버튼 위치를 봅시다」 — 도움 요청을 준비로 바꿈. 부르기는 두고 함께 하는 일로
    - 새 값: **"도움을 요청하며 곁을 지킵시다."**
  - 빈칸 [안전] linens / privacy / directions / help (정답 help) — linens·directions — 도움 대신 물품·안내를 부르는 말
    - 새 값: answer `help` · rain / mail / paint / help
  - decoy [안전] `for a chair` — "for a chair" — 도움 대신 물품을 부르는 말로 조립됨
    - 새 값: `the whiteboard`
- **order** [안전] (A의 사실·역할 + B의 묶음) 새 tagline은 "should I just let him rest?"인데 "On it"은 쉬게 두라는 허락으로 들림(A O7). A의 첫말(「코를 골아요」)을 쓰되, 턱을 든 사람이 부르기와 기도기까지 하는 것은 할 수 없어 상대에게 맡김. A의 3줄은 4줄과 바꿔 읽어도 자연스러워 앞 줄을 가리키는 말로 묶음
  - 1줄 "On it — I'm calling for help and doing a jaw thrust." → 새 값 {"en": "No — he's snoring, so call for help while I do a jaw thrust.", "ko": "아니요, 코를 골아요, 제가 턱을 밀어 올릴 테니 도움을 불러 주세요"}
  - 3줄 "With that airflow in mind, I'll keep an oral airway handy." → 새 값 {"en": "While I keep listening, get an oral airway ready in case.", "ko": "제가 계속 듣는 동안 만약을 위해 기도기를 준비해 주세요", "note": "준비"}
  - 4줄 "When help arrives, I'll report what I've heard and done." → 새 값 {"en": "When help arrives, tell them that's ready and I'll report what I heard.", "ko": "도움이 오면 그게 준비됐다고 하세요, 들은 건 제가 알릴게요"}
  - why → 잠이 아니라 코골이라고 바로잡으며 도움을 부르게 하고, 턱을 든 채 공기 흐름을 듣고, 기도기를 준비시킨 뒤 도착한 사람에게 전해요.

### 10. 저산소 조기 감시 — 새 tagline: "I've got a minute — do you need a hand with her?"
- **10.0** `Her oxygen saturation is drifting down to 90.` — 산소포화도가 90까지 서서히 내려가고 있어요.  (모양 FF→SF)
  - 오답1 [정답 둘] "산소포화도 90은 정상보다 낮은 편이에요." — 「90은 정상보다 낮은 편」 — "down to 90"을 다른 말로 푼 참인 사실(②)이고 오답 둘 다 사실문. 같은 수치의 똑같이 걱정되는 상태로
    - 새 값: **"산소포화도가 90에서 좀처럼 오르지 않아요."**
  - 빈칸 [안전] pressure / saturation / temperature / count (정답 saturation) — pressure·temperature·count — "Her oxygen pressure/temperature/count is drifting down to 90"은 보고 대상을 바꾼 자연스러운 말
    - 새 값: answer `saturation` · appointment / saturation / registration / signature
- **10.1** `Let's increase her oxygen and stimulate her.` — 산소를 늘리고 자극을 줍시다.  (모양 AA→NS)
  - 오답1 [기타] "산소 부족은 안색에 드러남을 압시다." — 감싼 사실 청유(「~드러남을 압시다」). 산소를 늘린 바로 뒤 단계로
    - 새 값: **"산소를 늘린 뒤 곁을 지킵시다."**
  - 오답2 [안전] "늘릴 산소 유량계를 찾읍시다." — 「늘릴 산소 유량계를 찾읍시다」 — 산소 늘리기를 물건 찾기로 바꿈(「동사+ㄹ+명사」 준비 꼴). 자극은 두고 함께 하는 처치로
    - 새 값: **"자극을 주면서 상체도 세웁시다."**
  - decoy [안전] `and dim the screen` — "and dim the screen" — "increase her oxygen and dim the screen"은 감시 화면을 어둡게 하는 말로 조립됨
    - 새 값: `her locker key`
  - icon [기타] `bulb` — bulb — 설명에 쓰는 그림이라 산소를 늘리고 깨우는 행동과 맞지 않음(14.2 자극 지속과 같은 종으로)
    - 새 값: `bell`
- **10.2** `Encourage deep breaths and watch the trend.` — 깊게 숨쉬도록 격려하고 추세를 지켜보세요.  (모양 AF→AS)
  - why [A §5-4] `"the trend"는 한 번의 값보다 방향을 보라는 말이에요.`
    - 새 값: `"the trend"는 한 번의 값보다 방향을 보라는 말이에요. 계속 내려가면 지켜보기만 하지 않고 바로 알려요.`
  - 오답2 [기타] "깊은 호흡은 폐를 펴는 데 도움이 돼요." — 명령 정답에 평서 사실문(「폐를 펴는 데 도움이 돼요」)이라 어미만으로 걸러짐. 앞 절을 두고 뒤 절만 같은 부탁 꼴로
    - 새 값: **"깊게 숨쉬도록 상체를 조금 세워 주세요."**
  - 빈칸 [안전] clock / pain / drain / trend (정답 trend) — clock·pain·drain — "watch the clock/pain/drain"은 지켜볼 대상을 산소포화도에서 다른 것으로 바꿈
    - 새 값: answer `trend` · sink / tray / apron / trend
  - decoy [안전] `the clock` — "the clock" — "Encourage deep breaths and watch the clock"으로 조립됨(감시 대상 바꾸기)
    - 새 값: `the paper towels`
- **10.4** `Let's recheck the reading and stay close.` — 수치를 다시 확인하고 가까이 있읍시다.  (모양 AA→SN)
  - 문장 [A §5-1] 새 값: {"en": "Let's recheck the reading and let anesthesia know now.", "ko": "수치를 다시 확인하고 지금 마취과에 알립시다.", "chunks": ["Let's recheck", "the reading", "and let anesthesia know", "now", "."], "words": ["w-recheck", "w-anesthesia"]}
  - why [A §5-1] `수치를 의심해 다시 재면서도 환자 곁을 떠나지 않아요.`
    - 새 값: `다시 재는 동안에도 알리는 일은 미루지 않아요.`
  - 오답1 [안전] "수치를 다시 확인할 센서를 손에 듭시다." — 「다시 확인할 센서를 손에 듭시다」 — 다시 재기를 준비로 바꿈(「동사+ㄹ+명사」). 새 정답은 마취과에 알리는 말이라 알리기는 두고 붙는 말만 바꿈
    - 새 값: **"마취과에 알리고 산소 유량도 전합시다."**
  - 오답2 [안전] "안색도 같이 살피고 옆에 섭시다." — 「안색도 같이 살피고 옆에 섭시다」 — 새 정답(마취과에 알리기)에 대면 알리기를 곁에 있기로 바꾼 말. 알린 뒤 단계로
    - 새 값: **"마취과가 오면 그사이 수치를 전합시다."**
  - 빈칸 [안전] reading / wristband / armrest / label (정답 reading) — wristband·label — 다시 확인할 대상을 수치에서 손목띠·라벨로 바꾼 자연스러운 지시
    - 새 값: answer `reading` · reading / armrest / pillow / hallway
  - decoy [안전] `and stay seated` — "and stay seated" — "recheck the reading and stay seated"는 알리는 대신 앉아 있자는 말로 조립됨
    - 새 값: `the parking meter`
  - icon [새 문장] `magnify` — 알리는 말이 됨
    - 새 값: `pager`
  - tag [새 문장] `재측정·곁 지키기` — 곁 지키기가 문장에서 빠짐
    - 새 값: `재측정·알림`
- **order** [기타] (A의 사실·역할 + B의 묶음) 새 tagline은 "do you need a hand with her?"인데 "Agreed"는 답이 아님(A O8). A처럼 무슨 일인지 말하고, 도와주겠다는 상대에게 호출을 맡김
  - 1줄 "Agreed — I'm raising her oxygen and calling anesthesia." → 새 값 {"en": "Yes — her sat's dropping, so call anesthesia while I raise her oxygen.", "ko": "네, 산소포화도가 떨어져요, 제가 산소를 올리는 동안 마취과를 불러 주세요", "note": "호출"}

### 11. 서맥·저혈압 관찰 — 새 tagline: "You keep looking at his monitor — is something going on?"
- **11.0** `His heart rate is down to 48 and pressure is low.` — 심박수가 48까지 떨어졌고 혈압도 낮아요.  (모양 FF→FS)
  - 오답2 [기타] "심박수가 낮으면 장기로 가는 피가 줄어요." — 오답 둘 다 사실문. 앞 절을 두고 뒤 절만 똑같이 급한 소견으로
    - 새 값: **"심박수가 48까지 떨어졌고 얼굴도 창백해요."**
  - 빈칸 [안전] heart / liver / urine / pain (정답 heart) — urine — "His urine rate is down to 48 and pressure is low"는 보고 대상을 소변량으로 바꾼 그럴듯한 보고
    - 새 값: answer `heart` · heart / liver / bone / pain
- **11.1** `Let's recheck and look for a cause.` — 다시 확인하고 원인을 찾아봅시다.  (모양 AF→AN)
  - 오답2 [기타] "서맥을 만드는 약도 있음에 유의합시다." — 감싼 사실 청유(「~도 있음에 유의합시다」). 다시 확인한 뒤 단계로
    - 새 값: **"다시 확인한 값을 소리 내어 말합시다."**
  - 빈칸 [안전] chart / chair / blanket / cause (정답 cause) — chart·chair·blanket — "recheck and look for a chart/chair/blanket"은 원인 찾기를 물건 찾기로 바꾼 자연스러운 지시
    - 새 값: answer `cause` · visit / shift / birthday / cause
  - decoy [안전] `and relabel` — "and relabel" — "Let's recheck and look and relabel"로 조립됨(원인 찾기 대신 이름표 붙이기)
    - 새 값: `and the doorbell`
- **11.2** `I'll notify anesthesia if it doesn't improve.` — 나아지지 않으면 마취팀에 알릴게요.
  - 교체 단계에서 피할 것(새 en `I'll notify anesthesia now in case it doesn't improve.` / 나아지지 않을 수 있으니 지금 마취과에 알릴게요.): 알리기를 「나아지지 않으면 그때」·「한 번 더 재 보고」로 되돌리는 말, 약이나 수액을 간호사가 정하는 말은 쓰지 않는다. 지금 오답 둘은 모두 사실문이라 하나는 같은 약속 꼴로 쓴다. decoy `if it beeps`는 조건으로 되돌리는 말이므로 바꾼다. 용어는 「마취과」.
- **11.3** `His pressure has been trending low for the last hour.` — 지난 한 시간 동안 혈압이 계속 낮았어요.  (모양 AA→SS)
  - 문장 [A §5-1] 새 값: {"en": "His pressure has been trending low since I last checked.", "ko": "지난번 확인한 뒤로 혈압이 계속 낮아지고 있어요.", "chunks": ["His pressure", "has been", "trending low", "since I last checked", "."], "words": ["w-pressure", "w-low", "w-check"]}
  - why [A §5-1] `"for the last hour"로 일시적인 값이 아니라 흐름이라고 알려요.`
    - 새 값: `"since I last checked"로 언제부터 낮아졌는지 알려요. 한 번의 값이 아니라 흐름이에요.`
  - 오답1 [새 문장] "지난 한 시간의 혈압 흐름을 말할게요." — 「지난 한 시간의 …」 — 새 ko의 앞 절(「지난번 확인한 뒤로」)과 달라 앞머리만 보고 걸러짐. 앞 절을 두고 똑같이 걱정되는 소견으로
    - 새 값: **"지난번 확인한 뒤로 심박수도 같이 느려졌어요."**
  - 오답2 [새 문장] "지난 한 시간 동안 혈압이 들쭉날쭉했어요." — 같은 이유. 앞 절과 혈압을 두고 상태만 바꿈
    - 새 값: **"지난번 확인한 뒤로 혈압이 들쭉날쭉했어요."**
  - 빈칸 [안전] appetite / weight / sodium / pressure (정답 pressure) — sodium — "His sodium has been trending low"는 보고 대상을 바꾼 그럴듯한 검사 보고
    - 새 값: answer `pressure` · appetite / weight / hearing / pressure
  - decoy [안전] `for the last shift` — "for the last shift" — 새 문장에서도 "trending low for the last shift"로 조립되어 시점을 바꾼 보고가 됨
    - 새 값: `on the clipboard`
- **11.4** `Let's find the cause before it gets worse.` — 더 나빠지기 전에 원인을 찾읍시다.  (모양 FA→SS)
  - 오답1 [기타] "원인이 하나가 아닐 수 있음에 유의합시다." — 감싼 사실 청유(「~수 있음에 유의합시다」). 앞 절을 두고 함께 하는 일로 — "find the cause"를 들어야 갈림
    - 새 값: **"더 나빠지기 전에 정맥로를 살핍시다."**
  - 오답2 [기타] "원인을 찾으려면 수치를 모읍시다." — 「수치」가 오답에만 11칸이라 낱말만 보고 걸러짐. 같은 틀로 — "before it gets worse"를 들어야 갈림
    - 새 값: **"원인을 찾게 배액관도 살펴봅시다."**
  - 빈칸 [안전] cause / room / cart / form (정답 cause) — room·cart·form — "Let's find the cart/form before it gets worse"는 원인 찾기를 물건 찾기로 바꾼 자연스러운 지시
    - 새 값: answer `cause` · cause / bedtime / visit / shift
  - decoy [안전] `the label` — "the label" — "Let's find the label before it gets worse"로 조립됨(원인 찾기를 늦춤)
    - 새 값: `in purple ink`
- **order** [기타] (A §4-4 값 그대로) "both of those"가 가리키는 것이 새 tagline에 없음(A O9)
  - 1줄 "I'm rechecking both of those and calling anesthesia now." → 새 값 {"en": "His heart rate and pressure are low — I'm calling anesthesia now.", "ko": "심박수와 혈압이 낮아요, 지금 마취과를 부를게요"}
  - why → 바로 알리고 원인을 살핀 뒤, 다시 잰 활력과 함께 도착한 마취과에 넘겨요.

### 12. Aldrete 점수 평가 — 새 tagline: "She says she feels great — can I send her up to the floor now?"
- **12.2** `Let's document her activity, breathing, and circulation.` — 활동, 호흡, 순환을 기록합시다.
  - why [A §5-4] `평가한 세 영역을 순서대로 말해 빠지는 게 없게 해요.`
    - 새 값: `다섯 항목 가운데 셋이에요. 의식과 산소포화도까지 매겨야 점수가 완성돼요.`
  - 빈칸 [안전] hydration / breathing / nutrition / elimination (정답 breathing) — hydration·nutrition·elimination — 평가 항목을 다른 간호 사정 항목으로 바꾼 자연스러운 지시
    - 새 값: answer `breathing` · billing / breathing / parking / spelling
- **12.3** `Her Aldrete score meets discharge criteria today.` — 오늘 Aldrete 점수가 퇴실 기준을 충족해요.  (모양 AF→AN)
  - 문장 [A §5-1] 새 값: {"en": "Her Aldrete score meets discharge criteria now.", "ko": "이제 Aldrete 점수가 퇴실 기준을 충족해요.", "chunks": ["Her Aldrete score", "meets", "discharge criteria", "now", "."]}
  - why [A §5-1] `점수가 기준에 닿았다는 사실만 말해요. 퇴실 결정은 따로예요.`
    - 새 값: `점수가 지금 기준에 닿았다는 사실만 말해요. 퇴실 결정은 따로예요.`
  - 오답2 [새 문장] "오늘 Aldrete 점수는 방금 새로 매겼어요." — 「오늘 …」 — 새 ko의 첫말이 「이제」라 앞머리만 보고 걸러짐. 점수가 나온 뒤 단계로
    - 새 값: **"이제 Aldrete 점수를 마취과에 전할게요."**
  - 빈칸 [안전] visiting / diet / transfusion / discharge (정답 discharge) — transfusion — "meets transfusion criteria now"는 수혈 기준을 충족했다는 다른 임상 판단
    - 새 값: answer `discharge` · visiting / diet / parking / discharge
  - decoy [새 문장] `meets visiting` — "meets visiting" — 조각이 「meets」로 다시 잘려 꼴이 맞지 않음
    - 새 값: `visiting hours`
- **12.4** `Let's check her activity level together.` — 함께 활동 수준을 확인합시다.
  - 빈칸 [안전] sodium / activity / noise / literacy (정답 activity) — sodium — "check her sodium level together"는 확인 대상을 바꾼 자연스러운 지시
    - 새 값: answer `activity` · noise / activity / literacy / paperwork
  - decoy [안전] `her bed level` — "her bed level" — "Let's check her bed level together"로 조립됨(활동 수준 대신 침대 높이)
    - 새 값: `her shoe size`
- **order** [안전] (A §4-4 값 그대로) 새 tagline은 "can I send her up to the floor now?"인데 "Sure"는 지금 보내도 된다는 허락으로 들림(A O10, HIGH)
  - 1줄 "Sure, let's score her Aldrete together at the bedside." → 새 값 {"en": "Not yet — let's score her Aldrete together first.", "ko": "아직요, 먼저 함께 Aldrete 점수를 매겨요"}

### 13. 각성 흥분 관찰 (환자)
- **13.0** `You're safe — your surgery is over.` — 안전해요 — 수술은 끝났어요.  (모양 FF→FS)
  - 오답2 [기타] "여기는 회복실이에요." — 오답 둘 다 사실문. 앞 절을 두고 뒤 절만 바꿈 — "surgery is over"를 들어야 갈림
    - 새 값: **"안전해요 — 여기는 회복실이에요."**
  - 빈칸 [안전] visit / shift / course / surgery (정답 surgery) — visit·shift — "your visit is over"는 나가겠다는 환자에게 가도 된다는 말로 들림
    - 새 값: answer `surgery` · pillow / bedrail / stretcher / surgery
- **13.2** `Try to relax and take a slow breath with me.` — 긴장을 풀고 저와 함께 천천히 숨을 쉬어 봐요.
  - 빈칸 [안전] step / look / breath / sip (정답 breath) — step·sip — "take a slow step with me"는 흥분한 환자를 일으켜 걷게 하고(낙상), sip은 덜 깬 환자에게 마시게 하는 말(흡인)
    - 새 값: answer `breath` · label / tray / breath / bandage
- **13.3** `I know you're scared, but you're safe now.` — 무서우신 거 알아요, 하지만 이제 안전해요.  (모양 FF→SS)
  - 문장 [A §5-1] 새 값: {"en": "I know you're scared — let me check your oxygen.", "ko": "무서우신 거 알아요 — 산소 수치부터 볼게요.", "chunks": ["I know", "you're scared", "— let me check", "your oxygen", "."], "words": ["w-scared", "w-check", "w-oxygen"]}
  - why [A §5-1] `두려움을 먼저 알아준 뒤 안전을 말하면 반박으로 들리지 않아요.`
    - 새 값: `흥분은 산소가 모자라서 올 수도 있어요. 두려움을 알아준 뒤 산소부터 확인해요.`
  - 오답1 [기타] "무서우신 거 알아요, 처음 보는 곳이죠." — 오답 둘 다 사실문이고 새 ko(산소를 확인하겠다는 말)와도 맞지 않음. 앞 절과 산소는 두고 할 일만 바꿈
    - 새 값: **"무서우신 거 알아요 — 산소를 조금 더 드릴게요."**
  - 오답2 [기타] "무서우실 만해요, 방금 깨어나셨잖아요." — 같은 이유. 뒤 절(산소 확인)은 두고 앞 절의 느낌만 바꿈 — "scared"를 들어야 갈림
    - 새 값: **"아프신 거 알아요 — 산소 수치부터 볼게요."**
  - 빈칸 [정답 둘] hungry / scared / tired / busy (정답 scared) — tired·hungry — "I know you're tired — let me check your oxygen"도 이 환자에게 맞는 공감
    - 새 값: answer `scared` · billable / scared / washable / stackable
  - decoy [새 문장] `but the room` — "but the room" — but이 없는 새 문장에서는 어느 자리에도 맞지 않는 조각
    - 새 값: `the ceiling lights`
  - icon [새 문장] `faceWorried` — faceWorried — 산소를 확인하는 말이 됨
    - 새 값: `monitor`
  - tag [새 문장] `두려움 인정` — 「두려움 인정」 — 새 문장의 핵심은 산소 확인(A §8-2)
    - 새 값: `산소 확인`
- **13.4** `Let's take this one slow breath at a time.` — 천천히 한 호흡씩 해 봅시다.  (모양 AA→SS)
  - 문장 [A §5-1] 새 값: {"en": "Breathe slowly, and tell me if anything hurts.", "ko": "천천히 숨 쉬면서, 아픈 데가 있으면 말해 주세요.", "chunks": ["Breathe slowly", ", and tell me", "if anything hurts", "."], "words": ["w-breathe", "w-slow", "w-hurt"]}
  - why [A §5-1] `"one… at a time"은 한 번에 하나만 하면 된다고 부담을 줄여요.`
    - 새 값: `통증도 흥분의 원인일 수 있어요. 함께 숨을 고르면서 짧게 물어요.`
  - 오답1 [새 문장] "천천히 어깨를 내려 봅시다." — 「어깨를 내려 봅시다」 — 새 ko의 말해 달라는 부탁이 빠짐. 알리기는 두고 증상만 바꿈
    - 새 값: **"천천히 숨 쉬면서, 어지러우면 말해 주세요."**
  - 오답2 [새 문장] "천천히 손을 한 번 쥐어 봅시다." — 「손을 한 번 쥐어 봅시다」 — 알리기는 두고 알리는 방법만 바꿈
    - 새 값: **"아픈 데가 있으면, 제 손을 꽉 쥐어 주세요."**
  - 빈칸 [정답 둘] bite / sip / breath / step (정답 breath) — 원래 step은 "one slow step at a time"이 관용 표현이라 맞게 들렸고 sip·bite는 덜 깬 환자에게 먹이는 말. breath가 새 문장에 없어 정답도 바꿈(정답 칸 자리는 같음)
    - 새 값: answer `hurts` · prints / folds / hurts / melts
  - decoy [새 문장] `one more line` — "one more line" — 줄을 하나 더 뽑자는 말로 들리고 새 문장의 꼴과 맞지 않음
    - 새 값: `the parking ticket`
  - icon [새 문장] `redo` — redo — 통증을 묻는 말이 됨
    - 새 값: `magnify`
  - tag [새 문장] `한 호흡씩` — 「한 호흡씩」 — 새 문장은 통증을 묻는 말(A §8-2)
    - 새 값: `통증 묻기`
- **order** [안전] (A §4-4 값 그대로) 흥분한 환자에게 산소와 통증을 살피는 말이 없음(A O11, F12·F18)
  - 2줄 "I'm staying right with you while you wake up from that." → 새 값 {"en": "While you wake up from that, this finger clip checks your oxygen.", "ko": "깨어나시는 동안 손가락 집게로 산소를 볼게요", "note": "산소", "icon": "monitor"}
  - 3줄 "With me beside you, try one slow breath." → 새 값 {"en": "With that clip on, try one slow breath with me.", "ko": "집게를 끼운 채 저와 천천히 숨 쉬어요"}
  - 4줄 "As you breathe like that, I'll explain what each line does." → 새 값 {"en": "As you breathe like that, point to anywhere that hurts.", "ko": "그렇게 숨 쉬면서 아픈 곳을 짚어 주세요", "note": "통증", "icon": "magnify"}
  - why → 어디인지 먼저 알리고 산소부터 확인해요. 그다음 숨을 함께 고르며 아픈 곳을 물어요.

### 14. 각성 지연 회복 — 새 tagline: "I'm back from my break — is she awake yet?"
- **14.0** `Her emergence is slower than we'd expect.` — 각성이 예상보다 느려요.  (모양 AF→AS)
  - 오답2 [기타] "각성에 약이 남아 있나 봐요." — 「각성에 약이 남아」는 말이 서지 않아 듣지 않고 걸러짐. 비교 대상만 바꾼 같은 틀로 — "than we'd expect"를 들어야 갈림
    - 새 값: **"각성이 아까보다 더뎌요."**
- **14.1** `Let's check for residual anesthetic or other causes.` — 잔류 마취제나 다른 원인이 있는지 확인합시다.  (모양 FA→NS)
  - why [A §5-4] `"residual anesthetic or other causes"는 가능성을 열어 두는 표현이에요.`
    - 새 값: `"or other causes"로 가능성을 열어 둬요. 남은 마취제는 투약 기록을 보고 마취과에 물어요.`
  - 오답1 [기타] "남은 마취제는 각성을 늦춘다는 데 유의합시다." — 감싼 사실 청유(「~는 데 유의합시다」). 확인한 뒤 단계로
    - 새 값: **"확인한 내용을 마취과에 차례로 전합시다."**
  - 오답2 [안전] "잔류 마취제 관련 투약 내역을 폅시다." — 「투약 내역을 폅시다」 — 원인 확인을 준비로 미룸. 확인은 두고 함께 보는 것으로
    - 새 값: **"잔류 마취제를 확인하며 호흡도 같이 봅시다."**
  - 빈칸 [안전] caffeine / antibiotic / contrast / anesthetic (정답 anesthetic) — antibiotic·contrast — 잔류를 볼 약을 다른 약으로 바꿈
    - 새 값: answer `anesthetic` · paperwork / laundry / handwriting / anesthetic
  - decoy [안전] `for missing labels` — "for missing labels" — "Let's check for missing labels or other causes"로 조립됨(확인 대상 바꾸기)
    - 새 값: `her magazine`
- **14.2** `I'll keep stimulating her and watching closely.` — 계속 자극을 주고 면밀히 지켜볼게요.  (모양 FF→SF)
  - 오답1 [기타] "자극에 늦게 반응하는 건 살필 신호예요." — 오답 둘 다 사실문. 앞 절을 두고 뒤 절만 같은 약속 꼴로
    - 새 값: **"계속 자극을 주고 이름도 불러 볼게요."**
  - 빈칸 [안전] charting / bathing / watching / feeding (정답 watching) — charting — 지켜보기를 기록으로 바꿈. feeding은 깨지 않은 환자에게 먹이는 말(흡인)
    - 새 값: answer `watching` · billing / parking / watching / printing
  - decoy [안전] `and relabeling` — "and relabeling" — "I'll keep stimulating her and relabeling"로 조립됨(지켜보기를 이름표 붙이기로 바꿈)
    - 새 값: `and the crossword`
- **14.3** `Let's rule out low sugar or leftover anesthetic.` — 저혈당이나 남은 마취제를 배제해 봅시다.  (모양 FA→NS)
  - 오답1 [기타] "저혈당도 각성을 늦춘다는 점을 기억합시다." — 감싼 사실 청유(「~점을 기억합시다」). 저혈당을 배제한 뒤 단계로
    - 새 값: **"저혈당을 배제한 뒤 체온도 재어 봅시다."**
  - 오답2 [안전] "저혈당 확인용 혈당기를 가져옵시다." — 「혈당기를 가져옵시다」 — 배제하기를 준비로 바꿈. 남은 마취제는 두고 할 일만 바꿈
    - 새 값: **"남은 마취제 얘기는 마취과와 나눕시다."**
  - 빈칸 [정답 둘] salt / sugar / iron / water (정답 sugar) — salt — "low salt"(저나트륨)도 각성을 늦추는 원인이라 맞음. 어떤 원인도 아닌 말로
    - 새 값: answer `sugar` · ceiling / sugar / shelf / chair
- **14.4** `I'll update the team if she doesn't wake soon.` — 곧 깨어나지 않으면 팀에 알릴게요.  (모양 AF→SS)
  - 문장 [A §5-1] 새 값: {"en": "I'll update anesthesia now — she's not waking up.", "ko": "지금 마취과에 알릴게요 — 깨어나지 않고 있어요.", "chunks": ["I'll update", "anesthesia", "now", "— she's not waking up", "."], "words": ["w-update", "w-anesthesia", "w-wake"]}
  - why [A §5-1] `"if she doesn't wake soon"은 조건이지만, 늦어지면 바로 알려야 해요.`
    - 새 값: `더 지켜보다 알리지 않고 지금 알려요. 본 것을 뒤에 한마디로 붙여요.`
  - 오답1 [안전] "깨어나지 않으면 크게 부를게요." — 「크게 부를게요」 — 알리기를 환자를 부르는 일로 바꿈. 알리기는 두고 참인 다른 이유로
    - 새 값: **"지금 마취과에 알릴게요 — 호흡이 느려지고 있어요."**
  - 오답2 [새 문장] "각성 지연은 팀이 함께 살필 일이에요." — 「각성 지연은 팀이 함께 살필 일」 — 새 ko는 지금 알린다는 말. 알리기는 두고 참인 다른 이유로
    - 새 값: **"지금 마취과에 알릴게요 — 자극에 늦게 반응해요."**
  - 빈칸 [안전] family / kitchen / team / valet (정답 team) — family — 알릴 대상을 가족으로 바꿈. team이 새 문장에 없어 정답도 바꿈(정답 칸 자리는 같음)
    - 새 값: answer `waking` · signing / dressing / waking / lining
  - decoy [새 문장] `if it prints` — "if it prints" — 조건이 없는 새 문장에서 알리기를 조건으로 되돌리는 조각
    - 새 값: `— the printer`
  - icon [새 문장] `speech` — speech — 호출하는 말이 됨
    - 새 값: `pager`
  - tag [새 문장] `팀 보고` — 「팀 보고」 — 새 문장은 마취과에 알리는 말(A §8-2)
    - 새 값: `마취과 보고`
- **order** [기타] (A §4-4 값 그대로) 새 tagline은 "is she awake yet?"인데 "I'll keep watching"은 답이 아님(A O12)
  - 1줄 "I'll keep watching, and I'm letting anesthesia know right now." → 새 값 {"en": "Not yet — I'm letting anesthesia know right now.", "ko": "아직요, 지금 마취과에 알릴게요"}
  - why → 바로 알리고 깨워 보면서, 호흡을 먼저 본 뒤 혈당을 확인해 전해요.

### 15. 무호흡 발생 — 새 tagline: "I heard her alarm — what do you need?"
- **15.0** `No respiratory effort — I'm starting bag-mask ventilation.` — 호흡 노력이 없어요 — 백마스크 환기를 시작할게요.  (모양 FA→FS)
  - 오답2 [안전] "호흡 노력이 없어요 — 마스크를 대기 좋게 턱을 들게요." — 「마스크를 대기 좋게 턱을 들게요」 — 숨이 멎었는데 환기를 준비로 바꿈. 환기는 두고 함께 보는 일로
    - 새 값: **"호흡 노력이 없어요 — 환기하며 가슴 오르는지 볼게요."**
  - decoy [안전] `— I'm sorting` — "— I'm sorting" — 환기 시작을 정리하는 일로 바꾼 말로 조립됨
    - 새 값: `— the parking lot`
- **15.1** `Call anesthesia and get the airway cart.` — 마취팀을 부르고 기도 카트를 가져오세요.  (모양 AA→NS)
  - 문장 [A §5-1·§5-2 ko만] 새 값: {"ko": "마취과를 부르고 기도 카트를 가져오세요."}
  - 오답1 [안전] "기도 카트를 가져올 길을 비우세요." — 「기도 카트를 가져올 길을 비우세요」 — 호출과 카트를 길 비우기로 바꿈(「동사+ㄹ+명사」 준비 꼴). 카트가 온 뒤 단계로
    - 새 값: **"가져온 기도 카트는 제 오른쪽에 대세요."**
  - 오답2 [기타] "마취팀을 부를 때 무호흡이라고 하세요." — 「마취팀」 — 새 ko가 「마취과」라 낱말만 보고 걸러짐(용어만 맞춤)
    - 새 값: **"마취과를 부를 때 무호흡이라고 하세요."**
  - 빈칸 [안전] medication / airway / isolation / splint (정답 airway) — medication·isolation — 무호흡에서 가져올 카트를 다른 실제 카트로 바꿈
    - 새 값: answer `airway` · laundry / airway / meal / trash
  - decoy [안전] `the linen cart` — "the linen cart" — "Call anesthesia and get the linen cart"로 조립됨(카트 바꾸기)
    - 새 값: `the rooftop`
- **15.2** `Let's check for a reversible cause.` — 되돌릴 수 있는 원인이 있는지 확인합시다.  (모양 AA→AN)
  - 오답2 [안전] "원인을 알아보게 투약 내역을 띄웁시다." — 「원인을 알아보게 투약 내역을 띄웁시다」 — 숨이 멎은 환자의 원인 확인을 화면 띄우기로 바꿈(14.1 「투약 내역을 폅시다」와 같은 실패). 원인을 찾은 뒤 단계로
    - 새 값: **"찾은 원인을 마취과와 맞춰 봅시다."**
  - 빈칸 [정답 둘] visible / distant / billable / reversible (정답 reversible) — visible — "Let's check for a visible cause"도 이 장면에서 맞는 말
    - 새 값: answer `reversible` · washable / distant / billable / reversible
- **15.3** `She's not breathing — start bagging her now.` — 숨을 안 쉬어요 — 지금 백을 짜기 시작하세요.  (모양 AF→SS)
  - 문장 [A §5-1] 새 값: {"en": "She's still not breathing — I'll keep bagging her.", "ko": "아직 숨을 안 쉬어요 — 제가 계속 백을 짤게요.", "chunks": ["She's still not breathing", "— I'll keep", "bagging her", "."], "words": ["w-breathe", "w-keep", "w-bag"]}
  - why [A §5-1] `"start bagging"처럼 짧은 동사로 말해야 급할 때 바로 움직여요.`
    - 새 값: `환자 상태와 내가 맡은 일을 말하면, 동료는 나머지 일을 맡으면 된다는 걸 알아요.`
  - 오답1 [안전] "숨을 안 쉬어요 — 백에 달 마스크를 잡으세요." — 「백에 달 마스크를 잡으세요」 — 백 짜기를 준비로 바꿈. 새 문장은 학습자가 백을 짜는 말이라 백 짜기는 두고 함께 하는 일로
    - 새 값: **"제가 백을 짜는 동안 턱도 계속 들고 있을게요."**
  - 오답2 [새 문장] "숨이 멎으면 산소가 빨리 떨어지게 돼요." — 「산소가 빨리 떨어지게 돼요」 — 새 ko(「제가 계속 백을 짤게요」)와 어미도 말하는 일도 다름. 뒤 절(백 짜기)을 두고 앞 절의 상태만 바꿈 — "breathing"을 들어야 갈림
    - 새 값: **"아직 깨어나지 않아요 — 제가 계속 백을 짤게요."**
  - 빈칸 [안전] breathing / eating / walking / sleeping (정답 breathing) — sleeping — "She's still not sleeping"은 숨이 멎은 환자를 깨어 있는 것처럼 말함
    - 새 값: answer `breathing` · breathing / eating / walking / singing
  - decoy [안전] `— label the bag` — "— label the bag" — 환기 대신 라벨을 붙이라는 지시로 조립됨
    - 새 값: `— the coffee`
  - tag [새 문장] `백 환기 지시` — 「백 환기 지시」 — 이제 학습자가 짜는 말(A §8-2)
    - 새 값: `백 환기 유지`
- **15.4** `Someone call anesthesia and bring the code cart.` — 누군가 마취팀을 부르고 코드 카트를 가져오세요.  (모양 AA→SN)
  - 문장 [A §5-1] 새 값: {"en": "Can you call anesthesia and bring the code cart?", "ko": "마취과를 부르고 응급 카트를 가져와 주시겠어요?", "chunks": ["Can you call", "anesthesia", "and bring", "the code cart", "?"]}
  - why [A §5-1] `"Someone"은 누군가 맡게 하는 말이라, 가능하면 이름을 불러 지정해요.`
    - 새 값: `앞에 있는 사람에게 바로 부탁하면 누가 할지 분명해요. 여럿이면 이름을 불러요.`
  - 오답1 [안전] "누군가 마취팀을 부를 전화를 바로 드세요." — 「전화를 바로 드세요」 — 부르기를 전화 들기로 바꿈(「동사+ㄹ+명사」). 부르기는 두고 할 말만 더하며 새 ko의 부탁 어미로
    - 새 값: **"마취과를 부르면서 숨이 멎었다고 해 주시겠어요?"**
  - 오답2 [안전] "누군가 응급 카트를 가져올 길을 터 주세요." — 「가져올 길을 터 주세요」 — 카트 가져오기를 준비로 바꿈. 카트가 온 뒤 단계를 새 ko의 부탁 어미로
    - 새 값: **"응급 카트를 침대 발치에 대 주시겠어요?"**
  - decoy [안전] `and bring a chair` — "and bring a chair" — "call anesthesia and bring a chair"로 조립됨(카트 대신 의자)
    - 새 값: `the wallpaper`
  - tag [기타] `코드 카트 요청` — code cart는 「응급 카트」로 부르기로 함(지시문 용어, A §8-2)
    - 새 값: `응급 카트 요청`
- **order** [안전] (A §4-4 값 그대로) 새 tagline에서는 학습자가 백을 짜고 상대가 부르고 가져오는데 네 줄이 모두 거꾸로임(A O13, HIGH). 환기하는 사람이 자리를 떠나 카트를 가지러 가는 순서가 됨
  - 1줄 "Calling anesthesia for you right now." → 새 값 {"en": "She's not breathing — I'm bagging her now.", "ko": "숨을 안 쉬어요, 지금 제가 백을 짤게요", "note": "환기", "icon": "siren"}
  - 2줄 "With that call made, I'm bringing the airway cart over." → 새 값 {"en": "While I bag her, call anesthesia and get the airway cart.", "ko": "제가 백을 짜는 동안 마취과를 부르고 기도 카트를 가져와 주세요", "note": "호출", "icon": "pager"}
  - 3줄 "From that cart, I'll set up suction and an oral airway." → 새 값 {"en": "From that cart, hand me suction and an oral airway.", "ko": "그 카트에서 흡인기와 구강 기도기를 건네주세요"}
  - 4줄 "With those ready, I'll watch her chest rise and saturation." → 새 값 {"en": "With those ready, watch her chest rise and saturation with me.", "ko": "갖춰지면 가슴 움직임과 산소포화도를 함께 봐 주세요"}
  - why → 혼자 숨을 넣으며 호출과 카트를 맡기고, 도구를 갖춘 뒤 환기가 되는지 함께 봐요.

### 16. 후두경련 재발 — 새 tagline: "I've got the bag and mask on her, but something's wrong — what is it?"
- **16.0** `She's in laryngospasm — apply positive pressure now.` — 후두경련이에요 — 지금 양압을 적용하세요.
  - 교체 단계에서 피할 것(새 en `I think she's in laryngospasm — apply positive pressure now.` / 후두경련 같아요 — 지금 양압을 걸어 주세요.): 양압을 마스크 맞추기·준비로 바꾸는 말(지금 오답1), 다른 진단을 단정하는 말, 양압을 멈추거나 세게 주라는 말은 쓰지 않는다. 상대가 이미 백과 마스크를 대고 있으므로 마스크를 가져오라는 말도 쓰지 않는다. 오답 하나 이상은 「후두경련 같아요 — …」 틀의 지시로 쓴다.
- **16.1** `Call anesthesia and prep for medication.` — 마취팀을 부르고 투약을 준비하세요.  (모양 FA→SS)
  - 문장 [A §5-1·§5-2 ko만] 새 값: {"ko": "마취과를 부르고 투약을 준비하세요."}
  - why [A §5-4] `"prep for"는 결정된 약을 바로 줄 수 있게 갖춰 두라는 말이에요.`
    - 새 값: `약과 용량은 마취과가 정해요. "prep for"는 오면 바로 줄 수 있게 물품을 갖춰 두라는 말이에요.`
  - 오답1 [기타] "후두경련은 순식간에 올 수 있어요." — 명령 정답에 평서 사실문이라 어미만으로 걸러짐. 부르기는 두고 함께 하는 일로
    - 새 값: **"마취과를 부르면서 문도 여세요."**
  - 오답2 [안전] "마취팀 호출 버튼에 손을 올리세요." — 「호출 버튼에 손을 올리세요」 — 부르기를 준비로 바꿈. 부르기는 두고 뒤에 붙는 일만 바꿈
    - 새 값: **"마취과를 부르고 흡인기도 켜 주세요."**
  - 빈칸 [안전] medication / imaging / visiting / dialysis (정답 medication) — imaging·dialysis — 경련 중에 검사·투석을 준비하라는 그럴듯한 다른 지시
    - 새 값: answer `medication` · medication / visiting / laundry / bedtime
  - decoy [안전] `for transport` — "for transport" — "Call anesthesia and prep for transport"는 기도가 막힌 환자를 옮길 준비를 하라는 지시로 조립됨
    - 새 값: `for the printer`
- **16.2** `Perform a jaw thrust and get the airway open.` — 턱을 밀어 올리고 기도를 여세요.  (모양 AA→SA)
  - 오답1 [안전] "턱 밀기를 할 손을 귀밑에 두세요." — 「턱 밀기를 할 손을 귀밑에 두세요」 — 턱 밀기를 준비로 바꿈(「동사+ㄹ+명사」). 턱 밀기는 두고 함께 볼 것으로
    - 새 값: **"턱을 밀어 올린 채 가슴을 보세요."**
  - 빈칸 [안전] gown / airway / splint / wound (정답 airway) — wound — "get the wound open"은 상처를 벌리라는 지시로 읽힘
    - 새 값: answer `airway` · gown / airway / splint / drawer
  - decoy [안전] `a neck pillow` — "a neck pillow" — "Perform a jaw thrust and get a neck pillow"로 조립됨(기도 열기를 베개 가져오기로)
    - 새 값: `a coat hanger`
- **16.3** `I can't move air — let's apply positive pressure.` — 공기가 안 통해요 — 양압을 적용합시다.  (모양 FA→SS)
  - 문장 [A §5-1] 새 값: {"en": "She's not moving any air — let's apply positive pressure.", "ko": "공기가 전혀 안 통해요 — 양압을 걸어 봅시다.", "chunks": ["She's not moving", "any air", "— let's apply", "positive pressure", "."]}
  - why [A §5-1] `"can't move air"는 환기가 안 된다는 것을 짧게 알리는 말이에요.`
    - 새 값: `공기가 안 통한다는 것을 먼저 말하고, 마스크를 든 동료와 함께 할 일을 말해요.`
  - 오답1 [안전] "양압을 줄 마스크를 손에 꽉 쥡시다." — 「양압을 줄 마스크를 손에 꽉 쥡시다」 — 양압을 준비로 바꿈(「동사+ㄹ+명사」). 새 ko의 앞 절을 두고 함께 하는 처치로(F14)
    - 새 값: **"공기가 전혀 안 통해요 — 산소를 최대로 올립시다."**
  - 오답2 [기타] "닫힌 성대는 공기를 막는다는 점을 기억합시다." — 감싼 사실 청유(「~점을 기억합시다」). 양압을 걸며 함께 듣는 일로
    - 새 값: **"양압을 걸면서 공기가 들어가는지 들읍시다."**
  - 빈칸 [안전] pressure / traction / heat / ice (정답 pressure) — traction — "apply positive traction"은 양압을 견인으로 바꾼 처치 지시로 읽힘
    - 새 값: answer `pressure` · pressure / posture / heat / ice
  - decoy [안전] `positive traction` — "positive traction" — 같은 이유
    - 새 값: `positive feedback`
- **16.4** `Let's call the team and get ready for medication.` — 팀을 부르고 투약을 준비합시다.  (모양 AF→SS)
  - 오답1 [안전] "팀을 부를 버튼을 손에 듭시다." — 「팀을 부를 버튼을 손에 듭시다」 — 부르기를 준비로 바꿈(「동사+ㄹ+명사」). 부르기는 두고 할 말만 더함
    - 새 값: **"팀을 부르면서 상황을 알립시다."**
  - 오답2 [기타] "양압만으론 모자라기도 함을 압시다." — 감싼 사실 청유(「~함을 압시다」). 부르기는 두고 뒤에 붙는 일만 바꿈
    - 새 값: **"팀을 부르고 백을 계속 짭시다."**
  - 빈칸 [안전] family / team / kitchen / valet (정답 team) — family — 부를 대상을 팀에서 가족으로 바꿈
    - 새 값: answer `team` · mattress / team / kitchen / valet
  - decoy [안전] `for bed transfer` — "for bed transfer" — 투약 준비를 이동 준비로 바꾼 지시로 조립됨
    - 새 값: `the doormat`
- **order** [기타] (A §4-4 값 그대로) 새 tagline은 "something's wrong — what is it?"인데 첫 줄이 무엇인지 답하지 않음(A O14). why의 「막히면」은 4줄에 없는 조건
  - 1줄 "Calling for help now, so keep that mask sealed." → 새 값 {"en": "I think it's laryngospasm — I'm calling for help, keep that mask sealed.", "ko": "후두경련 같아요, 도움을 부를 테니 마스크를 밀착해 주세요"}
  - why → 무엇 같은지 답하며 도움을 부르고, 턱을 밀어 올려 양압을 주면서 약 물품도 갖춰 둬요.

### 17. 재삽관 필요 판단 — 새 tagline: "I saw you wave me over — what's happening with her?"
- **17.0** `She can't protect her airway and is desaturating.` — 기도를 보호하지 못하고 산소포화도가 떨어지고 있어요.  (모양 FA→FS)
  - why [A §5-4] `보호 실패와 산소 저하를 함께 말해 재삽관 판단의 근거를 건네요.`
    - 새 값: `기도를 못 지키는 것과 산소 저하를 함께 말하면, 왜 마취과를 불러야 하는지 바로 전해져요.`
  - 오답2 [안전] "기도를 지키지 못해 산소를 주며 살피는 상황이에요." — 「산소를 주며 살피는 상황」 — 산소포화도가 떨어진다는 급한 보고를 지켜보는 중이라는 말로 낮춤. 앞 절을 두고 뒤 절을 똑같이 급한 소견으로
    - 새 값: **"기도를 보호하지 못하고 불러도 반응이 점점 줄어요."**
  - 빈칸 [정답 둘] clean / see / protect / rest (정답 protect) — clean — "She can't clean her airway"는 기도를 못 지킨다(can't clear)는 뜻으로 들려 맞음
    - 새 값: answer `protect` · see / rest / protect / fold
  - decoy [안전] `and is sitting` — "and is sitting" — 산소포화도 저하를 앉아 있다는 덜 급한 보고로 바꾼 문장으로 조립됨
    - 새 값: `and is printing`
- **17.1** `Let's prepare for reintubation.` — 재삽관을 준비합시다.  (모양 AA→SA)
  - 오답1 [정답 둘] "재삽관용 흡인기를 켭시다." — 「재삽관용 흡인기를 켭시다」 — "prepare for reintubation"의 한 부분이라 이것도 맞는 말(②). 결정은 마취과라는 역할에 맞는 말로
    - 새 값: **"재삽관 판단을 여쭙시다."**
  - 빈칸 [안전] reeducation / retraining / recovery / reintubation (정답 reintubation) — recovery — "prepare for recovery"는 나빠지는 환자를 회복 준비로 돌리는 방향 뒤집기
    - 새 값: answer `reintubation` · reeducation / retraining / registration / reintubation
  - decoy [안전] `for relocation` — "for relocation" — 기도가 위험한 환자를 옮길 준비를 하자는 지시로 조립됨
    - 새 값: `for recycling`
- **17.2** `Call anesthesia and get the intubation kit ready.` — 마취팀을 부르고 삽관 키트를 준비하세요.  (모양 AA→SS)
  - 문장 [A §5-1·§5-2 ko만] 새 값: {"ko": "마취과를 부르고 삽관 키트를 준비하세요."}
  - 오답1 [기타] "마취팀에 산소 수치도 바로 말하세요." — 「마취팀」 — 새 ko가 「마취과」라 낱말만 보고 걸러짐(용어만 맞춤)
    - 새 값: **"마취과에 기도 상태도 바로 말하세요."**
  - 오답2 [안전] "삽관 키트 놓는 머리맡을 비우세요." — 「머리맡을 비우세요」 — 호출과 키트를 자리 비우기로 바꿈. 부르기는 두고 뒤에 붙는 일만 바꿈
    - 새 값: **"마취과를 부르고 환기를 계속 도우세요."**
  - 빈칸 [안전] catheter / intubation / dressing / suture (정답 intubation) — catheter·suture·dressing — 삽관 키트를 실제로 있는 다른 키트로 바꿈
    - 새 값: answer `intubation` · repair / intubation / shaving / visitor
- **17.3** `Her oxygen levels keep dropping despite the mask.` — 마스크를 써도 산소 수치가 계속 떨어져요.  (모양 FF→SS)
  - 오답1 [정답 둘] "마스크 산소만으로는 부족할 때가 있어요." — 「마스크 산소만으로는 부족할 때가 있어요」 — "keep dropping despite the mask"를 다른 말로 푼 참인 사실(②)이고 오답 둘 다 사실문. 앞 절을 두고 뒤 절을 똑같이 급한 소견으로
    - 새 값: **"마스크를 써도 입술이 점점 파래져요."**
  - 오답2 [기타] "산소를 주는 동안에도 수치는 살펴야 해요." — 오답 둘 다 사실문. 앞 절을 두고 뒤 절을 똑같이 급한 소견으로
    - 새 값: **"마스크를 써도 숨 쉬는 게 점점 얕아져요."**
  - 빈칸 [안전] glucose / protein / bilirubin / oxygen (정답 oxygen) — glucose·protein·bilirubin — 떨어지는 수치를 산소에서 다른 검사로 바꾼 그럴듯한 보고
    - 새 값: answer `oxygen` · noise / water / literacy / oxygen
- **17.4** `Let's protect her airway before she gets worse.` — 더 나빠지기 전에 기도를 보호합시다.  (모양 FA→SS)
  - 오답1 [기타] "늦은 삽관은 더 힘들다는 걸 새깁시다." — 감싼 사실 청유(「~걸 새깁시다」). 앞 절을 두고 함께 하는 처치로
    - 새 값: **"더 나빠지기 전에 산소를 더 올립시다."**
  - 오답2 [안전] "기도 보호 장비를 한데 모읍시다." — 「장비를 한데 모읍시다」 — 기도 보호를 준비로 바꿈. 앞 절을 두고 함께 하는 처치로
    - 새 값: **"더 나빠지기 전에 입안을 흡인합시다."**
  - 빈칸 [안전] dignity / dentures / drain / airway (정답 airway) — dignity·dentures·drain — 지킬 대상을 기도에서 다른 것으로 바꾼 자연스러운 지시
    - 새 값: answer `airway` · locker / clipboard / armrest / airway
  - decoy [안전] `before she sits` — "before she sits" — 시점을 「앉기 전에」로 바꾼 지시로 조립됨
    - 새 값: `before the movie`
- **order** [안전] (A의 사실·역할 + B의 묶음) 상대가 동료 간호사가 되어 "Agreed"와 "while you intubate"가 맞지 않고, 마취과를 부르는 줄이 없음(A O15, HIGH). 1~3줄은 A의 값, 4줄은 3줄과 바꿔 읽어도 자연스러워 환기를 가리키는 말로 묶음
  - 1줄 "Agreed, I'm getting the intubation kit and suction now." → 새 값 {"en": "Her sats keep dropping, and she can't protect her airway.", "ko": "산소포화도가 계속 떨어지고 기도를 못 지켜요", "note": "상황", "icon": "siren"}
  - 2줄 "With those beside you, I'll keep bag-mask ventilating her." → 새 값 {"en": "Call anesthesia about that, then get the intubation kit.", "ko": "그 일로 마취과를 부르고, 삽관 키트를 가져와 주세요", "note": "호출", "icon": "pager"}
  - 3줄 "As I ventilate, I'm watching her saturation and chest rise." → 새 값 {"en": "While you get it, I'll keep ventilating her with the bag-mask.", "ko": "가져오시는 동안 제가 백마스크 환기를 이어 갈게요", "note": "환기", "icon": "stetho"}
  - 4줄 "I'll call out both of those while you intubate." → 새 값 {"en": "When anesthesia arrives, I'll report how she did on that bagging.", "ko": "마취과가 오면 그 환기에 어땠는지 알릴게요", "note": "보고", "icon": "speech"}
  - why → 무슨 일인지 먼저 알리고 호출과 장비를 맡긴 뒤, 그동안 환기하고 도착한 마취과에 전해요.

### 18. 마약 과다 호흡정지 — 새 tagline: "I gave him his pain medicine a few minutes ago, and now he won't wake up!"
- **18.0** `Respiratory arrest from opioids — bag him now.` — 마약성 진통제로 인한 호흡정지예요 — 지금 백을 짜세요.
  - 교체 단계에서 피할 것(새 en `He's stopped breathing after the opioids — bag him now.` / 마약성 진통제를 맞은 뒤 숨이 멈췄어요 — 지금 백을 짜 주세요.): 「마스크를 잡으세요」처럼 환기를 준비로 바꾸는 말, 날록손을 먼저 찾거나 주느라 환기를 미루는 말, 흔들어 깨워 보라는 말은 쓰지 않는다. 잠들었다고 낮춰 말하는 것도 쓰지 않는다. decoy `— turn him now`는 환기 대신 돌려 눕히는 지시로 조립되므로 바꾼다.
- **18.1** `Give naloxone and call the code team.` — 날록손을 주고 코드팀을 부르세요.
  - 교체 단계에서 피할 것(새 en `Call the code team and give naloxone per protocol.` / 코드팀을 부르고, 프로토콜에 따라 날록손을 주세요.): 날록손을 준 뒤에 부르라는 말, 용량·횟수를 말하는 말, 환기를 멈추고 약을 주라는 말은 쓰지 않는다. 지금 오답 둘은 평서 사실문이라 하나 이상은 「코드팀을 부르고 …」 틀의 지시로 쓴다. decoy `and page the desk`는 부를 곳을 바꾸므로 바꾼다.
- **18.2** `Keep ventilating until he responds.` — 반응할 때까지 계속 환기하세요.  (모양 FF→SS)
  - why [A §5-4] `"until he responds"로 멈추는 때를 분명히 해 환기가 중간에 끊기지 않게 해요.`
    - 새 값: `"until he responds"로 멈추는 때를 정해 둬요. 여기서는 스스로 충분히 숨 쉬는 것을 말해요.`
  - 오답1 [기타] "환기를 멈추면 산소가 떨어져요." — 명령 정답에 평서 사실문. 환기는 두고 함께 볼 것을 같은 지시 꼴로
    - 새 값: **"환기하는 동안 가슴을 계속 보세요."**
  - 오답2 [기타] "날록손 효과는 금세 사라져 버려요." — 명령 정답에 평서 사실문이고 오답 둘 다 사실문. 환기는 두고 하는 방법만 바꿈
    - 새 값: **"환기는 둘이서 번갈아 하세요."**
  - 빈칸 [안전] sneezes / yawns / hiccups / responds (정답 responds) — yawns·hiccups·sneezes — 환기를 멈출 때를 하품·딸꾹질로 바꾸는 지시
    - 새 값: answer `responds` · signs / votes / parks / responds
  - decoy [안전] `until it rings` — "until it rings" — 환기를 멈출 때를 기계 소리로 바꾼 지시로 조립됨
    - 새 값: `a postcard`
- **18.3** `This is a respiratory arrest — call the code now.` — 호흡정지예요 — 지금 코드를 부르세요.  (모양 FA→SN)
  - 오답1 [기타] "호흡이 멎은 뇌는 오래 못 버텨요." — 명령 정답에 평서 사실문. 부르기는 두고 할 말만 더함
    - 새 값: **"코드를 부르면서 환자 위치도 말하세요."**
  - 오답2 [안전] "호흡정지예요 — 코드 부를 전화를 드세요." — 「코드 부를 전화를 드세요」 — 부르기를 전화 들기로 바꿈(「동사+ㄹ+명사」). 부른 뒤 단계로
    - 새 값: **"호흡정지예요 — 코드 부른 시각을 말하세요."**
  - 빈칸 [안전] code / family / chaplain / porter (정답 code) — family·chaplain·porter — 부를 대상을 코드팀에서 다른 사람으로 바꿈
    - 새 값: answer `code` · code / kitchen / valet / cafeteria
  - decoy [안전] `— check the clock` — "— check the clock" — "This is a respiratory arrest — check the clock now"는 부르기 대신 시계를 보라는 지시로 조립됨
    - 새 값: `— the postcard`
- **18.4** `Let's give the naloxone and keep bagging him.` — 날록손을 주고 계속 백을 짭시다.  (모양 FF→SS)
  - 문장 [A §5-1] 새 값: {"en": "Keep bagging him while we give the ordered naloxone.", "ko": "처방된 날록손을 주는 동안 계속 백을 짜 주세요.", "chunks": ["Keep bagging him", "while", "we give", "the ordered naloxone", "."], "words": ["w-keep", "w-bag", "w-give", "w-naloxone"]}
  - why [A §5-1] `약을 주는 동안에도 환기를 멈추지 않는다는 말을 함께 해요.`
    - 새 값: `약을 주는 동안에도 환기를 멈추지 않아요. 날록손은 처방된 것을 줘요.`
  - 오답1 [기타] "날록손이 먼저 풀림을 압시다." — 감싼 사실 청유(「~풀림을 압시다」)이고 오답 둘 다 사실문. 새 ko의 부탁 꼴로, 백 짜기는 두고 함께 볼 것으로
    - 새 값: **"계속 백을 짜면서 가슴이 오르는지 봐 주세요."**
  - 오답2 [기타] "날록손은 진통 효과도 되돌림을 압시다." — 감싼 사실 청유(「~되돌림을 압시다」). 백 짜기는 두고 때만 「주는 동안」에서 「들어간 뒤에도」로 바꿈(환기를 더 잇는 쪽)
    - 새 값: **"날록손이 들어간 뒤에도 계속 백을 짜 주세요."**
  - 빈칸 [안전] counting / charting / bagging / weighing (정답 bagging) — charting·counting — 약을 주는 동안 환기를 기록·세기로 바꿈
    - 새 값: answer `bagging` · weighing / greeting / bagging / measuring
  - decoy [안전] `and keep sorting` — "and keep sorting" — 환기를 정리로 바꾼 지시로 조립됨
    - 새 값: `and the postcards`
- **order** [안전] (A §4-4 값 그대로) 한 사람이 백을 짜면서 코드도 부르는 순서라 할 수 없고, 새 18.0(상대가 백을 짠다)과 어긋남(A O16)
  - 1줄 "I'm bagging him now and calling the code." → 새 값 {"en": "He's not breathing — bag him while I call the code.", "ko": "숨을 안 쉬어요, 제가 코드를 부르는 동안 백을 짜 주세요"}
  - 2줄 "While I do that, please get the ordered naloxone." → 새 값 {"en": "With the code called, I'll get the ordered naloxone.", "ko": "코드를 불렀으니 처방된 날록손을 가져올게요", "note": "약"}
  - 3줄 "Once it's given, I'll keep ventilating until he breathes well." → 새 값 {"en": "Once that's given, keep ventilating until he breathes well.", "ko": "약이 들어가면 잘 숨쉴 때까지 환기를 이어 가 주세요"}
  - 4줄 "After he does, I'll watch for that sedation coming back." → 새 값 {"en": "After he does, we'll watch for that sedation coming back.", "ko": "숨을 쉬면 진정이 다시 오는지 지켜봐요"}

### 19. 각성 지연 원인 위기 — 새 tagline: "I just came on shift — how's he doing?"
- **19.0** `He's unresponsive well past expected emergence.` — 예상 각성 시점을 훨씬 지났는데 반응이 없어요.  (모양 FF→FS)
  - 오답2 [기타] "늦은 각성은 저혈당이나 저산소 탓일 때도 있죠." — 오답 둘 다 사실문. 앞 절을 두고 뒤 절을 똑같이 급한 소견으로
    - 새 값: **"예상 각성 시점을 훨씬 지났는데 호흡도 얕아요."**
  - 빈칸 [안전] cheerful / hungry / talkative / unresponsive (정답 unresponsive) — cheerful·talkative·hungry — 반응 없는 환자를 깨어 있다고 보고하는 방향 뒤집기
    - 새 값: answer `unresponsive` · washable / stackable / refundable / unresponsive
- **19.1** `Let's check glucose, oxygen, and residual drugs.` — 혈당, 산소, 잔류 약물을 확인합시다.  (모양 AF→AS)
  - why [A §5-4] `세 항목을 순서대로 말해 빠지는 원인이 없게 해요.`
    - 새 값: `흔한 원인 셋이에요. 산소부터 확인하고, 남은 약은 투약 기록을 보고 마취과에 물어요.`
  - 오답2 [기타] "각성 지연의 원인은 여럿이라는 걸 새깁시다." — 감싼 사실 청유(「~걸 새깁시다」). 확인은 두고 함께 하는 보고로
    - 새 값: **"혈당과 산소를 확인하며 수치를 전합시다."**
  - 빈칸 [정답 둘] sodium / calcium / iron / glucose (정답 glucose) — sodium·calcium — 각성이 늦을 때 실제로 함께 보는 검사라 넣어도 맞음
    - 새 값: answer `glucose` · posture / spelling / footwear / glucose
- **19.2** `Call anesthesia and escalate immediately.` — 마취팀을 부르고 즉시 상황을 격상하세요.  (모양 FA→SS)
  - 문장 [A §5-1·§5-2 ko만] 새 값: {"ko": "마취과를 부르고 바로 상급자에게도 알리세요."}
  - 오답1 [기타] "반응 없음은 기도를 위협하기도 해요." — 명령 정답에 평서 사실문. 부르기는 두고 함께 할 일을 같은 지시 꼴로
    - 새 값: **"마취과를 부르면서 기도를 지켜 주세요."**
  - 오답2 [기타] "마취팀에 무반응이라고 먼저 말하세요." — 「마취팀」 — 새 ko가 「마취과」라 낱말만 보고 걸러짐(용어만 맞춤)
    - 새 값: **"마취과에 무반응이라고 먼저 말하세요."**
  - 빈칸 [안전] document / rehearse / escalate / translate (정답 escalate) — document — "Call anesthesia and document immediately"는 상급자에게 알리기를 기록으로 바꿈
    - 새 값: answer `escalate` · rehearse / translate / escalate / vacuum
  - decoy [안전] `and stand aside` — "and stand aside" — 반응 없는 환자 곁에서 물러나라는 지시로 조립됨
    - 새 값: `and decorate`
  - tag [기타] `즉시 격상` — 「즉시 격상」 — 새 ko에서 「격상」을 쓰지 않기로 함(A §5-2·§8-2)
    - 새 값: `상급자 알림`
- **19.4** `Let's escalate now and call for backup.` — 지금 상황을 격상하고 지원을 요청합시다.  (모양 AA→SA)
  - 문장 [A §5-1·§5-2 ko만] 새 값: {"ko": "지금 상급자에게도 알리고 지원을 요청합시다."}
  - 오답1 [안전] "지원을 요청할 번호를 크게 읽읍시다." — 「요청할 번호를 크게 읽읍시다」 — 지원 요청을 준비로 바꿈(「동사+ㄹ+명사」). 요청은 두고 함께 할 일로. 새 ko에도 맞음
    - 새 값: **"지원을 요청하면서 기도를 계속 지킵시다."**
  - 빈칸 [안전] backup / linens / a porter / an interpreter (정답 backup) — linens·a porter·an interpreter — 지원 대신 물품·다른 직원을 부르는 자연스러운 말
    - 새 값: answer `backup` · backup / furniture / a signature / visitors
  - decoy [안전] `and call for linens` — "and call for linens" — "Let's escalate now and call for linens"로 조립됨(지원 대신 물품)
    - 새 값: `a grocery list`
- **order** [기타] (A의 사실·역할 + B의 묶음) 새 tagline은 "how's he doing?"인데 상태를 말하지 않음(A O17). 기도를 잡은 채 혈당까지 재는 것은 할 수 없어 3줄은 상대에게 맡김
  - 1줄 "I'm calling anesthesia now and staying on his airway." → 새 값 {"en": "He's still unresponsive — I'm calling anesthesia and holding his airway.", "ko": "아직 반응이 없어요, 마취과를 부르고 기도를 지킬게요"}
  - 3줄 "With that number noted, I'll get a glucose check next." → 새 값 {"en": "With that number noted, could you check his glucose next?", "ko": "그 수치를 봤으니 다음은 혈당을 재 주시겠어요?"}

### 20. 순환 허탈 발생 — 새 tagline: "His monitor won't stop alarming — should I silence it?"
- **20.0** `His pressure has crashed — he's collapsing.` — 혈압이 급격히 떨어졌어요 — 허탈에 빠지고 있어요.  (모양 FF→FS)
  - 문장 [A §5-1·§5-2 ko만] 새 값: {"ko": "혈압이 급격히 떨어졌어요 — 순환 허탈이 오고 있어요."}
  - 오답2 [기타] "낮은 혈압은 장기로 가는 피를 점점 줄여 가요." — 오답 둘 다 사실문. 앞 절을 두고 뒤 절을 똑같이 급한 소견으로
    - 새 값: **"혈압이 급격히 떨어졌어요 — 안색이 잿빛이에요."**
  - decoy [안전] `— he's sitting` — "— he's sitting" — 허탈을 앉아 있다는 덜 급한 보고로 바꾼 문장으로 조립됨
    - 새 값: `— he's printing`
- **20.1** `Start fluids, call the code, and get help now.` — 수액을 시작하고, 코드를 부르고, 지금 도움을 요청하세요.
  - 교체 단계에서 피할 것(새 en `Call the code, get help, and start fluids now.` / 코드를 부르고, 도움을 요청하고, 지금 수액을 시작하세요.): 수액을 먼저 하고 부르라는 말, 수액 양·속도를 간호사가 정하는 말, 승압제를 넣자는 말은 쓰지 않는다. 지금 오답 둘은 모두 평서 사실문이라 하나 이상은 「코드를 부르고, …」 틀의 지시로 쓴다. decoy `, move the chair`는 새 조각 자리에서 다시 읽는다.
- **20.2** `Let's find the cause while we resuscitate.` — 소생시키면서 원인을 찾읍시다.  (모양 AF→SS)
  - 오답1 [안전] "소생하며 쓸 기록지를 챙깁시다." — 「쓸 기록지를 챙깁시다」 — 원인 찾기를 기록 준비로 바꿈(「동사+ㄹ+명사」). 앞 절을 두고 함께 하는 일로
    - 새 값: **"소생시키면서 역할을 나눕시다."**
  - 오답2 [기타] "허탈은 출혈 탓도 있음을 압시다." — 감싼 사실 청유(「~있음을 압시다」). 앞 절을 두고 뒤 절만 바꿈
    - 새 값: **"소생시키면서 반응을 살핍시다."**
  - 빈칸 [안전] chart / register / resuscitate / admit (정답 resuscitate) — chart·register·admit — "while we chart/admit"은 소생을 기록·입원 처리로 바꿈
    - 새 값: answer `resuscitate` · retire / rehearse / resuscitate / repaint
  - decoy [안전] `while we relocate` — "while we relocate" — 소생 대신 환자를 옮기는 지시로 조립됨
    - 새 값: `while we vacation`
- **20.3** `His pressure is crashing — I need help in here now.` — 혈압이 급격히 떨어지고 있어요 — 지금 여기 도움이 필요해요.  (모양 FF→FS)
  - 오답2 [기타] "혈압 저하에는 출혈 같은 원인이 숨어 있기도 하죠." — 오답 둘 다 사실문. 앞 절을 두고 뒤 절을 똑같이 급한 소견으로
    - 새 값: **"혈압이 급격히 떨어지고 있어요 — 맥박이 점점 약해져요."**
  - 빈칸 [안전] privacy / help / directions / advice (정답 help) — advice·directions·privacy — "I need advice/directions in here now"는 도움 요청을 조언·안내로 낮춤
    - 새 값: answer `help` · rest / help / mail / paint
  - decoy [안전] `— I need linens` — "— I need linens" — 도움 대신 물품을 부르는 말로 조립됨
    - 새 값: `— the stamps`
- **20.4** `Let's start fluids and call for backup right away.` — 수액을 시작하고 바로 지원을 요청합시다.  (모양 AF→SS)
  - 문장 [A §5-1] 새 값: {"en": "Let's call for backup and start the ordered fluids.", "ko": "지원을 요청하고 처방된 수액을 시작합시다.", "chunks": ["Let's call", "for backup", "and start", "the ordered fluids", "."]}
  - why [A §5-1] `시작과 호출을 함께 말해 처치와 도움이 동시에 와요.`
    - 새 값: `부르기를 먼저 말해요. 수액은 처방된 것을 시작해요.`
  - 오답1 [안전] "수액을 시작할 정맥로를 확인합시다." — 「시작할 정맥로를 확인합시다」 — 수액을 확인으로 미루고(「동사+ㄹ+명사」) 부르기가 없음. 새 ko의 앞 절(지원 요청)을 두고 뒤 절만 바꿈
    - 새 값: **"지원을 요청하고 맥박을 계속 지켜봅시다."**
  - 오답2 [기타] "허탈은 금방 나빠진다는 점을 잊지 맙시다." — 감싼 사실 청유(「~점을 잊지 맙시다」). 지원 요청은 두고 함께 전할 말로
    - 새 값: **"지원을 요청하면서 지금 혈압도 말합시다."**
  - 빈칸 [안전] a chaplain / a porter / backup / an interpreter (정답 backup) — a chaplain·a porter·an interpreter — 지원 대신 병원에 실제로 있는 다른 사람을 부르는 말
    - 새 값: answer `backup` · visitors / a mirror / backup / signatures
  - decoy [새 문장] `and call for takeout` — "and call for takeout" — 부르는 조각이 앞으로 와 꼴이 맞지 않음
    - 새 값: `a birthday card`
  - tag [새 문장] `수액·지원` — 부르기가 수액보다 먼저로 바뀜
    - 새 값: `지원·수액`
- **order** [안전] (A의 사실·역할 + B의 묶음) 새 tagline은 "should I silence it?"인데 첫 줄이 답하지 않아 알람을 꺼도 되는 것처럼 남음(A O18). 3줄 "someone"은 앞에 있는 상대에게 바로 맡기는 말로
  - 1줄 "Calling the code now, so help is coming to us." → 새 값 {"en": "Don't silence it — his pressure crashed, so call the code.", "ko": "끄지 마세요, 혈압이 급락했으니 코드를 불러 주세요"}
  - 3줄 "While someone stays on that pulse, I'll run the ordered fluids." → 새 값 {"en": "Now stay on that pulse while I run the ordered fluids.", "ko": "이제 그 맥박을 계속 봐 주세요, 제가 처방 수액을 올릴게요"}
  - why → 알람을 끄지 않고 코드부터 부르게 한 뒤, 맥박을 보고 처방 수액을 주며 팀에 알려요.

### 단어 exKo — 검사(V17) 때문에 사본에 넣은 값 18개
ko만 바뀐 문장을 예문으로 쓰는 카드입니다. en까지 바뀐 문장의 예문 카드(A §3-2)는 검사에 걸리지 않아 사본에는 옛 값이 있고, 수정 단계가 A §3-2대로 바꿉니다.

- `w-reposition` 예문 `Let's reposition his head to keep it open.` · exKo 「기도를 열어 두게 머리 자세를 바꿔 봅시다.」 → 새 값 「기도가 계속 열려 있게 머리 자세를 바꿔 봅시다.」
- `w-keep` 예문 `Let's reposition his head to keep it open.` · exKo 「기도를 열어 두게 머리 자세를 바꿔 봅시다.」 → 새 값 「기도가 계속 열려 있게 머리 자세를 바꿔 봅시다.」
- `w-equal` 예문 `Breath sounds are equal on both sides.` · exKo 「양쪽 호흡음이 동일해요.」 → 새 값 「양쪽 호흡음이 같아요.」
- `w-flag` 예문 `I'll flag any change right away.` · exKo 「변화가 있으면 바로 표시할게요.」 → 새 값 「변화가 있으면 바로 알릴게요.」
- `w-change` 예문 `I'll flag any change right away.` · exKo 「변화가 있으면 바로 표시할게요.」 → 새 값 「변화가 있으면 바로 알릴게요.」
- `w-respiratory` 예문 `His respiratory rate is dropping — now eight.` · exKo 「호흡수가 떨어지고 있어요 — 지금 여덟이에요.」 → 새 값 「호흡수가 떨어지고 있어요 — 지금 분당 8회예요.」
- `w-drop` 예문 `His respiratory rate is dropping — now eight.` · exKo 「호흡수가 떨어지고 있어요 — 지금 여덟이에요.」 → 새 값 「호흡수가 떨어지고 있어요 — 지금 분당 8회예요.」
- `w-eight` 예문 `His respiratory rate is dropping — now eight.` · exKo 「호흡수가 떨어지고 있어요 — 지금 여덟이에요.」 → 새 값 「호흡수가 떨어지고 있어요 — 지금 분당 8회예요.」
- `w-notify` 예문 `Let's notify anesthesia and monitor her closely.` · exKo 「마취팀에 알리고 면밀히 관찰합시다.」 → 새 값 「마취과에 알리고 면밀히 관찰합시다.」
- `w-monitor` 예문 `Let's notify anesthesia and monitor her closely.` · exKo 「마취팀에 알리고 면밀히 관찰합시다.」 → 새 값 「마취과에 알리고 면밀히 관찰합시다.」
- `w-cart` 예문 `Call anesthesia and get the airway cart.` · exKo 「마취팀을 부르고 기도 카트를 가져오세요.」 → 새 값 「마취과를 부르고 기도 카트를 가져오세요.」
- `w-prep` 예문 `Call anesthesia and prep for medication.` · exKo 「마취팀을 부르고 투약을 준비하세요.」 → 새 값 「마취과를 부르고 투약을 준비하세요.」
- `w-intubation` 예문 `Call anesthesia and get the intubation kit ready.` · exKo 「마취팀을 부르고 삽관 키트를 준비하세요.」 → 새 값 「마취과를 부르고 삽관 키트를 준비하세요.」
- `w-kit` 예문 `Call anesthesia and get the intubation kit ready.` · exKo 「마취팀을 부르고 삽관 키트를 준비하세요.」 → 새 값 「마취과를 부르고 삽관 키트를 준비하세요.」
- `w-escalate` 예문 `Call anesthesia and escalate immediately.` · exKo 「마취팀을 부르고 즉시 상황을 격상하세요.」 → 새 값 「마취과를 부르고 바로 상급자에게도 알리세요.」
- `w-immediate` 예문 `Call anesthesia and escalate immediately.` · exKo 「마취팀을 부르고 즉시 상황을 격상하세요.」 → 새 값 「마취과를 부르고 바로 상급자에게도 알리세요.」
- `w-crash` 예문 `His pressure has crashed — he's collapsing.` · exKo 「혈압이 급격히 떨어졌어요 — 허탈에 빠지고 있어요.」 → 새 값 「혈압이 급격히 떨어졌어요 — 순환 허탈이 오고 있어요.」
- `w-collapse` 예문 `His pressure has crashed — he's collapsing.` · exKo 「혈압이 급격히 떨어졌어요 — 허탈에 빠지고 있어요.」 → 새 값 「혈압이 급격히 떨어졌어요 — 순환 허탈이 오고 있어요.」

## 새로 쓴 임상 사실·처치 말 (사실 확인용)
확인 수준은 셋입니다. **A 원문 표**는 검토 A §0에 출처와 확인 수준이 있는 것, **검색 요약**은 2026-12-22에 검색 결과의 요약만 보고 원문은 열지 못한 것, **미확인**은 출처를 찾지 않은 일반 간호 지식입니다.

| 자리 | 새 말 | 확인 수준과 출처 |
|---|---|---|
| 1.2 오답2 | 침이 고이지 않게 머리 자세를 바꿈 | 미확인 |
| 2.0 오답2 | 마취가 덜 깨서 산소를 드림 | 미확인 |
| 4.1 오답2 | 메스꺼우면 입에 침이 고일 수 있음 | 검색 요약: 메스꺼움에 침 분비가 따라올 수 있음(NCBI Bookshelf https://www.ncbi.nlm.nih.gov/books/NBK410/) |
| 5.2 오답2 | 마취가 풀리면서 입이 마르는 것은 정상 | 검색 요약: 회복실 갈증 연구가 마른 입을 함께 다룸(https://bmcanesthesiol.biomedcentral.com/articles/10.1186/s12871-024-02676-6). 「정상」은 문장 틀에서 온 말 |
| 5.3 오답2 | 수술 뒤 목이 마를 수 있음 | 검색 요약: 회복실 갈증은 흔함(https://pubmed.ncbi.nlm.nih.gov/32999369/) |
| 6.1 오답2, 6.3 오답1 | 자극을 주며 턱을 받침, 기도를 열며 이름을 크게 부름 | A 원문 표 F5(머리 자세, 턱 들기) |
| 7.0 오답1 | 근력이 약하고 겹쳐 보임 | 검색 요약: 잔류 근이완에서 복시가 나타남(Kopman 1997, https://pubmed.ncbi.nlm.nih.gov/9105219/) |
| 7.0 오답2 | 머리 들기가 약하고 침을 잘 못 삼킴 | 위와 같은 연구(삼키기 어려움) |
| 7.1 오답2 | 숨 쉬는 근육도 약할 수 있음 | 미확인. 검색 요약에는 저산소·기도 보호 반사 저하까지만 있었음 |
| 7.4 오답2 | 힘이 돌아올 때까지 보온 | 미확인. 저체온이 근이완을 늘린다는 근거가 필요함 |
| 8.1 오답2 | 깨어나면서 목이 칼칼한 것은 흔함 | 검색 요약: 기관 삽관 전신마취 뒤 인후통이 흔함(https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10289720/) |
| 8.4 오답2 | 체온이 오르면 담요를 한 겹 걷음 | 미확인 |
| 9.0 오답1 | 코골이와 함께 숨이 중간에 끊김 | 미확인 |
| 10.1 오답2, 10.2 오답2 | 산소포화도가 떨어질 때 상체를 세움 | 검색 요약: 복강경 상복부 수술 뒤 30도 상체 올림이 저산소를 줄인 무작위 시험(https://pubmed.ncbi.nlm.nih.gov/38941098/). 수술에 따른 자세 제한과 저혈압은 예외 |
| 11.4 오답2 | 혈압이 낮을 때 배액관을 살핌 | 미확인 |
| 14.3 오답1 | 각성이 늦을 때 체온도 잼 | A 원문 표 F13(저체온 교정) |
| 15.0 오답2, 16.3 오답2, 18.2 오답1, 18.4 오답1 | 환기하면서 가슴이 오르는지, 공기가 들어가는지 봄 | 미확인 |
| 15.3 오답1 | 백을 짜는 동안 턱을 계속 듦 | A 원문 표 F3·F5(기도를 열고 환기) |
| 16.1 오답2 | 후두경련에서 마취과를 부르고 흡인기를 켬 | 미확인. 자극을 없애라는 F14와 어긋나지 않게 「켜 주세요」까지만 씀 |
| 16.3 오답1 | 후두경련에서 산소를 최대로 올림 | A 원문 표 F14(100% 산소) |
| 17.3 오답1 | 산소가 떨어질 때 입술이 파래짐 | 미확인 |
| 17.4 오답2 | 기도가 위험할 때 입안을 흡인함 | A 원문 표 F5(필요하면 흡인) |
| 18.2 오답2 | 환기를 둘이 번갈아 함 | 미확인 |
| 18.4 오답2 | 날록손이 들어간 뒤에도 계속 백을 짬 | A 원문 표 F3(환기 먼저). 「효과가 날 때까지」라는 끝은 말하지 않음 |
| 19.0 오답2, 20.0 오답2, 20.3 오답2 | 얕은 호흡, 잿빛 안색, 약해지는 맥박 | 미확인(위급 소견) |

order의 새 사실은 A의 값에서 온 것이 대부분입니다. B가 더한 처치 말은 9(기도기 준비를 상대에게 맡김), 19(혈당을 상대에게 맡김), 20(맥박 보기를 상대에게 맡김)이고 새 사실문은 없습니다.
