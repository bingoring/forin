"""A 검토(or-induction-airway) 대안 문장 검증 — 읽기 전용. 대안 en의 chunks(V5·V8·V9), 원래 words가 대안에 나오는지, 남는 단어 쓰임 수."""
import sys, pathlib, yaml
from collections import Counter
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D = yaml.safe_load(open(HERE / 'or-induction-airway.yaml'))
W = {w['id']: w for w in D['words']}
S = {f'{i}.{j}': t for i, s in enumerate(D['situations']) for j, t in enumerate(s['sentences'])}
A = {  # 키: (대안 en, chunks, ko)
 '5.2': ("Do you want the tube secured at this depth?", ["Do you want", "the tube", "secured", "at this depth", "?"], "이 깊이에서 튜브를 고정할까요?"),
 '8.2': ("Do you want an oral airway if it's still tight?", ["Do you want", "an oral airway", "if it's", "still tight", "?"], "여전히 빡빡하면 구강 기도기를 넣으시겠어요?"),
 '9.2': ("Can we bag him back up before you try again?", ["Can we", "bag him", "back up", "before you try again", "?"], "다시 시도하시기 전에 백으로 산소를 다시 올릴까요?"),
 '15.1': ("The LMA is ready if you want to rescue and reoxygenate with it.", ["The LMA is ready", "if you want", "to rescue and reoxygenate", "with it", "."], "후두마스크로 구조해서 산소화하실 수 있게 준비해 뒀어요."),
 '19.2': ("Calling for help now in case he doesn't come up quickly.", ["Calling for help now", "in case", "he doesn't come up", "quickly", "."], "빨리 회복되지 않을 수 있으니 지금 도움을 부를게요."),
 '18.2alt': ("Should I increase oxygen to one hundred percent?", ["Should I increase", "oxygen", "to one hundred percent", "?"], "산소를 100퍼센트로 올릴까요?"),
 '20.1alt': ("The surgeon is here at the side of the bed now.", ["The surgeon", "is here", "at the side of the bed", "now", "."], "외과의가 지금 침대 옆에 와 있어요."),
 '10.1alt': ("Do you want phenylephrine drawn up and ready?", ["Do you want", "phenylephrine", "drawn up", "and ready", "?"], "페닐레프린을 뽑아서 준비해 둘까요?"),
 '4.0alt': ("The propofol syringe is labeled and ready.", ["The propofol syringe", "is labeled", "and ready", "."], "프로포폴 주사기는 라벨이 붙어 있고 준비됐어요."),
 '7.3': ("He's not empty — will you skip the mask and go straight to the tube?", ["He's not empty", "— will you skip", "the mask", "and go straight to the tube", "?"], "위가 비어 있지 않은데, 마스크 없이 바로 튜브로 가실 건가요?"),
 '9.5': ("Let's take a breath — I'll reset everything for the next try.", ["Let's take a breath", "— I'll reset", "everything", "for the next try", "."], "숨 한 번 돌려요 — 다음 시도를 위해 제가 다 다시 준비할게요."),
 '9.5b': ("While you bag him, I'll reset everything for the next try.", ["While you bag him,", "I'll reset", "everything", "for the next try", "."], "백 환기하시는 동안 다음 시도를 위해 전부 다시 준비할게요."),
 '10.4': ("Do you want the vasopressor if his pressure doesn't come up?", ["Do you want", "the vasopressor", "if his pressure", "doesn't come up", "?"], "혈압이 안 오르면 승압제를 쓰시겠어요?"),
 '12.3': ("The tube reads twenty-two at the lip — is that right?", ["The tube", "reads twenty-two", "at the lip", "— is that right", "?"], "튜브가 입술 기준 22예요 — 맞나요?"),
 '13.4': ("Is it okay for his mom to stay right beside him?", ["Is it okay", "for his mom", "to stay", "right beside him", "?"], "엄마가 바로 옆에 있어도 될까요?"),
 '15.4': ("Second attempt failed — are we moving to plan B?", ["Second attempt", "failed", "— are we moving", "to plan B", "?"], "두 번째 시도도 실패했어요 — 계획 B로 넘어갈까요?"),
 '16.5': ("The airway looks clear now — it's your call when to secure it.", ["The airway", "looks clear now", "— it's your call", "when to secure it", "."], "이제 기도가 깨끗해 보여요 — 고정할 때는 정해 주세요."),
 '17.4': ("Understood — we're treating this as anaphylaxis.", ["Understood", "— we're treating this", "as anaphylaxis", "."], "알겠습니다 — 아나필락시스로 대응할게요."),
 '17.5': ("Here's the epinephrine you asked for.", ["Here's", "the epinephrine", "you asked for", "."], "요청하신 에피네프린 여기 있어요."),
 '18.4': ("Give me a second and the succinylcholine will be in your hand.", ["Give me a second", "and the succinylcholine", "will be", "in your hand", "."], "잠깐만요, 석시닐콜린을 곧 손에 건네 드릴게요."),
 '18.5': ("I'll watch his sats and heart rate once this hits.", ["I'll watch", "his sats", "and heart rate", "once this hits", "."], "약이 듣기 시작하면 산소포화도와 심박수를 지켜볼게요."),
 '19.4': ("The seal and tube look fine, so let's check the circuit.", ["The seal and tube", "look fine,", "so let's check", "the circuit", "."], "밀착과 튜브는 괜찮아 보이니 회로를 확인해요."),
 '20.4': ("Understood — surgical airway now, I'll clear space at the neck.", ["Understood", "— surgical airway now,", "I'll clear space", "at the neck", "."], "알겠습니다 — 외과적 기도요, 목 주변을 비울게요."),
 '4.3': ("Everything's ready whenever you want to push these.", ["Everything's ready", "whenever", "you want", "to push these", "."], "언제 투여하셔도 되게 다 준비됐어요."),
 '5.3': ("Tube's in — I'll get the tape ready now.", ["Tube's in", "— I'll get", "the tape ready", "now", "."], "튜브 들어갔어요 — 지금 테이프를 준비할게요."),
 '5.4': ("I'll listen to both sides to help confirm placement.", ["I'll listen", "to both sides", "to help", "confirm placement", "."], "위치 확인을 도우려고 양쪽을 들어 볼게요."),
 '7.4': ("I'll press cricoid the second you call for it.", ["I'll press cricoid", "the second", "you call", "for it", "."], "말씀하시는 순간 바로 윤상연골을 누를게요."),
 '1.3': ("You'll start to feel sleepy once the medicine goes in.", ["You'll start", "to feel sleepy", "once the medicine", "goes in", "."], "약이 들어가면 졸린 느낌이 시작될 거예요."),
}
use = Counter(w for s in D['situations'] for t in s['sentences'] for w in t['words'])
for k, (en, ch, ko) in A.items():
    base = k.rstrip('alt').rstrip('b') if k not in S else k
    t = S[base]
    prob = []
    if not V.assembles_to(ch, en): prob.append('V5 ' + V.chunks_join(ch))
    if V.meaningful_chunks(ch) < V.min_chunks_for(en): prob.append(f'V8 {V.meaningful_chunks(ch)}<{V.min_chunks_for(en)}')
    if V.dangling_chunks(ch): prob.append(f'V9 {V.dangling_chunks(ch)}')
    lost = [w for w in t['words'] if not V.word_appears(en, W[w]['en'])]
    lostinfo = [f"{w}(쓰임 {use[w]})" for w in lost]
    d = V._norm(t.get('decoy') or '')
    if d and d in V._norm(en): prob.append('decoy-in-en')
    print(f"{k}: {'OK' if not prob else prob} | 빠지는 단어 {lostinfo} | blank {t['blank']['answer']!r} 남음={V.count_word_occurrences(en, t['blank']['answer'])}")
