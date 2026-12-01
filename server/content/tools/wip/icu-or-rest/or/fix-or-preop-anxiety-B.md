# or-preop-anxiety — B 검토 (v46 절 1~6·8, distractorsKo ①~⑥·되풀이 상한)

대상: `or-preop-anxiety.yaml`(A·B 합친 파일, 수정하지 않음 — md5 전후 같음 `8e11366a…`) · 문장 109 · 상황 21 · 대화 상대는 정본 `nurse/topics/or.yaml`에서 21개 상황 모두 환자(소아 1 — 7세 Mia, 위기 6 — S15 공황·S16 거부·S18 과호흡·S19 유도 저항·S20 나쁜 예후는 urgent, S17 자해는 critical).
**새 값 전부를 넣은 사본:** `/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools/wip/icu-or-rest/or/_reviewB_or-preop-anxiety_after.yaml`
→ `verify_one_theme.py or …_after.yaml` **위반 0 · 경고 0 · 통과**. 바뀐 것은 문장 `distractorsKo`·`blank`·`decoy`·`why`와 order 17장(줄 en·ko·note·icon, why)뿐이고, 단어·뉘앙스·문장 en/ko/chunks/words/goal은 원본 그대로입니다(`_patch.py`가 assert로 대조).

스크립트(같은 폴더, 이름에 `_reviewB_or-preop-anxiety_`): `dump.py`(en|ko|오답1|오답2·why·빈칸 네 줄·decoy를 청크 자리마다 넣어 읽기·order 인접 교환 21장 → `_table.txt`/`_after_table.txt`) · `prop1~7.py`(원래 칸 모양 SH와 새 값·사유 — 한 곳에서 관리) · `patch.py`(새 값 적용 + V20·한쪽은 정답 길이 이하·빈칸 경계·정답 칸 자리·decoy·order 15단어·B 필드만 바뀜 assert → `_after.yaml`, 검사기 실행) · `stats.py`(W19식 어간·표지 틀·빈칸 정답 위치·두 오답 모두 김·order 조건 줄·사실문 둘) · `md.py`(아래 목록 생성) · `_changed.txt`(사본에서 바뀐 문장만 다시 뽑은 표).

## 점수
| 항목 | 점수 | 근거 |
|---|---|---|
| 1 why | 4 | 109개 모두 ko를 되풀이하지 않고 표현의 이유를 말함. 고칠 것 10: 사실 3(19.1 'only oxygen'을 마스크 속 내용으로 단언, 5.2 이동 기준 '두 가지', 9.0 기도 시간 '환자가 정함'), 마취과 몫·결과 보장·원인 단정을 그대로 칭찬 7(7.1·7.2·7.3·15.2·18.3·19.0·19.3) |
| 2 빈칸 | 3 | 45문장: 정답 둘 13(right away·back there·숫자 thirty·longest·however·last/final·privately·because/as·minute·that time·room·alone·bravely), 넣어 읽으면 위험 2(11.0 pale/red '괜찮아요', 16.0 habit), 동떨어짐·우스움·문법·소리만 닮음 30 |
| 3 decoy | 3 | 16개: 조립하면 위험 3(8.2 next week, 16.0 to ask questions, 17.2 who can translate), ko·장면에 맞는 다른 문장 5(ready·all morning·longest part·later·to meet you), 어느 자리에도 모양이 안 맞음 8 |
| 4 distractorsKo | 3 | 218칸 중 36칸(33문장): 안전 3(16.0 거부 비켜 가기, 17.1 자해 위기의 지지→휴식·설명 두 칸), 정답 둘 16(같은 상황 다른 문장의 정답 6, 정답 행위에 하나를 더하거나 좁힌 말 6, 거의 같은 뜻 4), 기타 17(반대말 뒤집기 6, 두 오답 모두 김 8, 논리로 걸러짐 2, 같은 모양 가능 1). 원본 11문장은 두 오답이 모두 정답보다 김 → 사본 0 |
| 5 order | 3 | 21장 인접 교환 전부: 고칠 것 17장 — 자연스러운 교환 16(That's why·With that·Now·감사/칭찬 줄이 어느 줄 뒤에나 붙음; 그중 S7은 3줄 '그래서 마취는 아주 안전해요', S19는 'only oxygen'·'don't fight it'의 역할·사실 문제도 함께), S18 3줄 'While we do that … because you're breathing fast' 모순 1. 머리말 ko는 모두 맞음 |
| 6 tag·icon | 5 | 상황 안에서 일관, 아이콘 뜻과 맞음. 고칠 것 0 |
| 8 파일럿 갈래 | 3 | 우스운·동떨어진 빈칸 오답(laundry·invoice·photograph·cook/drive/paint 등 약 25문장), 순서를 못 박지 못하는 접착어, 반대말 뒤집기 오답이 주제 전체에 퍼짐. 임상 순서가 틀린 order는 없음 |

## 심각한 문제
1. **자해 위험(S17)** — 17.1 오답 둘이 위기에서 챙길 것을 '지지'에서 '휴식'·'설명'으로 바꿈(그대로 하면 도움 연결이 빠짐). 17.2 decoy `who can translate`(조립하면 부를 사람을 통역사로 바꿈). 17.2 빈칸 'someone who can ___'은 무엇을 넣어도 호출 대상 바꾸기라 빈칸을 w-bring으로 옮김. order 3줄 ko '모셔올게요'는 자리를 비우는 뜻으로 읽혀 '부를게요'로. **같은 문제가 문장 17.2 ko '도와줄 수 있는 분을 모셔올게요'에도 있음(A 메모와 같음, 문장 ko는 A 몫 — 부르는 쪽 판단)**.
2. **수술 거부(S16)** — 16.0 오답1 '질문을 하는 건 환자님의 권리'와 decoy `to ask questions`는 수술을 안 하겠다는 말을 '질문'으로 바꿔 받는 말(거부 무시). 빈칸 `habit`('원래 마음을 자주 바꾸시잖아요')은 거부를 깎아내림.
3. **유도 중 저항(S19)** — why 19.1이 'only oxygen'을 마스크 속 내용의 사실로 단언(마스크 흡입 유도에서는 마취 가스가 함께 나감 — 저작자 질문의 판정). 19.3 why가 'let it happen은 받아들이라는 뜻'으로만 설명해, 'take it off'라고 거부하는 환자에게 받아들이라고 가르침. order 2줄·4줄이 그 둘을 되풀이. **en 19.1(keyPhrase)·19.3은 B가 못 고침 — 부르는 쪽 판단 필요**(B 몫인 why·order는 고침).
4. **간호사가 마취과 몫을 함(S7)** — order 3줄 'That's why modern anesthesia is very safe and carefully controlled'는 감시에서 안전성을 결론짓는 말. why 7.1·7.2·7.3은 '아주 안전·극히 드묾·보장'을 간호사 말로 칭찬. **en 7.1·7.2(keyPhrase)·7.3도 같은 문제(A 메모) — 부르는 쪽 판단**.
5. **잘못된 안심** — 빈칸 11.0 `pale`·`red`를 넣으면 'You seem a little pale/red — that's okay'(창백·홍조라는 임상 징후를 괜찮다고 넘김).
6. **처치 지연 decoy** — 8.2 `next week`(조립하면 '통증을 다음 주에 들어 드릴게요').
7. **공황·과호흡의 원인 단정** — why 15.2('일시적이라는 약속')·18.3('이유를 먼저 알려 주면 덜 무서움')이 단정을 그대로 칭찬. order S18 3줄은 넷을 세며 천천히 쉬는 동안 '빨리 쉬어서 저린다'는 모순. 흉통·호흡곤란이 남으면 팀에 알린다는 단서를 붙임.

## 판정 기준 (이 검토에서 쓴 규칙)
- **안전:** 정답 행동의 바로 앞·뒤 단계는 통과, 그 순간 정답 행동 대신 하는 일은 실패. 이 주제에서 실패로 본 것 — 자해 위험 장면에서 곁을 떠나거나 도움 요청을 늦추거나 지지 대신 다른 것을 챙기는 말, 거부를 질문·일정으로 바꿔 받거나 깎아내리는 말(거부 무시), 임상 징후를 괜찮다고 넘기는 말(잘못된 안심), 간호사가 마취과·의사 몫(마취 안전성·위험의 크기·결과 보장·원인 단정)을 하는 말, 부를 사람 바꾸기, 처치를 미루는 시각 decoy.
- **정답 둘:** 같은 상황 다른 문장의 정답(15.3 = 15.1, 16.3 = 16.2, 16.4 = 16.0, 17.3 = 17.4, 7.3 = 7.0·7.4, 19.3 = 19.0), 정답 행위에 하나를 더한 말(옆에 앉아 있을·옆에서 지켜볼·옆에서 이야기할·여기 앉을·뭘 가져오면·함께 앉게), 거의 같은 뜻(저를 보며 = 함께, 편히 숨 쉬시라고 ≈ 편히 쉬시라고, 여기서 볼게요 ≈ 여기 있어요).
- **사실문 둘**은 판단·결정권·보고·호출·우선순위·원인 문장과 세부를 바꿀 자리가 없는 위기 약속 문장에서만 남겼습니다(아래 세기). 그 밖은 하나를 같은 틀(해 없는 세부)로.
- **⑤ 뒤집기:** 계속↔잠깐(0.4·4.3·12.1), 많이↔조금(10.0·14.0), 천천히↔빨리(13.4), 촛불 끄듯 들이마시기(3.1)·내 뒤 수술이 지금 끝나 감(1.0)처럼 논리로 걸러지는 것도 기타.
- **빈칸:** 넷을 넣어 읽어 이 장면에서 맞으면 정답 둘. 숫자끼리(1.1 thirty/three/sixty/ten)는 ko 없이 못 정해 빈칸을 should로 옮김(1.3 next/second/third는 1.0 'the case before yours'로 정해져 통과). 우스운 말·동떨어진 말·소리만 닮은 말(13.2 in-, 13.4 re-)·문법으로 걸러지는 말(to the team·from me·with me·yesterday 앞)은 기타. 새 오답은 W18(4회)·W21을 피함.
- **decoy:** (a) ko에 맞는 다른 문장 (b) 조립하면 위험·지연 (c) 어느 청크 자리에도 모양이 안 맞음 → 실패. 장면에서 말이 되더라도 ko와 뜻이 분명히 다르면 통과(3.2 many more, 4.4 by text message, 8.3 feeling rushed 등).
- **order:** 인접 교환을 해도 자연스러우면 기타. 새 줄은 앞 줄을 가리키는 말(those·them·like that·Instead·For example·That's it·that level·that case·that talk)로 묶었습니다. 앞 줄의 동사구를 그대로 되풀이해 잇는 줄(press it → So please press it)은 쓰지 않았고, 가리키는 명사구(that level·that case·that talk)는 썼습니다. 조건·시간 줄(If·While·Once·After·When)은 모두 비임상 연결이거나 원래 조건부인 행동이라 TASK 10 위반 없음(S18 While 줄은 모순이라 고침).

## 저작자가 부탁한 곳 (`notes-or-preop-anxiety-B.md`)
| 곳 | 판정 | 새 값 |
|---|---|---|
| 오답 둘 다 사실문 '8문장'(메모: 공황 3·거부 3·4·자해 2·3·4·과호흡 4 + 마취 '계속 감시') | 번호는 공황·거부·자해가 0부터, 과호흡이 1부터 센 번호 — 15.3·16.3·16.4·17.2·17.3·17.4·18.3·7.4로 맞음. **6문장은 판단이 맞음**(7.4 감시 주체·대상·빈도, 16.3 결정권, 16.4 보고 대상·시점, 17.2 호출+곁, 17.3 우선순위, 18.3 원인 — 어느 세부를 바꿔도 안전 실패). **15.3·17.4는 같은 모양 가능**(듣는 자리 alone·going through만 해 없는 말로) | 15.3 오답1 '이상한 게 아니에요, 이건 곧 지나갈 거예요' · 17.4 오답1 '혼자 기다리지 않으실 거예요'. 사실로 남긴 문장 중 16.3 오답1·16.4 오답1·17.3 오답2는 같은 상황 다른 문장의 정답이라 다른 사실로 교체 |
| 마취 각성 '가능성'(7.3)·'계속 감시'(7.4) — 한쪽 이상 사실문 | 7.3은 사실 칸('마취팀이 곁에서 계속 지켜봐요')이 7.0·7.4 정답과 같아 정답 둘. 7.4는 사실 둘이 맞음 | 7.3 오답2 '궁금한 건 마취과 선생님께 직접 여쭤봐도 돼요' |
| 19.1 'The mask is only oxygen' | **저작자 걱정이 맞음.** 성인 정맥 유도 전 산소 공급(전산소화) 때는 사실이지만, 마스크 흡입 유도에서는 마취 가스가 함께 나가 '그냥 산소'는 사실이 아님. en은 keyPhrase라 B가 못 고침 → why와 order가 그 주장을 되풀이·강화하지 않게 고침. en은 부르는 쪽 판단 | why 19.1, order S19 2줄 'Keep looking at me — this mask is giving you oxygen.' |
| 오답 '의사 선생님'은 3인칭 호칭이 아님 | 맞음 — 10.1 오답2 '의사 선생님께'는 제3자. **대화 상대를 그 사람 앞에서 3인칭으로 부른 오답·order 줄 0**(전수 검색: 오답의 '환자님'은 2인칭 호칭, order S4의 he/him은 환자 앞의 남편, 소아 S12는 모두 you) | — |

## 세기 (원본 → 사본)
- **오답 둘 다 사실문:** **8 → 7**(109문장의 6.4%) — 원본 7.4·15.3·16.3·16.4·17.2·17.3·17.4·18.3 / 사본 7.4·16.3·16.4·17.1·17.2·17.3·18.3. 15.3·17.4는 같은 모양으로 풀었고, **17.1은 원래 같은 틀이었으나 두 칸 모두 안전 실패**(자해 위기에서 챙길 것을 지지→휴식·설명)라 사실 둘로 감 — '지지를 꼭 챙기겠다'는 약속뿐이라 어느 세부를 바꿔도 위기 대응이 빠짐. 칸 모양(손으로 단 표, 218칸): 같은 틀·세부 200→196 · 사실 18→20 · 앞 단계 0→1(15.1) · 뒤 단계 0→1(20.2).
- **'~려고·~려면':** 오답 칸 2 / 정답 ko 1 — 둘 다 9.1, 정답 ko 자체가 '해 드리려면' 틀이라 같은 틀을 유지한 것. **오답 쪽 몰림 없음**(원본·사본 같음). 다른 표지(오답 칸 / 정답 ko 문장): '~기 전에' 0→1 / 0 · '~는 동안' 5→4 / 2 · '~도록' 4 / 2 · 조건 '~면' 28→27 / 12 · '먼저' 7 / 3 · '~고 나서/뒤' 0 / 0 — 모두 정답 쪽 두 배(칸 기준) 안팎.
- **대화 상대를 3인칭으로 부른 오답·order 줄:** 0 → 0.
- **두 오답 모두 정답보다 긴 문장:** 11 → 0(2.4·5.2·12.2·17.0·17.3·17.4·18.1·18.2·18.4·19.0·19.4).
- **빈칸 정답 위치(1~4번 칸):** 28·27·27·27 → 28·27·27·27 — 고르게 나뉨. 빈칸을 옮긴 1.1·17.2·20.1도 정답 칸 자리를 원래대로 두었습니다. **수정 담당도 선택지를 바꿀 때 정답 칸 자리를 그대로 두세요**(사본의 순서를 그대로 쓰면 됨).
- **되풀이 상한 — 어간 기준(조사 떼고 활용형 묶음, `_stems.py`: 보다·지켜보다·살펴보다·묻다/물어보다/여쭤보다·있다·듣다·앉다·쉬다·기다리다·말하다·적다 등):** **원본 초과 1 — 쉬다 6**(0.2·4.1·5.0·9.0·11.2·15.3) → **사본 최대 5**(적다·쉬다·묻다·손·기록 각 5). 검사기식(앞 두 음절) 셈도 원본·사본 모두 최대 5, W19 0. **적다·쉬다·묻다·손·기록은 상한에 닿아 있어 수정 담당이 오답에 새로 쓰면 넘습니다**(사본 검토 중 기록·가족·묻다가 6이 되어 16.0·16.3 새 값을 두 번 바꿨음).
- **W18(같은 빈칸 오답·decoy 4회 이상):** 0 → 0(first·alone·chart·sign이 4회가 되는 것을 피해 고름).
- **decoy 모양:** 어느 청크 자리에도 안 맞는 것 8 → 0 · 장소 구 몰림 없음.

## 구조 관찰 (고칠 것 아님, 부르는 쪽 판단용)
- **en 쪽 문제는 B 반영만으로 해결되지 않습니다.** 19.1 'only oxygen'(keyPhrase), 19.3 'just let it happen', 7.1 'very safe'·7.2 'exactly … ensure'(keyPhrase)·7.3 'extremely rare', 15.2·15.3 'will pass (soon)', 18.3 원인 단정, 문장 ko 17.2 '모셔올게요'·20.2 '모셔와서' — A 메모와 같은 지적이고, B는 why·order에서 되풀이하지 않게만 했습니다.
- **13.0 빈칸(an ___)은 그대로 둠.** 'an' 때문에 오답이 umbrella·ice pack·extra chair처럼 동떨어진 물건인데, 같은 분야 사람(orderly·intern)으로 바꾸면 넣어 읽을 때 통역사 대신 엉뚱한 사람을 부르는 말(호출 대상 바꾸기), 가족은 통역 기준 위반, iPad는 원격 통역이라 정답 둘입니다. 빈칸을 clearly 등 다른 말로 옮길지 정해 주세요.
- **경계로 통과시킨 order 교환:** S1 3↔4, S2 1↔2(반영→인정), S13 2↔3, S14 3↔4, S16 1↔2(권리 존중이 먼저인 것이 표준), S17 1↔2. 환자 첫마디(tagline)가 있어 어느 줄이든 그 말을 가리킬 수 있는 것이 이 주제 order의 공통 약점이었습니다.
- **빈칸 오답의 어려움:** 이 주제 문장은 감정·안심 표현이라 '같은 분야의 틀린 말'이 곧 다른 위로가 되어 정답 둘이 되기 쉬웠습니다(face this bravely·one minute at a time·tell me however·fasting alone·talk it through privately). 그래서 새 오답 일부는 문법은 맞지만 다소 딱딱합니다. 남은 것 중 경계로 둔 것: 3.5 grow, 8.3 unpaid/unwashed/untied, 11.1 washing/folding/clapping, 12.1 break, 13.1 debt, 18.0 daily/nearby — 병원·아이 맥락에서 아주 엉뚱하지는 않아 남겼습니다.
- 값을 다시 바꾸면 `_patch.py` → `_stats.py` → `verify_one_theme.py` 순서로 돌려 주세요(patch가 길이·정답 칸 자리·decoy·15단어를 assert).

## 종합
고칠 것을 반영하면 내보내도 됩니다. 다만 **안전 11건(16.0 오답1·decoy·빈칸, 17.1 오답 둘, 17.2 decoy, 8.2 decoy, 11.0 빈칸, why 19.1·19.3, order S7)은 반영 없이 내보내면 안 되고**, en 쪽 문제(19.1 only oxygen·19.3 just let it happen·S7 안전성 단언)는 B 반영과 별도로 부르는 쪽 판단이 필요합니다. 반영값은 사본에 다 들어 있고 검사기 위반 0·경고 0입니다.

## 고칠 것 — 124건 (안전 11 · 정답 둘 34 · 기타 79)
빈칸 45(안전 2 · 정답둘 13 · 기타 30) · decoy 16(안전 3 · 정답둘 5 · 기타 8) · 오답1 18(안전 2 · 정답둘 11 · 기타 5) · 오답2 18(안전 1 · 정답둘 5 · 기타 12) · order 17(안전 1 · 정답둘 0 · 기타 16) · why 10(안전 2 · 정답둘 0 · 기타 8)

[안전]·[정답둘]·[기타]의 사유는 **원래 값**에 대한 것이고, 모양은 오답 두 칸(S 같은 틀·세부 / P 앞 단계 / N 뒤 단계 / F 사실) 원본→권고입니다. 빈칸 정답 칸 자리는 원래와 같게 두었습니다(옮긴 빈칸 포함). 값은 전부 사본 `_reviewB_or-preop-anxiety_after.yaml`에 들어 있습니다.

### 0. 수술 절차 간단 설명
- **0.0** `Let me walk you through what happens step by step.` — 무슨 일이 일어날지 단계별로 안내해 드릴게요.  (모양 SS→SS)
  - 빈칸 [정답둘] step by step / all at once / in a hurry / right away (정답 step by step) — right away — 'Let me walk you through what happens right away'는 '바로 다음에 일어날 일을 안내할게요'로 이 장면에서 그대로 맞는 말
    - 새 값: answer `step by step` · step by step / all at once / in a hurry / in one go
- **0.1** `First we'll take you back, then the anesthesia team will get you comfortable.` — 먼저 안으로 모시고, 그다음 마취팀이 편안하게 해 드릴 거예요.  (모양 SS→SS)
  - 빈칸 [기타] apologetic / nervous / comfortable / exhausted (정답 comfortable) — apologetic — 마취팀이 환자를 '미안해하게' 만든다는 말은 장면과 동떨어져 읽기만 해도 걸러짐(파일럿 2). 같은 분야(마취 전후 환자 상태)의 틀린 말로
    - 새 값: answer `comfortable` · restless / nervous / comfortable / exhausted
  - decoy [정답둘] `ready` — `ready` — 3번 자리에 넣으면 'the anesthesia team will get you ready'(마취팀이 준비시켜 드릴 거예요)로 이 장면에서 그대로 맞는 문장
    - 새 값: `, then your family`
- **0.4** `I'll be right here with you the whole time.` — 제가 계속 옆에 있을 거예요.  (모양 SS→SS)
  - 오답1 [정답둘] "제가 계속 옆에 앉아 있을 거예요." — '옆에 앉아 있을' — 정답 행동(옆에 있기)에 '앉아'를 더한 말이라 정답 둘
    - 새 값: **"제가 계속 밖에 있을 거예요."**
  - 오답2 [기타] "제가 잠깐 옆에 있을 거예요." — '잠깐' — '계속'의 반대말로 뒤집은 오답(⑤). 들리는 자리(right here)의 장소만 바꿈
    - 새 값: **"제가 계속 문 앞에 있을 거예요."**
  - 빈칸 [정답둘] up there / back there / right here / out there (정답 right here) — back there — 'I'll be back there with you the whole time'은 순회간호사가 '수술실 안에서도 함께 있을게요'라고 할 때 실제로 쓰는 말이라 정답 둘
    - 새 값: answer `right here` · up there / over there / right here / out there
  - decoy [정답둘] `all morning` — `all morning` — 4번 자리에 넣으면 'I'll be right here with you all morning'(아침 내내 옆에 있을게요)으로 ko '계속 옆에'와 같은 뜻
    - 새 값: `with your wife`

### 1. 대기 시간 안내
- **1.0** `The team is finishing the case before yours right now.` — 지금 팀이 환자님 앞 수술을 마무리하고 있어요.  (모양 SS→SS)
  - 오답2 [기타] "지금 팀이 환자님 다음 수술을 마무리하고 있어요." — '다음 수술을 마무리' — 내 차례 뒤 수술이 지금 끝나 간다는 말은 논리로 걸러짐(앞·다음을 뒤집은 꼴). 들리는 자리(the case)를 다른 일로
    - 새 값: **"지금 팀이 오전 회의를 마무리하고 있어요."**
- **1.1** `It should be about another thirty minutes or so.` — 앞으로 삼십 분 정도 더 걸릴 것 같아요.  (모양 SS→SS)
  - 빈칸 [정답둘] thirty / three / sixty / ten (정답 thirty) — 숫자끼리(thirty/three/sixty/ten) — 'about another sixty/ten minutes'도 이 장면에서 그대로 맞고 ko 없이는 못 정함(core-safety-or 20.2와 같은 처리). 빈칸을 why가 가르치는 should로 옮김. 정답 칸은 원래대로 1번
    - 새 값: answer `should` · should / has to / used to / had to
- **1.2** `I'll come right back and update you if anything changes.` — 바뀌는 게 있으면 바로 와서 알려 드릴게요.  (모양 SS→SS)
  - 빈칸 [기타] update / remind / thank / teach (정답 update) — thank·teach — '바뀌면 와서 고마워할게요/가르칠게요'는 우스운 말이라 읽기만 해도 걸러짐. 같은 분야(대기 중 환자에게 하는 일)의 틀린 동사로
    - 새 값: answer `update` · update / remind / move / wake
- **1.4** `I know waiting is the hardest part.` — 기다리는 게 제일 힘드시다는 거 알아요.  (모양 SS→SS)
  - 빈칸 [정답둘] hardest / longest / shortest / first (정답 hardest) — longest — 'I know waiting is the longest part'는 이 장면에서 그대로 하는 공감의 말이라 ko 없이는 정답 둘
    - 새 값: answer `hardest` · hardest / safest / shortest / first
  - decoy [정답둘] `the longest part` — `the longest part` — 2번 자리에 넣으면 위 빈칸과 같은 'waiting is the longest part'가 되어 장면에서 맞는 다른 공감 문장
    - 새 값: `the best part`
- **1.5** `I'll check on you again soon.` — 곧 다시 와서 살펴볼게요.  (모양 SS→SS)
  - decoy [정답둘] `later` — `later` — 2번 자리에 넣으면 'I'll check on you again later'(나중에 다시 살펴볼게요)로 ko '곧 다시 와서 살펴볼게요'와 거의 같은 말
    - 새 값: `I'll page the team`

### 2. 불안 감정 경청
- **2.2** `I'm right here, and you can tell me whatever you're feeling.` — 제가 여기 있으니, 느끼는 걸 뭐든 말씀해 주세요.  (모양 SS→SS)
  - 빈칸 [정답둘] however / whenever / wherever / whatever (정답 whatever) — however — 'you can tell me however you're feeling'은 '어떤 기분이든 말해 주세요'로 통하는 영어라 정답 둘
    - 새 값: answer `whatever` · whichever / whenever / wherever / whatever
- **2.3** `It's okay to feel scared before an operation.` — 수술 전에 무서운 건 괜찮아요.  (모양 SS→SS)
  - 빈칸 [기타] exam / interview / operation / appointment (정답 operation) — interview — 면접은 병원 밖 분야라 동떨어짐(파일럿 2). 같은 분야의 틀린 명사로(관사 an 유지)
    - 새 값: answer `operation` · exam / X-ray / operation / appointment
- **2.4** `You don't have to hide what you're feeling from me.` — 저한테는 느끼는 걸 숨기지 않으셔도 돼요.  (모양 SS→SS)
  - 오답1 [기타] "남편분께는 느끼는 걸 숨기지 않으셔도 돼요." — 두 오답(19·19자)이 모두 정답(18자)보다 김 — 오답 하나는 정답 길이 이하(25주제 규칙). 같은 세부를 줄여서
    - 새 값: **"남편께는 느끼는 걸 숨기지 않으셔도 돼요."**
  - 빈칸 [기타] fix / prove / measure / hide (정답 hide) — fix·prove·measure — 뒤의 from me와 이어지지 않아 문법으로 걸러짐(파일럿 2). 'X what you're feeling from me'가 문법상 되는 틀린 동사로(배우다·듣다·따라 하다)
    - 새 값: answer `hide` · learn / hear / copy / hide
- **2.5** `Thank you for sharing that with me.` — 그렇게 말씀해 주셔서 감사해요.  (모양 SS→SS)
  - 빈칸 [기타] hiding / repeating / sharing / explaining (정답 sharing) — explaining — 'explaining that with me'는 비문이라 문법으로 걸러짐. with me와 이어지는 다른 동사로
    - 새 값: answer `sharing` · hiding / repeating / sharing / checking
- **order** [기타] 3↔4 교환이 자연스러움('That's understandable. Thank you for sharing that with me. You can tell me whatever you're feeling about all of it.' — 환자가 이미 털어놓은 말에 감사하고 더 말하라고 초대). 4줄이 3줄의 말을 가리키게
  - 3줄 "You can tell me whatever you're feeling about all of it." → **"You can tell me whatever you're feeling, even the scary parts."** (ko: 무서운 부분까지 뭐든 느끼는 걸 말씀해 주세요)
  - 4줄 "Thank you for sharing that with me." → **"Thank you for trusting me with them."** (ko: 그런 마음을 털어놓아 주셔서 감사해요)
  - why → 먼저 마음에 걸리는 게 많아 보인다고 반영하고, 그 감정이 당연하다고 인정한 뒤, 무서운 부분까지 말해도 된다고 초대하고, 그것을 털어놓아 준 것에 감사해요.

### 3. 심호흡 이완 유도
- **3.1** `Now breathe out gently, like you're blowing out a candle.` — 이제 촛불을 끄듯이 부드럽게 숨을 내쉬어 봐요.  (모양 SS→SS)
  - 오답2 [기타] "이제 촛불을 끄듯이 부드럽게 숨을 들이마셔 봐요." — '촛불을 끄듯이 … 들이마셔 봐요' — 촛불을 끄면서 들이마실 수는 없어 논리로 걸러짐. 들리는 자리(gently)를 다른 방법으로
    - 새 값: **"이제 촛불을 끄듯이 길게 숨을 내쉬어 봐요."**
- **3.2** `You're doing great — let's do that a few more times.` — 아주 잘하고 계세요 — 몇 번만 더 해 봐요.  (모양 SS→SS)
  - 빈칸 [정답둘] more / last / final / late (정답 more) — last·final — 'let's do that a few final/last times'(마지막으로 몇 번 더)는 이 장면에서 같은 뜻으로 통함. late는 비문. 문법은 맞고 뜻이 틀린 말로
    - 새 값: answer `more` · more / other / hard / odd
- **order** [기타] 3↔4 교환이 자연스러움('숨 쉴 때마다 몸이 편안해질 거예요 → 잘하고 계세요, 몇 번 더 해 봐요'). 4줄이 3줄의 '몇 번 더'를 가리키게
  - 4줄 "Each breath will help your body relax a little more." → **"Each of those extra breaths will help your body relax a little more."** (ko: 그렇게 더 쉬는 숨마다 몸이 조금씩 더 편안해질 거예요)
  - why → 코로 들이쉬는 것부터 시작하고, 이어서 내쉬는 방법을 안내하고, 한 바퀴를 마친 환자를 격려하며 반복을 청한 뒤, 그 반복이 주는 효과를 알려요.

### 4. 가족 면회 안내
- **4.0** `Your husband can stay with you right up until we head to the OR.` — 수술실로 가기 직전까지 남편분이 함께 계실 수 있어요.  (모양 SS→SS)
  - 빈칸 [기타] sleep / work / sing / stay (정답 stay) — sleep — 'Your husband can sleep with you'는 성적인 뜻으로 읽힘(V21 취지). sing은 우스운 말. 장면에서 틀린 말로(eat는 금식 환자에게 먹어도 된다는 말로 읽혀 피함)
    - 새 값: answer `stay` · travel / work / scrub / stay
- **4.1** `He'll wait in the family lounge and we'll update him during surgery.` — 남편분은 가족 대기실에서 기다리시고, 수술 중에 저희가 소식을 전해 드릴게요.  (모양 SS→SS)
  - 빈칸 [기타] cafeteria / garage / lounge / pharmacy (정답 lounge) — garage — 'family garage'는 우스운 말이라 걸러짐. 같은 분야(병원 안 장소)의 틀린 명사로
    - 새 값: answer `lounge` · cafeteria / clinic / lounge / pharmacy
- **4.3** `Your family can wait in the same lounge the whole time.` — 가족분들은 같은 대기실에서 계속 기다리실 수 있어요.  (모양 SS→SS)
  - 오답2 [기타] "가족분들은 같은 대기실에서 잠시만 기다리실 수 있어요." — '잠시만' — '계속'의 반대말로 뒤집은 오답(⑤). 들리는 자리(same)를 장소로
    - 새 값: **"가족분들은 1층 대기실에서 계속 기다리실 수 있어요."**

### 5. 회복 과정 설명
- **5.2** `Once you're stable and awake, we'll move you to your room.` — 상태가 안정되고 깨어나시면 병실로 옮겨 드릴게요.  (모양 SS→SS)
  - 오답2 [기타] "상태가 안정되고 깨어나시면 수술실로 옮겨 드릴게요." — 두 오답(25·23자)이 모두 정답(22자)보다 김. 또 '깨어나시면 수술실로'는 논리로 걸러짐. 들리는 자리(your room)를 해 없는 장소로
    - 새 값: **"상태가 안정되고 깨어나시면 창가로 옮겨 드릴게요."**
  - why [기타] `Once는 조건이 갖춰진 뒤라는 뜻이라 안정이 먼저라는 순서를 알려요. stable and awake로 이동 기준이 두 가지임을 밝혀요.` — 'stable and awake로 이동 기준이 두 가지임을 밝혀요' — 회복실에서 병실로 옮기는 기준은 통증·구역·활력징후 등 더 많아 '두 가지'는 사실과 다름
    - 새 값: `Once는 조건이 갖춰진 뒤라는 뜻이라 안정이 먼저라는 순서를 알려요. stable and awake는 옮기기 전에 확인하는 것 가운데 환자가 알아듣기 쉬운 두 가지를 짚은 말이에요.`

### 6. 통증 두려움 호소
- **6.0** `We have a clear plan to keep your pain under control.` — 통증을 조절할 명확한 계획이 있어요.  (모양 SS→SS)
  - 빈칸 [기타] plan / rule / price / story (정답 plan) — price·story — '통증을 조절할 분명한 가격/이야기'는 동떨어져 걸러짐. 같은 분야(병원 문서)의 틀린 명사로
    - 새 값: answer `plan` · plan / rule / form / record
- **6.1** `You'll be able to tell us your pain level, and we'll adjust the medication.` — 통증 정도를 말씀해 주시면 약을 조절해 드릴게요.  (모양 SS→SS)
  - 빈칸 [기타] color / name / level / price (정답 level) — color·price — '통증 색깔/가격'은 우스운 말이라 걸러짐. 같은 분야의 틀린 명사로(통증 일지·약)
    - 새 값: answer `level` · diary / name / level / pill
- **6.2** `The goal is to keep you comfortable enough to rest and heal.` — 목표는 편안하게 쉬고 회복하실 수 있게 하는 거예요.  (모양 SS→SS)
  - decoy [기타] `talk and laugh` — `talk and laugh` — 'and heal' 자리에 넣으면 'rest talk and laugh'가 되어 어느 자리에도 안 맞음(모양). 'and heal'과 같은 모양의 틀린 구로
    - 새 값: `and go home`
- **order** [기타] 2↔3('계획이 있어요 → 그래서 아프면 바로 말해 달라는 거예요 → 통증 정도를 말하는 데서 시작해요'), 3↔4(With that·That's why가 어느 줄 뒤에나 붙음) 교환이 자연스러움. 3줄이 2줄의 '통증 정도'를, 4줄이 3줄의 '일찍 알리기'를 가리키게
  - 3줄 "That's why we ask you to tell us the moment something starts to hurt." → **"Please tell us the moment that level starts to rise."** (ko: 그 정도가 오르기 시작하면 바로 말씀해 주세요)
  - 4줄 "With that, you can be comfortable enough to rest and heal." → **"Catching it early like that keeps you comfortable enough to rest and heal."** (ko: 그렇게 일찍 잡으면 쉬고 회복할 만큼 편안하실 수 있어요)
  - why → 통증을 조절할 계획이 있다고 먼저 알리고, 그 계획이 환자가 말하는 통증 정도에서 시작된다고 설명하고, 그 정도가 오르면 바로 말해 달라고 청한 뒤, 그렇게 일찍 잡을 때 얻는 목표로 맺어요.

### 7. 마취 각성 못할까 두려움
- **7.0** `The anesthesia team monitors you every second you're asleep.` — 마취팀이 환자님이 잠든 매초를 감시하고 있어요.  (모양 SS→SS)
  - 빈칸 [기타] greets / monitors / dresses / weighs (정답 monitors) — greets·dresses·weighs — '잠든 매초 인사/옷 입히기/몸무게'는 우스운 말이라 걸러짐. 같은 분야(간호 동작)의 틀린 동사로
    - 새 값: answer `monitors` · wakes / monitors / turns / bathes
- **7.1** `Modern anesthesia is very safe and carefully controlled.` — 요즘 마취는 아주 안전하고 신중하게 조절돼요.  (모양 SS→SS)
  - why [기타] `very safe는 완전 무위험이 아니라 매우 안전하다는 정직한 정도 표현이에요. carefully controlled가 용량을 사람이 조절한다는 근거를 줘요.` — 'very safe·carefully controlled가 근거를 준다'고만 설명 — 간호사가 마취 안전성을 단언하는 말(마취과 몫, A 메모)을 그대로 칭찬함. 역할 경계를 덧붙임
    - 새 값: `very safe는 완전 무위험이 아니라 매우 안전하다는 정도 표현이에요. 다만 마취의 위험을 설명하는 건 마취과 의사의 몫이라, 더 물으면 마취팀과 직접 이야기하도록 이어 줘요.`
- **7.2** `Waking up smoothly is exactly what they're trained to ensure.` — 순조롭게 깨어나도록 하는 게 바로 그들이 훈련받은 일이에요.  (모양 SS→SS)
  - 빈칸 [기타] trained / paid / born / dressed (정답 trained) — born·dressed — '태어나서/옷을 입어서 보장한다'는 우스운 말이라 걸러짐. 'what they're ___ to ensure'가 문법상 되는 틀린 말로
    - 새 값: answer `trained` · trained / paid / asked / told
  - why [기타] `exactly는 바로 그것이라고 못 박아 안심의 근거로 삼아요. trained to ensure로 우연이 아니라 훈련된 역할이라는 점을 말해요.` — 'exactly로 못 박아 안심의 근거로 삼아요' — 결과 보장(ensure)을 간호사 말로 못 박게 가르침(A 메모·주제 기준: 마취 위험 설명은 마취과 몫)
    - 새 값: `trained to ensure는 순조로운 각성이 우연이 아니라 그들이 훈련받은 일이라는 뜻이에요. 결과를 보장하는 말로 들릴 수 있어, 위험에 대한 질문은 마취팀이 답하도록 이어 줘요.`
- **7.3** `Not waking up is extremely rare with modern monitoring.` — 다시 깨어나지 못하는 건 요즘 감시 체계에서 극히 드물어요.  (모양 SF→SF)
  - 오답2 [정답둘] "마취가 진행되는 동안 마취팀이 곁에서 계속 지켜봐요." — '마취가 진행되는 동안 마취팀이 곁에서 계속 지켜봐요' — 같은 상황 7.0·7.4의 정답(마취팀이 계속 감시)과 같은 말. 해 없는 다른 사실로(위험 질문은 마취과로)
    - 새 값: **"궁금한 건 마취과 선생님께 직접 여쭤봐도 돼요."**
  - why [기타] `extremely rare는 불가능하다고 단정하지 않고 극히 드문 정도로 말해 정직하게 안심시켜요. with modern monitoring이 그렇게 말할 수 있는 근거를 붙여요.` — '극히 드물다고 정직하게 안심시켜요' — 위험의 크기를 간호사가 말하게 가르침(마취과 몫, A 메모). 역할 경계를 덧붙임
    - 새 값: `extremely rare는 불가능하다고 단정하지 않는 정도 표현이고, with modern monitoring이 그 근거예요. 위험이 얼마나 드문지 더 묻는다면 마취과 의사가 설명하도록 이어 줘요.`
- **order** [안전] 3줄 'That's why modern anesthesia is very safe and carefully controlled'는 간호사가 마취 안전성을 결론처럼 단언하는 말(마취과 몫, 주제 기준). 또 2↔3('매초 지켜봐요 → 그래서 아주 안전해요 → 심장과 호흡을 봐요'), 3↔4 교환이 자연스러움. 3줄은 2줄을 가리키는 말로, 4줄은 위험 이야기를 마취과로 잇는 맺음으로
  - 3줄 "That's why modern anesthesia is very safe and carefully controlled." → **"Watching that closely is how they keep you safe."** (ko: 그렇게 가까이 지켜보는 게 환자님을 안전하게 지키는 방법이에요, note: 이유)
  - 4줄 "Waking up smoothly is exactly what they're trained to ensure." → **"Your anesthesiologist will talk with you about all of this before surgery."** (ko: 수술 전에 마취과 선생님이 이 모든 걸 직접 이야기해 드릴 거예요, note: 연결, icon: speech)
  - why → 마취팀이 잠든 동안 매초 지켜본다고 시작하고, 심장과 호흡을 본다고 구체화한 뒤, 그렇게 지켜보는 것이 안전을 지키는 방법이라고 잇고, 자세한 이야기는 마취과 선생님이 직접 한다고 맺어요.

### 8. 이전 나쁜 수술 경험
- **8.0** `That sounds like a really frightening experience last time.` — 지난번엔 정말 무서운 경험이셨겠어요.  (모양 SS→SS)
  - 빈칸 [정답둘] last / next / this / that (정답 last) — that — 'a really frightening experience that time'(그때)은 환자가 말한 지난번을 가리켜 정답과 같은 뜻
    - 새 값: answer `last` · last / next / this / every
- **8.2** `We'll listen to you closely and stay ahead of your pain this time.` — 저희가 가까이서 귀 기울이고 통증보다 한발 앞서 대비할게요.  (모양 SS→SS)
  - decoy [안전] `next week` — `next week` — 2번 자리에 넣으면 'We'll listen to you next week and stay ahead of your pain' — 통증을 들어 주는 일을 다음 주로 미루는 문장(처치를 늦추는 시각 decoy)
    - 새 값: `quietly`
- **8.4** `I'm going to check on your pain often today.` — 오늘은 통증을 자주 확인하러 올게요.  (모양 SF→SF)
  - 빈칸 [기타] often / weekly / monthly / yearly (정답 often) — weekly·monthly·yearly — 모두 뒤의 today와 어긋나 논리로 걸러짐. once·later는 넣어 읽으면 통증 확인을 줄이거나 미루는 지시가 되어 피함. 같은 자리의 해 없는 틀린 부사로
    - 새 값: answer `often` · often / loudly / quietly / politely
- **order** [기타] 1↔2 교환이 자연스러움('이야기해 주셔서 감사해요 → 정말 무서운 경험이셨겠어요' — 감사가 먼저 와도 됨). 감사 줄을 빼고, 2줄이 1줄의 last time을 this time으로 받고, 3줄이 2줄의 약속을, 4줄이 3줄의 '들르기'를 가리키게
  - 2줄 "Thank you for telling me about it." → **"This time, we'll listen to you closely and stay ahead of your pain."** (ko: 이번에는 가까이서 귀 기울이고 통증보다 앞서 대비할게요, note: 약속, icon: shield)
  - 3줄 "This time, we'll listen to you closely and stay ahead of your pain." → **"That means I'll check on your pain often today."** (ko: 그러니 오늘은 통증을 자주 확인하러 올게요, note: 실행, icon: bell)
  - 4줄 "That means I'll check on your pain often today." → **"Each time I come by, tell me honestly how much it hurts."** (ko: 제가 들를 때마다 얼마나 아픈지 솔직하게 말씀해 주세요, note: 요청, icon: speech)
  - why → 지난 경험에 먼저 공감하고, 이번에는 귀 기울이며 통증보다 앞서 대비하겠다고 약속한 뒤, 그 약속을 자주 확인하러 오는 것으로 구체화하고, 들를 때마다 솔직하게 말해 달라고 청해요.

### 9. 종교·문화적 요구
- **9.0** `Of course — please take the time you need to pray.` — 물론이죠 — 기도하는 데 필요한 시간을 가지세요.  (모양 SS→SS)
  - why [기타] `Of course로 먼저 흔쾌히 수락해 환자가 눈치 보지 않게 해요. the time you need는 시간의 길이를 환자가 정한다는 뜻이에요.` — '시간의 길이를 환자가 정한다는 뜻' — 수술 일정이 있어 지킬 수 없는 약속을 그대로 가르침(A 메모). 팀과 맞춘다는 단서로
    - 새 값: `Of course로 먼저 흔쾌히 수락해 환자가 눈치 보지 않게 해요. the time you need는 서두르지 않아도 된다는 뜻이라, 수술 시각이 정해져 있으면 팀에 알려 기도 시간을 맞춰요.`
- **9.1** `Is there anything I can do to make that easier for you?` — 그걸 좀 더 편하게 해 드리려면 제가 뭘 하면 될까요?  (모양 SS→SS)
  - 오답1 [정답둘] "그걸 좀 더 편하게 해 드리려면 제가 뭘 가져오면 될까요?" — '제가 뭘 가져오면 될까요' — '뭘 하면'을 '뭘 가져오면'으로 좁힌 말이라 정답 행동(도울 방법 묻기)에 들어감. 들리는 자리(easier)를 해 없는 말로
    - 새 값: **"그걸 좀 더 길게 해 드리려면 제가 뭘 하면 될까요?"**
- **order** [기타] 2↔3 교환이 자연스러움('기도할 사생활이 필요하면 알려 주세요 → 더 편하게 할 방법이 있을까요?'). 3줄이 2줄의 '할 수 있는 일'의 예가 되게
  - 3줄 "Please let me know if you'd like some privacy for it." → **"For example, I can give you some privacy for it."** (ko: 예를 들면, 기도하실 수 있게 사생활을 지켜 드릴 수 있어요)
  - why → 기도할 시간을 흔쾌히 허락하고, 더 편하게 할 방법을 물은 뒤, 그 예로 사생활을 지켜 줄 수 있다고 하고, 신념이 치료만큼 중요하다고 이유를 밝혀요.

### 10. 정보 과다 요구 환자
- **10.0** `I can tell you've done a lot of research — that's good.` — 조사를 많이 하신 걸 알겠어요 — 좋은 일이에요.  (모양 SS→SS)
  - 오답2 [기타] "조사를 조금 하신 걸 알겠어요 — 좋은 일이에요." — '조사를 조금' — '많이'의 반대말로 뒤집은 오답(⑤). 들리는 자리(research)를 다른 일로
    - 새 값: **"운동을 많이 하신 걸 알겠어요 — 좋은 일이에요."**
  - 빈칸 [기타] laundry / cooking / shopping / research (정답 research) — laundry·cooking·shopping — 집안일은 장면과 동떨어져 걸러짐(파일럿 2). 'done a lot of ___'가 되는 같은 장면의 틀린 명사로
    - 새 값: answer `research` · paperwork / waiting / exercise / research
  - decoy [기타] `a lot of notes` — `a lot of notes` — 'you've done a lot of notes'는 비문이라 모양으로 걸러짐. 같은 자리·같은 모양의 틀린 구로
    - 새 값: `a lot of walking`
- **10.2** `Your surgeon can answer the more detailed medical questions.` — 더 자세한 의학적 질문은 집도의가 답해 드릴 수 있어요.  (모양 SS→SS)
  - 빈칸 [기타] detailed / expensive / painful / crowded (정답 detailed) — expensive·painful·crowded — '비싼/아픈/붐비는 의학 질문'은 동떨어지거나 우스워 걸러짐. 간호사도 답하는 쪽의 질문을 가리키는 틀린 형용사로
    - 새 값: answer `detailed` · detailed / basic / routine / common
- **order** [기타] 1↔2 교환이 자연스러움('질문을 준비해 온 건 현명해요 → 조사를 많이 하신 걸 알겠어요' — 칭찬 둘은 어느 쪽이 먼저여도 됨). 칭찬 줄을 하나로 줄이고, 3줄이 2줄의 '가장 중요한 것'을, 4줄이 3줄의 '집도의에게 물을 것'을 가리키게
  - 2줄 "That's smart, coming prepared with questions." → **"Let me focus on what matters most for you today."** (ko: 오늘은 가장 중요한 것에 집중할게요, note: 초점, icon: compass)
  - 3줄 "Let me focus on what matters most for you today." → **"Anything beyond that, your surgeon can answer in more detail."** (ko: 그 밖의 것은 집도의가 더 자세히 답해 드릴 수 있어요, note: 안내, icon: scalpel)
  - 4줄 "For anything beyond that, your surgeon can answer the more detailed medical questions." → **"Please write down those questions so you don't forget them."** (ko: 잊지 않게 그 질문들을 적어 두세요, note: 요청, icon: pencil)
  - why → 조사한 노력을 먼저 인정하고, 오늘은 가장 중요한 것에 집중하겠다고 말한 뒤, 그 밖의 것은 집도의가 자세히 답한다고 알리고, 그 질문들을 잊지 않게 적어 두라고 청해요.

### 11. 침묵·회피 불안 환자
- **11.0** `You seem a little quiet — that's okay.` — 좀 조용해 보이세요 — 괜찮아요.  (모양 SS→SS)
  - 빈칸 [안전] tired / pale / quiet / red (정답 quiet) — pale·red — 'You seem a little pale/red — that's okay'는 창백·홍조라는 임상 징후를 괜찮다고 넘기는 말이라 넣어 읽으면 잘못된 안심. 징후가 아닌 틀린 형용사로
    - 새 값: answer `quiet` · tired / early / quiet / formal
- **11.2** `I'm here whenever you feel like talking.` — 이야기하고 싶어지시면 언제든 제가 여기 있을게요.  (모양 SS→SS)
  - 오답2 [정답둘] "이야기하고 싶어지시면 언제든 제가 여기 앉을게요." — '제가 여기 앉을게요' — 여기 있는 것을 '앉아서'로 좁힌 말이라 정답 둘(0.4 오답1과 같은 틀). 들리는 자리(here)를 장소로
    - 새 값: **"이야기하고 싶어지시면 언제든 제가 문 앞에 있을게요."**
- **11.3** `You don't have to say anything right now.` — 지금 당장 무슨 말씀을 하지 않으셔도 돼요.  (모양 SS→SS)
  - 빈칸 [기타] last night / right now / next year / yesterday (정답 right now) — last night·yesterday — 'don't have to … yesterday'는 시제가 안 맞아 문법으로 걸러짐. 앞으로의 틀린 시각으로
    - 새 값: answer `right now` · tonight / right now / next year / this week
- **11.4** `I'll just sit here with you for a while.` — 잠시 동안 그냥 옆에 앉아 있을게요.  (모양 SS→SS)
  - 빈칸 [기타] lie / walk / kneel / sit (정답 sit) — lie — 'I'll just lie here with you'(옆에 누워 있을게요)는 간호사-환자 경계를 넘는 말로 읽힘. 해 없는 틀린 자세 동사로
    - 새 값: answer `sit` · stand / walk / kneel / sit
- **order** [기타] 3↔4 교환이 자연스러움('그냥 옆에 앉아 있을게요 → 지금 말하지 않으셔도 돼요'). 4줄이 3줄의 '말하지 않아도 됨'을 받게
  - 4줄 "I'll just sit here with you for a while." → **"Instead, I'll just sit here with you for a while."** (ko: 대신 잠시 동안 그냥 옆에 앉아 있을게요)
  - why → 조용해 보인다고 수용하며 시작하고, 손 떨림을 관찰한 대로 전한 뒤, 그것에 대해 말하지 않아도 된다고 압박을 풀고, 말 대신 곁에 앉아 있겠다고 맺어요.

### 12. 소아 놀이 통한 안심
- **12.1** `You can hold your teddy bear the whole time.` — 계속 곰인형을 안고 있어도 돼요.  (모양 SS→SS)
  - 오답1 [기타] "곰인형을 잠깐 안고 있어도 돼요." — '잠깐 안고' — '계속'의 반대말로 뒤집은 오답(⑤). 들리는 자리(hold)를 해 없는 동작으로
    - 새 값: **"계속 곰인형을 쓰다듬어도 돼요."**
- **12.2** `Let's pretend we're blowing up a big balloon together.` — 우리 함께 큰 풍선을 부는 척해 봐요.  (모양 SS→SS)
  - 오답2 [기타] "우리 함께 작은 풍선을 부는 척해 봐요." — 두 오답(17·16자)이 모두 정답(15자)보다 김. 같은 세부를 같은 길이로
    - 새 값: **"우리 함께 작은 풍선 부는 척해 봐요."**
- **order** [기타] 2↔3 교환이 자연스러움('그 공기를 풍선이라고 해 봐요 → 들이마시는 동안 곰인형을 안아도 돼요' — 둘 다 1줄의 공기를 가리킴). 3줄이 2줄의 곰인형을 받게
  - 3줄 "Let's pretend that air is a big balloon we're blowing up together." → **"While you hug it, let's pretend that air is a big balloon."** (ko: 곰인형을 안은 채로, 그 공기가 큰 풍선이라고 해 봐요)
  - why → 졸린 공기가 아프지 않다고 먼저 알려 주고, 숨 쉬는 동안 인형을 안아도 된다고 한 뒤, 인형을 안은 채 그 공기를 풍선 불기로 바꿔 놀이로 만들고, 낮잠 뒤의 보상으로 맺어요.

### 13. 통역 통한 불안 완화
- **13.2** `I want to make sure you feel safe and informed.` — 환자님이 안전하고 잘 안내받았다고 느끼셨으면 해요.  (모양 SS→SS)
  - 빈칸 [기타] impressed / informed / invited / insured (정답 informed) — impressed·invited·insured — informed와 소리만 닮은 in- 낱말이라 뜻이 아니라 철자로 고르게 됨(ICU 묶음 6번). 같은 장면에서 틀린 느낌 말로
    - 새 값: answer `informed` · rushed / informed / pressured / sleepy
- **13.3** `The interpreter will explain everything in your language.` — 통역사가 환자님의 언어로 전부 설명해 드릴 거예요.  (모양 SS→SS)
  - 빈칸 [정답둘] room / chart / order / language (정답 language) — room — 'explain everything in your room'(병실에서 전부 설명)은 장소로 읽혀 장면에서 그대로 맞음. order도 'in your order'로 뜻이 흐림. 같은 '무엇으로' 자리의 틀린 명사로
    - 새 값: answer `language` · handwriting / chart / accent / language
- **13.4** `It's okay to ask us to slow down or repeat things.` — 천천히 해 달라거나 다시 말해 달라고 요청하셔도 괜찮아요.  (모양 SS→SS)
  - 오답2 [기타] "빨리 해 달라거나 다시 말해 달라고 요청하셔도 괜찮아요." — '빨리 해 달라거나' — slow down의 반대말로 뒤집은 오답(⑤). 들리는 자리(slow down)를 해 없는 다른 요청으로
    - 새 값: **"쉬었다 해 달라거나 다시 말해 달라고 요청하셔도 괜찮아요."**
  - 빈칸 [기타] rewrite / return / rename / repeat (정답 repeat) — rewrite·return·rename — repeat와 소리만 닮은 re- 낱말(ICU 묶음 6번). explain은 정답 둘, skip은 W21, sign은 W18(4회). 장면에서 틀린 동사로
    - 새 값: answer `repeat` · rush / move / change / repeat
- **order** [기타] 3↔4 교환이 자연스러움('천천히 해 달라고 하셔도 돼요 → 천천히 하셔도 돼요, 서두르지 않아요'). 3줄이 2줄의 설명을, 4줄이 3줄의 질문을 가리키게
  - 3줄 "You can take your time with that — we're in no rush." → **"If any part of that is unclear, ask us to repeat it."** (ko: 그중 잘 모르겠는 부분이 있으면 다시 말해 달라고 하세요, note: 확인, icon: speech)
  - 4줄 "It's okay to ask us to slow down or repeat anything." → **"Take your time with those questions — we're in no rush."** (ko: 그런 질문은 천천히 하셔도 돼요 — 저희는 서두르지 않아요, note: 여유, icon: coffee)
  - why → 통역사를 부르겠다고 알리고, 통역사가 환자의 언어로 전부 설명한다고 말한 뒤, 그중 모르는 부분은 다시 말해 달라고 하라고 하고, 그런 질문은 서두르지 않아도 된다고 맺어요.

### 14. 수술 취소 걱정 안심
- **14.0** `Your surgery isn't cancelled — the schedule just shifted a bit.` — 수술이 취소된 게 아니라 일정이 조금 밀린 거예요.  (모양 SS→SS)
  - 오답2 [기타] "수술이 취소된 게 아니라 일정이 많이 밀린 거예요." — '많이 밀린' — '조금'의 반대말로 뒤집은 오답(⑤). 들리는 자리(surgery)를 다른 일로
    - 새 값: **"검사가 취소된 게 아니라 일정이 조금 밀린 거예요."**
- **14.1** `The delay is because the previous case ran longer than expected.` — 앞선 수술이 예상보다 길어져서 지연되고 있어요.  (모양 SS→SS)
  - 빈칸 [기타] shorter / longer / earlier / louder (정답 longer) — louder — '앞 수술이 시끄럽게 진행돼서'는 우스운 말이라 걸러짐. slower·later는 정답 둘이라 피함. 같은 분야의 틀린 비교어로
    - 새 값: answer `longer` · shorter / longer / earlier / smoother
  - decoy [기타] `shorter than usual` — `shorter than usual` — 어느 청크 자리에 넣어도 비문(모양으로 걸러짐). 'ran longer' 자리의 같은 모양 틀린 구로
    - 새 값: `ran shorter`
- **14.3** `Fasting overnight doesn't mean your surgery will be cancelled.` — 밤새 금식했다고 수술이 취소되는 건 아니에요.  (모양 SS→SS)
  - 빈칸 [정답둘] twice / yearly / overnight / alone (정답 overnight) — alone — 'Fasting alone doesn't mean your surgery will be cancelled'(금식만으로 취소되는 건 아니에요)는 같은 뜻의 자연스러운 영어라 정답 둘
    - 새 값: answer `overnight` · twice / yearly / overnight / weekly
- **14.4** `The team is moving as quickly as they safely can.` — 팀은 안전한 범위에서 최대한 빠르게 움직이고 있어요.  (모양 SS→SS)
  - 빈칸 [기타] safely / usually / proudly / secretly (정답 safely) — proudly·secretly — '자랑스럽게/몰래 할 수 있는 만큼'은 우스운 말이라 걸러짐. possibly·carefully는 정답 둘. 같은 자리의 틀린 부사로
    - 새 값: answer `safely` · safely / usually / easily / comfortably
- **order** [기타] 2↔3('취소 아니에요 → 팀이 최대한 빨리 움직여요 → 앞 수술이 길어져서예요') 교환이 자연스러움, 3↔4도 경계. 3줄이 2줄의 앞 수술을 가리키게
  - 3줄 "The team is moving as quickly as they safely can." → **"They're finishing that case as quickly as they safely can."** (ko: 팀이 그 수술을 안전한 범위에서 최대한 빠르게 마무리하고 있어요)
  - why → 취소가 아니라는 결론을 먼저 전하고, 지연의 이유가 앞 수술이라고 설명한 뒤, 그 수술을 안전하게 서둘러 마무리하고 있다고 알리고, 시간이 정해지면 바로 알리겠다고 맺어요.

### 15. 극심한 공황 발작
- **15.1** `Let's breathe together slowly, in and out.` — 천천히, 들이쉬고 내쉬면서 함께 숨을 쉬어 봐요.  (모양 SS→PS)
  - 오답1 [정답둘] "천천히, 들이쉬고 내쉬면서 저를 보며 숨을 쉬어 봐요." — '저를 보며 숨을 쉬어 봐요' — 간호사를 보며 따라 쉬는 것이 곧 '함께' 쉬는 것이라 뜻이 겹침(공황 호흡 코칭에서 같은 말). 정답 동사를 종속절에 남긴 바로 앞 단계로
    - 새 값: **"함께 숨 쉬기 전에, 편하게 등을 기대 보세요."**
  - 빈칸 [기타] alone / aloud / together / proudly (정답 together) — proudly — '자랑스럽게 숨 쉬자'는 우스운 말이라 읽기만 해도 걸러짐(파일럿 2). 같은 분야(숨소리)의 틀린 부사로
    - 새 값: answer `together` · alone / aloud / together / loudly
- **15.2** `Focus on my voice — this feeling will pass.` — 제 목소리에 집중하세요 — 이 느낌은 지나갈 거예요.  (모양 SS→SS)
  - why [기타] `Focus on my voice는 불안한 생각 대신 붙잡을 한 가지를 줘요. will pass는 지금의 감각이 일시적이라는 약속으로 공황의 공포를 덜어요.` — 'will pass는 … 일시적이라는 약속' — 공황과 비슷한 신체 원인(흉통·호흡곤란)을 놓칠 수 있는 단정을 약속으로 가르침(A 메모). 18.3과 같은 단서
    - 새 값: `Focus on my voice는 불안한 생각 대신 붙잡을 한 가지를 줘요. will pass는 지금의 감각이 오래가지 않는다고 알려 공포를 덜지만, 가슴 통증이나 숨참이 계속되면 공황으로 단정하지 않고 팀에 알려요.`
- **15.3** `You're not alone, and this will pass soon.` — 혼자가 아니에요, 이건 곧 지나갈 거예요.  (모양 FF→SF)
  - 오답1 [정답둘] "지금은 숨을 천천히 쉬어 보는 게 좋아요." — '지금은 숨을 천천히 쉬어 보는 게 좋아요' — 같은 상황 15.1의 정답 행동(천천히 함께 호흡)이라 정답 둘. 사실문 둘을 풀고 같은 틀에서 들리는 자리(alone)만 바꿈
    - 새 값: **"이상한 게 아니에요, 이건 곧 지나갈 거예요."**
  - decoy [기타] `to blame` — `to blame` — 첫 청크가 'You're not alone' 통째라 어느 자리에 넣어도 비문(모양으로 걸러짐). 첫 청크와 같은 모양의 틀린 구로
    - 새 값: `You're not late`
- **15.4** `Let your body relax with each breath out.` — 숨을 내쉴 때마다 몸에 힘을 빼 보세요.  (모양 SS→SS)
  - 빈칸 [기타] shake / bounce / relax / spin (정답 relax) — bounce·spin — '몸이 튀게/돌게 두세요'는 우스운 말이라 걸러짐. 같은 분야(몸의 긴장)의 틀린 동사로
    - 새 값: answer `relax` · shake / tighten / relax / stiffen
  - decoy [기타] `each step` — `each step` — 'with each' 뒤에 붙이면 'each each step'이 되어 어느 자리에도 안 맞음(모양). 'breath out' 자리의 틀린 구로
    - 새 값: `breath in`
- **order** [기타] 2↔3 교환이 자연스러움('you're safe → 날숨마다 힘 빼기 → 이제 목소리에 집중하고 함께 호흡' — Now는 어느 줄 뒤에도 붙음), 3↔4도 4줄이 어느 줄 뒤에나 오는 맺음말. 3줄이 2줄의 호흡을, 4줄이 3줄의 힘 빼기를 가리키게. 4줄의 'will pass soon'(시간 약속, A 메모)도 뺌
  - 3줄 "Let your body relax with each breath out." → **"With each of those slow breaths out, let your body relax."** (ko: 그렇게 천천히 내쉴 때마다 몸에 힘을 빼 보세요)
  - 4줄 "You're not alone, and this will pass soon." → **"As your body lets go, remember that you're not alone."** (ko: 몸에서 힘이 빠지는 동안, 혼자가 아니라는 걸 기억하세요)
  - why → 곁에 있고 안전하다고 먼저 짧게 말하고, 목소리에 집중하며 함께 천천히 호흡하게 한 뒤, 그 날숨마다 몸의 힘을 빼게 하고, 힘이 빠지는 동안 혼자가 아니라고 맺어요.

### 16. 수술 직전 거부 의사
- **16.0** `It's your right to change your mind, and I'll respect that.` — 마음을 바꾸는 건 환자님의 권리이고, 저는 그걸 존중할게요.  (모양 SS→SS)
  - 오답1 [안전] "질문을 하는 건 환자님의 권리이고, 저는 그걸 존중할게요." — '질문을 하는 건 환자님의 권리' — 수술을 안 하겠다는 말을 '질문'으로 바꿔 받는 말이라 거부 의사를 비켜 감(거부 무시). 권리는 그대로 두고 뒤 동사(respect)만 해 없는 말로('기록'은 W19 6회가 되어 피함)
    - 새 값: **"마음을 바꾸는 건 환자님의 권리이고, 저는 끝까지 들을게요."**
  - 빈칸 [안전] right / job / turn / habit (정답 right) — habit — 'It's your habit to change your mind'(원래 마음을 자주 바꾸시잖아요)는 넣어 읽으면 거부 의사를 깎아내리는 말(거부 무시). 해 없는 틀린 명사로
    - 새 값: answer `right` · right / job / turn / time
  - decoy [안전] `to ask questions` — `to ask questions` — 2번 자리에 넣으면 'It's your right to ask questions, and I'll respect that' — 오답1과 같은 거부 비켜 가기 문장
    - 새 값: `write that down`
- **16.1** `Can you help me understand what's making you hesitate?` — 무엇이 망설이게 하는지 제가 이해하도록 도와주시겠어요?  (모양 SS→SS)
  - 빈칸 [기타] hesitate / laugh / dance / travel (정답 hesitate) — laugh·dance·travel — 수술 거부 장면과 동떨어져 읽기만 해도 걸러짐. 같은 장면의 틀린 동사로(서두르다·동의하다·서명하다)
    - 새 값: answer `hesitate` · hesitate / hurry / agree / sign
- **16.2** `I'll let your surgeon know so we can talk it through together.` — 집도의에게 알려서 함께 이야기 나눌 수 있게 할게요.  (모양 SS→SS)
  - 빈칸 [정답둘] briefly / together / privately / separately (정답 together) — privately — 'so we can talk it through privately'(따로 조용히 이야기 나누게)는 거부 환자에게 실제로 하는 말이라 정답 둘
    - 새 값: answer `together` · briefly / together / by phone / separately
  - decoy [기타] `so we can all meet` — `so we can all meet` — 'so we can talk' 자리에 넣으면 'all meet it through'가 되어 비문(모양으로 걸러짐). 같은 모양의 틀린 구로('동의서를 함께 읽어 보게')
    - 새 값: `so we can read`
- **16.3** `This is completely your decision to make.` — 이건 온전히 환자님의 결정이에요.  (모양 FF→FF)
  - 오답1 [정답둘] "필요하면 집도의와 다시 만나 봐요." — '필요하면 집도의와 다시 만나 봐요' — 같은 상황 16.2의 정답(집도의에게 알려 함께 이야기)과 같은 말. 사실문은 남기되 다른 사실로(결정권 문장이라 사실 둘 허용)
    - 새 값: **"보호자분께 연락드릴 수도 있어요."**
- **16.4** `I need to report this to the team right away.` — 이걸 바로 팀에 보고할게요.  (모양 FF→FF)
  - 오답1 [정답둘] "언제든 마음을 바꾸셔도 돼요." — '언제든 마음을 바꾸셔도 돼요' — 같은 상황 16.0의 정답(마음을 바꿀 권리)과 같은 말. 보고 문장이라 사실 둘은 허용, 보고를 대신하는 행동이 아닌 다른 사실로(동의 원칙)
    - 새 값: **"동의 없이는 수술하지 않아요."**
  - 빈칸 [기타] print / frame / photograph / report (정답 report) — print·frame·photograph — 뒤의 'to the team'과 이어지지 않아 문법으로 걸러짐(frame/photograph는 우스움). 'X this to the team'이 되는 틀린 동사로
    - 새 값: answer `report` · read / hand / fax / report
- **order** [기타] 3↔4 교환이 자연스러움('무엇을 결정하든 환자님 몫이에요 → 집도의에게 알려 함께 이야기하게 할게요'). 4줄이 3줄의 대화를 가리키게
  - 4줄 "No matter what you decide, that decision is yours to make." → **"Whatever you decide after that talk, the decision is yours."** (ko: 그 대화 뒤에 무엇을 결정하시든, 결정은 환자님 몫이에요)
  - why → 마음을 바꿀 권리를 먼저 존중하고, 무엇이 망설이게 하는지 묻고, 집도의에게 알려 함께 이야기하겠다고 한 뒤, 그 대화 뒤의 결정도 환자의 몫이라고 맺어요.

### 17. 자해 위험 표현
- **17.0** `I'm really glad you told me how you're feeling.` — 느끼는 걸 말씀해 주셔서 정말 다행이에요.  (모양 SS→SS)
  - 오답1 [기타] "오늘 있었던 일을 말씀해 주셔서 정말 다행이에요." — 두 오답(21·22자)이 모두 정답(18자)보다 김 — 오답 하나는 정답 길이 이하(25주제 규칙). 같은 세부를 줄여서
    - 새 값: **"오늘 일을 말씀해 주셔서 정말 다행이에요."**
  - 빈칸 [기타] sure / ready / late / glad (정답 glad) — ready·late — 'I'm really ready/late you told me'는 비문이라 문법으로 걸러짐. 뒤에 절을 받는 형용사 중 장면에서 틀린 말로
    - 새 값: answer `glad` · sure / confident / aware / glad
  - decoy [기타] `what happened` — `what happened` — 'how you're'·'feeling' 두 청크를 함께 대신해야 문장이 되어 어느 한 자리에도 안 맞음(모양). 0.0 decoy와도 같음. 'you told me' 자리의 틀린 구로
    - 새 값: `you told them`
- **17.1** `I want to make sure you have the support you need right now.` — 지금 필요한 지지를 꼭 받으셨으면 해요.  (모양 SS→FF)
  - 오답1 [안전] "지금 필요한 휴식을 꼭 받으셨으면 해요." — '필요한 휴식을' — 자해 위험 장면에서 챙길 것을 지지에서 휴식으로 바꿈. 그대로 하면 환자를 쉬게 두고 도움 연결이 빠짐(위기 처치 대상 바꾸기)
    - 새 값: **"이런 이야기를 꺼내기가 쉽지 않으셨을 거예요."**
  - 오답2 [안전] "지금 필요한 설명을 꼭 받으셨으면 해요." — '필요한 설명을' — 같은 이유. 위기를 수술 설명으로 돌림. 이 문장은 지지를 꼭 챙기겠다는 약속뿐이라 어느 세부를 바꿔도 위기 대응이 빠져 사실 둘로
    - 새 값: **"지금 하신 말씀은 가볍게 듣지 않을게요."**
- **17.2** `I'm going to stay with you and bring in someone who can help.` — 제가 옆에 있으면서 도와줄 수 있는 분을 모셔올게요.  (모양 FF→FF)
  - 빈칸 [기타] cook / drive / paint / help (정답 help) — cook·drive·paint — 우스운 말이라 걸러짐. 그런데 'someone who can ___' 자리는 무엇을 넣어도 부를 사람을 바꾸는 말(호출 대상 바꾸기)이 되어, 빈칸을 가르치는 말 w-bring으로 옮김(같은 동사·틀린 짝 소사). 정답 칸은 원래대로 4번
    - 새 값: answer `bring` · take / check / hand / bring
  - decoy [안전] `who can translate` — `who can translate` — 4번 자리에 넣으면 '통역할 수 있는 사람을 부를게요'로 자해 위험 장면에서 부를 사람을 바꾼 문장(호출 대상 바꾸기)
    - 새 값: `I'm going to pray`
- **17.3** `Your safety matters more than anything right now.` — 지금은 환자님의 안전이 무엇보다 중요해요.  (모양 FF→FF)
  - 오답2 [정답둘] "지금은 환자님이 혼자가 아니라는 게 중요해요." — '환자님이 혼자가 아니라는 게 중요해요' — 같은 상황 17.4의 정답(혼자 겪지 않으실 거예요)과 같은 말. 우선순위 판단 문장이라 사실 둘 허용, 다른 사실로
    - 새 값: **"이런 마음을 말하는 건 약한 게 아니에요."**
- **17.4** `You're not going through this alone.` — 이걸 혼자 겪지 않으실 거예요.  (모양 FF→SF)
  - 오답1 [기타] "지금 느끼는 감정을 말해도 괜찮아요." — 사실문 둘 — 같은 틀에서 들리는 자리(going through)만 해 없는 말로 바꿀 수 있음(11-24 결정: 하나는 같은 모양). 곁을 떠나거나 도움을 늦추는 말이 아님. 또 원래 두 오답(16·15자)이 모두 정답(13자)보다 김
    - 새 값: **"혼자 기다리지 않으실 거예요."**
- **order** [기타] 2↔3 교환이 자연스러움('말해 줘서 다행이에요 → 곁에 있으면서 도울 사람을 부를게요 → 지금은 안전이 무엇보다 중요해요' — 행동 뒤에 이유). 2줄이 1줄의 말을, 3줄이 2줄의 판단을 가리키게. 3줄 ko '모셔올게요'는 자리를 비우는 뜻으로 읽혀(A 메모) '부를게요'로
  - 2줄 "Your safety matters more than anything right now." → **"What you just said makes your safety my first concern."** (ko: 방금 하신 말씀 때문에 환자님의 안전이 제게 가장 먼저예요)
  - 3줄 "I'm going to stay with you and bring in someone who can help." → **"That's why I'm staying with you and bringing in someone who can help."** (ko: 그래서 제가 곁에 있으면서 도와줄 분을 부를게요)
  - why → 위험한 감정을 말해 준 것을 먼저 환영하고, 그 말 때문에 안전이 가장 먼저라고 밝힌 뒤, 그래서 곁에 머물며 도울 사람을 부른다고 알리고, 사람들이 함께 있으니 혼자가 아니라고 맺어요.

### 18. 과호흡 진정 요구
- **18.0** `I'm here — let's slow this down together.` — 제가 여기 있어요 — 함께 천천히 가라앉혀 봐요.  (모양 SS→SS)
  - 오답1 [정답둘] "제가 여기 있어요 — 저를 보면서 천천히 가라앉혀 봐요." — '저를 보면서 천천히 가라앉혀 봐요' — 간호사를 보며 따라 하는 것이 곧 '함께'라 뜻이 겹침(15.1 오답1과 같은 틀). 들리는 자리(slow this down)의 동사만 해 없는 말로
    - 새 값: **"제가 여기 있어요 — 함께 천천히 말해 봐요."**
- **18.1** `Breathe in with me for four, and out for four.` — 저와 함께 넷을 세며 들이쉬고, 넷을 세며 내쉬어요.  (모양 SS→SS)
  - 오답2 [기타] "저와 함께 다섯을 세며 들이쉬고, 다섯을 세며 내쉬어요." — 두 오답(24·24자)이 모두 정답(22자)보다 김 — 오답 하나는 정답 길이 이하. 숫자만 같은 길이로(셋 박자도 느린 호흡이라 해 없음)
    - 새 값: **"저와 함께 셋을 세며 들이쉬고, 셋을 세며 내쉬어요."**
  - 빈칸 [기타] Count / Sing / Breathe / Stand (정답 Breathe) — Sing — '함께 넷을 노래하며 들이쉬세요'는 우스운 말이라 걸러짐. 같은 자리의 틀린 동사로
    - 새 값: answer `Breathe` · Count / Lean / Breathe / Stand
- **18.2** `The tingling will ease as your breathing settles.` — 숨이 안정되면 저린 느낌도 가라앉을 거예요.  (모양 SS→SS)
  - 오답2 [기타] "마음이 안정되면 저린 느낌도 가라앉을 거예요." — 두 오답(21·20자)이 모두 정답(19자)보다 김. 같은 자리를 같은 길이로
    - 새 값: **"몸이 안정되면 저린 느낌도 가라앉을 거예요."**
  - 빈칸 [정답둘] until / unless / because / as (정답 as) — because — as가 '~하면서/~하니까' 둘 다라 'will ease because your breathing settles'도 같은 뜻(정답 둘)
    - 새 값: answer `as` · until / unless / before / as
- **18.3** `Your fingers tingle because you're breathing fast.` — 빠르게 숨을 쉬어서 손가락이 저린 거예요.  (모양 FF→FF)
  - why [기타] `because로 증상의 이유를 먼저 알려 주면 낯선 감각이 덜 무서워져요. breathing fast라고 이유를 환자의 호흡으로 짚어 스스로 조절할 수 있다는 방향으로 이어져요.` — 원인을 단정하는 문장(A 메모: 진단성)을 '이유를 먼저 알려 주면 된다'고만 칭찬함. 과호흡과 비슷한 증상의 다른 원인을 놓치지 않게 단서를 덧붙임
    - 새 값: `because로 낯선 감각의 흔한 이유를 짚어 주면 덜 무서워져요. 다만 원인을 단정하는 말이라, 호흡이 가라앉아도 저림이 남거나 가슴 통증이 있으면 바로 팀에 알려요.`
- **18.4** `Let's slow everything down, one breath at a time.` — 한 번에 하나씩, 천천히 가라앉혀 봐요.  (모양 SS→SS)
  - 오답1 [기타] "한 번에 한 걸음씩, 천천히 가라앉혀 봐요." — 두 오답(18·18자)이 모두 정답(17자)보다 김. 같은 세부를 줄여서
    - 새 값: **"한 걸음씩, 천천히 가라앉혀 봐요."**
  - 빈칸 [정답둘] day / word / breath / minute (정답 breath) — minute — 'one minute at a time'은 공황·과호흡 환자에게 그대로 쓰는 대처 표현이라 정답 둘
    - 새 값: answer `breath` · day / word / breath / page
  - decoy [기타] `in a row` — `in a row` — 어느 청크 자리에 넣어도 비문(모양으로 걸러짐). 그리고 ko '한 번에 하나씩'은 'one X at a time' 어느 것과도 맞아 그 자리를 피함. 'everything down' 자리의 틀린 구로
    - 새 값: `the music down`
- **order** [기타] 3줄 'While we do that, your fingers may tingle because you're breathing fast' — 넷을 세며 천천히 쉬는 동안 '빨리 쉬어서' 저리다는 말이라 앞뒤가 어긋나고, 시간으로 묶은 줄(TASK 10). 3줄이 2줄의 세기를 가리키며 이유를 말하게
  - 3줄 "While we do that, your fingers may tingle because you're breathing fast." → **"Counting like that slows the fast breathing that makes your fingers tingle."** (ko: 그렇게 세면 손가락을 저리게 하는 빠른 숨이 느려져요)
  - why → 곁에서 함께 속도를 낮추자고 말하고, 넷을 세는 호흡 박자를 알려 준 뒤, 그렇게 세면 저림을 부르는 빠른 숨이 느려진다고 설명하고, 호흡이 안정되면 저림이 가라앉는다고 맺어요.

### 19. 유도 중 극도 저항
- **19.0** `I've got you — you're safe, just look at me.` — 제가 잡고 있어요 — 안전해요, 저만 보세요.  (모양 SS→SS)
  - 오답2 [기타] "제가 잡고 있어요 — 안전해요, 천장만 보세요." — 두 오답(20·20자)이 모두 정답(19자)보다 김. 같은 세부를 같은 길이로
    - 새 값: **"제가 잡고 있어요 — 안전해요, 벽만 보세요."**
  - why [기타] `I've got you는 붙잡아 준다는 뜻으로 내가 책임진다는 안정감을 줘요. just look at me로 공포에서 눈을 돌릴 한 가지 방향을 줘요.` — '붙잡아 준다는 뜻' — 몸부림치는 환자 장면에서 붙잡기(억제)로 읽힘. 관용 뜻(곁에서 받쳐 줌)으로
    - 새 값: `I've got you는 '제가 곁에서 받쳐 드릴게요'라는 관용 표현이라 혼자가 아니라는 안정감을 줘요. just look at me로 공포에서 눈을 돌릴 한 가지 방향을 줘요.`
- **19.1** `The mask is only oxygen to help you rest.` — 이 마스크는 그냥 산소예요, 편히 쉬시라고요.  (모양 SS→SS)
  - 오답1 [정답둘] "이 마스크는 그냥 산소예요, 편히 숨 쉬시라고요." — '편히 숨 쉬시라고요' — '편히 쉬시라고요'와 한 음절 차이라 뜻이 거의 같고, 산소 공급의 실제 목적이라 정답 둘. 들리는 자리(rest)를 해 없는 다른 목적으로
    - 새 값: **"이 마스크는 그냥 산소예요, 따뜻하시라고요."**
  - why [안전] `only oxygen으로 마스크 안에 든 것이 무엇인지 짧게 밝혀 낯선 물건에 대한 공포를 줄여요. to help you rest가 마스크의 목적을 환자 입장에서 말해요.` — 'only oxygen으로 마스크 안에 든 것이 무엇인지 밝혀'는 마스크 유도(흡입 마취)에서는 사실이 아님 — 마취 가스가 함께 나가는데 '그냥 산소'라고 말하게 가르침(저작자 메모의 질문, 아래 판정)
    - 새 값: `only oxygen은 마스크로 산소만 줄 때(정맥 마취 전 산소 공급) 하는 말이에요. 마취 가스를 함께 줄 때는 이렇게 말하지 않고, to help you rest처럼 목적만 환자 입장에서 말해요.`
- **19.2** `Take slow breaths, we're right here with you.` — 천천히 숨 쉬세요, 저희가 바로 여기 있어요.  (모양 SS→FS)
  - 오답1 [정답둘] "천천히 숨 쉬세요, 저희가 바로 여기서 볼게요." — '저희가 바로 여기서 볼게요' — 바로 여기서 지켜보는 것이 곧 '여기 함께 있음'이라 뜻이 겹침. 장소·사람을 바꾸면 곁을 떠나거나 잘못된 안심이 되어, 처치의 참인 다른 효과로
    - 새 값: **"천천히 숨 쉬면 마스크도 덜 답답해요."**
- **19.3** `You don't have to fight it, just let it happen.` — 맞서 싸우지 않으셔도 돼요, 그냥 흘러가게 두세요.  (모양 SS→SS)
  - 오답1 [정답둘] "맞서 싸우지 않으셔도 돼요, 그냥 저를 보세요." — '그냥 저를 보세요' — 같은 상황 19.0의 정답(저만 보세요)과 같은 말. 들리는 자리(let it happen)를 해 없는 다른 동작으로
    - 새 값: **"맞서 싸우지 않으셔도 돼요, 그냥 손을 펴세요."**
  - why [안전] `don't have to fight it은 저항하는 행동을 비난하지 않고 내려놓아도 된다고 허락해요. let it happen은 받아들이라는 뜻으로 몸의 긴장을 풀게 해요.` — 'let it happen은 받아들이라는 뜻'으로만 설명 — 'take it off'라고 거부하는 환자에게 받아들이라고 가르치는 꼴(거부 의사 무시). 계속 거부할 때 멈춘다는 단서를 붙임
    - 새 값: `don't have to fight it은 저항을 꾸짖지 않고 내려놓아도 된다고 허락하는 말이에요. 환자가 계속 마스크를 떼어 달라고 하면 그 말을 바로 마취팀에 전해요.`
- **19.4** `We're staying right beside you the whole time.` — 저희가 계속 바로 옆에 있을 거예요.  (모양 SS→SF)
  - 오답1 [정답둘] "저희가 계속 바로 옆에서 지켜볼 거예요." — '옆에서 지켜볼 거예요' — 정답(곁에 있기)에 '지켜보기'를 더한 말이라 정답 둘. 들리는 자리(the whole time)의 시각만 바꿈
    - 새 값: **"저희가 오늘 밤 내내 바로 옆에 있을 거예요."**
  - 오답2 [정답둘] "저희가 계속 바로 옆에서 이야기할 거예요." — '옆에서 이야기할 거예요' — 역시 정답(옆에 있기)에 하나를 더한 말. 또 두 오답(17·18자)이 모두 정답(15자)보다 김. 장소·사람·시각을 더 바꾸면 곁을 떠나는 말이 되어 사실문으로
    - 새 값: **"마스크가 답답한 건 당연해요."**
- **order** [기타] 1↔2 교환이 자연스러움('마스크 떼 달라'는 말에 '마스크는 그냥 산소예요 → 제가 잡고 있어요, 저만 보세요'로 바로 답해도 됨). 2줄이 1줄의 '저를 보세요'를 따른 것을 받게(That's it). 2줄의 'only oxygen'(흡입 유도에서는 사실 아님)과 4줄의 'You don't have to fight it'(거부하는 환자에게 받아들이라는 말)도 빼고, 4줄이 3줄의 숨을 가리키게
  - 2줄 "The mask is only oxygen to help you rest." → **"That's it — this mask is giving you oxygen."** (ko: 그렇죠, 잘하고 계세요 — 이 마스크로 산소가 나와요)
  - 3줄 "Take slow breaths through it, and we're right here with you." → **"Take slow breaths through it."** (ko: 그걸로 천천히 숨 쉬세요)
  - 4줄 "You don't have to fight it, we're staying beside you the whole time." → **"With each of those breaths, we're staying right beside you."** (ko: 그렇게 숨 쉬는 동안 저희가 바로 곁에 있을게요)
  - why → 붙잡아 주며 안전하다고 말하고 눈을 맞추게 한 뒤, 잘 따라 한다고 받으며 마스크로 산소가 나온다고 알리고, 그것으로 천천히 숨 쉬게 한 다음, 그 숨마다 곁에 있겠다고 맺어요.

### 20. 나쁜 예후 인지 절망
- **20.0** `I can hear how much pain you're carrying right now.` — 지금 얼마나 큰 아픔을 짊어지고 계신지 들려요.  (모양 SS→SS)
  - 빈칸 [기타] hiding / building / carrying / selling (정답 carrying) — selling — '아픔을 팔고 계신지'는 우스운 말이라 걸러짐. 같은 분야(통증 점수)의 틀린 동사로
    - 새 값: answer `carrying` · hiding / building / carrying / rating
- **20.1** `You don't have to face this alone.` — 이걸 혼자 마주하지 않으셔도 돼요.  (모양 SS→SS)
  - 빈칸 [정답둘] twice / alone / bravely / upstairs (정답 alone) — bravely — 'You don't have to face this bravely'(용감하게 버티지 않아도 돼요)는 절망한 환자에게 실제로 하는 위로라 정답 둘. alone 자리는 부사 오답마다 위로가 되어, 빈칸을 가르치는 말 w-face로 옮김. 정답 칸은 원래대로 2번
    - 새 값: answer `face` · sign / face / read / write
- **20.2** `I'd like to bring in our chaplain and support team to be with you.` — 원목님과 지지팀을 모셔와서 함께 있게 할게요.  (모양 SS→SN)
  - 오답2 [정답둘] "원목님과 지지팀을 모셔와서 함께 앉게 할게요." — '함께 앉게 할게요' — '함께 있게'와 같은 뜻(곁에 앉는 것이 함께 있는 것). 부를 사람·시점은 바꿀 수 없어 해 없는 뒤 단계로
    - 새 값: **"원목님과 지지팀이 오면, 커튼을 쳐 드릴게요."**
  - 빈칸 [기타] bring / take / push / carry (정답 bring) — push·carry — '원목님을 밀어/들어 넣다'는 우스운 말이라 걸러짐. in과 짝이 되는 같은 분야(입원 절차)의 틀린 동사로
    - 새 값: answer `bring` · bring / take / sign / check
  - decoy [정답둘] `to meet you` — `to meet you` — 4번 자리에 넣으면 'bring in our chaplain and support team to meet you'(만나게 할게요)로 ko '함께 있게'와 거의 같은 말
    - 새 값: `to update your chart`
- **20.3** `Whatever happens, we'll be here to support you and your family.` — 무슨 일이 있어도, 환자님과 가족을 지지하러 저희가 있을게요.  (모양 SS→SS)
  - 빈칸 [기타] photograph / interview / support / invoice (정답 support) — photograph·interview·invoice — 사진·면접·청구서는 장면과 동떨어져 걸러짐. 같은 분야(병원 일)의 틀린 동사로
    - 새 값: answer `support` · examine / discharge / support / test
- **order** [기타] 2↔3 교환이 자연스러움('원목과 지지팀을 부를게요 → 혼자 마주하지 않으셔도 돼요'), 3↔4도 경계. 3줄이 2줄을, 4줄이 3줄의 사람들을 가리키게. 3줄 ko '모셔와서'도 '부르고'로
  - 3줄 "I'd like to bring in our chaplain and support team to be with you." → **"To make sure of that, I'd like to bring in our chaplain and support team."** (ko: 그렇게 되도록 원목님과 지지팀을 부르고 싶어요)
  - 4줄 "Whatever happens next, we'll be here to support you and your family." → **"Together with them, we'll be here for you and your family, whatever happens."** (ko: 그분들과 함께, 무슨 일이 있어도 환자님과 가족 곁에 있을게요)
  - why → 아픔의 무게를 먼저 알아봐 주고, 혼자 마주하지 않아도 된다고 말한 뒤, 그렇게 되도록 원목과 지지팀을 부르겠다고 알리고, 그분들과 함께 무슨 일이 있어도 곁에 있겠다고 맺어요.
