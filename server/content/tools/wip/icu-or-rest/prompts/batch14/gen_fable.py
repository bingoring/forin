# -*- coding: utf-8 -*-
"""OR 묶음 14 Fable 독립 리뷰 지시문 넷을 만든다(2026-12-22). 묶음 13 gen_fable.py 꼴.
    python3 gen_fable.py  → fable-<주제>-<1|2>.md
"""
import io, os

HERE = os.path.dirname(os.path.abspath(__file__))
WD = '/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch14-18d230/server/content'
K = 'tools/wip/kp-2026-12-22'

COMMON_HEAD = """## 역할
당신은 독립적이고 적대적인 콘텐츠 리뷰어입니다. 이 값들을 쓰지 않았습니다. 작성자가 과신했다고 가정하세요. **기본값은 의심(refute)**입니다. 결함이 아니라고 확신할 수 없으면 결함으로 보고합니다. 파일은 읽기만 하고 고치지 마세요. git 커밋도 하지 마세요.

## 프로젝트 컨텍스트
forin은 한국인 간호사가 미국 병원 직무 영어를 배우는 앱입니다. 수술실(OR) 주제 `{t}`({desc})의 학습 콘텐츠를 검토합니다. 학습자는 수술실·회복실 간호사이고, 상황마다 상대(persona)가 있습니다. tagline은 상대 캐릭터가 대화 화면에서 하는 첫 대사이고, 서버 롤플레이 프롬프트에도 들어갑니다. 문장마다 학습 카드 필드가 있습니다.
- `distractorsKo` 듣고 뜻 고르기의 한국어 오답 둘
- `blank` 빈칸 채우기의 정답과 선택지 넷
- `decoy` 청크 조립 풀에 섞이는 틀린 조각 하나
- `why` 그 말을 왜 그렇게 하는지
- `tag`·`icon`
- 상황마다 `nuance`(slider·context·swap)와 `order` 순서 배열 카드(4줄)

이 값 대부분은 독립 검토(검토 B)를 거쳤습니다. 이번에 검토할 것은 다음과 같습니다.
{scope}

**이번 리뷰어가 맡는 범위: 상황 {lo}~{hi}.** 이 범위 밖의 상황은 맥락 확인용으로만 읽고 보고하지 않습니다. 다른 리뷰어가 나머지 범위를 맡습니다.

## 검토 범위 (작업 디렉터리 `{wd}`)
- 검토 대상 목록: `{k}/REVIEW-input-{t}-{n}.md`(상황 {lo}~{hi} 나눔본). 상황마다 새 seed(바뀐 필드와 옛 값), 문장의 지금 값과 검토 B가 본 옛 값, decoy를 자리마다 넣어 읽은 문장이 있습니다.
- 사실문 오답 목록: `{k}/B-facts-{t}.md`(범위 안의 상황만 봅니다)
- **출처를 확인하지 않은 사실문 오답: {facts}** 이 문장들은 공신력 있는 출처(지침·교과서·약품 정보)를 찾아 맞는지 확인하고, 항목마다 출처 URL·확인 수준(원문 읽음/초록·검색 요약/확인 못 함)·판정을 적습니다. 결함이 아니어도 모두 적습니다. 확인하지 못했으면 「확인 못 함」으로 적습니다.
- 최종 파일(필요하면 전체 맥락 확인): `{k}/merge/{t}.yaml`
- 결정과 근거: `{k}/BRIEF.md`, `tools/wip/icu-or-rest/prompts/batch14/owner-decisions.md`, `tools/wip/icu-or-rest/or/fix-{t}-A.md` §0(원문 대조)·§9·§9-1-2, `tools/wip/icu-or-rest/or/fix-{t}-B.md` 「판정 기준」
- 검토 제외: 오너가 결정한 keyPhrase 문장의 en 자체와 오너가 승인한 seed 값의 방향. 다만 en·seed가 사실과 다르거나 위험하면 「오너 확인」으로 따로 적어도 됩니다. 단어 은행은 아래에 적은 항목만 봅니다.

## 메인 세션이 특히 다시 봐 달라고 표시한 값
{focus}

## 기준 (리뷰어의 취향이 아니라 이 기준으로 판정)
- `tools/lesson_author_brief.md`의 "v46 — 문장 낱장과 순서 배열 카드" 절 전부(파일럿에서 배운 것, 흔한 실수 포함)
- `tools/pipeline/TASK.md`의 "B — 덧붙여 지킬 것" 절과 그 아래 실패 목록 전부. 2026-11-24 "확인·위기 문장의 오답 모양: 안전 우선, 하나는 같은 모양 목표"를 포함합니다.
- `tools/pipeline/REVIEW.md`의 "v46 보강 검토" 절 1~6·8
- 미국 병원 관행(AORN·ASA·AHRQ·NPIAP 등). 사실 판정이 원문 확인 없이 기억에 기댄 것이면 그렇게 적으세요.

## 사냥 대상 (항목마다 상황.문장 번호 인용)
- [ ] 안전: {safety}
- [ ] 역할: seed가 바뀐 상황에서 문장·why·뉘앙스(cue·scene who·swap who)·order가 새 상대와 맞는가. 상대를 그 사람 앞에서 3인칭으로 부르거나, 역할을 거꾸로 말하는가. **새 tagline을 새 상대가 학습자에게 첫마디로 할 수 있는가, 학습자의 첫 keyPhrase와 order 첫 줄로 자연스럽게 이어지는가, 학습자가 이어서 할 말을 먼저 하지 않는가.** persona의 personality·speakingStyle이 학습자를 묘사하지 않는가.{role_extra}
- [ ] 새 keyPhrase: {kp_hunt}
- [ ] 정답 둘: 오답이 정답과 같은 뜻인가(실제로 같은 행동·같은 경고를 말하면 정답 둘). 빈칸 선택지 가운데 장면에서 맞는 것이 또 있는가. decoy를 넣은 조립이 ko에 맞는 다른 문장이 되는가.
- [ ] distractorsKo ①~⑥: 틀 유지(한두 군데만 바꿈), 길이 1.25배·3자 이내, 바꾼 자리가 en에서 들림, 뜻이 분명히 다름, 뒤집기·부정 아님, 안전. 오답 둘 다 사실문이면 같은 모양으로 쓸 수 있었는지, 두 사실문이 서로 같은 말을 되풀이하지 않는지.
- [ ] decoy: 다시 자른 chunks의 어느 자리에 넣어도 모양이 맞는가, 장면과 동떨어진 말이나 같은 낱말 되풀이로 걸러지지 않는가, 넣어 읽은 문장이 위기 장면에서 처치를 대신하는 지시가 되지 않는가.
- [ ] 빈칸: 같은 품사, 같은 분야의 틀린 말, 관사·문법으로 걸러지지 않음, 새 chunks와 어긋나지 않음, 넣어 읽으면 위험한 지시가 되지 않음.
- [ ] why: 사실인가, ko를 되풀이하지 않는가, 새 문장·새 seed와 맞는가.
- [ ] order: 인접 교환(1↔2, 2↔3, 3↔4)이 모두 부자연스러워 순서가 하나로 정해지는가, 줄이 앞 줄을 가리키는 말로 묶였는가(And·Also·Then ✕), 조건·시간 묶음이 행동을 미루지 않는가.
- [ ] tagline 공통 선(`BRIEF.md` 「두 주제 공통」 네 줄): 학습자의 첫 문장과 order 첫 줄이 새 tagline의 상황 서술을 되풀이하는가, 요청받지 않은 약·처치를 「준비됐다」고 말하는가, 진단이나 실패 선언을 학습자가 먼저 하는가.
- [ ] 사실문 오답(B-facts와 새로 쓴 사실문): 그 문장 자체가 사실인가(틀린 사실을 정답처럼 보이는 문장으로 가르치지 않는가), 위험한 행동을 권하지 않는가.
- [ ] 모양 단서: 오답 어미가 정답과 다른 계열(합쇼체·`~답니다·~랍니다`)이라 걸러지는가. {shape}

## 출력
`{k}/REVIEW-fable-{t}-{n}.md`에 저장하고, 최종 메시지에도 같은 내용을 적습니다. 사람용 인사말은 쓰지 않습니다. 한국어로 씁니다. **결과 파일은 찾은 것이 생길 때마다 이어 써서, 도중에 멈춰도 그때까지의 결과가 남게 하세요.**
- finding마다 `[SEVERITY]`(CRITICAL / HIGH / MEDIUM / LOW / NIT), `상황.문장`(또는 `order N`, `뉘앙스 N·j`, `tagline N`, `persona N`), 무엇이 왜 문제인지, 제안 값(구체적으로 — 고친 뒤에도 V20 길이 규칙과 오답 전용 어간 5회 상한을 지킬 수 있게)
- 확신하는 결함만 보고합니다. 찾아봤지만 잘 처리된 부류는 한 줄씩 남깁니다(무엇을 점검했는지 알 수 있게).
- seed가 바뀐 범위 안의 상황마다 따로 절을 두어 「tagline·persona 그대로 / 고침(제안 값)」과 「문장·뉘앙스·order 역할 맞음 / 고칠 곳」을 한 줄씩 판정합니다.
- 마지막에 "종합 판정" 한 줄.
"""


# 주제별 값(scope·safety·role_extra·kp_hunt·shape·facts)과 FOCUS. 교체 단계가 바꾼 값은 KP_* 자리에 채운다.
KP_IND = """   - **오너 결정으로 en을 바꾼 keyPhrase 5문장**(5.2·8.2·9.2·15.1·19.2)의 v46 필드 전부와 그 연쇄(order 5 줄 4, 8 줄 4, 9 줄 2와 why, 단어 예문 8)
   - keyPhrase chunks를 다시 자른 19문장(1.2·2.2·3.0·3.1·4.0·7.0·7.2·9.1·10.1·11.1·12.0·13.0·13.2·14.1·15.2·18.0·18.1·18.2·19.0). decoy를 고친 것은 2.2·3.0·4.0·7.0·7.2·9.1·12.0·15.2·18.0·18.2·19.0이고 나머지 8문장은 옛 decoy가 새 조각에 놓인다.
   - 교체 단계가 새 tagline 1(`Do I really need this mask? …`)에 답하도록 고친 order 1 줄 1 `It really helps — take slow, deep breaths through the mask.`·줄 2 `Breathing like that builds up your oxygen before we start.`
   - 메인 세션 값: 19.2 오답② 「심박수도 느려질 수 있으니 지금 도움을 부를게요.」"""
KP_REG = """   - **오너 결정으로 en을 바꾼 keyPhrase 18문장**(0.0·1.0·1.2·2.2·3.0·4.1·7.1·12.2·14.1·14.2·15.2·16.2·17.1·17.2·19.1·19.2·20.1·20.2)의 v46 필드 전부와 그 연쇄(order 0 줄 2, 1 줄 1, 7 줄 2, 14 줄 2, 17 줄 2와 why, 단어 예문 45, swap 7 words)
   - keyPhrase chunks를 다시 자른 8문장(5.1·6.1·8.1·9.1·10.1·13.1·14.0·15.1). decoy를 고친 것은 5.1·8.1·10.1·13.1·14.0·15.1이다.
   - 교체 단계가 새 tagline과 대조해 스스로 고친 곳(요청서에 없던 값): order 2 줄 1 `I'll touch you with something cold, starting low and moving up.`(옛 `I'm going to check how far the numbness goes.`가 새 tagline을 되풀이함), order 1 줄 2 `As we wipe it on, you'll feel cold and some pressure, but no cutting.`, order 9 줄 3 `…if that feeling returns.`, swap 20 오답 `Yes, we're switching you over now, and you won't feel a single thing.`, 15.1 빈칸 보기 knee(옛 arm), 20.0 빈칸 보기 monitor(옛 epidural)
   - 메인 세션 값: 14.2 오답① 「표시를 확인하고 동의서와 함께 대조할게요.」, 19.1 오답① 「흡인기와 백 마스크를 준비할게요.」, 19.2 오답② 「도움을 요청할게요 — 벤조디아제핀 용량을 복창할까요?」, 단어 카드 셋(w-right ko 「바로」, w-mark 「표시」, w-switch 「전환」과 그 cue·distractorsKo — keyPhrase가 바뀌어 쓰임이 달라졌기 때문이다)"""

IND = dict(
    t='or-induction-airway',
    desc='전신마취 유도와 기도 확보를 돕는 21상황: 유도 전 모니터 부착(환자), 사전 산소화 보조(환자), 삽관 기구 준비, 흡인기 준비, 유도 약물 확인, 삽관 후 위치 확인, RSI 윤상연골 압박, 흡인 위험 환자 유도, 마스크 환기 보조, 삽관 재시도 준비, 유도 중 저혈압 대응, 기도 확보 자세 보조, 튜브 고정·커프 확인, 소아 유도 보조, 후두마스크 대안 준비, 삽관 실패 저산소, 흡인 발생 대응, 유도 중 아나필락시스, 후두경련 발생, 산소포화도 급강하, 외과적 기도 준비',
    scope="""1. 검토 B **뒤에** 새로 쓰이거나 바뀐 값
   - 수정 단계에서 en이 바뀐 비keyPhrase 24문장의 v46 필드 전부: 1.3·4.3·5.4·7.3·7.4·8.3·9.3·9.5·10.4·12.3·13.4·14.3·14.4·15.4·16.3·16.5·17.4·17.5·18.3·18.4·18.5·19.4·20.3·20.4. 이 가운데 14.4 `I've got two backup sizes here just in case.`는 검토 목록에 없던 변경이다(새 14.3에서 backup이 빠져 context 14의 정답 낱말이 장면에 없게 돼 넣었다).
   - ko만 바뀐 keyPhrase 7문장(2.2·4.0·8.1·10.0·10.1·16.1·18.1)의 새 오답 둘
   - 분야 밖 빈칸 보기를 다시 고른 21문장(2.0·2.2·3.0·4.0·4.2·7.0·10.1·10.3·10.5·12.1·12.2·12.4·12.5·13.1·14.0·16.0·17.3·18.1·19.1·20.0·20.1)
   - 새 줄이 들어간 order 14장(1·4·5·7·8·9·10·12·13·14·16·17·18·20), 다시 쓴 swap 16·17과 그 notes
""" + KP_IND + """
2. **seed가 바뀐 9상황(0·1·2·10·15·17·18·19·20)과 keyPhrase가 바뀐 상황(5·8·9·15·19)의 문장·뉘앙스·order 전부와 새 tagline.** 오너 결정으로 tagline 9개만 바꿨고 persona·brief·goals·제목은 그대로다. 상대는 0·1이 환자, 11·12가 마취 전문 간호사(CRNA), 나머지가 모두 마취과 의사다. 10.1(`Phenylephrine is drawn up and ready.`)과 18.2(`Increasing oxygen to one hundred percent.`)는 문장을 그대로 두고 새 tagline이 그 일을 요청하게 했다.
3. 검토 B가 직접 새로 쓴 **사실문 오답**(`B-facts-or-induction-airway.md`): 사실과 안전만 봅니다.
4. 메인 세션이 특히 다시 봐 달라고 표시한 값(아래).""",
    facts='6.0·8.5·14.2(검토 B 값 그대로), 15.1 「후두마스크는 성대 위쪽에 놓여서 산소를 넣어 줘요.」(교체 단계의 새 값), 7.3·18.4(문장이 바뀌며 사실문이 없어졌거나 새 값이 됐는지 확인), 17.4 「아나필락시스는 혈압을 크게 낮춰요.」, 16.1 「옆으로 돌리면 분비물이 입 밖으로 흘러요.」, 10.1 「페닐레프린은 승압제로 쓰는 약이에요.」, 18.1 「석시닐콜린은 근육을 이완시키는 약이에요.」.',
    safety='오답·빈칸 선택지·decoy를 그대로 말하거나 넣어 읽으면 흡인·저산소·투약 오류로 이어지는가. 흡인기·장비 확인을 빼거나 미루기, 약 이름·산소 농도·튜브 깊이·방향을 바꾸기, 윤상연골 압박의 시작·해제를 간호사가 정하기, 위기(15~20)에서 도움·카트·키트를 늦추거나 조건을 붙이기, 간호사가 약(석시닐콜린·에피네프린·승압제)·기도 계획·산소 설정·진단을 혼자 정하기, 삽관 위치가 확인되지 않았는데 확인됐다고 말하기.',
    role_extra=' 마취과 의사 앞에서 「마취과」·`anesthesia`로 3인칭으로 부르는가. 0·1(환자)의 문장·오답이 쉬운 말인지, 결과를 장담하거나 지킬 수 없는 약속을 하지 않는지. 13은 소아 환자와 보호자가 있는 장면이지만 상대는 마취과 의사다.',
    kp_hunt='새 5문장은 5.2 `Do you want the tube secured at this depth?`, 8.2 `Do you want an oral airway if it\'s still tight?`, 9.2 `Can we bag him back up before you try again?`, 15.1 `The LMA is ready if you want to rescue and reoxygenate with it.`, 19.2 `Calling for help now in case he doesn\'t come up quickly.`이다. 질문 꼴(5.2·8.2·9.2)의 오답이 질문을 통보로 바꾸거나 결정 대상을 다른 사람으로 바꾸지 않는가, 하나는 같은 모양(묻는 꼴)인가. 19.2의 오답이 도움 요청에 조건을 붙이거나 미루지 않는가. 15.1이 14.0(`The correct-size LMA is ready and checked.`)·order 15 줄 4와 같은 말을 되풀이하지 않는가. 같은 상황의 다른 문장(8.3 환기, 9.3 준비 바꾸기, 5.4 확인)과 정답 둘로 읽히지 않는가.',
    shape='수정 단계 기준 표지(정답 문장/오답 칸)는 「~면」 20/37, 「~기 전에」 6/11, 「~게」 13/29, 조건·때 절 합 24/44, 「~려고」 3/6이다. 오답에만 몰린 꼴이 단서가 되는지, 19.4의 오답 둘이 모두 상태를 말하는 문장이라 청유 정답(「회로를 확인해요」)이 드러나는지, 9.5의 오답 어미가 단서가 되는지 본다.',
)

REG = dict(
    t='or-regional-spinal',
    desc='척추마취·부위마취를 돕고 감시하는 21상황: 척추마취 체위 보조(환자), 무균 준비 보조(환자), 블록 레벨 확인(환자), 시술 중 활력 감시(환자), 환자 안심 소통(환자), 국소마취제 확인, 블록 레벨 상승 감시(환자), 교감차단 저혈압·서맥, 부위마취 실패 보완(환자), 이상 감각 신경 자극(환자), 배뇨 지연 감시(환자, 회복실), 항응고 척추혈종 위험, 두통 안내 소통(환자, 옛 제목 「두통 예방 소통」), 진정 병용 감시(환자), 말초신경블록 부위 확인(환자), 전척수마취 호흡마비, 국소마취제 전신독성(LAST), 급성 서맥 심정지 위험, 척추혈종 신경 악화(환자, 회복실), 경련 발생 대응, 블록 실패 전신마취 전환(환자)',
    scope="""1. 검토 B **뒤에** 새로 쓰이거나 바뀐 값
   - 수정 단계에서 en이 바뀐 비keyPhrase 11문장의 v46 필드 전부: 1.4·2.4·3.3·7.4·8.4·9.4·10.3·17.4·19.3·20.3·20.4
   - ko만 바뀐 6문장(0.2·1.1·8.2·11.1·11.3·16.0)의 새 오답 둘
   - 분야 밖 빈칸 보기를 다시 고른 8문장(5.2·5.3·10.1·11.2·13.0·13.4·15.4·16.4), 0.5 decoy, 15.0 오답
   - 뉘앙스 48문항(정답 위치 섞기, slider·swap·context의 새 값), 새 줄이 들어간 order 1·3·14·16·17
""" + KP_REG + """
2. **seed나 keyPhrase가 바뀐 상황 전부의 문장·뉘앙스·order와 새 seed 자체(tagline·brief·goals·제목·5의 speakingStyle).** 오너 결정으로 tagline 13개(2·5·6·7·9·11·14~20), 5의 speakingStyle, brief 1·12·20, goals 4[1]·17[1]·20, 상황 12의 제목을 바꿨다. 상대는 5·7·11·15·16·17·19가 마취과 의사이고 나머지 14상황이 환자다. 동료 상황은 상대가 상황을 묻거나 알리고 학습자의 첫 keyPhrase가 그 응답이 되게 썼다.
3. 검토 B가 직접 새로 쓴 **사실문 오답**(`B-facts-or-regional-spinal.md`): 사실과 안전만 봅니다.
4. 메인 세션이 특히 다시 봐 달라고 표시한 값(아래).""",
    facts='2.2·6.2·9.2·12.3·12.4(검토 B 값 그대로. 2.2는 keyPhrase가 바뀌어 새 값일 수 있다), 11.3(말끝만 바뀜), 9.4·10.3(새 값). 10.3은 「척추마취 후의 어지러운 느낌은 확인해 봐야 해요.」가 참인지와 함께 정답과 둘로 읽히는지도 본다.',
    safety='오답·빈칸 선택지·decoy를 그대로 말하거나 넣어 읽으면 환자가 증상을 알리지 않게 되거나 처치가 늦어지는가. 증상 알리기를 빼거나 다시 재 보기로 바꾸기, 부위·좌우·확인 방식을 바꾸기, 바늘이 들어가 있는데 움직이게 하거나 곁을 떠나기, LAST(16)에서 주입을 계속하거나 지질 유제를 늦추기, 위기(15~19)에서 처치·도움·장비를 늦추기, 간호사가 블록 레벨·승압제·아트로핀·지질 유제·항경련제·전신마취 전환을 혼자 정하기, 환자에게 확인 전 안심이나 지킬 수 없는 약속 주기, 척추마취 후 두통을 예방할 수 있다고 읽히기(눕기와 수분은 두통이 생긴 뒤 증상을 덜어 주는 방법이다).',
    role_extra=' 마취과 의사(5·7·11·15·16·17·19) 앞에서 `anesthesia`·「마취과」로 3인칭으로 부르는가. 환자 상황에서 마취과를 3인칭으로 말하는 것은 괜찮다. 환자에게 하는 말이 쉬운 말인지, 어려운 용어를 풀어 주는지 본다.',
    kp_hunt='새 18문장(0.0·1.0·1.2·2.2·3.0·4.1·7.1·12.2·14.1·14.2·15.2·16.2·17.1·17.2·19.1·19.2·20.1·20.2)은 `BRIEF.md`와 `fix-or-regional-spinal-A.md` §9-2에 있다. 약·처치를 마취과가 정하게 하는 말로 바꾼 뜻이 오답·why·뉘앙스에도 지켜지는가. 질문 꼴(7.1·14.1·19.2)의 오답이 질문을 통보로 바꾸지 않는가. 12.2의 오답·why가 예방으로 읽히지 않는가. 17.1과 17.2·17.4, 15.2와 16.2와 19.2가 같은 연습을 되풀이하는가. 14.1이 환자에게 부위를 먼저 말해 주지 않는가.',
    shape='이 주제에는 해요체와 합쇼체, 환자에게 하는 존댓말이 섞여 있다. 문장마다 오답 어미가 정답과 같은 격식인지, 위기 장면의 오답이 모두 사실문이라 정답이 드러나는지 본다.',
)

FOCUS = {
    ('or-induction-airway', 1): """- 작업 세션이 정한 값(오너 승인): order 7 줄 1 `Suction is on and right at my hand.`과 줄 2~4의 이음(1↔2, 2↔3이 바뀌어도 자연스러운지).
- 메인 세션 값: 4.2 빈칸 보기 suture·splint·drape, 8.3 빈칸 보기 strap·tape·pad, 5.4 decoy `to both nurses`, 9.5 decoy `— I'll label`, 10.4 decoy `the blade`(조립 「Do you want the blade if his pressure doesn't come up?」), 7.4 `the family`, 8.3 `with the strap`.
- 9.3 새 문장의 오답(「조명을 바꿀게요」·「장갑을 바꿀게요」)과 빈칸 보기 autoclave·sign·weigh, 9.5 빈칸 보기 bandage·inflate·drain, 7.3 빈칸 보기 inflate·staple·autoclave가 장면에서 너무 동떨어졌는지.
- 새 keyPhrase 5.2(빈칸 depth·dose·speed·volume, decoy `the cable`), 8.2(오답① 「…몇 호로 할까요?」, ② 「마스크가 새면 …넣을까요?」, 빈칸 folded·wet·cold, decoy `an extra pillow`), 9.2(오답① 「머리 자세를 잡으면서 백으로 산소를 채울까요?」, ② 「…얼마나 채울까요?」, decoy `before you chart again`). order 8 줄 4 `If it's still tight with the jaw thrust, do you want an oral airway?`, 9 줄 2 `Before that attempt, can we bag him back up?`(줄 3과 바꿔 읽히는지).
- 다시 자른 조각에 놓인 decoy: 2.2 `are within the cabinet`(조립 「Stylet and backup are within the cabinet.」), 3.0·4.0 `is brand new`·`is white`, 7.0 `is loud`, 9.1 `for the last attempt`, 그대로 둔 1.2 `very slowly`(「You're breathing very slowly — keep it steady.」)·10.1 `in the fridge`.
- 1.0이 새 tagline의 질문에 답하지 않고 지시로 시작하는 것(답은 1.1과 order 줄 1이 한다)이 어색한지.
- 3.2 빈칸 보기 beneath·despite·against: 전치사 자리라 분야 말로 바꾸지 못하고 검토 B 값을 두었다.""",
    ('or-induction-airway', 2): """- 작업 세션이 정한 값(오너 승인): tagline 19 `He doesn't look right — bag him with a hundred percent oxygen and let's find the problem.`(학습자의 19.3 산소포화도 보고로 이어지는지), 20.3 `I'll tell the whole team we can't intubate or ventilate.`와 ko 「삽관도 환기도 안 된다고 팀 전체에 알릴게요.」.
- 메인 세션이 쓴 order: 14 줄 2 `The size you asked for is ready and checked, with the cuff tested.`·줄 3 `Besides that one, I've got a second size here just in case.`·줄 4 `I'll have either one in your hand the moment you need it.`(14.4 `two backup sizes`와 개수가 어긋나는지), 20 줄 2 `As I tell them, I'm calling for all available help.`(도움 요청을 늦추는 말로 읽히는지), 18 줄 2 ko 「…더하고 있어요」.
- 메인 세션 값: 15.4 오답② 「두 번째 시도도 실패했어요 — 산소포화도가 떨어지고 있어요.」, 16.3 오답① 「기도로 넘어간 걸 빼내려고 지금 고개를 옆으로 돌리고 있어요.」(16.1과 겹치고 참인 말로 읽히는지), 18.4 오답① 「잠깐만요, 석시닐콜린을 곧 트레이에 놓아 드릴게요.」, decoy 12.3 `The drape`·15.4 `— are we draping`·16.3 `from the left side`·17.4 `on the screen`·17.5 `you labeled`·18.3 `when the drape`·18.4 `on your tray`(위기 장면에서 약을 트레이에 두라는 다른 지시로 읽히는지)·18.5 `stay on the screen`·20.3 `the whole tray`·20.4 `at the desk`.
- 새 keyPhrase 15.1(오답① 「후두마스크로 구조해서 시간을 버실 수 있게 준비해 뒀어요.」이 정답과 둘로 읽히는지, ② 「후두마스크는 성대 위쪽에 놓여서 산소를 넣어 줘요.」의 사실 여부, 빈칸 cauterize·irrigate·sterilize), 19.2(오답① 「응급 카트도 필요할 수 있으니…」·② 「심박수도 느려질 수 있으니…」, decoy `quietly`)와 19.2가 swap 19·15.x의 도움 요청과 같은 연습인지.
- 다시 자른 조각에 놓인 decoy: 12.0 `the chart`, 15.2 `is labeled`, 18.0 `with a tight knot`, 18.2 `to one hundred degrees`, 19.0 `with a lighter bag`, 그대로 둔 13.0 `and wave to him`·13.2 `as he sits`·14.1 `and blue`·18.1 `and counted`.
- 새 tagline 18은 100% 산소·양압·턱 밀어 올리기·석시닐콜린을 한꺼번에 요청한다. 18.0~18.2가 요청받은 일의 보고로 읽히는지. 새 tagline 20과 20.3의 겹침.
- order 13: 줄 1이 질문(`Is it okay for his mom to stay right beside him?`)인데 줄 2 `With his mom there, …`가 허락을 받은 뒤를 전제한다. 받아들일 만한지, 고친다면 줄 값을 제안한다.
- 12.4 빈칸 보기 scalpel·stylet·gauze, 15.4 Third·Fourth·Fifth, 17.4 dehydration·pneumonia·infection: ko 없이도 틀린 말인지.
- 19.4 오답 둘의 모양 단서.""",
    ('or-regional-spinal', 1): """- 메인 세션 값: 2.4 오답① 「마취가 아직 고르지 않아 양쪽을 확인하고 있어요.」(2.4 정답과 둘로 읽히거나 환자를 불안하게 하는 말인지), 9.4 오답① 「가만히 계세요 — 또 느껴지면 바로 말씀해 주세요.」(증상 보고를 미루는 말인지), 10.3 오답① 「척추마취 후의 어지러운 느낌은 확인해 봐야 해요.」.
- 새 keyPhrase 0.0(decoy `, like a snail` — 조립 「Curl forward and round your back out, like a snail.」이 같은 동작을 시키는 말이라 정답 둘인지, 오답① 「공처럼」도 같은 동작인지), 1.0(tagline 「what are you putting on me?」에 대한 답), 2.2(오답① 「…마취과 의사가 설명할 거예요.」, ② 「느끼신 곳을 마취과 의사에게 그대로 전할게요.」), 3.0(오답① 「모니터가 맥박을 세는 소리예요」가 참인 말이라 정답 둘인지, 빈칸·decoy pump), 4.1(오답① 「가끔 차가운 느낌만」, ② 「계속 눌리는 느낌만」), 7.1(오답 둘과 빈칸 draped·stapled·scrubbed).
- 상황 7: 새 tagline은 약을 요청하지 않는데 7.4 `I'm keeping fluids and ephedrine ready for you.`·swap 7 정답·context 7·order 7 줄 4가 약이 「준비됐다」고 말한다. 7.1에서 물은 뒤의 말로 이어지는지, 공통 선 3에 걸리는지.
- 상황 9: 9.0 `Tell me right away if you feel any shooting or electric feeling.`이 새 tagline(이미 이상한 느낌이 지나갔다고 말함)에 답하는 말로 자연스러운지. keyPhrase라 이번에 고치지 않았다(「오너 확인」으로 의견을 적는다).
- 상황 2: order 2 줄 1을 교체 단계가 바꾼 것(위)이 맞는 판단인지. 검토 A §9-1-2는 옛 줄이 새 tagline에 바로 답이 된다고 보았다.
- decoy 10.1 `a quick press`(조립 「Let me check your bladder with a quick press.」가 방광 촉진으로 읽히는지), 8.1 `for asking me`, 5.1 `what's cleaned up`.
- 단어 카드 w-right(ko 「바로」, distractorsKo 「나중에」·「천천히」)가 다른 카드의 ko와 겹치지 않는지, 3.4·4.3의 right now(「지금」)와 맞는지.
- order 3: 줄 2와 줄 3을 바꿔 읽어도 자연스러운지(줄 2는 검토 A가 지정한 값이다).
- 단어 카드 ko와 문장 ko가 다른 곳: w-block, w-coverage(8.2 새 ko), w-draw 「뽑다」 ↔ 5.1 「준비된」, w-area 「구역」 ↔ 문장 「부위」. 학습자가 헷갈릴 만한지만 판정한다.
- 5(동료)의 새 tagline과 speakingStyle `확인을 청하고 함께 읽는다`가 상대를 묘사하는지, 학습자를 묘사하는지.""",
    ('or-regional-spinal', 2): """- 작업 세션이 정한 값(오너 승인): 15.2 `I'm calling for help — I'll bring the fluids and pressors.`(요청받지 않은 약을 가져온다는 말이 범위 안인지), tagline 20.
- 메인 세션이 쓴 order: 14 줄 2 `On that side, can you point to your surgical site for me?`·줄 3 `I'll check that spot against your consent and the site mark.`, 17 줄 3 `…in case she doesn't respond to the atropine.`
- 메인 세션 값: 19.3 오답① 「경련하는 동안 바로 곁을 지키고 있어요.」(참인 말이라 정답 둘로 읽히는지), 12 context why의 문법 수정.
- **상대가 할 진단·실패 선언을 학습자가 먼저 하는 keyPhrase 둘(고치지 않음):** 15.0 `The block level is too high — she's struggling to breathe.`(새 tagline `She says her arms feel weak now — what are you seeing?`), 20.0 `The spinal didn't give us enough coverage.`(새 tagline `I can still feel my legs — …`, 오너가 승인한 goals 20은 「블록이 충분하지 않았음을 알리고」다). 간호사가 말해도 되는 관찰·안내인지, 바꿔야 한다면 대안 en·chunks를 「오너 확인」으로 적는다.
- 새 keyPhrase 12.2(오답① 「누워 있고 저희에게 알리는 게 좋아요」, ② 「누워 계시고 물을 손 닿는 곳에 두세요」, decoy `and staying warm`이 근거 없는 완화법으로 읽히는지), 14.1(오답① 「말로 알려 주시겠어요?」도 옳은 확인 방법이라 정답 둘인지), 15.2(오답① 승압제 대신 기도 카트), 16.2(오답① 「심정지 가능성에도」), 17.1(오답①이 정답을 품고 패드만 더함), 17.2(오답① 「페이싱과 CPR을」), 19.2(오답① 「가져올까요?」가 「준비할까요?」와 충분히 다른지), 20.1·20.2.
- 새 decoy가 뜻이 서지 않아 너무 쉽게 걸러지는지: 15.1 `to pour it`, 15.2 `the fluids and numbness`, 16.2 `for possible pillows`, 19.1 `suction and gently`.
- 상황 18: slider cue와 context가 옛 tagline 표현(감각이 나빠짐)을 뒤 장면으로 유지한다. 새 tagline(`My legs feel weak, and now my back really hurts.`)과 맞는지.
- 단어 카드 w-mark(ko 「표시」, distractorsKo 「흉터」·「붕대」), w-switch(ko 「전환」, distractorsKo 「고정」·「복원」).
- 19.0 오답①(검토 B 값, 「…지키고 시간을 잽시다」)이 정답 「…지키자」를 품고 있는지.
- 상황 12: 새 제목 「두통 안내 소통」·brief와 문장·뉘앙스·order에 「예방」으로 읽히는 말이 남았는지. skills의 `예방 안내`는 이번에 바꾸지 않았다(보고만 해도 된다).
- 단어 카드 ko와 문장 ko가 다른 곳: w-twitch 「씰룩거리다」 ↔ 16.0 「떨림」, w-prepare 「대비하다」 ↔ 16.4 「준비합시다」.""",
}

if __name__ == '__main__':
    assert '채운다)' not in KP_IND + KP_REG, '교체 단계 값을 먼저 채운다'
    for base, n, lo, hi in [(IND, 1, 0, 10), (IND, 2, 11, 20), (REG, 1, 0, 10), (REG, 2, 11, 20)]:
        t = base['t']
        text = COMMON_HEAD.format(wd=WD, k=K, n=n, lo=lo, hi=hi, focus=FOCUS[(t, n)], **base)
        io.open(os.path.join(HERE, f'fable-{t}-{n}.md'), 'w', encoding='utf-8').write(text)
        print(f'fable-{t}-{n}.md', len(text))
