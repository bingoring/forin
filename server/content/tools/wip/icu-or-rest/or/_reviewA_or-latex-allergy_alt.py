import sys, yaml, json, copy, collections
ROOT='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch11-506e72/server/content/tools'
sys.path.insert(0, ROOT)
import verify_lesson_content as v
D=yaml.safe_load(open('or-latex-allergy.yaml'))
bank={w['id']:w for w in D['words']}
def chk(tag,en,chunks,words=None):
    ok5=v.assembles_to(chunks,en); need=v.min_chunks_for(en); got=v.meaningful_chunks(chunks); dang=v.dangling_chunks(chunks)
    miss=[w for w in (words or []) if w not in bank or not v.word_appears(en,bank[w]['en'])]
    flag='OK ' if ok5 and got>=need and not dang and not miss else 'BAD'
    print(f"{flag} {tag}: V5={ok5} V8={got}/{need} V9={dang} V2miss={miss} | {' / '.join(chunks)}")
# --- alternatives for sentences (en, chunks, words)
ALT={
 # KP decisions
 (10,1):("Let's use a latex-free vial or check with pharmacy.",["Let's use","a latex-free vial","or check","with pharmacy","."],['w-use','w-latex','w-free','w-vial','w-check']),
 (19,1):("Should we increase oxygen to one hundred percent?",["Should we increase","oxygen","to one hundred percent","?"],['w-increase','w-oxygen','w-percent']),
 (19,2):("Epinephrine is standing by — do you want it now?",["Epinephrine","is standing by","— do you want it","now","?"],['w-epinephrine','w-stand']),
 (16,1):("Should we hold any new medications while we investigate?",["Should we hold","any new medications","while","we investigate","?"],['w-hold','w-medication','w-investigate']),
 # non-KP
 (15,4):("Her pressure is still tanking — should I get more epinephrine?",["Her pressure","is still tanking","— should I get","more epinephrine","?"],['w-pressure','w-tank','w-still','w-get','w-epinephrine']),
 (18,3):("Her pressure's bottoming out — I'm calling for help now.",["Her pressure's bottoming out","— I'm calling","for help","now","."],['w-pressure','w-bottom','w-call','w-help']),
 (18,4):("The fluid bolus is running wide through the large-bore line.",["The fluid bolus","is running wide","through","the large-bore line","."],['w-fluid','w-bolus','w-wide','w-largebore','w-line']),
 (19,3):("You can barely ventilate her — I'm calling for help.",["You can barely","ventilate her","— I'm calling","for help","."],['w-barely','w-ventilate','w-call','w-help']),
 (19,5):("Here's the bronchodilator, and help is on the way.",["Here's","the bronchodilator,","and help","is on the way","."],['w-bronchodilator','w-help']),
 (19,4):("Bronchospasm from the latex — I'll pull every latex item.",["Bronchospasm","from the latex","— I'll pull","every latex item","."],['w-bronchospasm','w-latex','w-pull','w-item']),
 (10,5):("This vial is latex-free, so I'll add it to the bag.",["This vial","is latex-free,","so I'll add it","to the bag","."],['w-vial','w-latex','w-free','w-bag']),
 (12,3):("Latex gloves were used in this room for the last case.",["Latex gloves","were used","in this room","for the last case","."],['w-latex','w-glove','w-use','w-last','w-case']),
 (5,4):("Latex dust settles overnight, so there's less in the air in the morning.",["Latex dust settles overnight,","so there's less","in the air","in the morning","."],['w-latex','w-dust','w-settle','w-overnight','w-air']),
 (14,4):("If she was exposed, the first signs can show up fast.",["If she was exposed,","the first signs","can show up","fast","."],['w-expose','w-first','w-sign','w-fast']),
 (13,3):("Yes, that's true — spina bifida puts her at high risk.",["Yes, that's true —","spina bifida","puts her","at high risk","."],['w-true','w-spinabifida','w-high','w-risk']),
 (8,4):("Were they wearing latex gloves when they examined you?",["Were they wearing","latex gloves","when","they examined you","?"],['w-latex','w-glove','w-examine']),
}
# chunk-only fixes (same en)
CH={
 (0,3):["Hives","after touching latex","are","a real allergy sign","."],
 (5,5):["Thank you","for trusting us","with","this extra step","."],
 (6,3):["Do","kiwi or chestnuts","ever bother","your mouth too","?"],
 (6,4):["Reacting","to these foods","raises","your latex allergy risk","."],
 (9,5):["Thank you all","for speaking up","about","the latex case","."],
 (10,4):["We need","a latex-free vial","for this medication","."],
 (12,4):["Let's air","the room out","before","the patient comes in","."],
 (14,3):["Keep an eye","on her skin","and airway","."],
 (18,5):["I'll cycle","her blood pressure","every single minute","."],
 (20,5):["I'll","watch her","for the rest","of this case","."],
}
KPCH={
 (0,4):["I'll flag","your chart","as a latex allergy","."],
 (1,0):["Let's stock","only latex-free supplies","in here","."],
 (1,3):["Everyone entering","needs to know","it's","a latex case","."],
 (2,0):["These are","nitrile,","latex-free gloves","."],
 (3,1):["This tourniquet","is latex","— let's swap it out","."],
 (4,0):["The latex allergy sign","goes","on the door","."],
 (6,2):["This helps us","gauge","your latex allergy risk","."],
 (12,2):["No powdered latex gloves","anywhere near","this case","."],
 (13,0):["Yes,","spina bifida","raises","her latex allergy risk","."],
 (15,0):["Epinephrine","is drawn up","and ready","."],
 (16,0):["Let's check","what latex","she may have contacted","."],
 (16,2):["I'll pull","all latex items","off the field","."],
 (17,1):["Everyone","re-glove","with latex-free gloves","."],
 (17,2):["Wipe down","anything","that touched latex","."],
 (18,1):["Fluids","are wide open","through the large-bore line","."],
 (20,2):["Keep watching her","for","any recurrence","."],
 (5,1):["The room","is","cleanest","at the start of the day","."],
 (5,2):["This","is","an extra step","to keep you safe","."],
}
print('== sentence alternatives'); 
for k,(en,ch,w) in ALT.items(): chk(f"{k[0]}.{k[1]}",en,ch,w)
print('== non-KP chunk fixes')
for k,ch in CH.items(): chk(f"{k[0]}.{k[1]}",D['situations'][k[0]]['sentences'][k[1]]['en'],ch)
print('== KP chunk reports')
for k,ch in KPCH.items(): chk(f"{k[0]}.{k[1]}",D['situations'][k[0]]['sentences'][k[1]]['en'],ch)
# --- mock apply
M=copy.deepcopy(D)
for (i,j),(en,ch,w) in ALT.items():
    s=M['situations'][i]['sentences'][j]; s['en']=en; s['chunks']=ch; s['words']=w
for (i,j),ch in CH.items(): M['situations'][i]['sentences'][j]['chunks']=ch
# tag removals
def rm(i,j,wid):
    s=M['situations'][i]['sentences'][j]
    if wid in s['words']: s['words'].remove(wid)
rm(16,3,'w-first')
# swap 19 words after K3
for n in M['situations'][19]['nuance']:
    if n['kind']=='swap': n['words']=['w-epinephrine','w-stand']
used=collections.Counter()
for i,s in enumerate(M['situations']):
    ids=set(w for t in s['sentences'] for w in t['words'])
    for w in ids: used[w]+=1
    v15=[(n['kind'],w) for n in s['nuance'] for w in n['words'] if w not in ids]
    v2=[(j,w) for j,t in enumerate(s['sentences']) for w in t['words'] if not v.word_appears(t['en'],bank[w]['en'])]
    if len(ids)<8 or v15 or v2: print('MOCK situation',i,'distinct',len(ids),'V15',v15,'V2',v2)
print('min distinct per situation:',min(len(set(w for t in s['sentences'] for w in t['words'])) for s in M['situations']))
orph=[w for w in bank if used[w]==0]
print('orphans after mock:',orph)
# example sentences that no longer exist
allen={t['en'] for s in M['situations'] for t in s['sentences']}
print('examples pointing to changed sentences:',[(w['id'],w['example']) for w in D['words'] if w['example'] not in allen])
