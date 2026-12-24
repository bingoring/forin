"""Opus 교체 지시문을 만든다: python3 gen_kp.py → kp-<주제>.md"""
import io, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch15-b578c0/server/content/tools"
OTHER = {"or-anaphylaxis": "or-pacu-emergence", "or-pacu-emergence": "or-anaphylaxis"}
NEN = {"or-anaphylaxis": 19, "or-pacu-emergence": 9}
NCH = {"or-anaphylaxis": 12, "or-pacu-emergence": 11}
B2 = {"or-anaphylaxis": "", "or-pacu-emergence": ", `fix-or-pacu-emergence-B2.md`의 「판정에 쓴 시험」"}
ALIST = {
"or-anaphylaxis": "§9-1·§9-2·§5-4·§10·§11",
"or-pacu-emergence": "§9-1·§9-2·§3-2·§5-4·§8-2·§10",
}
SPEC = {
"or-anaphylaxis": """
- 새 19문장은 문장마다 `fix-or-anaphylaxis-B.md`의 「교체 단계에서 피할 것」이 한 줄씩 있습니다. 그 가운데 10문장(15.0·15.1·16.0·16.1·16.2·17.2·18.2·19.1·19.2·20.1)의 지금 오답에는 처치·호출을 준비로 미루는 위험한 말이 남아 있으니 **하나도 옮기지 마세요.** 위기 문장의 새 오답은 정답 행동을 품고 함께 하는 일이나 바로 뒤 단계로 바꿉니다.
- 다시 자르는 문장 가운데 6.0·7.0·18.0은 decoy도 바꿉니다. 값은 B 문서의 「교체 단계에서 chunks를 다시 자를 때 바꿀 decoy」 절에 있습니다.
- 되풀이 상한에 닿은 어간이 14개입니다(적으·적어·앞서·들어·바로·따로·남은·알람·두세·지금·소리·더·사람·혈압). 새 오답을 쓰면서 세세요. 옛 19문장의 오답이 빠지면 여유가 생길 수 있으니 합친 뒤에 다시 셉니다.
- 17.0·4.2·15.2의 why와 order 17·4·15는 수정 단계가 넣었습니다. A 문서 §5-4 첫 표와 §5-5의 조건(17은 맥박이 남은 채로 압박을 시작하는 말로 끝난다, 4에는 「피부가 깨끗해도 안심할 수 없다」가 있다, 15는 도움 요청이 맨 앞이다)이 그대로 있는지 확인하고, 이웃 문장이 바뀌어 어긋나면 이 조건을 지키면서 맞추세요.
- 17.3(`Start chest compressions if systolic is under 50, even with a pulse.`)은 손대지 않습니다. 새 17.2와 17.3, order 17이 서로 다른 기준을 말하지 않는지 봅니다.
- 16은 새 문장 셋(16.0·16.1·16.2)이 이어집니다. 셋의 정답이 서로 다른 문장의 오답이 되지 않게 하세요. 9(9.1·9.2), 15(15.0·15.1), 19(19.0·19.1·19.2)도 같습니다.
- 용어: `pressure bag`은 새 13.2의 ko대로 「가압백」입니다(order 13 줄 2의 「압력백」을 맞춥니다). 정맥로를 가리키는 말은 학습자가 보는 글에서 IV 카드의 ko인 「정맥 라인」으로 맞춥니다(8.0 why, 8.3 why, order 8의 「정맥로」). 고친 곳은 changes와 돌려줄 말에 적으세요.
- order 12의 줄 2(2등급)는 그대로 둡니다. 등급 설명이 12.0 why·새 12.1 why와 서로 다른 기준을 말하지 않는지만 보고, 어긋나면 적어 주세요.
""",
"or-pacu-emergence": """
- 새 9문장은 문장마다 `fix-or-pacu-emergence-B.md`에 「교체하는 사람이 피해야 할 것」이 한 줄씩 있습니다. **2.2의 오답 1과 8.2의 오답 둘은 새 정답과 같은 뜻이고, 16.0·18.0에도 앞 절이 새 정답과 같은 오답이 하나씩 있으니 옮기지 마세요.** 18.1·20.1의 오답 둘 다 사실문인 것도 새로 쓰면서 풀어 보세요.
- 명령 정답에 평서 사실문을 붙인 7칸(2.2 16.0 18.0 18.1 둘 20.1 둘)과 정답과 어미가 다른 오답은 이 9문장에 몰려 있습니다. 새 오답은 정답과 같은 문형으로 쓰세요.
- 되풀이 상한에 닿은 어간이 11개입니다(계속·숨·지금·마취·말합·동안·불러·산소·호흡·반응·전합). 새 오답을 쓰면서 세고, 옛 9문장의 오답이 빠진 뒤에 다시 셉니다.
- 17은 상대가 동료 간호사로 바뀌고 제목·brief·goals·skills도 바뀝니다. BRIEF의 「제목 변경」대로 하고, 17의 문장·order·뉘앙스가 새 goals(재삽관을 간호사가 정하지 않고 준비한다)와 맞는지 다섯 문장 모두 읽으세요.
- 검토 B는 문서가 둘입니다. `fix-or-pacu-emergence-B2.md`가 뒤에 다시 본 것이라 우선합니다. 값은 수정 단계가 넣었습니다. B·B2의 decoy 가운데에는 새로 자른 조각을 전제로 고른 것이 있으니(B2의 5·33번) 다시 자른 뒤에 자리마다 읽어 확인하세요.
- **수정 단계가 넘긴 것(빠뜨려도 검사는 통과하니 꼭 확인):** 상황 18 swap 카드의 `words`를 `[w-breathe]`로 바꾸기(A §4-1 N1, 새 18.0에 `w-breathe`가 들어온 뒤), 20.1의 words에 `w-start` 더하기, 예문을 새 keyPhrase로 옮기는 카드 15장(A §3-2). `w-arrest`의 예문은 수정 단계가 이미 18.3으로 옮겼습니다.
- 용어: 11.2의 ko와 `w-improve`의 exKo에 「마취팀」이 남아 있습니다. 교체한 뒤 파일 전체에 「마취팀」이 0인지 세세요. `w-anesthesia` 카드의 ko 「마취(과)」는 이 주제에서 마취약과 부서를 모두 가리키므로 그대로 둡니다.
- 19.3의 빈칸과 17.1·17.4의 오답 1, 19.1의 오답 2는 작업 세션이 정한 값입니다. 새 문장과 부딪칠 때만 고치고 적으세요.
- 새 오답이 같은 상황의 order나 다른 문장의 정답 행동과 겹치지 않는지 꼭 견주세요. B2가 새로 찾은 결함의 3분의 1이 이것이었습니다.
""",
}


def make(t):
    return f"""당신은 forin(한국인 간호사가 미국 병원 영어를 배우는 앱) 학습 콘텐츠의 keyPhrase 교체 담당입니다. 주제 하나({t})에 확정된 결정 셋을 반영합니다. 첫째는 keyPhrase {NEN[t]}문장 교체, 둘째는 keyPhrase chunks {NCH[t]}문장 다시 자르기, 셋째는 seed(tagline·상대·말투 등) 변경에 맞춘 정리입니다.

## 경로 (중요)
- ROOT = `{ROOT}`
- 작업 폴더 = `ROOT/wip/kp-2026-12-22b/` (주제 파일은 `or/` 아래)
- 메인 체크아웃(`/Users/ywyeom/private/forin/server/...`)과 다른 worktree에는 아무것도 쓰지 말고, 거기에 있는 스크립트도 실행하지 마세요. 본보기 스크립트의 TOOLS·sys.path에 든 묶음 14 worktree 경로(`2-9-or-batch14-18d230`)는 반드시 ROOT로 바꿉니다.
- 정본(`ROOT/../nurse/...`)은 읽기만 하세요. 정본의 keyPhrases·persona·tagline 등은 부르는 쪽(메인 세션)이 고칩니다. git 커밋도 하지 말고 하위 에이전트도 띄우지 마세요.
- 같은 폴더에서 {OTHER[t]} 담당이 일할 수 있습니다. 새 파일 이름에는 반드시 `{t}`를 넣으세요. `kp_common.py`, `_*.py` 공용 스크립트, `BRIEF.md`, `or/kpdata-*.yaml`, `or/seed-*.yaml`은 고치지 마세요.

## 먼저 읽을 것
1. `ROOT/wip/kp-2026-12-22b/BRIEF.md` 전부. 바꿀 값, 폴더, 문장마다 주의할 점, 검증 순서가 모두 여기에 있습니다.
2. 값: `or/kpdata-{t}.yaml`(새 en·chunks·ko), `or/seed-{t}.yaml`(새 tagline·상대 등). 근거: `ROOT/wip/icu-or-rest/prompts/batch15/owner-decisions.md`(값이 다르면 이 문서가 우선), `ROOT/wip/icu-or-rest/or/fix-{t}-A.md` {ALIST[t]}.
3. 판정 기준: `ROOT/wip/icu-or-rest/or/fix-{t}-B.md`의 「판정 기준」 절과 문장별 「피할 것」{B2[t]}. 새로 쓰는 값은 검토 B를 거치지 않으니 이 기준으로 스스로 판정하세요.
4. 수정 단계가 한 일: `ROOT/wip/icu-or-rest/or/_fixcheck_{t}.txt`, `or/changes-{t}.yaml`.
5. 본보기: `ROOT/wip/kp-2026-12-22/or/`의 `kp_or-regional-spinal.py`·`_verify_kp_or-regional-spinal.py`·`_diff_kp_or-regional-spinal.py`.
6. 기준: `ROOT/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절, `ROOT/pipeline/TASK.md` B 절의 실패 목록(마지막 단락까지).

## 지킬 것
- en을 바꾸는 keyPhrase는 정확히 {NEN[t]}개, chunks만 다시 자르는 것은 {NCH[t]}개입니다. `kpdata`의 en·chunks를 글자 그대로 씁니다. 그 밖의 keyPhrase en·chunks와 seed 값은 바꾸지 말고, 바꿔야 한다고 보면 「정할 것」에 적으세요.
- 지금 `base`의 값을 기준으로 바꾸세요. 검토 문서가 적은 옛 값은 수정 단계에서 이미 달라졌을 수 있습니다.
- 새 문장은 words·goal·why·tag·icon·decoy·distractorsKo·blank를 모두 새 문장에 맞춥니다. 빈칸 정답 칸은 base 자리에 둡니다. 새 문장을 예문으로 쓰던 단어의 example·exKo도 맞춥니다.
- 다시 자른 문장은 decoy를 새 조각의 자리마다 끼워 읽고, 어긋나면 decoy만 고칩니다.
- **seed가 바뀌는 상황은 다섯 문장의 오답·빈칸·decoy·why, order 네 줄, 뉘앙스 세 장을 모두 읽습니다**(BRIEF 「두 주제 공통」 1).
{SPEC[t].strip()}

## 검증
BRIEF의 「검증과 그 뒤 순서」 1~4를 모두 돌립니다. 같은 스크립트를 두 번 돌려 결과가 같은지, seed 파일의 old가 정본과 같은지도 확인하세요.

## 돌려줄 말 (한국어, 구조화)
- 검증 결과 한 줄씩
- 새 {NEN[t]}문장의 `en | ko | 오답1 | 오답2 | decoy | blank(정답과 선택지) | tag·icon | why`
- 다시 자른 문장 가운데 decoy·blank를 고친 것(옛 값 → 새 값), 그대로 둔 것은 한 줄로
- seed가 바뀐 상황에서 고친 곳(옛 값 → 새 값, 이유), 고칠 곳이 없던 상황도 한 줄로
- 옮긴 예문, changes 건수
- **「정할 것」**: 요청서에 없지만 바꿔야 한다고 본 keyPhrase·seed 값(옛 값·제안 값·이유). 없으면 없다고 적으세요.
- 확신이 낮은 값과 출처를 확인하지 못한 새 임상 사실
"""


if __name__ == "__main__":
    for t in SPEC:
        s = make(t); io.open(os.path.join(HERE, f"kp-{t}.md"), "w", encoding="utf-8").write(s); print(t, len(s))
