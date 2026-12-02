# or-preop-meds A 메모 (문장 en·ko는 고치지 않고 적어 둠)

## 간호사 몫이 아닌 판단·지킬 수 없는 약속처럼 읽히는 문장
- 경구 혈당약 중단 확인 2 "You did the right thing by skipping them." (keyPhrase) — 지시를 확인하기 전에는 맞다고 단정할 수 없다. 뉘앙스 slider는 "지시를 확인해 보겠다"를 정답으로 썼다.
- 수술일 인슐린 조정 4 "That matches the reduced dose your doctor ordered." — 지시와 대조한 뒤에만 할 수 있는 말. 감량 비율은 처방의 몫이라 뉘앙스에는 수치를 쓰지 않았다.
- 와파린 INR 위험 상승 1 "That's too high to proceed safely today." — 진행 가능 여부 판단은 마취과·집도의 몫이다. 간호사는 수치를 보고하는 쪽이 정확(문장 2·4는 보고·논의라 괜찮다). 뉘앙스에서는 취소·연기 결정을 오답으로 썼다.
- 인슐린 펌프 오작동 고혈당 2 "We'll manage this — try not to worry." — "저희가 처리할게요"는 결과 보장으로 읽히고, "걱정하지 마세요"는 감정을 접으라는 말로 들린다. 뉘앙스에서는 재측정·보고를 정답으로 썼다.
- 금식 중 저혈당 증상 2 "Stay with me — we'll treat this quickly if it's low." — ko "제 곁에 계세요"는 역할이 뒤집힌다(환자가 간호사 곁에 있으라는 말). 환자에게는 "정신 놓지 마세요"가 맞다. 처치도 처방·프로토콜에 따른다.
- 항혈소판 중단 심장 위험 4 "I'll check back with your surgeon before we change anything." — 약을 바꾸는 주체가 간호사로 읽힌다("바꾸기 전에" 팀과 확인한다는 뜻이면 괜찮음).
- 상시 스테로이드 복용 4 "Missing a stress dose today could put you at risk." — 필요한 용량을 정하는 건 처방이다. 위험을 단정하는 말로 환자를 겁줄 수 있다.
- 한약·보조제 출혈 위험 2 "Some of these can increase bleeding" — 일부 성분에 해당하는 말이라 "all"로 읽히지 않게 주의(뉘앙스는 'some'만 사용).

## 시간 약속·수치
- 중단 기간·감량 비율·혈당/INR 기준은 뉘앙스 why·notes에 새로 쓰지 않았다. base 문장의 수치(혈당 400, 38, INR 4.8, 스텐트 두 달, 여섯 시간 전)는 장면 설정이라 그대로 둠.
- 저혈당 의식 저하 1 "Can we push D50 ..." — 투여는 지시·프로토콜에 따르는 요청이라 문제없다. 뉘앙스에서는 입으로 마실 것을 주는 말을 오답으로 썼다(반응이 거의 없는 환자).

## 사실·표현
- 약물 중단 지시 미이행 0 "He took a full dose about six hours ago." 등은 문제없다. 장면 tagline의 apixaban이 문장에는 없고 "blood thinner"로만 나온다.
- 항혈소판 스텐트 응급 3 "Tell me exactly when the stent was placed." — 동료 장면인데 환자에게 묻는 말투다(동료 간 대화로는 어색). 대상이 환자라면 환자 앞 3인칭("he")이 아니라 "you"가 맞다.
- 심한 고혈당·DKA 2 "Should we hold the case..." 처럼 동료 상황 문장에서 대상은 마취과·집도의다. 호출·보고 대상은 바꾸지 않았다.
- w-hold(보류하다) 헤드워드는 "didn't hold his blood thinner"(약을 중단하다)에도 붙어 있어 ko가 약간 어긋난다. 하나의 단어 카드로 두고 ko는 그대로 뒀다.

## 결정 11 정리 요약 (changes-or-preop-meds.yaml)
- 공통 쉬운 단어 14개(name·morning·time·today·doctor·patient·body·hand·home·room·know·hour·minute·now) + 판단 3개(thing·right·new) 은행에서 뺌. 문장 태그에서 빼고 새 단어는 만들지 않음.
- ko 정정 6개(check→점검하다, correctly→올바르게, fast→빨리, shot→주사(한 대), concerned→우려되는, place→놓다)와 stat→긴급히. 모두 같은 뜻 단어가 듣고 뜻 고르기에서 정답이 둘이 되는 것을 막기 위함.
- 문장 태그만 3건 추가 정리(set of hands, get ... ready, make sure).
