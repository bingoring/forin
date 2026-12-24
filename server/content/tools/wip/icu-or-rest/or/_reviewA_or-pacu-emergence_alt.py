"""A 검토 1단계(or-pacu-emergence) — 대안 en·chunks·words와 제안 tagline 확인. 읽기 전용."""
import sys, json, pathlib, difflib, re, yaml
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
import verify_lesson_content as V
B = yaml.safe_load(open(HERE / 'base-or-pacu-emergence.yaml'))
I = json.load(open(HERE / 'in-or-pacu-emergence.json'))
W = {w['id']: w['en'] for w in B['words']}
S = [[s for s in x['sentences']] for x in B['situations']]
fail = 0
def one(tag, en, ch, words=None):
    global fail
    v5 = V.assembles_to(ch, en); n = V.meaningful_chunks(ch); m = V.min_chunks_for(en); d = V.dangling_chunks(ch)
    miss = [w for w in (words or []) if w not in W or not V.word_appears(en, W[w])]
    ok = v5 and n >= m and not d and not miss
    fail += (not ok)
    print('OK  ' if ok else 'FAIL', tag, f'V5={v5} V8={n}>={m} V9={d} words없음={miss}', en if not ok else '')
print('## base chunks 63 KP')
bad = 0; kp = 0
for i, x in enumerate(I['situations']):
    for j, s in enumerate(S[i]):
        if s['en'] in x['keyPhrases']:
            kp += 1
            if not (V.assembles_to(s['chunks'], s['en']) and V.meaningful_chunks(s['chunks']) >= V.min_chunks_for(s['en']) and not V.dangling_chunks(s['chunks'])):
                bad += 1; print('base 위반', i, j, s['chunks'])
            assert x['keyPhrases'].index(s['en']) == j
print('KP', kp, 'base 위반', bad)
NEW = {  # K 대안: (en, chunks, words)
 '2.2': ("Let me make sure your breathing is fine.", ["Let me make sure", "your breathing", "is fine", "."], ['w-breathe', 'w-fine']),
 '6.2': ("I'll have naloxone ready in case it worsens.", ["I'll have naloxone", "ready", "in case it worsens", "."], ['w-naloxone', 'w-ready', 'w-worsen']),
 '8.2': ("I can ask the doctor about medication to help it settle.", ["I can ask", "the doctor", "about medication", "to help it settle", "."], ['w-medication', 'w-help', 'w-settle']),
 '9.2': ("Get an oral airway ready in case he needs it.", ["Get", "an oral airway", "ready", "in case he needs it", "."], ['w-oral', 'w-airway', 'w-ready', 'w-need']),
 '11.2': ("I'll notify anesthesia now in case it doesn't improve.", ["I'll notify anesthesia", "now", "in case", "it doesn't improve", "."], ['w-notify', 'w-anesthesia', 'w-improve']),
 '18.1': ("Call the code team and give naloxone per protocol.", ["Call", "the code team", "and give naloxone", "per protocol", "."], ['w-give', 'w-naloxone', 'w-call', 'w-code', 'w-team']),
 '20.1': ("Call the code, get help, and start fluids now.", ["Call the code", ", get help", ", and start fluids", "now", "."], ['w-fluid', 'w-call', 'w-code', 'w-help']),
}
OPT = {  # 유지를 권하지만 고를 수 있게 적는 대안
 '0.0': ("You're in the recovery room and your surgery is all done.", ["You're in", "the recovery room", "and your surgery", "is all done", "."], ['w-recovery-room', 'w-surgery', 'w-done']),
 '5.0': ("Your surgery is all done, and you're waking up now.", ["Your surgery", "is all done", ", and you're waking up", "now", "."], ['w-surgery', 'w-done', 'w-wake']),
 '6.2+': ("I'll call anesthesia and have naloxone ready in case it worsens.", ["I'll call anesthesia", "and have naloxone", "ready", "in case it worsens", "."], ['w-call', 'w-anesthesia', 'w-naloxone', 'w-ready', 'w-worsen']),
 '12.2': ("Let's document all five items, starting with her activity.", ["Let's document", "all five items", ", starting with", "her activity", "."], ['w-document', 'w-activity']),
 '16.0': ("I think she's in laryngospasm — apply positive pressure now.", ["I think", "she's in laryngospasm", "— apply positive pressure", "now", "."], ['w-laryngospasm', 'w-apply', 'w-positive', 'w-pressure']),
 '17.2': ("I'm getting the intubation kit ready and calling for help.", ["I'm getting", "the intubation kit", "ready", "and calling for help", "."], ['w-intubation', 'w-kit', 'w-ready', 'w-call', 'w-help']),
 '18.0': ("He's stopped breathing after the opioids — bag him now.", ["He's stopped breathing", "after the opioids", "— bag him", "now", "."], ['w-breathe', 'w-opioid', 'w-bag']),
 '19.1': ("Let's check oxygen, glucose, and residual drugs.", ["Let's check", "oxygen", ", glucose", ", and residual drugs", "."], ['w-check', 'w-glucose', 'w-oxygen', 'w-residual', 'w-drug']),
}
OPT.update({
 '3.0': ("Let's check her vitals every five minutes for now.", ["Let's check", "her vitals", "every five minutes", "for now", "."], ['w-check', 'w-vital', 'w-minute']),
 '5.2': ("Many people feel foggy as the anesthesia wears off.", ["Many people", "feel foggy", "as the anesthesia", "wears off", "."], ['w-feel', 'w-foggy', 'w-anesthesia', 'w-wear-off']),
 '14.1': ("Let's ask anesthesia about residual anesthetic or other causes.", ["Let's ask", "anesthesia", "about residual anesthetic", "or other causes", "."], ['w-anesthesia', 'w-residual', 'w-anesthetic', 'w-cause']),
 '15.2': ("While we bag her, let's check for a reversible cause.", ["While we bag her", ", let's", "check for", "a reversible cause", "."], ['w-bag', 'w-check', 'w-reversible', 'w-cause']),
 '17.1': ("Let's prepare in case she needs reintubation.", ["Let's prepare", "in case", "she needs reintubation", "."], ['w-prepare', 'w-need', 'w-reintubation']),
 '17.1Q': ("Should we prepare for reintubation?", ["Should we", "prepare", "for reintubation", "?"], ['w-prepare', 'w-reintubation']),
 '20.0': ("His pressure has crashed — I'm worried he's collapsing.", ["His pressure", "has crashed", "— I'm worried", "he's collapsing", "."], ['w-pressure', 'w-crash', 'w-collapse']),
})
CH = {  # en 그대로, 다시 자르기
 '1.2': ["Let's reposition", "his head", "to keep it open", "."],
 '2.1': ["Take", "slow, deep breaths", "for me", "."],
 '4.2': ["Let me know", "if it gets worse", "and", "I'll help", "."],
 '5.0': ["Your surgery", "is all done", "and", "it went well", "."],
 '5.1': ["You're in", "the recovery room", "— it's Thursday afternoon", "."],
 '7.1': ["This", "may be", "residual neuromuscular blockade", "."],
 '8.1': ["The shivering", "is common", "as you wake up", "."],
 '8.2': ["I can", "give you", "medication", "to help it settle", "."],
 '9.0': ["I hear snoring", "— his airway", "is partially obstructed", "."],
 '11.2': ["I'll notify anesthesia", "if", "it doesn't improve", "."],
 '14.2': ["I'll keep", "stimulating her", "and watching closely", "."],
 '15.2': ["Let's", "check for", "a reversible cause", "."],
 '16.0': ["She's in laryngospasm", "— apply", "positive pressure", "now", "."],
 '16.2': ["Perform", "a jaw thrust", "and get", "the airway open", "."],
}
print('## 바꾸기 대안');  [one(k, *v) for k, v in NEW.items()]
print('## 선택 대안');   [one(k, *v) for k, v in OPT.items()]
print('## chunks만')
for k, c in CH.items():
    i, j = map(int, k.split('.')); s = S[i][j]; one(k, s['en'], c, s['words'])
print('## 바꾸기로 빠지는 단어 태그 → 다른 문장에 남는가')
for k, (en, ch, ws) in NEW.items():
    i, j = map(int, k.split('.'))
    for w in set(S[i][j]['words']) - set(ws):
        print(k, w, [f'{a}.{b}' for a, x in enumerate(S) for b, s in enumerate(x) if w in s['words'] and (a, b) != (i, j)])
TAG = {
 1: "He just got here from the OR — I'm hooking up his monitor.",
 3: "She's settled in — how often do you want vitals on her?",
 6: "That last dose of pain medicine really helped — how's he looking now?",
 7: "I'm about to chart on her — did you get to check her strength?",
 9: "He's finally sleeping soundly — should I just let him rest?",
 10: "I've got a minute — do you need a hand with her?",
 11: "You keep looking at his monitor — is something going on?",
 12: "She says she feels great — can I send her up to the floor now?",
 14: "I'm back from my break — is she awake yet?",
 15: "I heard her alarm — what do you need?",
 16: "I've got the bag and mask on her, but something's wrong — what is it?",
 17: "I saw you wave me over — what's happening with her?",
 18: "I gave him his pain medicine a few minutes ago, and now he won't wake up!",
 19: "I just came on shift — how's he doing?",
 20: "His monitor won't stop alarming — should I silence it?",
}
def toks(t): return re.findall(r"[a-z0-9']+", t.lower())
def tri(t): t = toks(t); return {tuple(t[n:n+3]) for n in range(len(t)-2)}
sim = lambda a, b: round(difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio(), 2)
allk = {f'{a}.{b}': s['en'] for a, x in enumerate(S) for b, s in enumerate(x)}
allk.update({k + '(새)': v[0] for k, v in NEW.items()})
print('## tagline 대조 — 옛 tagline(같은 상황 최고 닮음) → 새 tagline(같은 상황 / 전체, 3단어 겹침)')
for n, x in enumerate(I['situations']):
    own = {k: v for k, v in allk.items() if k.split('.')[0] == str(n)}
    old = max((sim(x['tagline'], v), k) for k, v in own.items())
    if n not in TAG: print(n, 'tagline 그대로', old); continue
    t = TAG[n]
    print(n, 'old', old, '| new', max((sim(t, v), k) for k, v in own.items()), max((sim(t, v), k) for k, v in allk.items()),
          '| 3단어', [(k, [' '.join(g) for g in tri(t) & tri(v)]) for k, v in allk.items() if tri(t) & tri(v)],
          '| 숫자', re.findall(r'\d+', t))
print('FAIL', fail)
