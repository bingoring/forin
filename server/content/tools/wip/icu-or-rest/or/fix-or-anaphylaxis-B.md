# or-anaphylaxis — B 검토 (v46 절 1~6·8, distractorsKo ①~⑥·되풀이 상한)

대상 `or-anaphylaxis.yaml`(상황 21, 문장 105, order 21장)은 고치지 않았습니다(md5 `2927f28266b864358d35148e6904d0ed`, 검토 전후 같음). 고칠 값을 모두 넣은 사본은 `_reviewB_or-anaphylaxis_after.yaml`이고, `verify_one_theme.py`의 결과는 **위반 0 · 경고 0 · 통과**입니다. 검토 A의 문장 변경을 변경 목록에 더해 검사했습니다(아래 「검사하는 법」).

- **사본에 든 것:** ① 검토 A의 최종 문장 값(en이 바뀌는 비keyPhrase 13문장, ko만 바뀌는 17문장, 4.2·15.2·17.0의 why) ② 그 위에서 새로 쓰거나 고친 `distractorsKo`·`blank`·`decoy`·`tag`·`icon`·`why`와 order 21장 ③ 새 문장을 예문으로 쓰는 단어 카드의 `example`·`exKo`.
- **17.3은 검토 A의 값이 아니라 코디네이터가 정한 값입니다.** 「수축기 혈압 50 아래면 맥박이 있어도 시작」이 en에 들어갔습니다. 사실과 안전에서 문제를 찾지 못했습니다(검토 A §0 F14와 같음). `w-disappear`는 쓰는 문장이 없어져 사본에서 지웠습니다.
- **옛 값 그대로인 것:** en이 바뀌는 keyPhrase 19문장은 교체 단계 몫이라 옛 값을 뒀고, 목록에는 「피할 것」만 적었습니다. 단어의 나머지 값, 뉘앙스, 새 tagline·상대, 다시 자르는 chunks도 넣지 않았습니다.
- **대조:** 아래 목록과 사본을 `crosscheck.py`로 양방향 대조했습니다(새 값 368개, 사본 변경 526개, 불일치 0). 문장 en·ko·chunks·words가 A의 값과 같은지도 봤습니다.
- **건수를 견줄 때:** 198건 가운데 31건은 원본의 결함이 아니라 en·ko가 바뀌어서 생긴 것입니다(안전 2, 기타 29). 사유가 「새 en:」이나 「새 ko:」로 시작합니다. 원본의 결함은 167건(안전 109 · 정답 둘 16 · 기타 42)입니다.
- **검토 A 값의 출처:** `abase.py`가 `_reviewA_or-anaphylaxis_vals.py`를 돌릴 때마다 읽습니다. 이번에 쓴 것은 12-22 21:38 판(md5 `c9af293647dc069308d20af1464e2f40`)입니다. 그 파일이 또 바뀌면 사본도 다시 만들어 대조해야 합니다.
- **다시 읽기:** 사본을 표로 다시 뽑아 빈칸 네 줄, decoy를 청크 자리마다 넣은 문장, order 이웃 줄 교환을 끝까지 읽었습니다.

**검사하는 법.** `_reviewB_or-anaphylaxis_verify.sh`를 돌립니다. 사본과 `_reviewB_or-anaphylaxis_changes-merged.yaml`(원래 변경 목록 36건 + 이번 43건)을 임시 폴더에 나란히 두고 검사합니다. 사본만 `verify_one_theme.py`에 넣으면 작업 폴더의 옛 변경 목록을 읽어 V16이 납니다. 수정 단계에서는 이 43건을 `changes-or-anaphylaxis.yaml`에 더해야 합니다.

나머지 스크립트(이름은 모두 `_reviewB_or-anaphylaxis_*`): `base.py` 새 tagline·상대·keyPhrase와 원본 오답의 모양 표, `abase.py` 검토 A 값을 얹은 바탕, `prop1~4.py` 상황별 새 값과 사유, `prop5.py` 13문장의 새 값, `patch.py` 적용과 검사, `stats.py` 표지·문형·길이·자리 세기(`_stats_before.txt`·`_stats_after.txt`), `md.py` 이 문서 만들기, `crosscheck.py` 대조, `dump.py` 읽기용 표.

## 점수
| 항목 | 점수 | 근거 |
|---|---|---|
| 1 why | 4 | 저작 메모가 남은 곳은 없습니다. 이 문서가 고치는 것은 둘(8.0 정맥로를 지킨다는 말, 12.2 용량을 정하는 사람)이고 값은 검토 A와 같습니다. [안전]인 4.2·15.2·17.0·17.3은 A와 코디네이터의 값으로 이미 들어갔습니다 |
| 2 빈칸 | 2 | 33곳을 고칩니다. 넣어 읽으면 위험한 것 29, 정답이 둘인 것 1(14.1), 새 en 때문에 바꾸는 것 3입니다 |
| 3 decoy | 2 | 36곳을 고칩니다. 조립하면 확인 대상·시점·지시가 바뀌는 것 30, 정답 둘 1(15.4), 새 en 때문에 바꾸는 것 5입니다 |
| 4 distractorsKo | 2 | 210칸 중 93칸을 고칩니다. 안전 41, 정답 둘 14, 기타 38입니다. 오답 둘 다 사실문인 문장이 26, 위기 15~20의 앞 단계 오답이 24문장 35칸이었습니다 |
| 5 order | 1 | 21장 모두 새 tagline에 답하지 않거나 상대와 맞지 않아 다시 썼습니다. 안전 문제가 8장입니다 |
| 6 tag·icon | 4 | 고치는 것은 tag 9, icon 4입니다. 대부분 새 en에 맞춘 것이고, tag 둘(8.3 「라인 새로」, 12.3 「사정 제안」)은 뜻이 안전과 어긋났습니다 |
| 8 파일럿 갈래 | 2 | 「둘 다 사실문이면 오답」, 「준비하는 말이면 오답」이 원본의 가장 큰 모양 단서였습니다 |

## 심각한 문제 (안전 111건 — 반영 없이 내보내면 안 됨)
1. **위기(15~20)에서 처치·호출을 준비로 미루는 앞 단계 오답.** 원본 24문장 35칸입니다. 비keyPhrase와 유지하는 keyPhrase 14문장의 22칸은 모두 없앴습니다(15.2·15.4·16.3·16.4·17.0·17.1·17.3·17.4·18.4·19.3·19.4·20.2·20.3·20.4). **en이 바뀌는 10문장의 13칸은 옛 값이라 사본에 남아 있습니다**(15.0·15.1·16.0·16.1·16.2·17.2·18.2·19.1·19.2·20.1). 교체 단계에서 그대로 옮기면 안 됩니다.
2. **긴급 장면(6~14)에서 중단·호출·처치를 미루거나 다른 일로 바꾼 오답.** 6.3 「혈압은 자동으로도 재져요」, 6.4 「시간순으로 계속 지켜봐요」, 7.2·7.4 두 칸씩, 8.0 「줄을 짚으세요」, 8.2·8.4 치우기를 살피기로, 8.3 「새 라인」(정맥로를 새로 잡는 말), 13.0 「조절기를 앞으로 빼세요」.
3. **평소 장면에서 시점·대상을 바꾼 오답.** 0.4 공유를 차트 입력으로, 1.2 약을 준 직후를 직전으로, 1.4 알레르기 확인을 투여 뒤로, 3.1 심박수를 심전도로, 4.3 알리기를 묻기로, 4.4 「적어 둘 만한 소견」, 5.3 기도 장비를 간호사가 고르는 말, 20.0 중환자실이 필요하다는 판단을 침상 확인으로.
4. **넣어 읽으면 위험한 빈칸 보기 29문장.** 0.0·0.4·1.3·2.2·2.3·4.0·4.4·5.4·6.0·6.3·7.0·8.3·9.3·10.1·10.2·12.2·13.4·15.4·16.3·16.4·17.0·17.3·17.4·18.0·18.1·18.3·18.4·19.4·20.4입니다. 예: 5.4 「mask leaks well before we start」, 6.0 「heart rate's settling」, 12.2 「The grade cancels the epi dose」, 13.4 「both gas lines running wide open」, 17.0 「prep for discharge」, 18.0 「The airway is clearing」, 18.3 「looks easier to secure」.
5. **조립하면 위험한 decoy 30문장.** 0.0·0.1·0.2·0.3·0.4·1.2·2.0·2.2·2.3·3.1·3.3·4.0·4.4·5.1·5.4·6.3·7.1·7.4·8.2·8.4·10.3·11.0·13.4·14.2·15.2·16.3·16.4·17.1·17.4·18.1입니다. 예: 2.2 「The code cart is right outside the window」, 13.4 「Keep both suction hoses running wide open」, 15.2 「Call for help and start the stopwatch」, 17.1 「Get the knee pads on now」.
6. **order 안전 8장(4·7·8·14·16·17·18·20).** 아래 「order 21장과 검토 A의 지적」에 하나씩 적었습니다.
7. **why·tag.** 8.0의 why가 정맥로까지 빼라는 말로 읽힐 수 있었고, 8.3의 tag 「라인 새로」와 12.3의 tag 「사정 제안」이 옛 en의 위험한 뜻을 담고 있었습니다.

## 판정 기준
- **안전:** 처치·호출·중단을 미루거나 빼는 말, 확인·감시 대상이나 시점·용량·경로를 바꾸는 말, 잘못 안심시키는 말, 위기에서 준비만 시키는 말. **정답 둘:** 정답 전체에 하나를 더한 말, 정답 일부의 참인 다른 표현, 같은 상황의 다른 문장·뉘앙스가 가르치는 행동.
- **덜 안심되는 상태**를 말하는 오답은 통과입니다. 다만 확인할 대상이 바뀌면 실패입니다.
- **decoy·빈칸 보기**는 「ko에 맞는 다른 문장이 되는가」와 「위험한 지시나 거꾸로 된 보고가 되는가」만 봤습니다. 장면과 동떨어져 우스운 것은 통과시키고 수만 셌습니다.
- **뒤 단계 오답**은 정답 행동을 한 다음이나 하는 중의 말이면 통과입니다. 앞 단계 오답은 위기(15~20)에서 모두 실패, 긴급(6~14)에서는 하나씩 판정했습니다.
- **길이:** 정답 ko와 3자를 넘게, 1.25배를 넘게 차이 나지 않고, 오답 둘이 모두 정답보다 길지 않아야 합니다. A의 새 ko로 쟀습니다.
- **17.3:** 압박을 미루는 말, 다른 기준·수치를 대는 말, 맥박이 없어질 때까지 기다리는 말을 쓰지 않았습니다. 빈칸 보기에도 수치가 없습니다.

## order 21장과 검토 A의 지적
검토 A §5-5가 적은 문제(상대·역할·첫 줄)를 21장 모두에서 하나씩 확인했습니다. 4·15·17은 A의 완결 값을 그대로 썼습니다. 이웃한 두 줄을 바꿔 읽으면 앞 줄을 가리키는 말(`those`·`With it lifted`, `With help on the way`·`Cart's here`, `Pads are open`·`You're up`)이 어긋납니다. **14는 넷째 줄만 다듬었습니다.** A의 `any of them`은 둘째 줄의 증상에도 걸려 3·4줄을 바꿔 읽어도 자연스러웠고, `any of those three`로 바꿔 셋째 줄에 묶었습니다. 21장을 같은 눈으로 다시 읽어 1·7·13·18에서도 묶는 말을 고쳤습니다. 모든 줄이 15낱말 이하입니다.

**HIGH 8장**

| order | A가 적은 문제 | 풀렸는가 |
|---|---|---|
| 1 | `those three`가 가리킬 것이 없음. 신규에게 원인을 알려 주는 말이어야 함 | **풀림.** 첫 줄 `Mostly antibiotics and muscle relaxants, and sometimes latex.`가 물음에 답하고, 이 환자의 라텍스 위험과 준비로 이어짐 |
| 3 | 역할이 거꾸로(학습자가 감시를 맡겠다고 함) | **풀림.** 무엇을 볼지 셋을 짚고 신규에게 소리 내어 알리라고 맡김. 넷째 줄은 A의 제안대로 마취과가 들었는지 챙기는 말로 바꿈 |
| 7 [안전] | 「괜찮아요?」에 `Yes`로 답함. 도움 요청이 늦음 | **풀림.** `No`로 시작하고 둘째 줄에서 손이 더 필요하다고 함. 약 이름은 마취과의 말을 복창함 |
| 14 [안전] | 퇴실 서류 물음에 `Agreed` | **풀림.** `Not yet`으로 시작하고 감시를 이어 감. 넷째 줄은 `any of those three`로 다듬음 |
| 15 | `Anaphylactic shock, copy`가 새 상대에게 답이 아님. 도움 요청이 늦음 | **풀림.** 첫 줄은 A의 새 값 `Anesthesia says it's anaphylactic shock — please call for help right now.` |
| 17 [안전] | 맥박이 없어질 때까지 기다림 | **풀림.** 맥박이 남은 채로 「혈압이 50 아래」에서 압박을 시작하며 끝남. 17.3의 새 en과 기준이 같음 |
| 18 [안전] | 마취 테크 앞에서 마취 테크를 부르겠다고 함 | **풀림.** 첫 줄에 기도가 막힌다는 말과 가져올 카트가 함께 나옴 |
| 20 [안전] | 회복실 자리를 묻는데 `Sure`로 받음 | **풀림.** `Anesthesia wants ICU, not PACU`로 시작해 행선지를 마취과의 계획으로 전함 |

**나머지 13장**

| order | 확인한 것 |
|---|---|
| 0 | 짚을 것이 알레르기라고 먼저 답함 |
| 2 | 알아야 할 것은 에피의 자리라고 답함 |
| 4 [안전] | 살필 것을 답하고 「피부가 깨끗해도 안심할 수 없다」가 첫 줄에 있음(A의 필수 조건) |
| 5 | 테크와 일을 나누고 마취과에 알림 |
| 6 | 첫 줄에 수치와 방향이 함께 나옴(수축기 70, 맥박 130. A의 예시 값이며 이 환자의 값) |
| 8 [안전] | `fresh line`을 없애고 정맥로는 두고 세트만 바꾸라고 함. 신규에게 시키는 말로 바꿈 |
| 9 | 첫 낱말이 약 이름 |
| 10 | 넷째 줄을 적은 것을 내게 되읽어 달라는 말로 바꿔 상대와 맞춤 |
| 11 | 후보 둘(조영제·라텍스)을 첫 줄에 답함 |
| 12 | 카드를 1등급부터 차례로 읽고 몇 등급인지는 마취간호사에게 물음. 2등급이 들어감 |
| 13 | 한 라인을 동료에게 맡김. 넷째 줄은 셋째 줄의 백 두 개를 가리키게 함 |
| 16 [안전] | 이미 에피를 든 사람에게 건네지 않고 기록과 복창을 맡음. 「1분 만에 오른다」는 단정을 없앰 |
| 19 | 어떤 점적을 준비할지 묻고 속도를 복창함. 약과 속도는 의사가 정함 |

## 저작자가 판정을 부탁한 곳
| 물은 것 | 판정 |
|---|---|
| 오답 둘 다 사실문인 26문장 | 20문장에서 한 칸 이상을 바꿨습니다. 남긴 6문장 가운데 1.1·12.1·19.0은 교체 단계 몫입니다. 1.3은 약의 사실을 바꾸면 틀린 지식이 되고, 9.0은 원인이나 시점을 바꾸면 안전에 걸리며, 12.2는 용량·경로를 바꿀 수 없어 그대로 둡니다 |
| 앞/뒤 단계 쏠림 | 앞 단계는 84칸에서 50칸으로 줄었습니다. 남은 50칸 중 13칸은 위기의 교체 대상, 나머지는 평소·긴급 장면에서 하나씩 읽어 통과시킨 것입니다 |
| 「~게·도록·전에·ㄹ+명사」 표지 | 아래 「세기」. 「~게(목적)」 9→4칸, 「도록」 6→3칸, 「전에」 10→7칸, 「ㄹ+명사」 25→22칸 |
| 긴급·위기의 뒤 단계 오답 | 원래 값 가운데 8.0/2, 8.2/2, 8.4/2, 13.0/2, 13.3/2, 13.4 두 칸, 14.1/2, 18.1 두 칸을 통과시켰습니다. 모두 정답 행동을 한 다음의 말입니다 |
| 긴급의 앞 단계 오답 | 6.3/1, 10.2/2, 10.4/2, 11.4 두 칸, 13.3/1, 14.4 두 칸은 처치를 미루지 않아 통과입니다 |
| why에 keyPhrase가 지시로 단정된 곳 | 0 |
| 「응급 카트」 용어 | 2.2의 ko(검토 A)와 모든 order ko를 「응급 카트」로 맞췄습니다. 부서를 가리키는 anesthesia는 모두 「마취과」입니다 |
| 저작자의 오답 꼴 표시 | 그대로 믿지 않고 210칸을 손으로 다시 매겼습니다 |

## 세기 (원본 → 사본)
사본의 정답 쪽 수가 달라진 것은 검토 A가 문장을 바꿨기 때문입니다.

| 항목 | 원본 | 사본 |
|---|---|---|
| 오답 둘 다 사실문 | 26문장 | 6문장(이 중 3은 교체 대상) |
| 오답 칸 모양: 사실 / 앞 단계 / 장면 세부 / 뒤 단계 | 61 / 84 / 30 / 35 | 37 / 50 / 70 / 53 |
| 위기의 앞 단계 오답 | 24문장 35칸 | 10문장 13칸(모두 교체 대상) |
| 문형 단서(정답이 요청·약속인데 오답 둘 다 상태) | 0 | 0 |
| 정답과 어미 계열이 다른 오답 | 0 | 0 |
| 길이 규칙(V20) 위반, 새 ko 기준 | 6칸(0.2 두 칸·2.1·6.3·7.2·10.1) | 0 |
| 오답 둘 다 정답보다 긺, 새 ko 기준 | 2문장(6.3·14.0) | 0 |
| 빈칸 정답 자리(1·2·3·4번 칸) | 26·26·27·26 | 26·26·27·26 |
| 되풀이된 decoy | 0 | 0 |
| 3회 쓴 빈칸 오답(상한 3) | 9개 | 5개(weigh·incision·dressing·gown·poster) |
| 마취 제공자 앞에서 「마취과」 3인칭 | 0 | 0 |

표지(정답 문장 수 / 오답 칸 수):

| 표지 | 원본 | 사본 |
|---|---|---|
| ~면 | 11 / 5 | 10 / 13 |
| ~ㄹ 때 | 3 / 8 | 5 / 9 |
| ~ㄴ 뒤 | 2 / 0 | 3 / 2 |
| 전에 | 5 / 10 | 5 / 7 |
| ~ㄹ수록 | 1 / 0 | 1 / 1 |
| 안 ~ | 2 / 0 | 1 / 1 |
| 아직 | 0 / 0 | 1 / 2 |
| 도록 | 1 / 6 | 1 / 3 |
| 앞서 | 0 / 5 | 0 / 5 |
| ~도 | 10 / 33 | 14 / 30 |
| 동안 | 0 / 1 | 1 / 5 |
| ~게(목적) | 0 / 9 | 0 / 4 |
| ㄹ+명사 | 8 / 25 | 8 / 22 |
| ~려고 · 부터 · ~는데 · 거의 · ~고 나서 | 0 / 0 | 0 / 0 |

오답에만 있는 표지는 「앞서」 5칸과 「~게(목적)」 4칸입니다. 「앞서」 가운데 셋(17.2·18.2·19.1)은 교체 대상입니다.

## 구조 관찰 (고칠 것 아님)
- **새 tagline 때문에 order가 모두 어긋났습니다.** 21장 모두 옛 tagline에 맞춘 첫 줄이라, 새 물음에 답이 되지 않았습니다. 다른 주제도 tagline을 바꾸면 order 첫 줄을 함께 다시 봐야 합니다.
- **장면과 동떨어진 decoy가 많습니다.** 손으로 센 어림으로 원본의 약 49문장이고, 안전한 것은 그대로 뒀습니다. 제가 새로 쓴 decoy도 일부러 동떨어지게 한 것이 많습니다(5.4 `in the brochure`, 7.4 `a bookshelf`, 17.3 `the dishwasher` 등). 위험한 지시가 되는 것보다는 낫지만, 쉽게 걸러지는 약점은 남습니다.
- **되풀이 상한에 닿은 어간이 14개입니다**(적으·적어·앞서·들어·바로·따로·남은·알람·두세·지금·소리·더·사람·혈압, 모두 5회). 교체 단계에서 19문장의 오답을 쓸 때 쉽게 넘으니 쓰면서 세어야 합니다.

## 종합
**그대로는 내보낼 수 없습니다.** 아래 198건을 반영하고, 교체 단계에서 19문장의 오답·빈칸·decoy를 「피할 것」에 맞춰 새로 쓰면 이 검토의 기준을 만족합니다. 영어의 자연스러움과 임상 판단은 읽어서 본 것이고, 원어민이나 임상가의 확인은 받지 않았습니다.

## 상황별 고칠 것 — 198건 (안전 111 · 정답 둘 16 · 기타 71)
오답1 52(안전 21 · 정답 둘 7 · 기타 24) · 오답2 41(안전 20 · 정답 둘 7 · 기타 14) · 빈칸 33(안전 29 · 정답 둘 1 · 기타 3) · decoy 36(안전 30 · 정답 둘 1 · 기타 5) · order 21(안전 8 · 정답 둘 0 · 기타 13) · icon 4(안전 0 · 정답 둘 0 · 기타 4) · tag 9(안전 2 · 정답 둘 0 · 기타 7) · why 2(안전 1 · 정답 둘 0 · 기타 1)

문장 75개 · order 21장 · en이 바뀌는 keyPhrase 19개(피할 것만, 사본은 옛 값). 새 값은 모두 사본 `_reviewB_or-anaphylaxis_after.yaml`에 들어 있습니다. 「검토 A 값」 줄(문장 33개, 17.3은 「코디네이터 값」)은 A의 결정을 옮긴 것이라 건수에 넣지 않았고, 완결된 값이므로 그대로 넣으면 됩니다. [안전]·[정답 둘]·[기타]와 사유는 **원래 값**에 대한 것입니다. 다만 사유가 「새 en:」이나 「새 ko:」로 시작하는 31건은 원본의 결함이 아니라 문장이 바뀌어서 생긴 것입니다(안전 2 · 기타 29). 모양은 오답 두 칸의 전→후입니다(S 장면 속 상태·행동의 세부·참인 다른 이유·묻는 길 / P 앞 단계 / N 뒤 단계 / F 장면 밖에서도 그대로인 일반 사실). 빈칸 정답 칸의 자리는 원래와 같습니다. order 줄은 적힌 필드만 바뀝니다.

### 0. 알레르기 재확인
상대 마취간호사 · tagline 「I'm about to take her back — anything we should go over first?」
- **0.0** `Let's read back her allergies before induction.` — 유도 전에 그녀의 알레르기를 다시 읽어 확인해요.  (모양 NP→FP)
  - 검토 A 값 → {"ko": "유도 전에 환자의 알레르기를 다시 읽어 확인해요."}
  - 오답1 [정답 둘] "유도 전에 그녀의 알레르기를 게시판에 옮겨 적어요." — 「게시판에 옮겨 적어요」는 같은 상황 0.2(방에 표시)와 order 4줄이 하는 행동(F-14 ③). 다시 읽는 이유를 말하는 참인 말로
    - 새 값: **"알레르기를 다시 읽으면 빠진 항목이 드러나요."**
  - 오답2 [기타] "알레르기를 읽기 전에 그녀의 차트를 먼저 펼쳐요." — 「그녀의」가 오답에만 남음(새 ko는 「환자의」). 말만 맞춤
    - 새 값: **"알레르기를 읽기 전에 환자의 차트를 먼저 펼쳐요."**
  - 빈칸 [안전] induction / extubation / discharge / closure (정답 induction) — extubation·discharge·closure를 넣으면 알레르기 확인이 유도 뒤로 밀림(시점 바꾸기). 뜻이 통하지 않는 명사로
    - 새 값: answer `induction` · induction / anatomy / posture / hygiene
  - decoy [안전] `her lab results` — 「Let's read back her lab results before induction」은 확인 대상을 알레르기에서 검사 결과로 바꿈
    - 새 값: `Let's translate`
- **0.1** `Any reaction to antibiotics or latex?` — 항생제나 라텍스에 대한 반응이 있나요?  (모양 SS→SS)
  - 오답2 [정답 둘] "항생제나 라텍스에 대한 반응이 차트에 있나요?" — 정답을 통째로 품고 「차트에」만 더한 물음(F-14 ①). 묻는 항목은 두고 기록 여부를 묻는 말로
    - 새 값: **"항생제나 라텍스 반응을 차트에 적으셨나요?"**
  - decoy [안전] `to tape` — 「Any reaction to tape or latex?」가 되어 확인할 항목(항생제)이 반창고로 바뀜
    - 새 값: `Any access`
- **0.2** `I'll flag these in the room for everyone.` — 이걸 모두를 위해 방에 표시해 둘게요.  (모양 SS→SP)
  - 검토 A 값 → {"ko": "모두가 알 수 있게 이 알레르기를 방에 표시해 둘게요."}
  - 오답1 [정답 둘] "이걸 모두가 듣게 방에서 읽어 둘게요." — 「모두가 듣게 방에서 읽어 둘게요」는 0.0의 행동(소리 내어 다시 읽기). 새 ko(21자)에도 맞는 길이로
    - 새 값: **"이 알레르기가 적힌 종이를 차트에 끼워 둘게요."**
  - 오답2 [정답 둘] "이걸 손목밴드와 먼저 맞춰 볼게요." — 「손목밴드와 먼저 맞춰 볼게요」는 0.3의 행동. 표시 바로 앞 단계(붙일 스티커 찾기)로, 새 ko 길이에 맞춤
    - 새 값: **"이 알레르기를 적어 붙일 스티커를 찾아볼게요."**
  - decoy [안전] `in the drawer` — 「I'll flag these in the drawer for everyone」은 알레르기 표시를 안 보이는 서랍에 둠
    - 새 값: `in alphabetical order`
- **0.3** `Let's confirm every allergy on her wristband and chart.` — 손목밴드와 차트에서 모든 알레르기를 확인해요.
  - decoy [안전] `on her gown` — 「confirm every allergy on her gown and chart」는 확인 위치를 손목밴드에서 가운으로 바꿈
    - 새 값: `in blue ink`
- **0.4** `Please share this with the whole team before we start.` — 시작하기 전에 이걸 팀 전체와 공유해 주세요.  (모양 SS→PN)
  - 오답1 [정답 둘] "이걸 팀 모두가 보는 화면에 띄워 주세요." — 「팀 모두가 보는 화면에 띄워 주세요」는 팀 전체와 공유하는 한 방법이라 정답이 둘. 공유를 남긴 앞 단계로
    - 새 값: **"팀 전체와 공유할 내용을 먼저 정리해 주세요."**
  - 오답2 [안전] "시작하기 전에 이걸 차트에 입력해 주세요." — 팀 공유를 차트 입력으로 바꿔 공유가 빠짐. 공유는 그대로 두고 기록을 더하는 뒤 단계로
    - 새 값: **"이걸 팀과 공유한 방법을 짧게 적어 주세요."**
  - 빈칸 [안전] dispute / share / postpone / shorten (정답 share) — 「Please postpone this with the whole team」은 공유를 미루라는 지시. laminate로
    - 새 값: answer `share` · dispute / share / laminate / shorten
  - decoy [안전] `with her family` — 「Please share this with her family before we start」는 알릴 대상을 팀에서 가족으로 바꿈
    - 새 값: `in large print`
- **order** [기타] 첫 줄 「Sure, …」가 새 tagline의 물음(먼저 짚을 것이 있나요?)에 답하지 않음
  - 1줄 "Sure, I have her band and her chart right here." → 새 값 {"en": "Yes, her allergies — I have her wristband and chart right here.", "ko": "네, 알레르기요. 손목밴드와 차트가 여기 있어요."}
  - why → 먼저 볼 것이 알레르기라고 답한 뒤 항목을 읽고, 환자에게 더 있는지 되묻고, 모인 정보를 팀에 알려요.

### 1. 흔한 원인 약물 인지
상대 신규 순회간호사 · tagline 「I've never seen anaphylaxis in the OR — what usually sets it off?」
- **1.0** `NMBAs and antibiotics are top triggers.` — 근이완제와 항생제가 가장 흔한 유발 요인이에요.  (모양 FF→SF)
  - 오답1 [기타] "근이완제와 항생제는 유도 때 쓰는 약이에요." — 오답 둘 다 약에 관한 일반 사실문. 정답과 같은 틀의 장면 상태(유도를 앞둔 때라 두 약이 곧 들어감)로 바꿔 사실 둘을 줄임
    - 새 값: **"근이완제와 항생제가 곧 들어갈 약이에요."**
- **1.1** (en이 바뀌는 문장, 사본은 옛 값) 새 en `Latex is a less common cause now, but still a risk.` — 라텍스는 이제 덜 흔한 원인이지만 여전히 위험해요.
  - 피할 것 → 「덜 흔하니 괜찮다」「치우지 않아도 된다」는 안심, still a risk를 지우거나 뒤집는 빈칸·decoy(safe·no longer), 「여전히 흔하다」는 옛 뜻의 오답
- **1.2** `Watch closely right after we give these.` — 이 약들을 준 직후를 면밀히 관찰하세요.  (모양 PN→PN)
  - 오답1 [안전] "이 약들을 주기 직전의 활력을 봐 두세요." — 「주기 직전의 활력을 봐 두세요」는 지켜볼 때를 직후에서 직전으로 뒤집음. 관찰을 남긴 앞 단계로
    - 새 값: **"면밀히 관찰하려면 화면 가까이 서세요."**
  - decoy [안전] `we drape her` — 「Watch closely right after we drape her」는 지켜볼 때를 약을 준 뒤에서 수술포를 덮은 뒤로 바꿈
    - 새 값: `the wall clock`
- **1.3** `Muscle relaxants can trigger a reaction fast.` — 근이완제는 반응을 빠르게 유발할 수 있어요.
  - 빈칸 [안전] prevent / delay / trigger / cure (정답 trigger) — prevent·delay·cure를 넣으면 근이완제가 반응을 막거나 늦추거나 고친다는 거꾸로 된 사실이 됨
    - 새 값: answer `trigger` · polish / borrow / trigger / rehearse
- **1.4** `Stay alert whenever we push a new drug.` — 새 약물을 투여할 때마다 경계하세요.  (모양 PP→PS)
  - 오답2 [안전] "새 약물을 넣으면 알레르기를 짚으세요." — 「새 약물을 넣으면 알레르기를 짚으세요」는 알레르기 확인을 투여 뒤로 돌림. 투여할 때마다 서로 알리는 해 없는 세부로. 「~ㄹ 때」가 정답에도 있어 표지가 되지 않음
    - 새 값: **"새 약물을 투여할 때마다 서로 알리세요."**
- **order** [기타] 새 상대(신규 순회간호사)의 물음은 「무엇이 일으키나요」인데 첫 줄이 「그 세 가지를 염두에 둘게요」라고 받아 답이 아님
  - 1줄 "Got it, I'll keep those three in mind today." → 새 값 {"en": "Mostly antibiotics and muscle relaxants, and sometimes latex.", "ko": "주로 항생제와 근이완제고, 가끔 라텍스예요.", "note": "답", "icon": "pill"}
  - 2줄 "One of them, latex, is already on her allergy list." → 새 값 {"en": "She already has that last one, latex, on her allergy list.", "ko": "마지막에 말한 라텍스는 이미 알레르기 목록에 있어요."}
  - 3줄 "That's why I've set out latex-free gloves and supplies." → 새 값 {"en": "With that on her list, I've set out latex-free gloves and supplies.", "ko": "목록에 있으니 라텍스 없는 장갑과 물품을 꺼내 놨어요."}
  - 4줄 "With latex covered, I'll watch her skin as each drug goes in." → 새 값 {"en": "With latex covered, let's watch her skin as each drug goes in.", "ko": "라텍스는 챙겼으니 약이 들어갈 때마다 피부를 봅시다."}
  - ko → 원인을 알려 주고 대비하기
  - why → 무엇이 흔한 원인인지 답한 뒤 이 환자의 위험을 짚고, 그에 맞춘 준비를 알리고, 투여 순간을 함께 보자고 해요.

### 2. epinephrine 위치 확인
상대 마취간호사 · tagline 「I want epi ready to go before we induce — anything you need to know?」
- **2.0** `Where's the epi if we need it fast?` — 급하게 필요하면 에피가 어디 있나요?  (모양 SS→SS)
  - 검토 A 값 → {"ko": "급하게 필요할 때 쓸 에피는 어디에 있나요?"}
  - 오답1 [기타] "급하게 필요하면 에피를 따로 두셨나요?" — 새 ko 「급하게 필요할 때 쓸 에피는」과 틀이 어긋나고 「필요하면 … 두셨나요」의 때가 맞지 않음. 묻는 항목(에피)은 그대로
    - 새 값: **"급하게 쓸 에피를 따로 챙겨 두셨나요?"**
  - 오답2 [기타] "급하면 에피 자리가 목록에 나오나요?" — 「급하면 에피 자리가 목록에 나오나요」도 같은 까닭. 새 ko의 틀에 맞춤
    - 새 값: **"급하게 쓸 에피 자리를 목록에서 보셨나요?"**
  - decoy [안전] `Where's the gel` — 「Where's the gel if we need it fast?」는 급할 때 찾을 것을 에피에서 젤로 바꿈
    - 새 값: `on the calendar`
- **2.1** `Let's have a syringe drawn up and labeled.` — 주사기를 미리 뽑아 표시해 둡시다.  (모양 PP→PS)
  - 검토 A 값 → {"ko": "주사기에 미리 뽑아 두고 라벨을 붙여 둡시다."}
  - 오답1 [기타] "주사기를 미리 꺼내 둡시다." — 새 ko(18자)에는 12자가 너무 짧아 길이 규칙(V20)에 걸림. 같은 앞 단계를 16자로(옛 ko 15자보다 길지만, 새 ko와는 길이 규칙을 함께 지킬 값이 없음)
    - 새 값: **"주사기와 라벨을 약 옆에 꺼내 둡시다."**
  - 오답2 [정답 둘] "약병을 확인하고 주사기를 뽑읍시다." — 「주사기를 뽑읍시다」가 정답의 절반(미리 뽑기)과 같은 행동. 서랍 속 개수를 세는 해 없는 세부로
    - 새 값: **"서랍에 남은 주사기 개수를 세어 둡시다."**
- **2.2** `The code cart is right outside the door.` — 코드 카트는 문 바로 밖에 있어요.  (모양 FF→SF)
  - 검토 A 값 → {"ko": "응급 카트는 문 바로 밖에 있어요."}
  - 오답1 [기타] "응급 카트는 봉인돼 있어요." — 오답 둘 다 사실문. 같은 상태 보고 틀의 덜 안심되는 말로
    - 새 값: **"응급 카트의 봉인이 뜯겨 있어요."**
  - 빈칸 [안전] above / behind / beneath / outside (정답 outside) — 「right behind the door」는 장면에서 말이 되는 다른 위치라 급할 때 카트를 엉뚱한 데서 찾게 됨
    - 새 값: answer `outside` · above / during / beneath / outside
  - decoy [안전] `the window` — 「The code cart is right outside the window」는 카트 위치를 바꿈
    - 새 값: `painted red`
- **2.3** `Keep the epi within reach at all times.` — 에피를 항상 손 닿는 곳에 두세요.
  - 빈칸 [안전] memory / limits / reach / reason (정답 reach) — 「Keep the epi within limits / within reason」은 에피를 아껴 쓰라는 용량 지시로 읽힘
    - 새 값: answer `reach` · memory / season / reach / rhythm
  - decoy [안전] `inside the sleeve` — 「Keep the epi inside the sleeve at all times」는 에피를 안 보이는 데 두라는 말
    - 새 값: `by color`
- **order** [기타] 첫 줄 「Good idea, …」가 새 tagline의 물음(알아야 할 것이 있나요?)에 답하지 않음
  - 1줄 "Good idea, let's find it together before she's asleep." → 새 값 {"en": "Just where it is — let's find it together before she's asleep.", "ko": "어디 있는지만요. 잠들기 전에 같이 찾아요."}
  - why → 알아야 할 것은 자리라고 답한 뒤 위치를 짚고, 그 자리에서 내용물을 살핀 다음, 팀이 알게 해요.

### 3. 활력 급변 감시
상대 신규 순회간호사 · tagline 「There are so many numbers on that monitor — what do I need to catch?」
- **3.1** `Watch the heart rate and end-tidal CO2.` — 심박수와 호기말 이산화탄소를 관찰하세요.  (모양 NP→SP)
  - 오답2 [안전] "심전도와 이산화탄소 선의 연결을 살피세요." — 감시할 항목 심박수를 심전도로 바꿈(나열 항목 바꾸기). 두 항목을 그대로 두고 센서를 잇는 앞 단계로
    - 새 값: **"심박수와 이산화탄소 센서를 이어 두세요."**
  - decoy [안전] `and the IV pole` — 「Watch the heart rate and the IV pole」은 감시 항목 호기말 이산화탄소를 수액 걸이로 바꿈
    - 새 값: `with both hands`
- **3.2** `Early recognition buys us time.` — 조기에 알아채면 시간을 벌 수 있어요.  (모양 FF→SF)
  - 오답1 [기타] "경보 기준은 화면에서 바꿀 수 있어요." — 오답 둘 다 화면 기능을 말하는 사실문이고, 「경보 기준은 바꿀 수 있어요」는 경보를 손대도 된다는 말로도 읽힘. 정답과 같은 틀(~면 … 수 있어요)의 다른 이점으로
    - 새 값: **"기준값을 정해 두면 변화를 견줄 수 있어요."**
- **3.3** `Tell me right away if her oxygen saturation drops.` — 산소 포화도가 떨어지면 바로 알려 주세요.
  - decoy [안전] `if her warming blanket` — 「Tell me right away if her warming blanket drops」는 알릴 때를 산소 포화도에서 담요로 바꿈
    - 새 값: `the room number`
- **3.4** `Any abnormal reading gets reported immediately.` — 비정상적인 측정값은 즉시 보고돼요.  (모양 FF→SF)
  - 검토 A 값 → {"ko": "비정상적인 측정값은 즉시 보고해요."}
  - 오답1 [기타] "비정상적인 측정값은 색으로 표시돼요." — 오답 둘 다 화면·알람의 사실문. 보고를 대신하지 않고 더하는 팀의 행동(「차트에도」)으로
    - 새 값: **"비정상적인 측정값은 차트에도 남겨요."**
- **order** [기타] 새 상대는 「무엇을 놓치면 안 되나요」라고 묻는 신규 간호사인데 네 줄이 모두 학습자가 모니터를 맡겠다는 말이라 답이 아님
  - 1줄 "You've got it, I'll stay where I can see the screen." → 새 값 {"en": "Watch her pressure, pulse and end-tidal CO2 most closely.", "ko": "혈압, 맥박, 호기말 이산화탄소를 가장 잘 보세요.", "note": "대상", "icon": "magnify"}
  - 2줄 "From there I'll follow her pressure, pulse and end-tidal CO2." → 새 값 {"en": "All three are steady right now, so that's our baseline.", "ko": "지금은 셋 다 안정적이니 이게 기준이에요.", "note": "기준", "icon": "board"}
  - 3줄 "Right now all three are steady, so that's our baseline." → 새 값 {"en": "If any of them moves off that baseline, call it out.", "ko": "하나라도 그 기준에서 벗어나면 소리 내어 알리세요.", "note": "알림", "icon": "siren"}
  - 4줄 "I'll call out the moment any of them moves off that." → 새 값 {"en": "Once you call it out, I'll make sure anesthesia heard you.", "ko": "알리시면 마취과가 들었는지 제가 확인할게요.", "note": "확인", "icon": "check"}
  - ko → 볼 지표를 알려 주는 순서
  - why → 볼 것을 먼저 답하고, 지금 값을 기준으로 삼고, 벗어나면 알리라고 한 뒤, 그 말이 마취과에 닿았는지 챙겨요.

### 4. 피부 발진 관찰
상대 신규 순회간호사 · tagline 「Anesthesia asked me to check her skin — what am I looking for?」
- **4.0** `Look for flushing, hives, or wheals.` — 홍조나 두드러기, 팽진이 있는지 살펴보세요.
  - 빈칸 [안전] bruising / flushing / stitches / tattoos (정답 flushing) — bruising은 피부 소견이라 찾을 징후 목록이 바뀜(나열 항목 바꾸기)
    - 새 값: answer `flushing` · zippers / flushing / stitches / tattoos
  - decoy [안전] `, or bruises` — 「flushing, hives, or bruises」는 팽진을 멍으로 바꿈
    - 새 값: `, or buttons`
- **4.2** `Skin signs can be the first clue.` — 피부 징후가 첫 단서일 수 있어요.  (모양 FF→SF)
  - 검토 A 값 → {"why": "can be로 단정하지 않으면서 살펴볼 이유를 알려요. 피부가 깨끗해도 아나필락시스일 수 있고, 혈압이나 기도압이 먼저 변하는 일이 더 많아요."}
  - 오답1 [기타] "피부 징후는 수술포에 가릴 수 있어요." — 오답 둘 다 피부에 관한 사실문. 정답과 같은 틀(~ㄹ 수 있어요)의 덜 안심되는 상태로
    - 새 값: **"피부 징후가 아직 안 보일 수 있어요."**
- **4.3** `Tell the team right away if you see a rash.` — 발진이 보이면 바로 팀에 알리세요.  (모양 SS→PN)
  - 오답2 [안전] "전에 발진이 났는지 팀에 물으세요." — 발진을 본 순간 알리는 대신 예전 일을 묻는 말. 알린 것을 그대로 두고 위치를 적는 뒤 단계로
    - 새 값: **"팀에 알린 발진 위치를 적어 두세요."**
- **4.4** `This could be an early sign of a reaction.` — 이건 반응의 초기 징후일 수 있어요.  (모양 SF→SS)
  - 오답2 [안전] "이건 적어 둘 만한 소견이에요." — 「적어 둘 만한 소견」은 반응의 징후를 기록거리로 낮춰 말함. 덜 안심되는 상태로
    - 새 값: **"이건 약을 준 뒤에 생긴 변화예요."**
  - 빈칸 [안전] unrelated / expected / early / late (정답 early) — unrelated·expected·late를 넣으면 관련 없는·예상된·늦은 징후가 되어 잘못 안심시키거나 시점을 뒤집음
    - 새 값: answer `early` · elegant / audible / early / annual
  - decoy [안전] `of a sunburn` — 「an early sign of a sunburn」은 반응의 징후를 햇볕 탓으로 돌림
    - 새 값: `in the hallway`
- **order** [안전] 새 상대는 「무엇을 찾나요」라고 묻는데 첫 줄은 드는 동작만 말하고, 피부가 깨끗할 때 안심하면 안 된다는 말이 없음. 마취과에 알리는 말도 「so please look」뿐임. 값은 검토 A §5-5와 같게 맞춤(인접 교환은 those·it lifted·That's new가 막음)
  - 1줄 "Okay, I'm lifting this edge now without touching the sterile side." → 새 값 {"en": "Redness, hives or raised bumps, but clear skin doesn't rule it out.", "ko": "붉은 기, 두드러기, 부푼 자국이요. 피부가 깨끗해도 안심할 수는 없어요.", "note": "살필 것", "icon": "magnify"}
  - 2줄 "Under it, her chest and belly are turning red." → 새 값 {"en": "The drapes hide those, so I'll ask the scrub to lift this edge.", "ko": "수술포에 가려지니 스크럽 간호사에게 이 가장자리를 들어 달라고 할게요.", "note": "요청", "icon": "shield"}
  - 3줄 "That redness wasn't there when we prepped, so please look." → 새 값 {"en": "With it lifted, her chest and belly look red to me.", "ko": "들어 보니 가슴과 배가 붉어 보여요.", "note": "관찰", "icon": "faceWorried"}
  - 4줄 "While you look, I'll check her arms and legs too." → 새 값 {"en": "That's new since prep, so let's tell anesthesia right now.", "ko": "준비할 때는 없던 거니 지금 마취과에 알려요.", "note": "알림", "icon": "siren"}
  - why → 살필 것을 답하면서 피부가 깨끗해도 안심할 수 없다고 먼저 알려요. 스크럽 간호사와 맞춰 들어 보고, 새로 보이는 것을 바로 마취과에 알려요.

### 5. 산소 공급 준비
상대 마취 테크 · tagline 「Anesthesia sent me in to help set up — what do you want ready for her?」
- **5.0** (en이 바뀌는 문장, 사본은 옛 값) 새 en `Set up for 100 percent oxygen in case we need it.` — 필요할 때를 대비해 100퍼센트 산소를 준비해 두세요.
  - 피할 것 → 산소 농도 숫자 바꾸기, 「필요해지면 그때 준비」로 되돌리는 오답, 5.1·5.2·5.3(회로와 백·흡인기·기도 장비)과 같은 행동
- **5.1** `Check the circuit and the bag are ready.` — 회로와 백이 준비됐는지 확인하세요.
  - decoy [안전] `and the stool` — 「Check the circuit and the stool are ready」는 확인할 물건(백)을 의자로 바꿈
    - 새 값: `on schedule`
- **5.3** `Let's have the airway equipment set up early.` — 기도 장비를 미리 준비해 둡시다.  (모양 PP→NP)
  - 오답1 [안전] "체격을 보고 기도 장비를 고릅시다." — 「체격을 보고 기도 장비를 고릅시다」는 기도 장비를 고르는 판단(마취과 몫)을 간호사가 하자는 말. 다 쓴 장비를 모으는 해 없는 뒤 단계로
    - 새 값: **"쓴 기도 장비는 따로 모아 둡시다."**
- **5.4** `Make sure the mask seals well before we start.` — 시작하기 전에 마스크가 잘 밀착되는지 확인하세요.
  - 빈칸 [안전] fogs / slips / seals / leaks (정답 seals) — 「Make sure the mask leaks / slips / fogs well before we start」는 새거나 미끄러지게 하라는 거꾸로 된 지시
    - 새 값: answer `seals` · whistles / folds / seals / prints
  - decoy [안전] `the curtain closes` — 「Make sure the curtain closes well before we start」는 마스크 밀착 확인을 커튼 확인으로 바꿈
    - 새 값: `in the brochure`
  - icon [기타] `faceWorried` — faceWorried(걱정하는 얼굴)는 시작 전 확인과 뜻이 다름
    - 새 값: `check`
- **order** [기타] 새 상대는 마취 테크이고 「무엇을 준비할까요」라고 물음. 네 줄이 모두 마취간호사의 지시를 받는 말(「whenever you want it」)이라 상대와 맞지 않음
  - 1줄 "I'm on it, starting with the wall oxygen." → 새 값 {"en": "Let's start with the wall oxygen — can you turn it on?", "ko": "벽 산소부터 하죠. 틀어 주시겠어요?"}
  - 2줄 "It's flowing well, so I'll connect the circuit and bag to it." → 새 값 {"en": "It's flowing well, so let's connect the circuit and bag to it.", "ko": "잘 나오니 회로와 백을 거기에 연결합시다."}
  - 3줄 "With those connected, I'll squeeze the bag to check for leaks." → 새 값 {"en": "With those connected, squeeze the bag to check for leaks.", "ko": "연결했으니 백을 짜서 새는지 봐 주세요."}
  - 4줄 "No leaks, so high flow is ready whenever you want it." → 새 값 {"en": "No leaks, so I'll tell anesthesia it's all ready.", "ko": "새지 않으니 준비됐다고 마취과에 말할게요."}
  - why → 무엇부터 할지 답한 뒤 공급원을 켜고, 거기에 회로를 연결해 새는지 보고, 준비됐다고 알려요.

### 6. 저혈압·빈맥 초기
상대 마취간호사 · tagline 「I'm tied up at her airway — what are her numbers doing?」
- **6.0** `Pressure's falling and heart rate's climbing.` — 혈압은 떨어지고 심박수는 오르고 있어요.  (모양 FF→SF)
  - 오답1 [기타] "아나필락시스는 순환 변화로도 시작해요." — 오답 둘 다 일반 사실문. 정답과 같은 두 항목의 덜 안심되는 상태 보고로(방향은 말하지 않음)
    - 새 값: **"혈압과 심박수 알람이 함께 울리고 있어요."**
  - 빈칸 [안전] dipping / climbing / settling / stalling (정답 climbing) — dipping·settling·stalling을 넣으면 심박수가 떨어지거나 가라앉는다는 거꾸로 된 보고가 됨
    - 새 값: answer `climbing` · folding / climbing / printing / drying
- **6.1** (en이 바뀌는 문장, 사본은 옛 값) 새 en `I'll tell the surgeon — want me to open the fluids?` — 집도의에게는 제가 알릴게요. 수액을 열까요?
  - 피할 것 → 알릴 사람(집도의)을 바꾸는 말, 알리기를 수액 뒤로 미루는 말, 허락 없이 수액을 여는 말, 상대(마취간호사) 앞에서 「마취과」. 오답 둘 다 질문으로 끝내기
- **6.2** `Could this be the start of anaphylaxis?` — 이게 아나필락시스의 시작일 수 있을까요?  (모양 SS→SS)
  - 오답2 [정답 둘] "이게 아나필락시스의 시작인지 수치에 나올까요?" — 「이게 아나필락시스의 시작인지」를 통째로 품고 「수치에 나올까요」만 더한 물음(F-14 ①). 도움을 앞당기는 다른 물음으로
    - 새 값: **"이게 아나필락시스라면 누구를 더 부를까요?"**
- **6.3** `Let's check her blood pressure again.` — 그녀의 혈압을 다시 확인해요.  (모양 PF→PS)
  - 검토 A 값 → {"ko": "혈압을 다시 확인해요."}
  - 오답2 [안전] "그녀의 혈압은 자동으로도 재져요." — 「혈압은 자동으로도 재져요」는 다시 재지 않아도 된다는 말로 읽힘. 덜 안심되는 상태로 바꾸고, 검토 A가 정답 ko에서 뺀 「그녀의」도 뺌
    - 새 값: **"혈압이 여전히 낮아요."**
  - 빈칸 [안전] sugar / type / donor / pressure (정답 pressure) — blood sugar·blood type은 실제로 있는 검사라 확인 대상이 혈압에서 바뀜
    - 새 값: answer `pressure` · drive / orange / donor / pressure
  - decoy [안전] `her bed number` — 「Let's check her bed number again」은 확인 대상을 혈압에서 침대 번호로 바꿈
    - 새 값: `with a smile`
- **6.4** `This pattern fits early anaphylaxis until proven otherwise.` — 달리 밝혀지기 전까지는 이 양상이 초기 아나필락시스에 들어맞아요.  (모양 FS→SN)
  - 검토 A 값 → {"en": "This pattern fits early anaphylaxis — should I get the epi?", "chunks": ["This pattern fits", "early anaphylaxis", "— should I", "get the epi", "?"], "words": ["w-pattern", "w-fit", "w-anaphylaxis", "w-early", "w-epi"], "ko": "이 양상은 초기 아나필락시스와 맞아요, 에피를 가져올까요?", "why": "fits로 본 것이 어디에 맞는지만 말하고, 할 일은 should I로 물어요. 판단은 마취과에 남기면서 준비는 늦추지 않아요."}
  - 오답1 [기타] "초기 아나필락시스는 피부 증상이 가려져 늦게 눈에 띄기도 해요." — 새 en: 정답이 묻는 말로 바뀌어 명령·평서 오답이 모양으로 걸러짐. 본 것 + 묻는 말의 두 토막으로 맞춤
    - 새 값: **"이 양상이 처음 나온 때는 적었어요, 불러 드릴까요?"**
  - 오답2 [안전] "달리 밝혀지기 전까지는 이 양상을 시간순으로 계속 지켜봐요." — 「시간순으로 계속 지켜봐요」는 움직일 때에 지켜보기만 하자는 말. 에피를 가져온 다음의 말로
    - 새 값: **"에피를 가져왔어요, 라벨에 적힌 농도를 읽어 드릴까요?"**
  - tag [기타] `잠정 판단` — 새 en: 판단을 말하지 않고 할 일을 물음
    - 새 값: `준비 질문`
- **order** [기타] 새 상대가 「수치가 어때요」라고 묻는데 첫 줄 「저도 보여요」는 수치를 말하지 않음
  - 1줄 "I see it too, and I'm calling for an extra nurse." → 새 값 {"en": "Seventy systolic and falling, and her pulse is up to 130.", "ko": "수축기 70이고 내려가는 중이에요. 맥박은 130까지 올랐어요.", "note": "수치", "icon": "monitor"}
  - 2줄 "Until they arrive, tell me what you need opened." → 새 값 {"en": "With numbers like that, I'm calling for an extra nurse now.", "ko": "그런 수치라 지금 간호사를 한 명 더 부를게요.", "note": "호출", "icon": "pager"}
  - 3줄 "Fluids wide open, copy, I'm opening that line now." → 새 값 {"en": "Help's on the way, so tell me what you need opened.", "ko": "도움이 오고 있으니 열 것을 말씀해 주세요.", "note": "지시", "icon": "speech"}
  - 4줄 "It's running, and her latest pressure is still low." → 새 값 {"en": "Fluids wide open, copy — I'm opening that line now.", "ko": "수액 전개방, 알겠어요. 지금 그 라인을 열어요.", "note": "복창", "icon": "run"}
  - ko → 수치를 묻는 말에 답하기
  - why → 묻는 수치부터 말하고, 그 수치를 근거로 도움을 부른 뒤, 지시를 받아 복창하며 움직여요.

### 7. 기관지 경련 감시
상대 선임 순회간호사 · tagline 「Just checking on your room — is everything okay in here?」
- **7.0** `There's wheezing and rising airway pressures.` — 쌕쌕거림과 기도압 상승이 있어요.  (모양 FF→SF)
  - 오답1 [기타] "좁아진 기관지는 숨을 내쉬기 어려워요." — 오답 둘 다 일반 사실문. 정답과 같은 상태 보고 틀의 덜 안심되는 말로
    - 새 값: **"산소 포화도가 조금씩 내려가고 있어요."**
  - 빈칸 [안전] snoring / wheezing / hiccups / sneezing (정답 wheezing) — snoring은 마스크 환기 때 실제로 듣는 소리라 보고할 소견이 바뀜
    - 새 값: answer `wheezing` · clapping / wheezing / hiccups / sneezing
- **7.1** `It's getting hard to ventilate her.` — 환기시키기가 점점 힘들어지고 있어요.  (모양 FF→SF)
  - 오답1 [기타] "기관지 경련은 기도를 좁게 만들어요." — 오답 둘 다 일반 사실문. 정답과 같은 틀(점점 …고 있어요)의 덜 안심되는 상태로
    - 새 값: **"입술 색이 점점 파래지고 있어요."**
  - decoy [안전] `to position` — 「It's getting hard to position her」는 환기가 어렵다는 보고를 자세 잡기로 바꿈
    - 새 값: `to pronounce`
- **7.2** `This looks like bronchospasm, let's escalate.` — 기관지 경련 같아요, 단계를 높입시다.  (모양 PN→NN)
  - 검토 A 값 → {"ko": "기관지 경련 같아요, 대응 단계를 높입시다."}
  - 오답1 [안전] "단계를 높이기 전에 카트를 당깁시다." — 「단계를 높이기 전에 카트를 당깁시다」는 도움을 부르는 일을 카트 뒤로 미룸. 단계를 높인 다음의 기록으로
    - 새 값: **"단계를 높인 까닭을 함께 적어 둡시다."**
  - 오답2 [안전] "높인 단계의 응급 카트를 엽시다." — 「높인 단계의 응급 카트를 엽시다」는 뜻이 흐리고, 단계 높이기 대신 카트를 열자는 말로 읽힘. 높인 다음 역할을 나누는 말로
    - 새 값: **"높인 단계에 맞춰 각자 할 일을 나눕시다."**
- **7.3** `Her airway pressure keeps rising every breath.` — 그녀의 기도압이 숨쉴 때마다 계속 오르고 있어요.  (모양 FF→SF)
  - 검토 A 값 → {"ko": "환자의 기도압이 숨 쉴 때마다 계속 오르고 있어요."}
  - 오답1 [기타] "그녀의 기도압이 숨쉴 때마다 화면에 나타나고 있어요." — 오답 둘 다 화면·기록지의 사실문이고, 오답1은 23자로 길었음. 정답과 같은 틀의 덜 안심되는 상태로
    - 새 값: **"숨 쉴 때마다 쌕쌕거림이 더 길게 들리고 있어요."**
- **7.4** `Let's give a bronchodilator and call anesthesia.` — 기관지 확장제를 주고 마취과에 알립시다.  (모양 PP→NN)
  - 검토 A 값 → {"en": "Anesthesia wants a bronchodilator — can you bring one in?", "chunks": ["Anesthesia wants", "a bronchodilator", "— can you", "bring one in", "?"], "words": ["w-anesthesia", "w-bronchodilator", "w-bring"], "ko": "마취과가 기관지 확장제를 달라고 해요. 하나 가져다주시겠어요?", "why": "누가 무엇을 찾는지 먼저 말하면 동료가 되묻지 않고 움직여요. 어떤 약을 쓸지는 마취과가 정하고, 간호사는 그 요청을 전해요."}
  - 오답1 [안전] "확장제를 주는 회로 어댑터를 챙깁시다." — 「회로 어댑터를 챙깁시다」는 마취과에 알리는 일을 빼고 준비로 바꿈. 넣은 다음의 부탁으로
    - 새 값: **"마취과가 확장제를 넣었어요. 숨소리를 같이 들어 주시겠어요?"**
  - 오답2 [안전] "확장제를 주기 전에 함께 대조해 봅시다." — 「주기 전에 함께 대조해 봅시다」는 처치를 확인 뒤로 미룸. 가져온 다음의 부탁으로
    - 새 값: **"가져오신 확장제의 용량을 마취과에 다시 읽어 주시겠어요?"**
  - 빈칸 [기타] thank / photograph / call / badge (정답 call) — 새 en: 정답 call이 문장에 없음
    - 새 값: answer `bring` · tape / paint / bring / steam
  - decoy [안전] `Let's label` — 「Let's label a bronchodilator …」는 처치를 라벨 붙이기로 바꿈. 새 en에는 Let's 자리도 없음
    - 새 값: `a bookshelf`
  - tag [기타] `처치 제안` — 새 en: 처치를 제안하지 않고 마취과가 찾는 약을 부탁함
    - 새 값: `약 요청`
- **order** [안전] 새 상대는 방을 들여다본 선임 간호사인데 「들으신 것과 맞아요」·「약 이름을 말씀하시면」이라고 마취과 의사에게 하는 말을 함. 약을 정할 사람이 바뀌고, 환자가 나쁘다는 답이 첫 줄에 없음
  - 1줄 "Yes, the peak pressure on the screen matches what you hear." → 새 값 {"en": "No, she's wheezing and her airway pressure keeps climbing.", "ko": "아니요, 쌕쌕거리고 기도압이 계속 올라요.", "note": "상태", "icon": "siren"}
  - 2줄 "I'm calling for more hands because of that." → 새 값 {"en": "Anesthesia's working on that now, and they need more hands.", "ko": "마취과가 지금 그걸 보고 있고 손이 더 필요해요."}
  - 3줄 "Once that call's made, I'll bring the cart with the inhaled meds." → 새 값 {"en": "Since they're short on hands, could you bring the inhaled meds cart?", "ko": "손이 부족하니 흡입약 카트를 가져다주시겠어요?", "note": "부탁"}
  - 4줄 "Cart's here, so name the drug and I'll read it back." → 새 값 {"en": "When you're back, I'll read back whatever drug they name.", "ko": "돌아오시면 마취과가 말하는 약을 제가 복창할게요."}
  - ko → 방 상황을 묻는 말에 답하기
  - why → 괜찮지 않다고 먼저 말하고, 손이 필요하다고 한 뒤, 가져올 것을 부탁하고, 약 이름은 복창하겠다고 해요.

### 8. 원인 물질 중단
상대 신규 순회간호사 · tagline 「She turned red right after that bag went up, and anesthesia knows — what do I do?」
- **8.0** `Stop whatever we just started.` — 방금 시작한 건 뭐든 중단하세요.  (모양 PN→SN)
  - 오답1 [안전] "중단하게 방금 연 줄을 짚으세요." — 「중단하게 방금 연 줄을 짚으세요」는 멈출 순간에 줄만 짚게 함. 중단한 뒤에도 정맥로를 지키는 참인 말로(검토 A §0 F9)
    - 새 값: **"중단해도 정맥로는 빼지 마세요."**
  - why [안전] `whatever we just started는 이름을 따지기 전에 방금 것부터 멈추라는 말이에요.` — whatever를 정맥로까지 빼라는 말로 읽을 수 있음. 약만 멈추고 정맥로는 지킨다는 단서를 넣음. 값은 검토 A §5-4와 같음
    - 새 값: `whatever we just started는 이름을 따지기 전에 방금 것부터 멈추라는 말이에요. 멈추는 것은 약이고, 정맥로는 그대로 지켜요.`
- **8.1** (en이 바뀌는 문장, 사본은 옛 값) 새 en `Clamp the antibiotic and swap the IV tubing.` — 항생제를 잠그고 수액 세트를 교체하세요.
  - 피할 것 → 정맥로를 빼거나 새로 잡는 말, 항생제를 늦추거나 다시 여는 말, 8.0 새 오답 「정맥로는 빼지 마세요」·「중단한 백은 버리지 말고 남기세요」와 겹치는 말, 8.3과 같은 행동
- **8.2** `Remove any latex from contact too.` — 라텍스도 접촉에서 모두 제거하세요.  (모양 PN→SN)
  - 검토 A 값 → {"ko": "환자에게 닿는 라텍스도 모두 치우세요."}
  - 오답1 [안전] "제거하는 라텍스를 서랍까지 살피세요." — 「제거하는 라텍스를 서랍까지 살피세요」는 치우기를 살피기로 바꾸고 뜻도 흐림. 대신 쓸 물품을 곁에 두는 말로
    - 새 값: **"라텍스 없는 물품을 손 가까이 두세요."**
  - decoy [안전] `from the inventory` — 「Remove any latex from the inventory too」는 환자에게 닿은 라텍스 대신 재고를 치우라는 말
    - 새 값: `with a ruler`
- **8.3** `Switch to a fresh IV line immediately.` — 즉시 새 정맥 라인으로 바꾸세요.  (모양 PN→NS)
  - 검토 A 값 → {"en": "Leave her IV line in, and switch only the tubing.", "chunks": ["Leave", "her IV line in", ", and switch", "only the tubing", "."], "words": ["w-switch", "w-iv", "w-line"], "ko": "정맥 라인은 그대로 두고 수액 세트만 바꾸세요.", "why": "바꾸는 것은 약이 남아 있는 수액 세트예요. 정맥로까지 빼면 에피와 수액이 들어갈 길을 잃어요."}
  - 오답1 [안전] "바꾸는 새 라인의 공기를 빼세요." — 「바꾸는 새 라인의 공기를 빼세요」의 「새 라인」은 정맥로를 새로 잡는 말로 읽힘. 세트로 바꾸고 바꾼 뒤의 일로
    - 새 값: **"바꾼 세트에는 연결한 날짜를 붙이세요."**
  - 오답2 [안전] "바꾼 라인에는 날짜를 붙이세요." — 「바꾼 라인」도 정맥로를 바꿨다는 말로 읽힘. 세트를 잇는 세부로
    - 새 값: **"새 세트는 공기를 모두 빼고 연결하세요."**
  - 빈칸 [안전] suture / phone / laundry / IV (정답 IV) — 새 en: 「Leave her suture line in」의 suture line은 실제로 쓰는 말이라 그대로 둘 것이 정맥로에서 바뀜
    - 새 값: answer `IV` · fishing / phone / laundry / IV
  - decoy [기타] `a fresh pillowcase` — 새 en: `fresh`가 없어져 `a fresh pillowcase`가 어느 자리에서도 겉돎
    - 새 값: `the pillowcase`
  - icon [기타] `gear` — 새 en: 지킨다는 뜻에 맞춤
    - 새 값: `lock`
  - tag [안전] `라인 새로` — 「라인 새로」는 정맥로를 새로 잡으라는 뜻. 지키는 것이 정맥로임(검토 A §0 F9)
    - 새 값: `라인 유지`
- **8.4** `Take any latex gloves out of the room now.` — 라텍스 장갑은 지금 방에서 모두 치우세요.  (모양 PN→SN)
  - 오답1 [안전] "치우는 장갑이 더 있는지 지금 서랍을 여세요." — 「치우는 장갑이 더 있는지 지금 서랍을 여세요」는 치우기를 찾기로 바꿈. 치운 다음에도 맞는 해 없는 세부로
    - 새 값: **"라텍스 장갑을 만진 사람은 손을 닦으세요."**
  - decoy [안전] `Count` — 「Count any latex gloves … now」는 치우기를 개수 세기로 바꿈
    - 새 값: `Paint`
- **order** [안전] 2·3줄이 「fresh line / new line」이라 정맥로를 새로 잡으라는 말로 들림. 정맥로는 지키고 수액 세트만 바꾸는 것이 맞음(검토 A §0 F9). 새 상대의 「뭘 하죠?」에도 답함
  - 1줄 "Stopping it now, I'm clamping the antibiotic line." → 새 값 {"en": "Clamp that antibiotic bag first — don't let any more run in.", "ko": "그 항생제 백부터 잠그세요. 더 들어가면 안 돼요."}
  - 2줄 "With that clamped, I'll set up a fresh line for you." → 새 값 {"en": "Good, it's clamped — now swap the tubing but keep her IV in.", "ko": "네, 잠겼어요. 이제 수액 세트를 바꾸되 정맥로는 두세요."}
  - 3줄 "Once the new line's running, I'll set the old bag aside." → 새 값 {"en": "With clean tubing on, take any latex off her skin too.", "ko": "새 세트를 달았으니 피부에 닿은 라텍스도 치우세요.", "note": "라텍스", "icon": "shield"}
  - 4줄 "Done, the bag's labeled and kept for the workup." → 새 값 {"en": "Once the latex is off, save that clamped bag for the workup.", "ko": "라텍스를 치웠으면 잠근 백은 검사용으로 남기세요.", "note": "보관", "icon": "pushpin"}
  - why → 들어가는 것부터 막고, 정맥로는 둔 채 세트만 바꾸고, 닿은 라텍스를 치운 뒤, 백을 검사용으로 남겨요.

### 9. 항생제 유발 반응
상대 마취과 의사 · tagline 「She was fine a minute ago — what went in right before this?」
- **9.0** `The timing points to the antibiotic.` — 시간 관계가 항생제를 가리켜요.
  - 검토 A 값 → {"ko": "시점을 보면 항생제가 의심돼요."}
- **9.1** (en이 바뀌는 문장, 사본은 옛 값) 새 en `I'm stopping the infusion and noting the dose and time.` — 주입을 멈추고 용량과 시각을 기록할게요.
  - 피할 것 → 주입을 줄이거나 이어 가는 말, 기록만 남기고 중단을 뺀 말, 의사 앞에서 「마취과」. 오답도 약속(「~ㄹ게요」)으로. order 2줄이 같은 행동이라 그 말을 오답으로 쓰지 않기
- **9.2** (en이 바뀌는 문장, 사본은 옛 값) 새 en `Should we start the anaphylaxis pathway?` — 아나필락시스 대응 경로를 시작할까요?
  - 피할 것 → 경로를 검사·확진 뒤로 미루는 물음, 간호사가 시작을 정하는 평서문. 오답 둘 다 질문으로. order 4줄이 같은 물음. `the warming protocol`처럼 실제로 있는 다른 절차 이름의 decoy
- **9.3** `Write down exactly when the reaction began.` — 반응이 정확히 언제 시작됐는지 적어 두세요.  (모양 SP→SS)
  - 검토 A 값 → {"en": "I'm writing down exactly when the reaction began.", "chunks": ["I'm writing down", "exactly when", "the reaction began", "."], "words": ["w-write", "w-reaction", "w-begin"], "ko": "반응이 정확히 언제 시작됐는지 적고 있어요.", "why": "exactly when으로 대략이 아니라 정확한 시각을 남긴다고 알려요. 적는 사람이 있으면 의사는 치료에 집중할 수 있어요."}
  - 오답1 [기타] "반응이 정확히 언제 시작됐는지 말해 주세요." — 새 en: 정답이 「~고 있어요」로 바뀌어 「말해 주세요」가 모양으로 걸러짐
    - 새 값: **"반응이 처음 보인 화면의 활력을 뽑고 있어요."**
  - 오답2 [기타] "반응이 처음 보인 화면의 활력을 뽑아 두세요." — 새 en: 위와 같음. 「뽑아 두세요」를 하고 있는 다른 일로
    - 새 값: **"반응 전에 넣은 약병을 모으고 있어요."**
  - 빈칸 [안전] began / ended / moved / faded (정답 began) — 「when the reaction ended / faded」는 시작 시각을 끝난 시각으로 바꾸고, 반응이 끝났다는 잘못된 안심을 줌
    - 새 값: answer `began` · began / rhymed / parked / froze
- **9.4** `This antibiotic is the most likely cause.` — 이 항생제가 가장 유력한 원인이에요.  (모양 FF→SN)
  - 검토 A 값 → {"en": "Do you think this antibiotic is the most likely cause?", "chunks": ["Do you think", "this antibiotic", "is the most likely", "cause", "?"], "words": ["w-antibiotic", "w-likely", "w-cause"], "ko": "이 항생제가 가장 유력한 원인이라고 보세요?", "why": "Do you think로 원인 판단을 의사에게 물어요. 간호사는 시간 관계를 알리고, 확정은 나중 평가에서 해요."}
  - 오답1 [기타] "원인은 알레르기 검사로 확정해요." — 새 en: 정답이 묻는 말로 바뀌어 명령·평서 오답이 모양으로 걸러짐. 원래 오답은 둘 다 사실문이기도 함
    - 새 값: **"이 항생제 반응이 검사로 가려진다고 보세요?"**
  - 오답2 [기타] "반응이 난 약은 앞으로 피할 대상이에요." — 새 en: 정답이 묻는 말로 바뀌어 명령·평서 오답이 모양으로 걸러짐. 원래 오답은 둘 다 사실문이기도 함
    - 새 값: **"이 항생제를 알레르기 목록에 올려야 한다고 보세요?"**
  - tag [기타] `원인 판단` — 새 en: 원인을 판단하지 않고 의사에게 물음
    - 새 값: `원인 질문`
- **order** [기타] 새 상대가 「바로 전에 뭐가 들어갔나요」라고 묻는데 첫 줄 「Agreed, …」는 동의하는 말이라 답이 아님
  - 1줄 "Agreed, the cefazolin is off and disconnected." → 새 값 {"en": "The cefazolin — it started just before she turned red.", "ko": "세파졸린이요. 붉어지기 바로 전에 들어갔어요.", "note": "답", "icon": "calendar"}
  - 2줄 "With it off, I'm getting extra staff and the code cart." → 새 값 {"en": "It's off now, clamped and disconnected from her line.", "ko": "지금은 잠그고 라인에서 분리했어요.", "note": "중단", "icon": "cross"}
  - 3줄 "Both are coming, so give me your next order." → 새 값 {"en": "With it off, I'm calling for extra staff and the code cart.", "ko": "껐으니 추가 인력과 응급 카트를 부를게요.", "note": "호출", "icon": "pager"}
  - 4줄 "Copy, and I'm writing that order down with the time." → 새 값 {"en": "While they're coming, tell me what you need drawn up.", "ko": "오는 동안 뽑아 둘 약을 말씀해 주세요.", "note": "지시", "icon": "speech"}
  - ko → 무엇이 들어갔는지 답하기
  - why → 들어간 약을 먼저 답하고, 껐다고 알린 뒤, 도움을 부르고, 오는 동안 지시를 받아요.

### 10. 근이완제 반응
상대 신규 순회간호사 · tagline 「Anesthesia thinks it was the muscle relaxant — can that really do this?」
- **10.0** `NMBAs are a leading cause of OR anaphylaxis.` — 근이완제는 수술실 아나필락시스의 주된 원인이에요.  (모양 FF→SF)
  - 오답1 [기타] "수술포 아래의 발진은 늦게 눈에 띄는 소견이에요." — 오답 둘 다 일반 사실문. 정답과 같은 틀(근이완제는 … 이에요)의 장면 속 사실로
    - 새 값: **"근이완제는 방금 삽관하면서 함께 준 약이에요."**
- **10.1** `Onset right after induction fits the picture.` — 유도 직후 발현은 이 양상과 들어맞아요.  (모양 FF→FS)
  - 검토 A 값 → {"ko": "유도 직후에 시작된 점이 이 양상과 들어맞아요."}
  - 오답2 [기타] "유도 시각은 기록지에서 찾아져요." — 오답 둘 다 사실문이고, 새 ko(20자)에는 15자가 너무 짧아 V20에 걸림. 같은 틀에서 다른 근거를 대는 말로
    - 새 값: **"떨어진 혈압이 이 양상과 잘 어울려요."**
  - 빈칸 [안전] recovery / induction / closure / admission (정답 induction) — 「Onset right after recovery / closure / admission」은 발현 시점을 바꿈
    - 새 값: answer `induction` · gauze / induction / signage / paperwork
- **10.2** `Document which relaxant and the exact time.` — 어떤 이완제였는지와 정확한 시각을 기록하세요.
  - 빈칸 [안전] rough / exact / usual / planned (정답 exact) — 「the rough / usual / planned time」은 정확한 시각 대신 어림값·예정 시각을 적으라는 지시가 됨
    - 새 값: answer `exact` · noisy / exact / wrinkled / salty
- **10.3** `This reaction started right after we gave rocuronium.` — 로쿠로늄을 준 직후 이 반응이 시작됐어요.  (모양 FF→FS)
  - 오답2 [기타] "투여한 약은 차례대로 적혀 있어요." — 오답 둘 다 사실문. 정답과 같은 과거 보고 틀의 해 없는 세부로
    - 새 값: **"로쿠로늄 약병은 버리지 않고 뒀어요."**
  - decoy [안전] `we weighed her` — 「This reaction started right after we weighed her」는 반응이 시작된 때를 바꿔 의심할 원인을 놓치게 함
    - 새 값: `on the invoice`
- **order** [기타] 새 상대는 「근이완제가 정말 이럴 수 있나요」라고 묻는 신규 간호사인데 네 줄이 지시하는 의사에게 답하는 말임
  - 1줄 "Yes, it went in just before her pressure changed." → 새 값 {"en": "Yes, they can — and hers went in just before her pressure fell.", "ko": "네, 그럴 수 있어요. 혈압이 떨어지기 직전에 들어갔어요.", "note": "답"}
  - 2줄 "That's enough for me to call for help now." → 새 값 {"en": "That's reason enough for more help, so I'm calling now.", "ko": "그 정도면 도움이 더 필요하니 지금 부를게요."}
  - 3줄 "Help's on the way, and I'll be the recorder." → 새 값 {"en": "Help's on the way — write down the drug and exact time.", "ko": "도움이 오고 있어요. 약과 정확한 시각을 적어 주세요.", "note": "기록"}
  - 4줄 "As recorder, I'll read each drug and time back to you." → 새 값 {"en": "Then read it back to me so we know it matches.", "ko": "그다음 맞는지 알 수 있게 제게 되읽어 주세요."}
  - why → 그럴 수 있다고 답하며 투여 시점을 대고, 도움을 부른 뒤, 기록을 맡기고, 적은 것을 되읽어 맞춰요.

### 11. 조영제·라텍스 감별
상대 마취과 의사 · tagline 「None of my drugs explain this — what else could it be?」
- **11.0** `Was it the contrast or a latex exposure?` — 조영제 때문일까요, 라텍스 노출 때문일까요?  (모양 SS→SS)
  - 오답2 [정답 둘] "조영제인지 라텍스인지 검사로 가려질까요?" — 「조영제인지 라텍스인지」를 통째로 품고 「검사로」만 더한 물음(F-14 ①). 묻는 것을 흔한 정도로 바꿈
    - 새 값: **"조영제와 라텍스 가운데 더 흔한 쪽이 있을까요?"**
  - decoy [안전] `the tourniquet` — 「Was it the tourniquet or a latex exposure?」는 따질 원인 하나를 지혈대로 바꿈
    - 새 값: `the wallpaper`
- **11.1** `Latex reactions often build more slowly.` — 라텍스 반응은 대개 더 느리게 진행돼요.  (모양 FF→SF)
  - 오답1 [기타] "라텍스 반응은 대개 피부 접촉에서 시작돼요." — 오답 둘 다 사실문. 「대개 피부 접촉에서 시작돼요」는 점막 접촉·흡입도 큰 경로라 사실도 의심스러움. 덜 안심되는 장면 상태로
    - 새 값: **"라텍스 장갑을 낀 팀원이 곁에 있어요."**
- **11.2** `Let's remove latex and note the contrast timing.` — 라텍스를 제거하고 조영제 투여 시각을 기록해요.  (모양 SS→NS)
  - 오답1 [정답 둘] "라텍스를 제거하고 대신 쓸 물품을 바로 꺼내요." — 앞 절 「라텍스를 제거하고」가 정답과 같은 말·같은 행동. 치운 다음의 일만 남김
    - 새 값: **"라텍스를 치운 자리에 쓸 물품을 바로 꺼내요."**
- **11.3** `Contrast reactions usually happen much faster.` — 조영제 반응은 대개 훨씬 빠르게 일어나요.  (모양 FF→FS)
  - 검토 A 값 → {"en": "Can a contrast reaction happen this fast?", "chunks": ["Can", "a contrast reaction", "happen", "this fast", "?"], "words": ["w-contrast", "w-reaction", "w-happen", "w-fast"], "ko": "조영제 반응이 이렇게 빨리 일어나기도 하나요?", "why": "Can…?으로 단정하지 않고 의사에게 물어요. 빠르기만으로 라텍스와 가려낼 수는 없어서 노출 시각도 함께 봐요."}
  - 오답1 [기타] "조영제 반응에도 두드러기가 나타나요." — 새 en: 정답이 묻는 말로 바뀌어 명령·평서 오답이 모양으로 걸러짐. 원래 오답은 둘 다 사실문이기도 함
    - 새 값: **"조영제 반응에도 두드러기가 흔히 나타나나요?"**
  - 오답2 [기타] "조영제 종류와 주입 때는 기록지에 적혀요." — 새 en: 정답이 묻는 말로 바뀌어 명령·평서 오답이 모양으로 걸러짐. 장면 상태를 묻는 말로
    - 새 값: **"조영제는 지금 모두 주입된 상태인가요?"**
  - 빈칸 [기타] faster / cheaper / quieter / cleaner (정답 faster) — 새 en: 정답 faster가 문장에 없음
    - 새 값: answer `happen` · happen / rhyme / dance / park
  - decoy [기타] `usually sound` — 새 en: `usually sound`가 들어갈 자리가 없음
    - 새 값: `a contrast brochure`
  - tag [기타] `속도 대비` — 새 en: 견주지 않고 물음
    - 새 값: `속도 질문`
- **order** [기타] 새 상대가 「또 무엇일 수 있나요」라고 묻는데 첫 줄은 후보를 말하지 않고, 3줄은 원인 비교를 간호사가 맡음
  - 1줄 "Okay, first I'm swapping out anything with latex." → 새 값 {"en": "It could be the contrast, or the latex in the gloves.", "ko": "조영제거나 장갑의 라텍스일 수 있어요.", "note": "후보", "icon": "magnify"}
  - 2줄 "While I swap, the recorder can pull the contrast time." → 새 값 {"en": "In case it's those gloves, I'm taking all latex away now.", "ko": "그 장갑 때문일 수 있으니 지금 라텍스를 모두 치울게요.", "note": "제거", "icon": "shield"}
  - 3줄 "I'll compare that time with when the gloves touched her." → 새 값 {"en": "With the latex gone, I'll look up the contrast time.", "ko": "라텍스는 치웠으니 조영제 시각을 찾아볼게요.", "note": "시각", "icon": "calendar"}
  - 4줄 "Comparing them, the contrast went in just before the rash." → 새 값 {"en": "Here it is — the contrast went in just before the rash.", "ko": "여기 있어요. 발진 바로 전에 조영제가 들어갔어요."}
  - why → 의심할 두 가지를 답하고, 라텍스부터 치운 뒤, 조영제 시각을 찾아 그대로 알려요. 원인 판단은 마취과가 해요.

### 12. 중증도 등급 사정
상대 마취간호사 · tagline 「My hands are full — can you read me the grading off the card?」
- **12.0** `Grade one is skin only, grade three is life-threatening.` — 1등급은 피부만, 3등급은 생명을 위협해요.  (모양 FF→SF)
  - 오답1 [기타] "등급을 나누는 기준표는 병원 지침에 실려요." — 오답 둘 다 등급에 관한 사실문. 등급 숫자를 건드리지 않고 카드를 읽는 장면의 덜 안심되는 상태로
    - 새 값: **"카드 아래쪽 글자가 조금 지워져 있어요."**
- **12.1** (en이 바뀌는 문장, 사본은 옛 값) 새 en `She has severe hypotension, so this is at least grade three.` — 심한 저혈압이 있으니 최소 3등급이에요.
  - 피할 것 → 등급 숫자 바꾸기, 「심한」을 뺀 「저혈압이니 3등급」(틀린 기준), severe 자리의 mild·low, 저혈압을 다른 지표로 바꾸기, 「기다렸다 다시 매기자」
- **12.2** `The grade drives the epi dose and route.` — 등급이 에피 용량과 경로를 결정해요.
  - 검토 A 값 → {"ko": "등급에 따라 에피 용량과 경로가 달라져요."}
  - 빈칸 [안전] cancels / drives / hides / erases (정답 drives) — 「The grade cancels the epi dose and route」는 에피를 취소하라는 말로 읽힘. hides·erases도 용량을 없애는 뜻
    - 새 값: answer `drives` · polishes / drives / decorates / photographs
  - why [기타] `drives는 여기서 '좌우하다'라는 뜻의 동사예요.` — 등급이 용량과 경로를 정한다고만 하면 카드를 읽는 간호사가 정하는 것으로 들림(§0 F3). 값은 검토 A §5-4와 같음
    - 새 값: `drives는 여기서 '좌우하다'라는 뜻이에요. 등급에 맞춰 용량과 경로를 정하는 사람은 마취과예요.`
- **12.3** `Let's grade this reaction before we treat it.` — 치료하기 전에 이 반응의 등급을 매겨요.  (모양 PP→SN)
  - 검토 A 값 → {"en": "I'll keep reading the grades while you treat the reaction.", "chunks": ["I'll keep reading", "the grades", "while you treat", "the reaction", "."], "words": ["w-grade", "w-reaction", "w-treat"], "ko": "치료하시는 동안 등급을 계속 읽을게요.", "why": "while you treat으로 읽는 일과 치료가 동시에 간다고 말해요. 아나필락시스가 의심되면 등급이 정해지기 전이라도 치료를 시작해요."}
  - 오답1 [기타] "등급을 매길 때 볼 피부를 지금 드러내요." — 앞 단계 「볼 피부를 지금 드러내요」. 새 en의 「~할게요」 꼴로, 치료와 함께 가는 다른 일로
    - 새 값: **"치료하시는 동안 피부 변화를 불러 드릴게요."**
  - 오답2 [기타] "치료에 쓸 카트를 방 안으로 옮겨요." — 앞 단계 「카트를 방 안으로 옮겨요」. 등급이 정해진 다음의 일로
    - 새 값: **"정하신 등급은 기록지에 남겨 둘게요."**
  - 빈칸 [기타] grade / photograph / rename / dispute (정답 grade) — 새 en: grade가 grades로 바뀌어 정답이 문장에 없음
    - 새 값: answer `grades` · grades / lyrics / recipes / coupons
  - decoy [기타] `print it` — 새 en: `print it`이 들어갈 자리가 없음
    - 새 값: `the menu`
  - icon [기타] `pencil` — 새 en: 적는 일이 아니라 카드를 읽는 일
    - 새 값: `board`
  - tag [안전] `사정 제안` — 「사정 제안」은 치료보다 등급을 먼저 매기자는 옛 en의 뜻(검토 A §0 F4)
    - 새 값: `등급 읽기`
- **order** [기타] 새 상대가 카드를 읽어 달라고 하는데 네 줄에 카드 내용이 없음
  - 1줄 "Sure, here's what I see: hives and low pressure." → 새 값 {"en": "Sure, from the top: grade one is skin signs only.", "ko": "네, 위에서부터요. 1등급은 피부 증상만 있어요.", "note": "1등급", "icon": "board"}
  - 2줄 "Besides those, I haven't heard any wheeze from here." → 새 값 {"en": "Then grade two: pressure or heart rate changes, not yet life-threatening.", "ko": "다음 2등급은 혈압이나 심박수가 변하지만 생명을 위협하진 않아요.", "note": "2등급", "icon": "monitor"}
  - 3줄 "Given all that, what grade would you call it?" → 새 값 {"en": "Grade three is life-threatening, like collapse or severe bronchospasm.", "ko": "3등급은 허탈이나 심한 기관지 경련처럼 생명을 위협해요.", "note": "3등급", "icon": "siren"}
  - 4줄 "I'll chart the grade you give, with the time." → 새 값 {"en": "Last, grade four is cardiac arrest — which one is she?", "ko": "마지막 4등급은 심정지예요. 환자는 몇 등급인가요?", "note": "질문", "icon": "speech"}
  - ko → 등급 카드 읽어 주기
  - why → 카드를 위에서부터 차례로 읽고, 몇 등급인지는 마취간호사에게 물어요.

### 13. 수액 부하 대응
상대 동료 간호사 · tagline 「Anesthesia wants fluids in fast — how can I help?」
- **13.0** `Run both IVs wide open.` — 두 정맥 라인 모두 완전히 열어 흘려보내세요.  (모양 PN→NN)
  - 오답1 [안전] "열기 좋게 두 라인의 조절기를 앞으로 빼세요." — 「열기 좋게 조절기를 앞으로 빼세요」는 여는 일을 준비로 미룸. 흘려보내면서 양을 알리는 뒤 단계로
    - 새 값: **"두 라인으로 보낸 양을 백마다 부르세요."**
- **13.1** `She may need liters, not milliliters.` — 밀리리터가 아니라 리터 단위가 필요할 수도 있어요.  (모양 FF→SF)
  - 오답1 [기타] "들어간 수액의 양은 백마다 따로 더해 볼 수 있어요." — 오답 둘 다 사실문. 정답과 같은 틀(필요할 수도 있어요)의 장비 세부로
    - 새 값: **"수액을 데울 기계가 하나 더 필요할 수도 있어요."**
- **13.2** (en이 바뀌는 문장, 사본은 옛 값) 새 en `Squeeze the bags and get pressure bags ready.` — 백을 짜고 가압백을 준비하세요.
  - 피할 것 → bags가 두 번 나오므로 빈칸 정답은 Squeeze나 pressure로, pressure 자리의 blood·suction, 조절기를 잠그거나 짜기를 멈추는 말, 13.0·13.4(라인 열기)와 같은 행동
- **13.4** `Keep both fluid lines running wide open.` — 두 수액 라인 모두 완전히 열어 두세요.
  - 빈칸 [안전] fluid / gas / suction / cable (정답 fluid) — 「Keep both gas lines running wide open」은 마취 가스를 끝까지 여는 지시, suction도 수액 대신 흡인을 여는 말
    - 새 값: answer `fluid` · fluid / phone / ribbon / cable
  - decoy [안전] `Keep both suction hoses` — 「Keep both suction hoses running wide open」은 수액 대신 흡인기를 열라는 말
    - 새 값: `Keep both paper clips`
- **order** [기타] 새 상대가 「어떻게 도울까요」라고 묻는데 네 줄이 모두 혼자 하는 일이라 도울 일을 말하지 않음
  - 1줄 "Wide open on both, starting with the left." → 새 값 {"en": "Open the left IV all the way while I open the right.", "ko": "왼쪽 라인을 끝까지 열어 주세요. 저는 오른쪽을 열게요.", "note": "개방"}
  - 2줄 "Left is running, so I'm opening the right one." → 새 값 {"en": "Now that both are flowing, put pressure bags on them.", "ko": "이제 둘 다 흐르니 압력백을 씌워 주세요.", "note": "가압"}
  - 3줄 "Now that both flow, I'll put pressure bags on them." → 새 값 {"en": "With those squeezing, get the next two bags ready to hang.", "ko": "압력이 걸렸으니 다음 백 두 개를 준비해 주세요.", "note": "다음 백", "icon": "pushpin"}
  - 4줄 "With the bags squeezing, I'll call out volumes as they finish." → 새 값 {"en": "As you hang each of those two, I'll call out the total to anesthesia.", "ko": "그 두 백을 걸 때마다 제가 마취과에 총량을 알릴게요."}
  - why → 두 라인을 나눠 열고, 흐르는 백에 압력을 걸고, 이어서 걸 백을 준비시킨 뒤, 들어간 양을 알려요.

### 14. 이상성 반응 감시
상대 신규 회복실간호사 · tagline 「She looks great now — can I start her discharge paperwork?」
- **14.0** `A second wave can hit hours later.` — 두 번째 파동이 몇 시간 뒤에 닥칠 수 있어요.  (모양 SF→SF)
  - 검토 A 값 → {"ko": "반응이 몇 시간 뒤에 다시 올 수 있어요."}
  - 오답1 [정답 둘] "두 번째 파동은 회복실에서도 올 수 있어요." — 「회복실에서도 올 수 있어요」는 정답의 일부(다시 올 수 있음)를 장소만 바꿔 말한 참인 말(F-14 ②). 새 ko에 없는 「두 번째 파동」도 오답에만 남음
    - 새 값: **"지금은 약 덕분에 좋아 보일 수 있어요."**
  - 오답2 [기타] "회복실에서는 환자가 직접 증상을 말해요." — 새 ko(16자)에는 두 오답이 모두 길고, 환자·증상·말해 어간이 몰려 있음. 참인 다른 사실로
    - 새 값: **"처음 반응이 심할수록 더 오래 지켜봐요."**
- **14.1** `Keep her monitored and don't rush the discharge.` — 계속 감시하고 퇴실을 서두르지 마세요.  (모양 SN→SN)
  - 오답1 [정답 둘] "계속 감시하며 새 증상은 말씀하게 하세요." — 「계속 감시하며」가 정답의 앞 절 그대로이고, 증상을 말하게 하기도 맞는 일(order 2줄). 감시 중의 해 없는 세부로
    - 새 값: **"감시 중에는 침상 난간을 올리세요."**
  - 빈칸 [정답 둘] paperwork / cleaning / discharge / dressing (정답 discharge) — 새 tagline이 퇴실 서류(discharge paperwork)를 묻고 있어 「don't rush the paperwork」가 그대로 맞음
    - 새 값: answer `discharge` · curtains / cleaning / discharge / dressing
- **14.2** `Have epi and fluids stay at the bedside.` — 에피와 수액을 침상 곁에 두세요.  (모양 NP→SS)
  - 검토 A 값 → {"ko": "에피와 수액을 침상 곁에 계속 두세요."}
  - 오답1 [기타] "곁에 둔 수액의 기간을 보세요." — 「수액의 기간」은 우리말로 뜻이 서지 않음
    - 새 값: **"곁에 둔 수액의 유효 기간을 보세요."**
  - decoy [안전] `and linens stay` — 「Have epi and linens stay at the bedside」는 곁에 둘 수액을 침구로 바꿈(나열 항목 바꾸기)
    - 새 값: `in silence`
- **14.3** `Biphasic reactions can happen even after she looks fine.` — 이상성 반응은 좋아 보인 뒤에도 일어날 수 있어요.  (모양 FF→FS)
  - 검토 A 값 → {"ko": "이상성(두 단계) 반응은 좋아 보인 뒤에도 일어날 수 있어요."}
  - 오답1 [기타] "이상성 반응은 첫 반응과 다른 모습일 수도 있어요." — 새 ko: 정답이 「이상성(두 단계)」로 바뀌어 풀이 없는 「이상성」이 모양으로 걸러짐. 표기를 맞춤
    - 새 값: **"이상성(두 단계) 반응은 첫 반응과 다른 모습일 수도 있어요."**
  - 오답2 [기타] "환자분께는 다시 살펴야 할 증상을 설명할 수 있어요." — 오답 둘 다 사실문. 정답과 같은 틀(~ㄹ 수 있어요)의 덜 안심되는 상태로
    - 새 값: **"아직도 목이 조이는 느낌이 조금 남아 있을 수 있어요."**
- **order** [안전] 새 상대가 「퇴실 서류를 시작해도 되나요」라고 묻는데 첫 줄 「Agreed」는 퇴실에 동의하는 말로 들림. 검토 A §5-5의 값에서 4줄만 `any of them`을 `any of those three`로 다듬음(3·4줄을 바꿔 읽어도 자연스러워서)
  - 1줄 "Agreed, I'll keep her on the monitor right here." → 새 값 {"en": "Not yet — keep her on the monitor, because it can come back.", "ko": "아직이요, 반응이 다시 올 수 있으니 모니터를 계속 달아 두세요."}
  - 2줄 "While she's on it, I'll tell her which symptoms to report." → 새 값 {"en": "While she's on it, tell her which symptoms to report.", "ko": "달아 둔 동안 알려야 할 증상을 환자에게 말해 주세요."}
  - 4줄 "If she mentions any of them, I'll tell you at once." → 새 값 {"en": "If she mentions any of those three, call anesthesia right away.", "ko": "그 셋 중 하나라도 말하면 바로 마취과에 연락하세요.", "note": "연락"}
  - why → 좋아 보여도 퇴실 준비로 넘어가지 않고 감시부터 이어 둬요. 알릴 증상을 환자에게 말해 두고, 퇴실 시점은 병원 기준과 마취과 지시를 따라요.

### 15. 아나필락시스 쇼크
상대 동료 간호사 · tagline 「I'm here for your break — what's going on in here?」
- **15.0** (en이 바뀌는 문장, 사본은 옛 값) 새 en `Anesthesia says it's anaphylactic shock — get the epi drawn.` — 마취과에서 아나필락시스 쇼크라고 해요. 에피를 뽑아 두세요.
  - 피할 것 → 간호사가 쇼크를 선언하는 말, 다른 쇼크 이름(septic·cardiogenic), 에피를 다른 약으로, 용량·농도 숫자, 뽑기를 준비 동작으로 미루는 위기 앞 단계(주사기·라벨 꺼내기). order 1줄이 같은 상황 설명
- **15.1** (en이 바뀌는 문장, 사본은 옛 값) 새 en `Stop all triggers while anesthesia goes to 100 percent oxygen.` — 마취과가 100퍼센트 산소로 올리는 동안 유발 요인을 모두 중단하세요.
  - 피할 것 → 산소 농도 숫자 바꾸기, 동료에게 산소를 올리라고 시키는 말, 중단을 산소 뒤로 미루는 말, 수액·정맥로까지 멈추는 말, 중단을 확인·따라가기로 바꾸는 말
- **15.2** `Call for help and start the algorithm.` — 도움을 요청하고 알고리즘을 시작하세요.  (모양 PP→NN)
  - 검토 A 값 → {"why": "Call for help를 맨 앞에 두어 사람부터 부르게 해요. 도움은 쇼크라는 말을 들은 순간 부르고, 알고리즘은 마취과의 지휘에 맞춰 따라가요."}
  - 오답1 [안전] "도움 요청 버튼 앞의 물건을 치우세요." — 「도움 요청 버튼 앞의 물건을 치우세요」는 도움을 부르기를 준비로 미룸. 부른 사람이 온 다음의 일로
    - 새 값: **"지침 카드를 도착한 사람에게 건네세요."**
  - 오답2 [안전] "시작하는 알고리즘의 지침 카드를 펼치세요." — 「지침 카드를 펼치세요」는 알고리즘 시작을 준비로 미루고 도움 요청이 빠짐. 온 사람에게 상황을 전하는 말로
    - 새 값: **"도우러 온 사람에게 지금 상황을 말하세요."**
  - decoy [안전] `the stopwatch` — 「Call for help and start the stopwatch」는 알고리즘 대신 시간만 재라는 말
    - 새 값: `the slideshow`
- **15.4** `Let's follow the shock algorithm step by step.` — 쇼크 알고리즘을 단계별로 따라갑시다.  (모양 PP→NS)
  - 오답1 [안전] "따라갈 알고리즘 카드를 뗍시다." — 「알고리즘 카드를 뗍시다」는 위기에서 따라가기를 준비로 미룸. 한 단계를 끝낸 다음의 말로
    - 새 값: **"끝낸 단계는 서로 바로 알립시다."**
  - 오답2 [안전] "알고리즘을 따라갈 기록지를 꺼냅시다." — 「기록지를 꺼냅시다」도 같은 앞 단계. 빠진 단계를 바로 말하자는 세부로
    - 새 값: **"단계가 빠지면 누구든 바로 말합시다."**
  - 빈칸 [안전] follow / print / mail / frame (정답 follow) — 「Let's print the shock algorithm」은 위기에서 인쇄부터 하자는 말이 됨
    - 새 값: answer `follow` · follow / paint / mail / frame
  - decoy [정답 둘] `page by page` — 「Let's follow the shock algorithm page by page」는 ko(단계별로 따라가기)에 거의 그대로 맞음
    - 새 값: `in pencil`
- **order** [기타] 새 상대는 교대하러 온 동료 간호사이고 「무슨 일이에요」라고 묻는데 네 줄이 마취과의 선언에 답하는 말임. 값은 검토 A §5-5와 같게 맞춤(도움 요청이 첫 줄)
  - 1줄 "Anaphylactic shock, copy, I'm calling for help now." → 새 값 {"en": "Anesthesia says it's anaphylactic shock — please call for help right now.", "ko": "마취과가 아나필락시스 쇼크래요. 지금 도움을 불러 주세요."}
  - 2줄 "Help's called, and the code cart is coming to your side." → 새 값 {"en": "With help on the way, bring the code cart to anesthesia.", "ko": "도움이 오는 동안 응급 카트를 마취과 쪽으로 가져와 주세요."}
  - 3줄 "Cart's beside you, tell me what to hand you first." → 새 값 {"en": "Cart's here, so hand anesthesia the epi they're asking for.", "ko": "카트가 왔으니 마취과가 찾는 에피를 건네주세요.", "note": "전달"}
  - 4줄 "Handing it over, and I'll call out the time it goes in." → 새 값 {"en": "While they give it, read us the next step on the algorithm.", "ko": "넣는 동안 알고리즘의 다음 단계를 읽어 주세요.", "note": "진행", "icon": "board"}
  - ko → 쇼크를 알리고 움직이기
  - why → 사람을 부르는 일이 맨 먼저예요. 도움을 기다리지 않고 카트와 에피를 마취과에 잇고, 들어가는 동안 다음 단계를 읽어요.

### 16. epinephrine 투여
상대 마취간호사 · tagline 「I've got the epi, and I need someone to keep track for me.」
- **16.0** (en이 바뀌는 문장, 사본은 옛 값) 새 en `Tell me when you push epi, and I'll note the dose and time.` — 에피를 넣을 때 말해 주세요. 용량과 시각을 기록할게요.
  - 피할 것 → 넣는 사람을 학습자로 뒤집는 말, 에피를 다른 약으로, 상대 앞에서 「마취과」, order 1·3줄(넣을 때 말해 달라·시각과 함께 적기)을 그대로 쓴 오답
- **16.1** (en이 바뀌는 문장, 사본은 옛 값) 새 en `Do you want to repeat it every few minutes if she doesn't respond?` — 반응이 없으면 몇 분마다 반복할까요?
  - 피할 것 → 간격 숫자 새로 쓰기, 간호사가 반복을 정하는 평서문·명령문, 반복을 늦추거나 멈추자는 물음, 16.3(한 번 더 투여)과 같은 물음
- **16.2** (en이 바뀌는 문장, 사본은 옛 값) 새 en `I'll read the dose back so we're closed-loop.` — 폐쇄루프가 되도록 제가 용량을 되읽을게요.
  - 피할 것 → 되읽는 사람을 상대로 뒤집는 말, 용량 대신 이름·경로만 되읽는 말, 되읽기를 투여 뒤 기록으로 바꾸는 말. order 2줄이 같은 행동
- **16.3** `Give another dose if she's still reacting.` — 여전히 반응 중이면 한 번 더 투여하세요.  (모양 PP→NS)
  - 검토 A 값 → {"en": "She's still reacting after that last dose.", "chunks": ["She's still", "reacting", "after that last dose", "."], "words": ["w-react", "w-dose"], "ko": "방금 용량이 들어간 뒤에도 아직 반응 중이에요.", "why": "본 것을 그대로 알려 다음 용량을 정할 근거를 줘요. 더 줄지는 투여하는 마취과가 정해요."}
  - 오답1 [안전] "한 번 더 투여하는 팔 라인을 비워 두세요." — 「팔 라인을 비워 두세요」는 다시 투여할 순간에 준비를 시킴. 새 en의 보고하는 꼴로, 들어간 다음의 일로
    - 새 값: **"방금 용량이 들어간 주사기는 따로 뒀어요."**
  - 오답2 [안전] "다음 투여분을 손 앞에 미리 대 두세요." — 「다음 투여분을 손 앞에 미리 대 두세요」도 앞 단계. 덜 안심되는 다른 소견으로
    - 새 값: **"혈압이 방금 잰 값보다 또 떨어졌어요."**
  - 빈칸 [안전] sneezing / reacting / hiccuping / yawning (정답 reacting) — sneezing·hiccuping·yawning은 알리는 소견을 반응에서 사소한 일로 바꿈
    - 새 값: answer `reacting` · laminated / reacting / polished / embroidered
  - decoy [안전] `sneezing` — 「She's still sneezing」은 알리는 소견을 바꿈
    - 새 값: `near the lamp`
  - tag [기타] `추가 조건` — 새 en: 조건이 아니라 보고
    - 새 값: `반응 지속`
- **16.4** `Confirm the route before every dose.` — 투여할 때마다 경로를 확인하세요.  (모양 PN→NS)
  - 검토 A 값 → {"en": "I'll confirm the route with you before every dose.", "chunks": ["I'll confirm", "the route", "with you", "before every dose", "."], "words": ["w-confirm", "w-route", "w-dose"], "ko": "투여할 때마다 경로를 함께 확인할게요.", "why": "with you로 혼자 보는 확인이 아니라 함께 맞추는 확인이라고 말해요. before every dose는 처음만이 아니라 매번이라는 뜻이에요."}
  - 오답1 [안전] "경로를 확인하게 라인 끝을 비추세요." — 「라인 끝을 비추세요」는 확인을 준비로 미룸. 확인한 다음의 일로
    - 새 값: **"확인한 경로는 투여 기록에 남길게요."**
  - 오답2 [기타] "투여가 끝난 주사기는 모아 두세요." — 새 en: 정답이 「~할게요」로 바뀌어 「모아 두세요」가 모양으로 걸러짐
    - 새 값: **"투여할 때마다 남은 수량을 세어 둘게요."**
  - 빈칸 [안전] color / route / price / brand (정답 route) — 「confirm the color / brand」는 확인할 것을 경로에서 다른 것으로 바꿈
    - 새 값: answer `route` · ribbon / route / poster / carpet
  - decoy [안전] `the brand` — 「confirm the brand」는 확인할 것을 상표로 바꿈
    - 새 값: `the weather`
- **order** [안전] 새 상대는 이미 에피를 들고 있는데 2줄이 주사기를 건네고, 4줄이 「1분 만에 혈압이 오른다」는 수치와 안심되는 결과를 단정함
  - 1줄 "Epinephrine, copy, say the dose so I can repeat it." → 새 값 {"en": "I'll keep track — tell me the dose before you push it.", "ko": "제가 기록할게요. 넣기 전에 용량을 말씀해 주세요.", "note": "응답"}
  - 2줄 "Repeated and matched, so here's your labeled syringe." → 새 값 {"en": "Copy, reading that dose back — it matches your syringe label.", "ko": "알겠어요. 그 용량을 되읽을게요. 주사기 라벨과 맞아요.", "note": "복창", "icon": "check"}
  - 3줄 "As you push it, I'm marking the time." → 새 값 {"en": "It's in, so I'm marking the time on the record.", "ko": "들어갔으니 기록지에 시각을 적을게요."}
  - 4줄 "One minute past that mark, her pressure is coming up." → 새 값 {"en": "Since that mark, her pressure hasn't come up yet.", "ko": "그 시각 이후로 혈압이 아직 안 올라왔어요."}
  - why → 기록을 맡겠다고 답하며 용량을 묻고, 되읽어 맞춘 뒤, 들어간 시각을 적고, 그 뒤의 혈압을 알려요.

### 17. 순환 허탈 CPR 준비
상대 동료 간호사 · tagline 「The code cart's here — where do you want me?」
- **17.0** `Pulse is fading, prep for compressions.` — 맥박이 약해지고 있어요, 흉부 압박을 준비하세요.  (모양 PP→SS)
  - 검토 A 값 → {"why": "소견을 먼저 말하고 할 일을 붙여 왜 준비하는지 바로 들려요. 맥박이 없거나, 맥박이 있어도 수축기 혈압이 50 아래면 준비에서 멈추지 말고 바로 압박을 시작해요."}
  - 오답1 [정답 둘] "압박을 준비하도록 가슴의 수술포를 걷으세요." — 「가슴의 수술포를 걷으세요」는 압박 준비 그 자체라 정답이 둘. 같은 소견을 방 안에 크게 알리는 말로
    - 새 값: **"맥박이 약해지고 있다고 모두에게 크게 알리세요."**
  - 오답2 [정답 둘] "압박 때 딛고 설 발판을 수술대 옆에 두세요." — 「발판을 수술대 옆에 두세요」도 압박 준비의 한 가지. 압박을 시작한 다음의 세부로
    - 새 값: **"압박을 시작하면 지치기 전에 교대하세요."**
  - 빈칸 [안전] compressions / discharge / dressings / photos (정답 compressions) — 「Pulse is fading, prep for discharge」는 맥박이 약해질 때 퇴실을 준비하라는 말
    - 새 값: answer `compressions` · compressions / drawings / dressings / photos
- **17.1** `Get the defibrillator pads on now.` — 지금 제세동기 패드를 붙이세요.  (모양 PN→NN)
  - 오답1 [안전] "패드를 붙이는 가슴의 물기를 닦으세요." — 「가슴의 물기를 닦으세요」는 위기에서 붙이기를 준비로 미룸. 붙인 다음의 일로
    - 새 값: **"패드가 붙으면 화면의 리듬을 보세요."**
  - 오답2 [정답 둘] "붙인 패드 선을 지금 꽂으세요." — 「패드 선을 지금 꽂으세요」는 같은 상황 slider의 정답(붙이고 연결함)과 같은 행동(F-14 ③). 잘 붙게 누르는 세부로
    - 새 값: **"붙인 패드는 손으로 꾹 누르세요."**
  - decoy [안전] `Get the knee pads` — 「Get the knee pads on now」는 제세동기 패드 대신 무릎 보호대를 붙이라는, 자연스럽게 읽히는 지시. 다시 자른 chunks에서는 「Get Get」으로 깨져 모양으로도 걸러짐
    - 새 값: `the window blinds`
- **17.2** (en이 바뀌는 문장, 사본은 옛 값) 새 en `Let's assign roles — anesthesia owns the airway.` — 역할을 나눕시다. 기도는 마취과가 맡아요.
  - 피할 것 → 기도를 다른 사람이 맡는 말, 「누군가」로 되돌리는 말, airway 자리의 장비·기록, 압박을 역할 정한 뒤로 미루는 말
- **17.3** `Start chest compressions if the pulse disappears.` — 맥박이 사라지면 흉부 압박을 시작하세요.  (모양 PN→SS)
  - 코디네이터 값 → {"en": "Start chest compressions if systolic is under 50, even with a pulse.", "chunks": ["Start", "chest compressions", "if systolic is under 50", ", even with a pulse", "."], "words": ["w-chest", "w-compression", "w-pulse"], "ko": "수축기 혈압이 50 아래면, 맥박이 있어도 흉부 압박을 시작하세요.", "why": "맥박이 없을 때만이 아니라, 맥박이 있어도 수축기 혈압이 50 아래면 바로 압박을 시작해요. 마취과가 부르면 바로 움직여요."}
  - 오답1 [안전] "압박을 시작할 손 위치를 가슴뼈에서 찾으세요." — 「손 위치를 가슴뼈에서 찾으세요」는 압박 시작을 준비로 미룸. 압박하는 중의 세부로
    - 새 값: **"흉부 압박을 하는 동안에는 깊이와 속도를 그대로 유지하세요."**
  - 오답2 [기타] "시작한 압박의 깊이와 속도를 유지하세요." — 새 en: 정답 ko가 길어져 「압박의 깊이와 속도를 유지하세요」가 길이 규칙을 넘음. 다른 세부(가슴이 다 올라오게)로
    - 새 값: **"압박할 때마다 가슴이 다 올라오는지 눈으로 지켜보세요."**
  - 빈칸 [안전] cuff / screen / pulse / cushion (정답 pulse) — 새 en: 「even with a cuff / screen」은 수술 장면에서 말이 되어 조건(맥박)을 바꿈
    - 새 값: answer `pulse` · melody / sofa / pulse / ticket
  - decoy [기타] `if the cuff` — 새 en: `if the cuff`는 시작 기준 자리에 들어가거나 문장이 깨짐. 기준을 건드리지 않는 명사로
    - 새 값: `the dishwasher`
- **17.4** `Call the code and get the cart ready.` — 코드를 요청하고 카트를 준비하세요.  (모양 NP→NN)
  - 오답1 [기타] "코드를 요청한 인력의 길을 여세요." — 「요청한 인력의 길을 여세요」는 뜻이 흐림. 코드 팀이 온 다음의 일로
    - 새 값: **"코드 팀이 오면 투여한 약을 말하세요."**
  - 오답2 [안전] "준비하는 카트의 길을 치우세요." — 「카트의 길을 치우세요」는 카트 준비를 미룸. 카트를 쓴 다음의 일로
    - 새 값: **"카트에서 쓴 약은 곧바로 외치세요."**
  - 빈칸 [안전] linen / cart / chart / poster (정답 cart) — 「Call the code and get the chart ready」는 응급 카트 대신 차트를 준비하라는 말
    - 새 값: answer `cart` · linen / cart / closet / poster
  - decoy [안전] `the linen ready` — 「Call the code and get the linen ready」는 응급 카트 대신 침구를 준비하라는 말
    - 새 값: `a library card`
- **order** [안전] 4줄 「ready to compress if her pulse goes」는 맥박이 없어질 때까지 기다림. 맥박이 있어도 혈압이 아주 낮으면 시작함(검토 A §0 F14). 첫 줄도 새 tagline 「어디에 있을까요」에 답하지 않음. 값은 검토 A §5-5와 같게 맞춤
  - 1줄 "Calling the code now and bringing the cart." → 새 값 {"en": "Right here — call the code while I open the pads.", "ko": "여기요, 제가 패드를 여는 동안 코드를 불러 주세요."}
  - 2줄 "Cart's here, so I'm putting the pads on her." → 새 값 {"en": "Pads are open, so help me get them on her chest.", "ko": "패드를 열었으니 가슴에 붙이는 걸 도와주세요."}
  - 3줄 "With the pads on, I'll move the step stool in beside her." → 새 값 {"en": "With the pads on, get up on the step stool beside her.", "ko": "패드를 붙였으니 옆 발판에 올라서 주세요."}
  - 4줄 "I'm up on it, ready to compress if her pulse goes." → 새 값 {"en": "You're up, and anesthesia says her pressure's under fifty, so start compressions now.", "ko": "올라섰고 마취과가 혈압이 50 아래라고 하니, 지금 압박을 시작하세요.", "note": "압박", "icon": "siren"}
  - why → 코드를 부르는 일이 맨 앞이에요. 맥박이 남아 있어도 마취과가 낮은 혈압을 알리면 바로 압박으로 넘어가요. 그 말이 더 일찍 나오면 패드나 발판보다 압박이 먼저예요.

### 18. 기도 부종 폐쇄
상대 마취 테크 · tagline 「I can grab whatever you need — what's going on with her?」
- **18.0** `The airway is edematous and closing.` — 기도가 부어서 닫히고 있어요.  (모양 FF→SF)
  - 오답1 [기타] "부은 혀는 겉으로 보여요." — 오답 둘 다 부종에 관한 사실문. 정답과 같은 상태 보고 틀의 덜 안심되는 말로
    - 새 값: **"목에서 거친 소리가 나고 있어요."**
  - 빈칸 [안전] closing / clearing / healing / resting (정답 closing) — clearing·healing·resting을 넣으면 부은 기도가 나아지고 있다는 거꾸로 된 보고가 됨
    - 새 값: answer `closing` · closing / singing / printing / drying
- **18.1** `Get the difficult airway cart and a smaller tube.` — 어려운 기도 카트와 더 작은 튜브를 가져오세요.
  - 빈칸 [안전] longer / warmer / older / smaller (정답 smaller) — 「a longer tube」는 부은 기도에 가져올 튜브를 더 긴 것으로 바꿈
    - 새 값: answer `smaller` · louder / warmer / older / smaller
  - decoy [안전] `a smaller bandage` — 「Get the difficult airway cart and a smaller bandage」는 가져올 튜브를 붕대로 바꿈
    - 새 값: `a nicer view`
- **18.2** (en이 바뀌는 문장, 사본은 옛 값) 새 en `Be ready for a surgical airway in case we can't intubate.` — 삽관이 안 될 때를 대비해 외과적 기도 확보를 준비하세요.
  - 피할 것 → 「안 되면 그때 준비」로 되돌리는 말, surgical 자리의 다른 기도 이름(nasal·oral), 준비를 조명·공간 치우기로 미루는 앞 단계, 18.4(대안 계획 준비)와 같은 행동
- **18.3** `This airway looks harder to secure now.` — 이 기도는 이제 확보하기가 더 어려워 보여요.  (모양 FF→FS)
  - 오답2 [기타] "어려운 기도 카트에는 여러 크기의 도구가 실려요." — 오답 둘 다 사실문. 정답과 같은 틀(이 기도는 … 보여요)의 덜 안심되는 상태로
    - 새 값: **"이 기도는 안쪽에 분비물이 꽤 많아 보여요."**
  - 빈칸 [안전] easier / cheaper / harder / neater (정답 harder) — 「This airway looks easier to secure now」는 거꾸로 된 안심
    - 새 값: answer `harder` · quieter / cheaper / harder / neater
- **18.4** `Have a backup plan ready in case we can't intubate.` — 삽관이 안 될 경우를 대비해 대안 계획을 준비하세요.  (모양 PP→SS)
  - 검토 A 값 → {"en": "Have the backup plan ready before the first attempt.", "chunks": ["Have", "the backup plan", "ready", "before the first attempt", "."], "words": ["w-plan", "w-ready", "w-first"], "ko": "첫 시도 전에 대안 계획을 준비해 두세요.", "why": "before the first attempt로 안 된 뒤가 아니라 시작 전에 챙기자고 해요. 어떤 방법을 쓸지는 마취과가 정해요."}
  - 오답1 [안전] "대안 계획에 쓰는 기구를 하나씩 복창하세요." — 「기구를 하나씩 복창하세요」는 위기에서 준비를 복창으로 바꿈. 시도하는 동안의 도움으로
    - 새 값: **"시도하는 동안 흡인기를 들고 계세요."**
  - 오답2 [안전] "계획을 준비하도록 머리맡 공간을 넓히세요." — 「머리맡 공간을 넓히세요」는 대안 준비를 앞 단계로 미룸. 계획을 함께 맞추는 말로
    - 새 값: **"대안 계획을 세웠으면 팀 모두와 맞추세요."**
  - 빈칸 [안전] seating / backup / discharge / parking (정답 backup) — discharge plan은 실제로 쓰는 말이라 「첫 시도 전에 퇴실 계획을 준비하라」로 읽힘
    - 새 값: answer `backup` · seating / backup / holiday / parking
  - decoy [기타] `Have a backup pen` — 새 en: chunks가 바뀌어 `Have a backup pen`은 Have가 겹침
    - 새 값: `the parking plan`
- **order** [안전] 1줄이 마취 테크 앞에서 「마취 보조 인력을 더 부를게요」라고 해 기도가 막히는 상황을 알리지 않고, 가져올 수 있다는 상대 대신 간호사가 카트를 가지러 감
  - 1줄 "Understood, I'm calling for another anesthesia tech now." → 새 값 {"en": "Her airway's swelling shut — please grab the difficult airway cart.", "ko": "기도가 부어서 막히고 있어요. 어려운 기도 카트를 가져다주세요.", "note": "상황", "icon": "siren"}
  - 2줄 "The tech's coming, so I'll bring the difficult airway cart." → 새 값 {"en": "Good, park it at her head and open the tube drawer.", "ko": "좋아요, 머리맡에 대고 튜브 서랍을 열어 주세요.", "note": "배치"}
  - 3줄 "It's open at your right hand, say which size you want." → 새 값 {"en": "From that drawer, hand anesthesia whatever size they ask for.", "ko": "그 서랍에서 마취과가 말하는 크기를 건네주세요."}
  - 4줄 "While you take it, I'll call out her saturation." → 새 값 {"en": "While they try that size, I'll call out her saturation.", "ko": "그 크기를 시도하는 동안 제가 산소 포화도를 부를게요.", "icon": "monitor"}
  - why → 무슨 일인지 답하며 카트를 부탁하고, 머리맡에 두게 한 뒤, 튜브를 건네게 하고, 산소 포화도를 불러요.

### 19. 난치성 쇼크 승압
상대 마취과 의사 · tagline 「I'm still pushing epi — help me get the next step ready.」
- **19.0** (en이 바뀌는 문장, 사본은 옛 값) 새 en `If she's refractory, do you want an epi or norepi drip?` — 난치성이면 에피와 노르에피 중 어느 것을 지속 점적할까요?
  - 피할 것 → 에피·노르에피·바소프레신을 서로 바꾸거나 하나로 정해 주는 말, 의사 앞에서 「마취과」, 승압제를 미루자는 물음. 오답 둘 다 질문으로. order 1줄이 같은 물음
- **19.1** (en이 바뀌는 문장, 사본은 옛 값) 새 en `Should we consider glucagon if she's on beta blockers?` — 베타차단제를 쓰고 있다면 글루카곤을 고려할까요?
  - 피할 것 → 글루카곤을 포도당·에피로, 베타차단제를 다른 약으로 바꾸는 말, 간호사가 글루카곤을 정하는 평서문. 오답 둘 다 질문으로
- **19.2** (en이 바뀌는 문장, 사본은 옛 값) 새 en `I'll keep the fluids running alongside the pressor.` — 승압제를 쓰는 동안 수액은 제가 계속 흘려보낼게요.
  - 피할 것 → 수액을 줄이거나 멈추는 말, alongside를 「대신」으로 바꾸는 말, 승압제 속도를 간호사가 바꾸는 말. order 4줄이 같은 행동
- **19.3** `Start the norepi drip at a low dose.` — 낮은 용량으로 노르에피 지속 점적을 시작하세요.  (모양 PP→NN)
  - 검토 A 값 → {"en": "Copy, norepi drip at a low dose — what rate?", "chunks": ["Copy", ", norepi drip", "at a low dose", "— what rate", "?"], "words": ["w-norepi", "w-drip", "w-low", "w-dose"], "ko": "네, 노르에피 지속 점적을 낮은 용량으로요. 속도는 얼마로 할까요?", "why": "Copy로 들은 지시를 되말하고, 빠진 속도를 물어 맞춰요. 약과 용량은 마취과가 정해요."}
  - 오답1 [안전] "점적을 시작하는 펌프의 전원을 지금 켜세요." — 「펌프의 전원을 지금 켜세요」는 점적 시작을 준비로 미룸. 새 en의 복창 + 물음 꼴로, 건 다음의 말로
    - 새 값: **"네, 노르에피 점적을 걸었어요. 혈압은 얼마마다 부를까요?"**
  - 오답2 [안전] "점적을 시작하기 전에 라인의 흐름을 확인하세요." — 「시작하기 전에 라인의 흐름을 확인하세요」는 점적을 확인 뒤로 미룸. 약과 용량은 그대로 두고 라벨을 붙인 다음의 물음으로
    - 새 값: **"네, 펌프에 노르에피 라벨을 붙였어요. 라인에도 붙일까요?"**
  - icon [기타] `pill` — 새 en: 위와 같음
    - 새 값: `speech`
  - tag [기타] `점적 시작` — 새 en: 시작을 지시하지 않고 되말하고 물음
    - 새 값: `복창·질문`
- **19.4** `She's not responding, let's add a second pressor.` — 반응이 없어요, 두 번째 승압제를 추가합시다.  (모양 PN→NS)
  - 검토 A 값 → {"en": "She's not responding — do you want a second pressor?", "chunks": ["She's", "not responding", "— do you want", "a second pressor", "?"], "words": ["w-respond", "w-second", "w-pressor"], "ko": "반응이 없어요, 두 번째 승압제를 쓸까요?", "why": "본 것을 먼저 말하고, 약을 더할지는 do you want로 물어요. 결정은 마취과에 남겨 둬요."}
  - 오답1 [안전] "추가하는 승압제의 펌프를 더 가져옵시다." — 「승압제의 펌프를 더 가져옵시다」는 추가를 준비로 미룸. 추가한 다음의 물음으로. 정답처럼 본 것 + 묻는 말의 두 토막
    - 새 값: **"승압제를 걸었어요, 속도를 적을까요?"**
  - 오답2 [기타] "추가되는 약을 복창하고 라벨을 붙입시다." — 새 en: 정답이 묻는 말로 바뀌어 명령·평서 오답이 모양으로 걸러짐. 「라벨을 붙입시다」를 주입 부위를 살피는 물음으로, 두 토막에 맞춤
    - 새 값: **"맥이 약해요, 승압제 넣는 팔을 다시 볼까요?"**
  - 빈칸 [안전] sweating / responding / sleeping / shivering (정답 responding) — 「She's not sweating / shivering」은 실제로 보는 소견이라 알리는 내용이 바뀜
    - 새 값: answer `responding` · juggling / responding / whistling / camping
  - tag [기타] `추가 제안` — 새 en: 제안이 아니라 물음
    - 새 값: `추가 질문`
- **order** [기타] 새 상대가 「다음 단계 준비를 도와 달라」고 하는데 첫 줄 「Agreed, …」는 난치성이라는 옛 tagline에 답하는 말임
  - 1줄 "Agreed, her pressure hasn't moved since the last dose." → 새 값 {"en": "Do you want an epi or norepi drip set up next?", "ko": "다음으로 에피와 노르에피 중 어느 점적을 준비할까요?", "note": "질문", "icon": "speech"}
  - 2줄 "Since it's stuck, I'm getting two infusion pumps." → 새 값 {"en": "Copy, I'm getting a pump and priming that drip now.", "ko": "알겠어요, 펌프를 가져와 그 점적 라인을 채울게요.", "note": "준비", "icon": "gear"}
  - 3줄 "Pumps are here, so tell me the drug and rate." → 새 값 {"en": "It's primed — tell me the rate and I'll read it back.", "ko": "라인을 채웠어요. 속도를 말씀하시면 되읽을게요.", "note": "복창", "icon": "check"}
  - 4줄 "Copy, I'll read those back and watch the arterial line." → 새 값 {"en": "With the drip running, I'll keep her fluids going alongside.", "ko": "점적이 들어가는 동안 수액도 같이 흘려보낼게요.", "note": "수액", "icon": "run"}
  - ko → 다음 단계 준비 돕기
  - why → 어떤 약을 준비할지 묻고, 정해 준 약의 라인을 채운 뒤, 속도를 되읽고, 수액도 이어 가요. 약과 속도는 의사가 정해요.

### 20. 위기 후 중환자 이송
상대 동료 간호사 · tagline 「Her pressure's been holding — should I call PACU for a spot?」
- **20.0** `She needs ICU-level monitoring after this.` — 이후 중환자실 수준의 감시가 필요해요.  (모양 SF→SS)
  - 오답2 [안전] "받는 쪽 침상이 준비됐는지 물어야 해요." — 「받는 쪽 침상이 준비됐는지 물어야 해요」는 중환자실 수준의 감시가 필요하다는 판단을 침상 확인으로 미룸. 덜 안심되는 상태로
    - 새 값: **"지금 혈압은 승압제로 버티는 중이에요."**
- **20.1** (en이 바뀌는 문장, 사본은 옛 값) 새 en `Keep the drips running while anesthesia keeps the airway secured.` — 마취과가 기도를 지키는 동안 지속 점적을 유지하세요.
  - 피할 것 → 점적을 잠그거나 줄이는 말, 기도를 동료에게 맡기는 말, drips·airway를 다른 물건으로 바꾼 빈칸·decoy(침상·창문), 20.2(에피와 모니터 챙기기)와 같은 행동
- **20.2** `Bring epi and the transport monitor for the trip.` — 이송 여정을 위해 에피와 이송용 모니터를 가져오세요.  (모양 PN→NN)
  - 검토 A 값 → {"ko": "이송할 때 쓸 에피와 이송용 모니터를 챙겨 오세요."}
  - 오답1 [안전] "가져가는 이송용 모니터의 배터리를 보고 오세요." — 「모니터의 배터리를 보고 오세요」는 챙겨 오기를 확인으로 바꿈. 가져온 다음 연결하는 말로
    - 새 값: **"모니터는 떠나기 전에 환자에게 연결하세요."**
  - 오답2 [안전] "가져온 에피와 모니터를 걸 거치대를 비우세요." — 「거치대를 비우세요」는 챙겨 오기를 앞 단계로 미룸. 이송 중의 말로
    - 새 값: **"이송하는 동안 쓴 약은 그때그때 제게 부르세요."**
- **20.3** `Let's give a full report before we leave.` — 떠나기 전에 상세히 보고합시다.  (모양 PP→NS)
  - 오답1 [안전] "보고할 투여 내용을 모읍시다." — 「보고할 투여 내용을 모읍시다」는 인계를 준비로 미룸. 도착한 다음의 일로
    - 새 값: **"도착하면 활력을 다시 잽시다."**
  - 오답2 [안전] "보고를 받을 전화를 가져옵시다." — 「보고를 받을 전화를 가져옵시다」는 인계를 앞 단계로 미루고 뜻도 흐림. 이송 중의 감시로
    - 새 값: **"떠난 뒤엔 화면을 계속 봅시다."**
- **20.4** `Make sure the epi is ready for transport.` — 이송을 위해 에피가 준비됐는지 확인하세요.  (모양 PP→SN)
  - 오답1 [안전] "이송에 쓰는 에피 주사기의 농도를 읽으세요." — 「에피 주사기의 농도를 읽으세요」는 준비 확인을 농도 읽기로 바꿈. 이송 중에 쓸 때의 말로
    - 새 값: **"이송하면서 에피를 쓰면 저를 바로 부르세요."**
  - 오답2 [안전] "에피를 확인하도록 이송 가방을 여세요." — 「이송 가방을 여세요」는 확인을 앞 단계로 미룸. 남은 개수를 전하는 말로
    - 새 값: **"남은 에피 개수를 중환자실에 전하세요."**
  - 빈칸 [안전] inventory / storage / transport / cleaning (정답 transport) — 「Make sure the epi is ready for storage / inventory / cleaning」은 쓸 에피를 치우거나 세라는 말
    - 새 값: answer `transport` · painting / carpentry / transport / homework
- **order** [안전] 새 상대가 회복실에 자리를 물어볼지 묻는데 첫 줄은 회복실이 아니라는 답 없이 「Sure」로 받아 회복실로 보내는 데 동의하는 말로 들림
  - 1줄 "Sure, I'll call the ICU charge nurse first." → 새 값 {"en": "Anesthesia wants ICU, not PACU — can you call their charge nurse?", "ko": "마취과는 회복실이 아니라 중환자실을 원해요. 책임간호사에게 전화해 주시겠어요?", "note": "답", "icon": "hospital"}
  - 2줄 "They have a bed ready, so I'm packing transport gear." → 새 값 {"en": "While you call, I'll pack the epi and the transport monitor.", "ko": "전화하시는 동안 에피와 이송용 모니터를 챙길게요.", "icon": "run"}
  - 3줄 "Gear's packed, and the pumps are clipped to the bed." → 새 값 {"en": "Those are packed — did the ICU say the bed's ready?", "ko": "그건 다 챙겼어요. 중환자실에서 침상이 준비됐대요?", "note": "확인"}
  - 4줄 "Everything's on board, shall we go when you're happy?" → 새 값 {"en": "Good, then give them a full report before we leave.", "ko": "좋아요, 그럼 떠나기 전에 상세히 인계해 주세요.", "note": "인계"}
  - why → 회복실이 아니라 중환자실이라고 답하며 연락을 맡기고, 장비를 챙긴 뒤, 침상을 확인하고, 인계하고 떠나요.

### 단어 카드(새 문장 때문에 검사가 요구한 것만)
예문으로 쓰는 문장이 바뀐 카드의 `example`·`exKo`와, 쓰는 문장이 없어진 카드의 삭제입니다. 단어의 나머지 값은 검토 A §3에서 가져옵니다.
- **단어** `w-read` → {"exKo": "유도 전에 환자의 알레르기를 다시 읽어 확인해요."}
- **단어** `w-induction` → {"exKo": "유도 전에 환자의 알레르기를 다시 읽어 확인해요."}
- **단어** `w-flag` → {"exKo": "모두가 알 수 있게 이 알레르기를 방에 표시해 둘게요."}
- **단어** `w-epi` → {"exKo": "급하게 필요할 때 쓸 에피는 어디에 있나요?"}
- **단어** `w-need` → {"exKo": "급하게 필요할 때 쓸 에피는 어디에 있나요?"}
- **단어** `w-fast` → {"exKo": "급하게 필요할 때 쓸 에피는 어디에 있나요?"}
- **단어** `w-syringe` → {"exKo": "주사기에 미리 뽑아 두고 라벨을 붙여 둡시다."}
- **단어** `w-label` → {"exKo": "주사기에 미리 뽑아 두고 라벨을 붙여 둡시다."}
- **단어** `w-abnormal` → {"exKo": "비정상적인 측정값은 즉시 보고해요."}
- **단어** `w-reading` → {"exKo": "비정상적인 측정값은 즉시 보고해요."}
- **단어** `w-report` → {"exKo": "비정상적인 측정값은 즉시 보고해요."}
- **단어** `w-immediately` → {"exKo": "비정상적인 측정값은 즉시 보고해요."}
- **단어** `w-pattern` → {"example": "This pattern fits early anaphylaxis — should I get the epi?", "exKo": "이 양상은 초기 아나필락시스와 맞아요, 에피를 가져올까요?"}
- **단어** `w-bronchospasm` → {"exKo": "기관지 경련 같아요, 대응 단계를 높입시다."}
- **단어** `w-escalate` → {"exKo": "기관지 경련 같아요, 대응 단계를 높입시다."}
- **단어** `w-bronchodilator` → {"example": "Anesthesia wants a bronchodilator — can you bring one in?", "exKo": "마취과가 기관지 확장제를 달라고 해요. 하나 가져다주시겠어요?"}
- **단어** `w-anesthesia` → {"example": "Anesthesia wants a bronchodilator — can you bring one in?", "exKo": "마취과가 기관지 확장제를 달라고 해요. 하나 가져다주시겠어요?"}
- **단어** `w-remove` → {"exKo": "환자에게 닿는 라텍스도 모두 치우세요."}
- **단어** `w-contact` → {"exKo": "환자에게 닿는 라텍스도 모두 치우세요."}
- **단어** `w-switch` → {"example": "Leave her IV line in, and switch only the tubing.", "exKo": "정맥 라인은 그대로 두고 수액 세트만 바꾸세요."}
- **단어** `w-timing` → {"exKo": "시점을 보면 항생제가 의심돼요."}
- **단어** `w-point` → {"exKo": "시점을 보면 항생제가 의심돼요."}
- **단어** `w-write` → {"example": "I'm writing down exactly when the reaction began.", "exKo": "반응이 정확히 언제 시작됐는지 적고 있어요."}
- **단어** `w-begin` → {"example": "I'm writing down exactly when the reaction began.", "exKo": "반응이 정확히 언제 시작됐는지 적고 있어요."}
- **단어** `w-likely` → {"example": "Do you think this antibiotic is the most likely cause?", "exKo": "이 항생제가 가장 유력한 원인이라고 보세요?"}
- **단어** `w-onset` → {"exKo": "유도 직후에 시작된 점이 이 양상과 들어맞아요."}
- **단어** `w-fit` → {"exKo": "유도 직후에 시작된 점이 이 양상과 들어맞아요."}
- **단어** `w-picture` → {"exKo": "유도 직후에 시작된 점이 이 양상과 들어맞아요."}
- **단어** `w-grade` → {"exKo": "등급에 따라 에피 용량과 경로가 달라져요."}
- **단어** `w-drive` → {"exKo": "등급에 따라 에피 용량과 경로가 달라져요."}
- **단어** `w-route` → {"exKo": "등급에 따라 에피 용량과 경로가 달라져요."}
- **단어** `w-treat` → {"example": "I'll keep reading the grades while you treat the reaction.", "exKo": "치료하시는 동안 등급을 계속 읽을게요."}
- **단어** `w-wave` → {"exKo": "반응이 몇 시간 뒤에 다시 올 수 있어요."}
- **단어** `w-hit` → {"exKo": "반응이 몇 시간 뒤에 다시 올 수 있어요."}
- **단어** `w-later` → {"exKo": "반응이 몇 시간 뒤에 다시 올 수 있어요."}
- **단어** `w-bedside` → {"exKo": "에피와 수액을 침상 곁에 계속 두세요."}
- **단어** `w-stay` → {"exKo": "에피와 수액을 침상 곁에 계속 두세요."}
- **단어** `w-biphasic` → {"exKo": "이상성(두 단계) 반응은 좋아 보인 뒤에도 일어날 수 있어요."}
- **단어** `w-happen` → {"exKo": "이상성(두 단계) 반응은 좋아 보인 뒤에도 일어날 수 있어요."}
- **단어** `w-chest` → {"example": "Start chest compressions if systolic is under 50, even with a pulse.", "exKo": "수축기 혈압이 50 아래면, 맥박이 있어도 흉부 압박을 시작하세요."}
- **단어** `w-disappear` → 삭제
- **단어** `w-plan` → {"example": "Have the backup plan ready before the first attempt.", "exKo": "첫 시도 전에 대안 계획을 준비해 두세요."}
- **단어** `w-low` → {"example": "Copy, norepi drip at a low dose — what rate?", "exKo": "네, 노르에피 지속 점적을 낮은 용량으로요. 속도는 얼마로 할까요?"}
- **단어** `w-bring` → {"exKo": "이송할 때 쓸 에피와 이송용 모니터를 챙겨 오세요."}
- **단어** `w-transport` → {"exKo": "이송할 때 쓸 에피와 이송용 모니터를 챙겨 오세요."}
- **단어** `w-trip` → {"exKo": "이송할 때 쓸 에피와 이송용 모니터를 챙겨 오세요."}
- **단어** `w-react` → {"example": "She's still reacting after that last dose.", "exKo": "방금 용량이 들어간 뒤에도 아직 반응 중이에요."}

## 교체 단계에서 chunks를 다시 자를 때 바꿀 decoy
사본은 옛 chunks라 이 셋을 바꾸지 않았습니다. 2.0·2.2·3.2·4.1·5.1·7.1·8.0·14.2·17.1의 decoy는 새 자리에서도 읽어 보았고 그대로 씁니다.

| 문장 | 지금 decoy | 새 decoy | 이유 |
|---|---|---|---|
| 6.0 | `and the table's` | `and the table's rising` | 새 덩어리가 서술어까지 묶여 지금 값은 문장이 깨짐 |
| 7.0 | `table height` | `and rising table height` | 새 덩어리가 `and`부터 시작함 |
| 18.0 | `sterile` | `is sterile` | 새 덩어리가 `is`를 포함함 |

## 다시 볼 곳
- **17.3:** 검토 A 문서(§5-1 S10)와 `_reviewA_…_vals.py`에는 옛 제안이 남아 있습니다. 이 문서와 사본의 값이 코디네이터가 정한 값입니다.
- **why:** 검토 A §5-4의 나머지 why(1.0·1.2·3.0·3.1·4.0·4.1·7.0·7.1·9.0·11.1·12.0·12.4·13.0·13.1·14.1·14.4·18.0·20.0)는 사본에 넣지 않았습니다. A 문서에서 가져옵니다.
- **단어·뉘앙스:** 단어 카드는 예문과 exKo만 맞췄습니다. `w-anesthesia`의 ko 「마취과」를 비롯한 나머지는 A §3·§4 값입니다. 1.3에 `w-fast`, 2.1에 `w-draw`를 더하는 태그도 넣지 않았습니다.
- **교체 단계:** 19문장의 빈칸 정답과 오답 길이는 새 en·ko에서 다시 맞춰야 합니다.

## 새로 쓴 임상 사실문 (확인용)
이 검토에서는 웹 조회를 하지 않았습니다. 「검토 A §0」은 A가 원문과 대조한 표에 근거가 있다는 뜻입니다. 「미확인」은 출처를 따로 확인하지 못했다는 뜻입니다. 장면 속 상태를 지어낸 문장(6.3 「혈압이 여전히 낮아요」 등)은 사실 주장이 아니라 뺐습니다.

| 곳 | 내용 | 근거 |
|---|---|---|
| 17.3 · order 17 | 맥박이 있어도 수축기 혈압이 50 아래면 압박을 시작 | 검토 A §0 F14 |
| order 4 첫 줄 | 피부가 깨끗해도 아나필락시스일 수 있음 | 검토 A §0 F17 |
| 8.0 why·오답1, 8.3 오답, order 8 | 약은 멈추고 정맥로는 지키며 수액 세트를 바꿈 | 검토 A §0 F9. 세트를 바꾸라고 정한 지침 원문은 A도 찾지 못함 |
| order 8 넷째 줄 | 잠근 백을 검사용으로 남김 | **미확인**(A도 출처를 찾지 못함, 병원 기준에 따름) |
| 12.2 why | 용량과 경로는 마취과가 정함 | 검토 A §0 F3 |
| order 1 | 흔한 원인은 항생제와 근이완제, 가끔 라텍스 | 검토 A §0 F5·F6 |
| order 12 | 1~4등급의 구분 | 검토 A §0 F2 |
| order 14 | 좋아진 뒤에도 다시 올 수 있음 | 검토 A §0 F8 |
| 14.0 오답2 | 처음 반응이 심할수록 더 오래 지켜봄 | **미확인** |
| 14.0 오답1, 14.3 오답2 | 약 덕분에 좋아 보일 수 있음, 목 조임이 조금 남을 수 있음 | **미확인** |
| 13.1 오답1 | 많이 넣는 수액은 데울 기계가 필요할 수 있음 | **미확인** |
| 11.3 오답1 | 조영제 반응에도 두드러기가 나타나는지 묻는 말(묻는 꼴이라 단정은 아님) | **미확인** |
| 17.0 오답2, 17.1 두 오답, 17.3 두 오답 | 지치기 전에 교대, 패드를 붙인 뒤 리듬 보기, 깊이와 속도 유지, 가슴이 다 올라오게 하기 | **미확인**(표준 소생술 상식으로 씀) |
| 18.0 오답1, 18.3 오답2 | 기도가 부을 때 거친 소리, 안쪽의 분비물 | **미확인** |
| 20.0 오답2, 20.3 오답1 | 승압제로 혈압을 유지 중, 도착하면 활력을 다시 잼 | **미확인**(장면 상태와 관행) |

사실로 의심돼 뺀 원래 문장도 있습니다: 11.1 「라텍스 반응은 대개 피부 접촉에서 시작돼요」(수술 중에는 다른 노출 길도 있어 「대개」라고 단정하기 어려움).
