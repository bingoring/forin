# 묶음 15 결과 검토의 「정할 것」 모음

결과 검토의 검토 요약에 빠짐없이 옮긴다. 영어 keyPhrase나 상대를 새로 바꿔야 하는 것은 여기에 두지 않고 `[2-9 질문]`으로 보고한다.

## A. 요청서의 값과 달라진 곳 (지금 값으로 넣었고 오너가 확인할 것)

`_vs_request.py`로 다시 센다.

| 주제·문장 | 바꾸기 전 | 바꾼 뒤 | 이유 |
|---|---|---|---|
| anaphylaxis 16.1 ko (`Do you want to repeat it every few minutes if she doesn't respond?`) | 반응이 없으면 몇 분마다 반복할까요? | 반응이 없으면 몇 분마다 반복하는 걸로 할까요? | 옛 문장은 「몇 분 간격으로 할지」를 묻는 말로도 읽힌다. 영어는 반복할지를 묻는다 |

## B. 작업 세션이 정하거나 그대로 둔 값

- anaphylaxis 17.3 en `Start chest compressions if systolic is under 50, even with a pulse.`(비keyPhrase, 작업 세션 값)
- anaphylaxis 7.2 `This looks like bronchospasm, let's escalate.` 유지(작업 세션 판단)
- 새 상대 `마취 테크`

## C. 안전·근거 판정 (독립 리뷰의 판정과 대안 문장을 채운다)

- anaphylaxis 8.1 `… swap the IV tubing.`: 근거가 요청서에 적은 것보다 약하다(NAP6 권고 20은 콜로이드 한정)
- anaphylaxis 17.0·4.2·15.2: 보완 뒤에도 압박·도움 요청이 늦어지는 말로 읽히는지

## D. 바꿀지 정할 seed

- pacu 상황 13 goals 1 → 「각성 흥분을 인지하고 산소와 통증부터 확인한다」
- pacu 상황 7 goals 2의 「마취팀」 → 「마취과」
- 마취과가 상대인 상황의 감소(anaphylaxis 20→8, pacu 1→0. 상황 17 포함, 되돌릴 수 있음)
