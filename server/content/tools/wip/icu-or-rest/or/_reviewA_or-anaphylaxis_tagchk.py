"""A 검토 1단계(or-anaphylaxis) — 현재·제안 tagline과 같은 상황 문장(대안 포함)·전체 105문장의 겹침. 읽기 전용."""
import json, re, yaml, pathlib
H = pathlib.Path(__file__).resolve().parent
D = yaml.safe_load(open(H/'base-or-anaphylaxis.yaml')); J = json.load(open(H/'in-or-anaphylaxis.json'))
NEW = {
0:"I'm about to take her back — anything we should go over first?",
1:"I've never seen anaphylaxis in the OR — what usually sets it off?",
2:"I want epi ready to go before we induce — anything you need to know?",
3:"There are so many numbers on that monitor — what do I need to catch?",
4:"Anesthesia asked me to check her skin — what am I looking for?",
5:"Anesthesia sent me in to help set up — what do you want ready for her?",
6:"I'm tied up at her airway — what are her numbers doing?",
7:"Just checking on your room — is everything okay in here?",
8:"She turned red right after that bag went up, and anesthesia knows — what do I do?",
9:"She was fine a minute ago — what went in right before this?",
10:"Anesthesia thinks it was the muscle relaxant — can that really do this?",
11:"None of my drugs explain this — what else could it be?",
12:"My hands are full — can you read me the grading off the card?",
13:"Anesthesia wants fluids in fast — how can I help?",
14:"She looks great now — can I start her discharge paperwork?",
15:"I'm here for your break — what's going on in here?",
16:"I've got the epi, and I need someone to keep track for me.",
17:"The code cart's here — where do you want me?",
18:"I can grab whatever you need — what's going on with her?",
19:"I'm still pushing epi — help me get the next step ready.",
20:"Her pressure's been holding — should I call PACU for a spot?",
}
ALT = {'1.1':"Latex is a less common cause now, but still a risk.",'5.0':"Set up for 100 percent oxygen in case we need it.",'6.1':"I'll tell the surgeon — want me to open the fluids?",'7.2':"I'm worried about bronchospasm, let's escalate.",'8.1':"Clamp the antibiotic and swap the IV tubing.",'9.1':"I'm stopping the infusion and noting the dose and time.",'9.2':"Should we start the anaphylaxis pathway?",'12.1':"She has severe hypotension, so this is at least grade three.",'13.2':"Squeeze the bags and get pressure bags ready.",'15.0':"Anesthesia says it's anaphylactic shock — get the epi drawn.",'15.1':"Stop all triggers while anesthesia goes to 100 percent oxygen.",'16.0':"Tell me when you push epi, and I'll note the dose and time.",'16.1':"Do you want to repeat it every few minutes if she doesn't respond?",'16.2':"I'll read the dose back so we're closed-loop.",'17.2':"Let's assign roles — anesthesia owns the airway.",'18.2':"Be ready for a surgical airway in case we can't intubate.",'19.0':"If she's refractory, do you want an epi or norepi drip?",'19.1':"Should we consider glucagon if she's on beta blockers?",'19.2':"I'll keep the fluids running alongside the pressor.",'20.1':"Keep the drips running while anesthesia keeps the airway secured."}
STOP = set("a an the i i'm i've i'll you we her she she's is it it's to of in on and or for me my that this what do can so if with be was at let's want need ready".split())
tok = lambda s: re.findall(r"[a-z0-9']+", s.lower().replace('’',"'"))
def g3(s): t=tok(s); return {' '.join(t[i:i+3]) for i in range(len(t)-2)}
content = lambda s: {w for w in tok(s) if w not in STOP}
for i, sit in enumerate(D['situations']):
    cur = J['situations'][i]['tagline']; new = NEW[i]
    print(f"## {i} {sit['title']}\n  지금: {cur}\n  제안: {new}")
    for j, t in enumerate(sit['sentences']):
        for lab, tg in (('지금', cur), ('제안', new)):
            c = content(tg) & content(t['en'])
            if len(c) >= (2 if lab == '지금' else 1) or g3(tg) & g3(t['en']):
                print(f"   [{lab}] {i}.{j} 겹친 낱말 {sorted(c)} 3단어 {sorted(g3(tg)&g3(t['en']))} | {t['en']}")
    # 이어 읽기: 둘 다 / seed만 / 문장만
    old = [sit['sentences'][j]['en'] for j in range(3)]
    kp = [ALT.get(f'{i}.{j}', old[j]) for j in range(3)]
    print('   둘 다:', new, '→', ' → '.join(kp))
    if kp != old:
        print('   seed만:', new, '→', ' → '.join(old)); print('   문장만:', cur, '→', ' → '.join(kp))
print('\n== 다른 상황 문장과 3단어 겹침(제안)')
for i, tg in NEW.items():
    for a, sit in enumerate(D['situations']):
        for j, t in enumerate(sit['sentences']):
            x = g3(tg) & g3(t['en'])
            if x and a != i: print(i, '↔', f'{a}.{j}', x)
print('같은 tagline 돌려쓰기:', len(NEW) - len(set(NEW.values())))
