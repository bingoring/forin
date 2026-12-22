"""A 검토(or-induction-airway) §9-1-2 검증 — 읽기 전용.
1) 새 X.3의 chunks·words·blank, 2) tagline과 학습자 문장이 이어서 겹치는 낱말 수(지금 → 새 값), 3) 새 값과 같은 상황 오답의 겹침."""
import sys, pathlib, re, yaml
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[2]))
import verify_lesson_content as V
D = yaml.safe_load(open(H/'or-induction-airway.yaml')); W = {w['id']: w for w in D['words']}
C = [t for t in yaml.safe_load(open(H.parents[3]/'nurse/topics/or.yaml')) if t.get('theme')=='or-induction-airway']
X = {  # 상황: (en, chunks, 새 words)
 8: ("Let me help with the seal — tell me if you still have trouble ventilating.", ["Let me help","with the seal","— tell me","if you still have","trouble ventilating","."], "trouble ventilate help seal"),
 9: ("Got it — I'll change the setup so the next attempt works better.", ["Got it","— I'll change the setup","so the next attempt","works better","."], "attempt work change"),
 14: ("Which size LMA do you want if the tube can't pass?", ["Which size LMA","do you want","if the tube","can't pass","?"], "tube pass lma size"),
 16: ("I'm suctioning deep right now to get out what he aspirated.", ["I'm suctioning deep","right now","to get out","what he aspirated","."], "aspirate suction deep"),
 18: ("I'm sealing tight — tell me when the airway spasm breaks.", ["I'm sealing tight","— tell me","when the airway spasm","breaks","."], "airway spasm seal tight"),
 20: ("Can't intubate, can't ventilate — I'll tell the whole team now.", ["Can't intubate,","can't ventilate","— I'll tell","the whole team","now","."], "intubate ventilate"),
}
T = {
 10: "Watch his pressure after induction — if it drops, open the fluids and have phenylephrine ready.",
 15: "I can't intubate — go to the difficult airway algorithm and call for help.",
 17: "This looks like anaphylaxis — get epinephrine and stop the agent.",
 18: "He's laryngospasming — a hundred percent oxygen, positive pressure, jaw thrust, and draw up succinylcholine.",
 19: "Something's wrong — bag him with a hundred percent oxygen and let's find the problem.",
 20: "We can't intubate or ventilate — open the cricothyrotomy kit and get the surgeon here now.",
}
tok = lambda s: re.findall(r"[a-z0-9']+", s.lower())
def run(a, b):
    a, b = tok(a), tok(b); best = []
    for i in range(len(a)):
        for j in range(len(b)):
            k = 0
            while i+k < len(a) and j+k < len(b) and a[i+k] == b[j+k]: k += 1
            if k > len(best): best = a[i:i+k]
    return best
print('## 1 새 X.3')
use = {}
for i, s in enumerate(D['situations']):
    for j, t in enumerate(s['sentences']):
        ws = ['w-'+w for w in X[i][2].split()] if j == 3 and i in X else t['words']
        for w in ws: use[w] = use.get(w, 0) + 1
for i, (en, ch, ws) in X.items():
    t = D['situations'][i]['sentences'][3]; p = []
    if not V.assembles_to(ch, en): p.append('V5')
    if V.meaningful_chunks(ch) < V.min_chunks_for(en): p.append('V8')
    if V.dangling_chunks(ch): p.append('V9')
    p += ['word없음 '+w for w in ws.split() if not V.word_appears(en, W['w-'+w]['en'])]
    if V._norm(t['decoy']) in V._norm(en): p.append('decoy')
    print(f'{i}.3', p or 'OK', len(tok(en)), '낱말 | blank', t['blank']['answer'], V.count_word_occurrences(en, t['blank']['answer']))
print('고아', [w for w in W if not use.get(w)])
print('## 2·3')
for i in (8,9,10,14,15,16,17,18,19,20):
    s = D['situations'][i]; old = C[i]['tagline']; new = T.get(i, old)
    x3 = X[i][0] if i in X else s['sentences'][3]['en']
    print(i, 'tagline~X.3', run(old, s['sentences'][3]['en']), '→', run(new, x3))
    wrong = [('swap', o) for n in s['nuance'] if n['kind']=='swap' for o in n['options'] if o != n['answer']]
    wrong += [('slider', o) for n in s['nuance'] if n['kind']=='slider' for k, o in enumerate(n['scale']) if k != n['answerAt']]
    wrong += [('context', o['en']) for n in s['nuance'] if n['kind']=='context' for o in n['scenes'] if not o['ok']]
    wrong += [('blank%d'%j, re.sub(r'\b'+re.escape(t['blank']['answer'])+r'\b', o['en'], t['en'])) for j, t in enumerate(s['sentences']) for o in t['blank']['options'] if o['en'] != t['blank']['answer'] and j != 3]
    for k, o in wrong:
        for name, v in (('tagline', new), ('X.3', x3)):
            r = run(v, o)
            if len(r) >= 3: print('   겹침', name, k, r, '|', o)
