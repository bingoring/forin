"""A 검토(or-induction-airway) chunks 대안 검증 — 읽기 전용. V5(조립)·V8(최소 조각)·V9(매달린 조각)·decoy가 조각과 같은지."""
import sys, pathlib, yaml
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
import verify_lesson_content as V
D = yaml.safe_load(open(HERE / 'or-induction-airway.yaml'))
S = {f'{i}.{j}': t for i, s in enumerate(D['situations']) for j, t in enumerate(s['sentences'])}
P = {
 # keyPhrase
 '0.2': ["You're doing great", "— this is all", "routine", "."],
 '1.2': ["You're breathing", "perfectly", "— keep it steady", "."],
 '2.2': ["Stylet", "and backup", "are within reach", "."],
 '3.0': ["Suction", "is on", "and tested", "."],
 '3.1': ["The Yankauer", "is right here", "within reach", "."],
 '4.0': ["Propofol", "is drawn up", "and labeled", "."],
 '6.1': ["I'll hold steady", "until you tell me", "to release", "."],
 '7.0': ["Suction", "is on", "and right at my hand", "."],
 '7.2': ["Tube", "and backup", "are prepped", "for a fast intubation", "."],
 '8.2': ["Let's add", "an oral airway", "if it's still tight", "."],
 '9.0': ["I'll reposition", "his head", "into a better sniffing position", "."],
 '9.1': ["Here's", "the video laryngoscope", "for the next attempt", "."],
 '9.2': ["Let's bag him", "back up", "before you try again", "."],
 '10.1': ["Phenylephrine", "is drawn up", "and ready", "."],
 '11.1': ["His ear", "is now", "level", "with the sternal notch", "."],
 '12.0': ["Securing", "the tube", "at twenty-two centimeters", "."],
 '12.1': ["Cuff pressure", "is", "within the safe range", "."],
 '13.0': ["I'll hold", "the mask", "gently", "and keep him calm", "."],
 '13.2': ["Watching", "his breathing", "as he goes under", "."],
 '14.1': ["Cuff", "is tested", "and lubricated", "."],
 '15.0': ["I'm calling for", "the difficult airway cart", "and backup", "."],
 '15.2': ["Surgeon", "is alerted", "for a possible surgical airway", "."],
 '18.0': ["Applying", "positive pressure", "with a tight seal", "."],
 '18.1': ["Succinylcholine", "is drawn up", "and ready", "."],
 '18.2': ["Increasing", "oxygen", "to one hundred percent", "."],
 '19.0': ["Bagging", "with one hundred percent oxygen", "now", "."],
 '19.2': ["Calling", "for help", "if he doesn't come up", "quickly", "."],
 '20.1': ["The surgeon", "is at the head of the bed", "now", "."],
 '20.2': ["I'm calling", "for all", "available help", "."],
 # 비KP
 '1.4': ["When you wake up,", "it will", "all be over", "."],
 '2.5': ["Everything's", "laid out", "in case", "you need it fast", "."],
 '3.5': ["Everything's", "set", "for a smooth induction", "."],
 '4.5': ["I won't say", "anything", "about him", "once he's under", "."],
 '7.5': ["We already know", "who's doing what", "before we start", "."],
 '9.5': ["Take a breath", "— we've got time", "to reset", "."],
 '10.4': ["I may need", "a vasopressor", "if this doesn't come up", "."],
 '14.3': ["If the tube", "can't pass,", "the LMA is", "our backup plan", "."],
 '15.4': ["Second attempt", "failed,", "so we move", "to plan B", "."],
 '19.3': ["His oxygen", "is dropping", "and I don't know", "why yet", "."],
 '18.5': ["Sats should", "come back up", "once this hits", "."],
}
for k, c in P.items():
    t = S[k]; en = t['en']; d = V._norm(t.get('decoy') or '')
    prob = []
    if not V.assembles_to(c, en): prob.append('V5 ' + V.chunks_join(c))
    if V.meaningful_chunks(c) < V.min_chunks_for(en): prob.append(f'V8 {V.meaningful_chunks(c)}<{V.min_chunks_for(en)}')
    if V.dangling_chunks(c): prob.append(f'V9 {V.dangling_chunks(c)}')
    if any(V._norm(x) == d for x in c): prob.append('decoy=chunk')
    print(k, 'OK' if not prob else prob, '|', ' / '.join(c), '| decoy:', t.get('decoy'))
