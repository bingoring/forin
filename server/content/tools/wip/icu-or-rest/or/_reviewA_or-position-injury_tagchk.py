import yaml, re
D=yaml.safe_load(open('or-position-injury.yaml'))
NEW={
 0:"I'm putting the arms out on the boards now — anything I should watch for?",
 1:"We're lifting the legs into lithotomy now — what should I keep an eye on?",
 2:"They're ready to drape — can I tell them to go ahead?",
 3:"He's asleep now — do I need to do anything about his eyes?",
 4:"His head's on the headrest now — does everything look okay to you?",
 5:"I'm putting the strap on now — is it okay like this?",
 6:"I've set the arm on the board — how does that look to you?",
 7:"We're still a while from closing — anything we should do in the meantime?",
 8:"He's prone now and they've started — anything I should keep watching?",
 9:"He'll be flat on his back for a long one — where should I start?",
 10:"I've set up the arm board — okay to start draping?",
 11:"I put our usual padding on him — is that enough?",
 12:"She's positioned now — anything different I should know about her?",
 13:"The strap's on across the legs — are we all set?",
 14:"This case is going really long — is there anything we can do for him?",
 16:"Something's wrong with my eyes since I woke up — what's happening?",
 17:"Can you come look at his leg? Something doesn't seem right to me.",
 18:"Can you look at his urine bag? I'm not sure about the color.",
 19:"He just came out of that long case — where do we start?",
 20:"I found an injury on him after the case — what do we do now?",
}
def toks(s): return re.findall(r"[a-z0-9']+", s.lower().replace('’',"'"))
def grams(s,n=3):
    t=toks(s); return {' '.join(t[i:i+n]) for i in range(len(t)-n+1)}
for i,tag in NEW.items():
    s=D['situations'][i]
    print(f'=== {i} NEW: {tag}')
    g=grams(tag)
    for j,t in enumerate(s['sentences']):
        ov=g & grams(t['en'])
        if ov: print(f'   overlap {i}.{j}:', ov, '|', t['en'])
    for k,l in enumerate(s['order']['lines'] if isinstance(s['order'],dict) and 'lines' in s['order'] else []):
        en=l['en'] if isinstance(l,dict) else l
        ov=g & grams(en)
        if ov: print(f'   overlap order{k}:', ov, '|', en)
    for n in s['nuance']:
        if n['kind']=='swap':
            for o in n['options']:
                if o!=n['answer']:
                    ov=g&grams(o)
                    print('   swap wrong:', o, ('OVERLAP '+str(ov)) if ov else '')
        if n['kind']=='slider':
            for k,o in enumerate(n['scale']):
                if k!=n['answerAt']: print('   slider other:', o)
    for j,t in enumerate(s['sentences']):
        b=t.get('blank') or {}
        wrong=[o['en'] for o in b.get('options',[]) if o['en']!=b.get('answer')]
        print(f'   {i}.{j} dKo:', t['distractorsKo'], '| blank wrong:', wrong)
