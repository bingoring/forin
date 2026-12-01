import sys, re, yaml, json
from collections import Counter, defaultdict
ROOT = '/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools'
sys.path.insert(0, ROOT)
import verify_lesson_content as v

T = 'core-handoff-or'
d = yaml.safe_load(open(f'{T}.yaml'))
inp = json.load(open(f'{T}.json'.replace(T, 'in-' + T)))
kp = {s['title']: s['keyPhrases'] for s in inp['situations']}
W = {w['id']: w for w in d['words']}
mode = sys.argv[1]

def L(s):
    return len(s.replace(' ', ''))

if mode == 'misc':
    # duplicate ko
    byko = defaultdict(list)
    for w in d['words']:
        byko[re.sub(r'\(.*?\)', '', w['ko']).strip()].append(w['id'])
    print('dup ko:', {k: v_ for k, v_ in byko.items() if len(v_) > 1})
    # cue repeating ko core
    for w in d['words']:
        core = re.sub(r'\(.*?\)', '', w['ko']).strip()
        toks = [t for t in re.split(r'[\s·,]+', core) if len(t) >= 2]
        stem = [t[:-1] if t.endswith('다') else t for t in toks]
        hit = [t for t in stem if t and t in w['cue']]
        if hit:
            print('cue~ko', w['id'], w['ko'], '|', w['cue'], '| hit', hit)
    # example tagged?
    sents = [(si, i, x) for si, s in enumerate(d['situations']) for i, x in enumerate(s['sentences'])]
    for w in d['words']:
        m = [(si, i, x) for si, i, x in sents if x['en'] == w['example']]
        if not m:
            print('example not a sentence', w['id'], w['example'])
            continue
        si, i, x = m[0]
        if w['id'] not in x['words']:
            print('example sentence does not tag', w['id'], f'{si}.{i}', w['example'])
        if x['ko'] != w['exKo']:
            print('exKo != sentence ko', w['id'], f'{si}.{i}', w['exKo'], '|', x['ko'])
    # words used count
    use = Counter(t for _, _, x in sents for t in x['words'])
    print('single-use words:', len([k for k in W if use[k] == 1]), 'unused:', [k for k in W if use[k] == 0])
    # nuance positions
    sl = Counter(); sw = Counter(); cx = Counter()
    for s in d['situations']:
        for n in s['nuance']:
            if n['kind'] == 'slider': sl[n['answerAt']] += 1
            if n['kind'] == 'swap': sw[n['options'].index(n['answer'])] += 1
            if n['kind'] == 'context': cx[[sc['ok'] for sc in n['scenes']].index(False)] += 1
    print('slider answerAt', sorted(sl.items()), 'swap answer idx', sorted(sw.items()), 'context bad idx', sorted(cx.items()))
    # swap ko vs before[1]/answer
    for si, s in enumerate(d['situations']):
        for n in s['nuance']:
            if n['kind'] == 'swap':
                print(f'swap {si}: before1={n["before"][1]!r} | answer={n["answer"]!r} | ko={n["ko"]!r}')
    # context word presence
    for si, s in enumerate(d['situations']):
        for n in s['nuance']:
            if n['kind'] == 'context':
                pres = [n['word'].lower() in sc['en'].lower() for sc in n['scenes']]
                bad = [sc['who'] for sc in n['scenes'] if not sc['ok']][0]
                print(f'context {si}: word={n["word"]} ko={n["ko"]} present={pres} bad={bad}')
    # slider lengths of answer
    for si, s in enumerate(d['situations']):
        for n in s['nuance']:
            if n['kind'] == 'slider':
                ls = [len(x) for x in n['scale']]
                a = n['answerAt']
                tag = 'longest' if ls[a] == max(ls) and ls.count(max(ls)) == 1 else ('shortest' if ls[a] == min(ls) else 'mid')
                print(f'slider {si}: ans={a} lens={ls} {tag}')

elif mode == 'chunks':
    P = [
        # label, en, chunks
        ('1.4', "Let me know which section needs the most detail.", ["Let me know", "which section", "needs", "the most detail", "."]),
        ('3.4', "The site marking has to match what's on the schedule.", ["The site marking", "has to match", "what's", "on the schedule", "."]),
        ('4.3', "Let me flag that her hemoglobin is a little low.", ["Let me flag", "that her hemoglobin", "is", "a little low", "."]),
        ('4.4', "Coags came back a bit prolonged, so I noted it.", ["Coags came back", "a bit prolonged", ", so", "I noted it", "."]),
        ('5.4', "I'll write down who gave the report and who took it.", ["I'll write down", "who gave", "the report", "and who took it", "."]),
        ('7.4', "Confirm the pain med dose and the last time given.", ["Confirm", "the pain med dose", "and", "the last time given", "."]),
        ('9.4', "I'll pass the key findings straight to the PACU nurse.", ["I'll pass", "the key findings", "straight", "to the PACU nurse", "."]),
        ('10.4', "I'll chart the implant size for the permanent record.", ["I'll", "chart", "the implant size", "for the permanent record", "."]),
        ('11.3', "We counted the sponges and needles twice.", ["We counted", "the sponges and needles", "twice", "."]),
        ('12.3', "Let the interpreter know we need her allergy history too.", ["Let the interpreter know", "we need", "her allergy history", "too", "."]),
        ('14.3', "The most unstable patient's report goes first, always.", ["The most unstable patient's report", "goes", "first", ", always", "."]),
        ('18.4', "Tell the next nurse exactly what to watch for.", ["Tell the next nurse", "exactly", "what", "to watch for", "."]),
        ('19.4', "I'll report this so we can fix the process.", ["I'll report this", "so", "we can fix", "the process", "."]),
        ('20.3', "Say each number back to me before I confirm it.", ["Say each number", "back to me", "before", "I confirm it", "."]),
        # S rewrites
        ('S 0.4', "I've confirmed her name and date of birth against the chart.", ["I've confirmed", "her name", "and date of birth", "against the chart", "."]),
        ('S 6.3', "Let's get on the same page before we go back.", ["Let's get", "on the same page", "before", "we go back", "."]),
        ('S 6.4', "I'll note the plan so our records match.", ["I'll note", "the plan", "so", "our records match", "."]),
        ('S 13.4', "Let's call the floor and fill the gap before we proceed.", ["Let's call", "the floor", "and fill the gap", "before we proceed", "."]),
        ('S 15.4', "Confirm the critical drips now, and we'll cover the rest at the bedside.", ["Confirm", "the critical drips now", ", and we'll cover", "the rest", "at the bedside", "."]),
        ('S 16.3', "Keep titrating the pressor to her ordered goal.", ["Keep titrating", "the pressor", "to her ordered goal", "."]),
        # KP alternatives (chunks only)
        ('K 0.1', "Confirm her NPO status and last vitals.", ["Confirm", "her NPO status", "and last vitals", "."]),
        ('K 4.1', "Hemoglobin and coags are within range.", ["Hemoglobin and coags", "are", "within range", "."]),
        ('K 4.2', "Type and screen is on file.", ["Type and screen", "is", "on file", "."]),
        ('K 7.0', "Situation, she's post-op lap chole, extubated and stable.", ["Situation", ", she's", "post-op lap chole", ", extubated and stable", "."]),
        ('K 7.2', "Read back the drips and her last pain med.", ["Read back", "the drips", "and", "her last pain med", "."]),
        ('K 9.0', "What were the key intraoperative findings?", ["What", "were", "the key intraoperative findings", "?"]),
        ('K 9.1', "Any complications I should pass along?", ["Any complications", "I should", "pass along", "?"]),
        ('K 9.2', "I'll include that in the PACU handoff.", ["I'll include", "that", "in the PACU handoff", "."]),
        ('K 10.1', "The device card goes in her permanent record.", ["The device card", "goes", "in her permanent record", "."]),
        ('K 10.2', "Note the manufacturer for future imaging.", ["Note", "the manufacturer", "for future imaging", "."]),
        ('K 14.0', "The unstable patient's handoff goes first.", ["The unstable patient's handoff", "goes", "first", "."]),
        ('K 14.2', "Who can take the routine transfer?", ["Who", "can take", "the routine transfer", "?"]),
        ('K 17.1', "We can't proceed on mismatched information.", ["We", "can't proceed", "on mismatched information", "."]),
        ('K 19.2', "We need a handoff process fix so this can't repeat.", ["We need", "a handoff process fix", "so", "this can't repeat", "."]),
        ('K 20.2', "Nothing moves until each item is confirmed.", ["Nothing moves", "until", "each item is confirmed", "."]),
        # KP en alternatives
        ('KA 20.1', "Epi drip at ten micrograms a minute, read that back to me.", ["Epi drip", "at ten micrograms a minute", ", read that back", "to me", "."]),
        ('KA 16.2', "I'll stay until you're comfortable taking her.", ["I'll stay", "until you're comfortable", "taking her", "."]),
        ('KA 8.1', "Pain's controlled, last dose was at two-fifteen.", ["Pain's controlled", ", last dose", "was at two-fifteen", "."]),
        ('KA 16.0', "Her pressure's labile, keep titrating the pressor per the order.", ["Her pressure's labile", ", keep titrating", "the pressor", "per the order", "."]),
    ]
    for lab, en, ch in P:
        print(lab, 'join', v.assembles_to(ch, en), 'got', v.meaningful_chunks(ch), 'want', v.min_chunks_for(en), 'dangling', v.dangling_chunks(ch))
    # word_appears checks
    for s, w in [("Keep titrating the pressor to her ordered goal.", 'order'), ("We had significant bleeding that we controlled.", 'bleeding'),
                 ("The bleeding was significant, but we got it controlled.", 'bleeding'), ("Type and screen is on file.", 'on file'),
                 ("Make sure the allergy band matches the list.", 'make sure'), ("Let me read that back to make sure I have it.", 'make sure'),
                 ("Make sure the specimen label matches the requisition.", 'make sure'), ("She's stable and breathing well on room air.", 'room air'),
                 ("Coags came back a bit prolonged, so I flagged it for anesthesia.", 'flag'), ("I'll note the plan so our records match.", 'record'),
                 ("Confirm the critical drips now, and we'll cover the rest at the bedside.", 'rest')]:
        print('appears', w, '<-', s, v.word_appears(s, w))

elif mode == 'len':
    # proposed distractor replacements: id -> (field, [values])
    P = json.load(open('_reviewA_core-handoff-or_proposals.json'))
    for wid, (field, vals) in P.items():
        w = W[wid]
        ans = w['ko'] if field == 'distractorsKo' else w['en']
        if '__ans' in P[wid][1][0] if False else False: pass
        for x in vals:
            a, b = L(ans), L(x)
            ok = (max(a, b) <= 1.25 * min(a, b)) or abs(a - b) <= 3
            print(wid, field, ans, '->', x, a, b, 'OK' if ok else 'LEN-FAIL')
