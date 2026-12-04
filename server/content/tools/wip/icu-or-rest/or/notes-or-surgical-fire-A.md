# or-surgical-fire A — 판단 거리와 keyPhrase 의심 (검토가 판정)

문장 en·ko·chunks는 하나도 바꾸지 않았다. 아래는 고치지 않고 적어 두는 것들이다. 지킬 수 있는 문장은 뉘앙스의 why·notes에서 옳다고 가르치지 않았다.
(keyPhrase = 각 상황 문장 0~2번. 이 base에는 표시가 없어 `in-or-surgical-fire.json`의 keyPhrases와 맞춰 확인함.)

## keyPhrase 의심 (학습자=간호사와 안 맞거나 사실 확인 필요)
- 16.0 「Airway fire — stop the gas and disconnect the circuit!」, 16.1 「Remove the tube and flood the field with saline.」, 16.2 「Re-establish the airway once it's out.」 — 상대가 마취과 의사인데 간호사가 기도 처치(가스 중단·회로 분리·관 제거·기도 재확보)를 지시하는 꼴. 또 ASA 권고에서 식염수는 기도(airway)에 붓는 것이고 「field」에 붓는 것이 아니다. 순서도 확인 필요. 뉘앙스 16은 「알리고 부른다」만 정답으로 가르치고, 기도 처치 지시를 오답(월권)으로 썼다.
- 18.0 「Shut off the oxygen at the source immediately.」 — 상대가 마취과 의사. tagline(18.3)이 같은 지시를 먼저 함. 뉘앙스 18은 「확인을 구한다」를 정답, 이 문장을 오답(명령조)으로 썼다. 다만 시설 화재 계획에 따라 의료가스 차단 밸브를 간호사가 잠그는 경우도 있어 판정 필요.
- 20.2 「We may need early intubation and ICU transfer.」 — 삽관·이송 결정은 마취과·의사 몫. 뉘앙스 20은 간호사가 삽관·이송을 정해 통보하는 말을 오답으로 썼다.
- 11.2 「A minute of airflow lowers the concentration.」 — 수치(1분)를 단정. 뉘앙스에는 쓰지 않음.
- 13.0 「Surgery above the chest is higher fire risk.」 — 위험 부위 기준(ASA는 「head, neck, upper chest」, 검상돌기 위는 기관마다 다름). 13.3의 「above the xiphoid」와 기준이 어긋날 수 있음.
- 위 외의 keyPhrase는 사실상 문제 없다고 봄(2.1 「wait the full dry time the manufacturer recommends」는 IFU를 따른다는 뜻이라 맞음).

## keyPhrase 아닌 문장 중 의심
- 6.4 「I'll let anesthesia know before the surgeon starts.」 — 상대가 마취과 의사인데 마취과를 3인칭으로 부름. 6번 뉘앙스는 이 문장을 쓰지 않음.
- 10.4 「I'll manage the FiO2 carefully during this case.」 — 간호사가 산소를 관리하겠다는 말(산소는 마취과 몫). 10번 swap에서 이 문장을 오답(월권)으로 씀.
- 15.3·16.3·17.3·18.3·19.3·20.3 — tagline과 같은 문자열. 16.3·18.3은 상대(마취과 의사)가 할 말이 학습자 문장에 들어 있음.
- 2.3 「A few more minutes now can prevent a fire later.」 — 시간 약속처럼 읽힘(건조 시간은 IFU를 따름). 2번 tagline 「Let's give the alcohol prep the full three minutes to dry before we drape.」도 건조 시간을 못 박는 표현이면 같은 이유로 확인 필요.
- 18.1 ko 「굶주려 꺼집니다」 — 번역투. 「산화제를 끊으면 불이 꺼집니다」 정도가 자연스럽다.
- 3.0·4.0 — ko에 en에 없는 내용이 있음(3.0 「드레이프가 아니라」, 4.0 「수술 부위 주변에」). 3.0 ko에 영어 holster가 섞임(3.0·3.3·3.4).
- 8.1 「Can anesthesia adjust the FiO2 now?」 — 마취과를 3인칭으로 부르며, 상대가 순회간호사인 상황에서 산소 조정 요청을 하는 모양.
- 9.1 「Can we lower the oxygen before the laser fires?」 — 상대가 스크럽인 상황에서 산소를 묻는 말(산소는 마취과 몫).
- 12.0·12.3·8.3 — 누가 소작기를 켜는가(집도의) 문제. 순회간호사·스크럽이 「I'll activate」「before I start」라고 말하는 문장이 있음.
- 16.4 「Let's flood the field with saline right away.」 — 16.1과 같은 식염수 부위 문제.
- 6.1 「Can we titrate the FiO2 down before cautery?」, 1.1 「Can we lower the FiO2 if it's clinically safe?」 — 산소를 낮추자는 제안. 질문 형태라 뉘앙스에서는 「계획을 묻는다」로만 씀.

## 정리(결정 11) 판단
- 쉬운 단어 14개 제거(공통 목록 7: know·minute·time·patient·head·go·room, 판단분 7: use·need·eye·face·neck·chest·skin). 어느 상황도 서로 다른 단어 8개 이상(V3)을 지킴.
- ko 4건: check(confirm과 같은 뜻이라 가름), cut(문장 3개 중 2개가 「산소를 끊다」), call(call it out/call for help), holster(문장 4개 중 3개가 동사).
- 문장 words 태그: 20.0의 burn(명사 burns)을 뺌.
- 같은 ko를 가진 은행 단어(start/begin, concentration/level, careful/cautious, transfer/transport)는 서로의 오답으로 쓰지 않았다.
