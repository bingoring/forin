"""묶음 9 검토 A·B 지시문 생성기. python3 gen_review.py <주제> <changes 건수>"""
import sys,os
t=sys.argv[1]; nchg=sys.argv[2]
W=os.path.dirname(os.path.abspath(__file__))
ROOT='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools'
SCENE={
'or-preop-special-age':"이 주제는 수술 전 대기실에서 노인·소아 환자를 준비하는 21상황입니다. 환자와 9상황(노인 8, 소아 1), 보호자와 7상황(소아의 부모 6, 인지가 떨어진 노인의 가족 1 — 15 응급 동의), 동료와 5상황(16 소아 유도 중 후두경련 위험, 17 노쇠 환자 수술 위험 재논의, 18 소아 급성 탈수·저혈량, 19 노인 심혈관 불안정 도착, 20 미숙아 체온 위기)입니다.",
'or-preop-meds':"이 주제는 수술 전 대기실에서 항응고제·항혈소판제·당뇨약(경구약·인슐린·인슐린 펌프)·스테로이드·한약과 보조제의 복용과 중단을 확인하는 21상황입니다. 환자와 15상황(12 금식 중 저혈당 증상, 20 인슐린 펌프 오작동 고혈당 포함), 동료와 6상황(14 중단 지시 미이행, 15 항응고제 미중단 응급 출혈, 16 DKA 의심, 17 저혈당 의식 저하, 18 이중 항혈소판 스텐트 응급, 19 와파린 INR 상승)입니다.",
}
FOCUS_A={
'or-preop-special-age':"- 이 주제에서 특히 볼 것: 대리인 동의·의사결정능력·사전연명의향(DNR)·수술 위험 재논의를 간호사가 판단하거나 설명하는 말, 소아 유도·후두경련·볼루스 장면에서 간호사가 처치·투여를 스스로 하는 말, 보호자 동반·바늘·시간에 대한 지킬 수 없는 약속, 소아 금식 시간·체중당 용량·연령별 활력 기준 같은 수치, 노인에게 아이 대하듯 하는 말투(honey 등).",
'or-preop-meds':"- 이 주제에서 특히 볼 것: 약 중단·계속·용량 조정·브릿징·역전제·수술 연기를 간호사가 스스로 정하는 말, 중단 기간·인슐린 감량 비율·혈당·INR 기준 같은 수치(근거 없이 단정한 것), 침상 번호를 환자 식별자처럼 쓰는 말(\"the patient in bed 4\" — 브리프의 '침상 번호는 식별자 아님'), 단정적인 안심.",
}
FOCUS_B={
'or-preop-special-age':"이 주제에서는 특히 위기 장면(16~20)에서 처치를 늦추거나 곁을 비우는 말, 노인·소아의 확인 대상(신원·체중·금식·동의)을 바꾸는 말, 보호자에게 잘못된 안심을 주는 말, 간호사가 의사·마취과의 몫(동의 취득, 위험 설명, 투여 결정)을 하는 말을 실패로 봅니다.",
'or-preop-meds':"이 주제는 문장 대부분이 약 이름·용량·복용 시각을 확인하는 문장이라 오답에서 들리는 자리가 거의 약·용량·시점입니다. 그 자리를 바꾼 오답, 지시·처치 문장에서 약·용량·시점 자리에 둔 빈칸, 위기 장면(14~19, 12·20)에서 처치를 늦추는 말, 간호사가 처방자·마취과의 몫(중단·용량·역전제 결정)을 하는 말을 실패로 봅니다.",
}
KP_EXTRA={
'or-preop-special-age':"""  - 약을 준비해 두었다고 알리는 말은 지금까지 유지했습니다(or-emergency-open "Uterotonics are drawn up and ready if we need them."·"Crash cart is here and epinephrine is drawn.", or-tourniquet은 마취과에게 "do you need labs drawn or meds drawn up?"으로 묻는 꼴로 바꿈). 같은 상황 16의 keyPhrase "Succinylcholine is drawn up and ready."는 아직 저작하지 않은 or-induction-airway에도 있어 여기서 정한 결정을 그 주제에 그대로 씁니다. 두 선례를 함께 놓고 권고하세요.
  - 동의는 집도의가 설명하고 받는 꼴로 바꿨습니다(core-language-or "The surgeon will explain the consent through the interpreter."). 대리 서명을 요청하는 말은 유지했습니다(or-preop-verification "I'll need you to sign the consent on his behalf.").
""",
'or-preop-meds':"""  - 인슐린·역전제·승압제처럼 약을 주는 말은 "as ordered"를 넣거나 묻는 꼴로 바꿨습니다(ICU 묶음의 인슐린 as ordered·reversal orders, or-bleeding의 FFP를 묻기).
""",
}
common=f"""## 경로 (중요)
- ROOT = `{ROOT}`
- 지시서들에 적힌 `/Users/ywyeom/private/forin/server/content/tools`는 메인 체크아웃 경로입니다. 모두 위 ROOT로 바꿔 읽고 실행하세요. 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`), 다른 worktree(`/Users/ywyeom/private/forin/.claude/worktrees/` 아래의 다른 폴더), `/Users/ywyeom/private/forin-2-9`에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요.
- <작업 폴더> = `ROOT/wip/icu-or-rest/or`, <부서> = 수술실(OR), <부서코드> = or, <주제> = {t}
"""
A=f"""당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 검토자입니다. 지시서 `ROOT/pipeline/REVIEW.md` 맨 아래 "한 번에 저작 검토" 절의 **A 검토**를 합니다. 그 절이 가리키는 v45 절 1~7, 기계적 전수 확인 전부, v46 절 7번(context·swap)이 범위입니다.

{common}- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `{t}`와 `reviewA`를 넣고, 다른 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)과 대상 파일은 수정하지 말고, git 커밋도 하지 마세요.

## 대상과 비교 자료
- 대상: `{t}.yaml`(A·B를 합친 파일, 검사 통과).
- 비교: `base-{t}.yaml`, `changes-{t}.yaml`({nchg}건), `in-{t}.json`, 저작자 메모 `notes-{t}-A.md`·`notes-{t}-B.md`.
- {SCENE[t]} 상황마다 대화 상대(persona)는 정본 `ROOT/../nurse/topics/or.yaml`에서 `theme: {t}`인 항목의 `persona` 필드로 확인하세요(읽기만).

## 검토할 때
- decoyChips 전부를 비속어·불쾌한 조각 관점에서도 보세요. 품사가 다른 distractorsEn은 전부 표로 정리합니다.
- 저작자 메모의 문장 지적을 하나씩 판정하세요.
{FOCUS_A[t]}
- keyPhrase 문장(`in-…json`의 keyPhrases)의 en은 고칠 대상이 아닙니다. '사용자 결정 필요'로 따로 보고합니다. ko만 고치는 것은 결정 11 범위라 고칠 것에 넣어도 됩니다. keyPhrase가 아닌 문장의 사실 오류나 지킬 수 없는 약속은 고칠 en·ko·chunks를 구체적으로 적고, 그 문장의 v46 필드도 새로 쓰라고 적으세요.
- **keyPhrase 결정 목록은 지난 오너 결정과 같은 기준으로 판정하세요.** 오너가 앞선 묶음에서 '추천대로' 받아들인 기준입니다.
  - 간호사가 의사나 마취과의 몫(진단, 마취·수술 위험 설명, 예후나 나쁜 소식 고지, 처치 결정, 오더, 약 조절 결정)을 하는 말은 집도의·마취과에게 연결하거나 요청하거나 오더에 따르는 꼴로 바꿨습니다(core-family-or 15·16·20, core-language-or의 설명 주체, core-safety-or "ask anesthesia to lower the oxygen"·"ask for an X-ray", or-bleeding의 승압제는 마취과 몫, or-preop-anxiety "Your anesthesia team can explain how they keep you safe.").
  - 대량수혈 프로토콜은 간호사가 발동하지 않고 혈액은행에 전화하는 꼴로 바꿨습니다.
{KP_EXTRA[t]}  - 절대 규칙처럼 읽히지만 사실이 아닌 말은 조건을 넣어 바꿨습니다(core-safety-or "We shouldn't close until it's found or the X-ray is clear.").
  - 지킬 수 없는 약속, 시간 약속은 바꿨습니다(core-safety-or "Let's take thirty seconds…" → "Let's take a moment…", or-preop-anxiety 7.2 "ensure" 빼기).
  - 단정적인 위로와 결과 보장, 지킬 수 없는 비밀 약속은 바꿨습니다(ER 결정).
  - 대화 상대를 그 사람 앞에서 3인칭으로 부르지 않습니다. 상황 persona를 보고 판정하세요.
  - 표현만 어색하거나 안전·사실 문제가 없는 문장은 유지를 권했고, 오너도 유지했습니다. 바꿀 이유가 약하면 "유지"를 권하세요.
- 사용자 결정 목록은 `fix-{t}-A.md`에 **"## 9. 사용자 결정 필요 — keyPhrase 문장 (en은 고치지 않음)"** 절로 씁니다. 묶음 7의 `fix-core-safety-or-A.md` §9가 본보기입니다(열어서 모양을 보세요). 항목마다 `K번호 · 상황 번호.문장 번호 · 현재 en · 문제 · 대안 en · 대안 chunks(V5·V8·V9를 함수로 확인) · words · ko · 권고(바꾸기/유지, 강약) · 연쇄 영향(example·exKo·뉘앙스·order 줄·seed brief·goals·tagline)`을 적습니다. 유지를 권하는 것도 검토했다면 한 줄로 남기고, keyPhrase chunks가 구 경계를 끊은 것은 대안 chunks와 함께 보고만 합니다.

## 결과
- `fix-{t}-A.md`로 저장하세요. 묶음 7의 `fix-core-safety-or-A.md`와 같은 절 구성(점수, 심각한 문제, 고칠 것 단어·뉘앙스·문장, 저작자 메모 판정, 표, 기계적 전수 확인, §9 사용자 결정, B에게 넘길 것, 종합)을 따릅니다. 끊겨도 남도록 절마다 이어 쓰며 저장하세요.
- 돌려줄 말: 고칠 것 개수와 그중 안전·사실 개수, 심각한 문제, keyPhrase 결정 목록(바꾸기/유지 권고 포함)을 한국어로 구조화해서.
"""
B=f"""당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 검토자입니다. 지시서 `ROOT/pipeline/REVIEW.md` 맨 아래 "한 번에 저작 검토" 절의 **B 검토**를 합니다. 그 절이 가리키는 v46 절 1~6·8 전부, distractorsKo ①~⑥, 되풀이 상한(어간 기준)이 범위입니다.

{common}- 같은 폴더에서 다른 에이전트들이 동시에 일합니다. 새로 만드는 파일 이름에는 반드시 `{t}`와 `reviewB`를 넣고, 다른 파일은 건드리지 마세요. 정본(`server/content/nurse/...`)과 대상 파일은 수정하지 말고, git 커밋도 하지 마세요.

## 대상과 기준
- 대상: `{t}.yaml`(A·B를 합친 파일, 검사 통과). 기준: `ROOT/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절 전부와 `ROOT/pipeline/TASK.md` B 절의 실패 목록(마지막 단락 2026-11-24 "확인·위기 문장의 오답 모양"까지).
- {SCENE[t]} 상황마다 대화 상대(persona)는 정본 `ROOT/../nurse/topics/or.yaml`에서 `theme: {t}`인 항목의 `persona` 필드로 확인하세요(읽기만).

## 검토할 때
- 문장 전수입니다. 스크립트로 `en | ko | 오답1 | 오답2`, 빈칸 네 줄, order 인접 교환을 전부 뽑아 한 줄씩 판정하세요.
- 안전 판정 기준: 오답이 정답 행동의 앞·뒤 단계면 통과, 그 순간 정답 행동 대신 하는 일이면 실패입니다. 호출 대상·확인 주체·확인 위치·용량·약·시점 바꾸기, 처치를 늦추는 decoy, 넣어 읽으면 위험한 지시가 되는 빈칸 선택지는 실패입니다. {FOCUS_B[t]}
- 앞 묶음에서 맞춘 판정 세 가지를 따르세요. ① 상태 보고 문장에서 항목을 바꾼 오답은 정답이 안심 쪽이고 오답이 덜 안심되는 쪽이면 통과, 확인 대상(부위 표시·신원·동의 등)을 바꾼 것은 실패. ② 기록 항목을 바꾼 오답은 안전. ③ decoy는 브리프 기준대로 "청크 자리에 넣어 읽은 문장이 ko에 맞는 다른 문장이 되는가"로 판정합니다.
- 2026-11-24 결정에 따라 **오답 둘 다 사실문인 문장 수를 세고**, 같은 모양으로 쓸 수 있는데 사실문으로 둔 문장을 고칠 것에 넣으세요. 저작자 메모 `notes-{t}-B.md`와 저작자가 둘 다 사실문으로 둔 문장의 판단도 판정하세요.
- "~려고"가 오답 쪽에만 몰렸는지 세고, 대화 상대를 그 사람 앞에서 3인칭으로 부르는 오답·order 줄을 찾으세요.
- 빈칸 정답 위치가 네 칸에 고르게 나뉘었는지 세어 적으세요(고칠 때 위치가 다시 몰리지 않게 안내).

## 결과
- `fix-{t}-B.md`로 저장하세요. 묶음 7의 `fix-core-safety-or-B.md`와 같은 구성(점수, 심각한 문제, 판정 기준, 저작자가 부탁한 곳, 세기, 구조 관찰, 종합, 상황별 고칠 것)을 따르고, 항목마다 고칠 값을 구체적으로 적으세요. 끊겨도 남도록 상황별로 이어 쓰며 저장하세요.
- **고칠 값을 모두 넣은 사본 `_reviewB_{t}_after.yaml`도 남기고 `python3 ROOT/verify_one_theme.py or <사본 경로>`로 위반 0건을 확인하세요.** 수정 담당이 B 값을 이 사본에서 가져오고, 결과 검토 전 독립 리뷰가 이 사본과 최종을 대조해 검토 B를 거치지 않은 값을 찾습니다. 단, 최종 목록은 반드시 md 파일 하나에 완결되어야 합니다. 사본에만 반영하고 목록을 다시 만들지 않은 채 끝내면 안 됩니다(묶음 7에서 그렇게 끊겨 목록을 다시 조립했습니다). 목록과 사본의 값이 같은지 마지막에 스크립트로 대조하세요.
- 돌려줄 말: 고칠 것 개수와 그중 안전·정답 둘 개수, 오답 둘 다 사실문인 문장 수(원본과 권고 뒤), 빈칸 정답 위치 분포(원본과 사본), 심각한 문제를 한국어로 구조화해서.
"""
open(os.path.join(W,f'reviewA-{t}.md'),'w').write(A)
open(os.path.join(W,f'reviewB-{t}.md'),'w').write(B)
print('ok',t)
