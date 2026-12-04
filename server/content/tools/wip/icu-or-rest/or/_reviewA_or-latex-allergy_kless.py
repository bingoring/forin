# K1~K4 rejected branch (KP en kept) + proposed tagline overlap check
import re, copy, collections, io, contextlib, runpy
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    g=runpy.run_path('_reviewA_or-latex-allergy_alt.py')
D=g['D']; ALT=g['ALT']; CH=g['CH']; bank=g['bank']; v=g['v']
K={(10,1),(19,1),(19,2),(16,1)}
M=copy.deepcopy(D)
for (i,j),(en,ch,w) in ALT.items():
    if (i,j) in K: continue
    s=M['situations'][i]['sentences'][j]; s['en']=en; s['chunks']=ch; s['words']=w
for (i,j),ch in CH.items(): M['situations'][i]['sentences'][j]['chunks']=ch
s=M['situations'][16]['sentences'][3]
if 'w-first' in s['words']: s['words'].remove('w-first')
used=collections.Counter()
for i,s in enumerate(M['situations']):
    ids=set(w for t in s['sentences'] for w in t['words'])
    for w in ids: used[w]+=1
    v15=[(n['kind'],w) for n in s['nuance'] for w in n['words'] if w not in ids]
    v2=[(j,w) for j,t in enumerate(s['sentences']) for w in t['words'] if not v.word_appears(t['en'],bank[w]['en'])]
    if len(ids)<8 or v15 or v2: print('K-OFF situation',i,'distinct',len(ids),'V15',v15,'V2',v2)
print('K-OFF min distinct:',min(len(set(w for t in s['sentences'] for w in t['words'])) for s in M['situations']))
print('K-OFF orphans:',[w for w in bank if used[w]==0])
allen={t['en'] for s in M['situations'] for t in s['sentences']}
print('K-OFF examples pointing to changed sentences:',[(w['id'],w['example']) for w in D['words'] if w['example'] not in allen])
# --- tagline overlap
TAG={
 0:"Rubber gloves sometimes bother my skin — does that count as a latex allergy?",
 1:"I'm setting up this room for the next case — anything special I should know?",
 4:"Should we put anything up for the latex-allergy patient?",
 6:"Bananas and avocado make my mouth itch — could that be related to my latex allergy?",
 7:"I'm opening the drain pack for this case — is everything in here okay to use?",
 9:"The team's almost all here — anything before we get started?",
 10:"Before I draw this up — is this vial's stopper okay for our latex patient?",
 11:"I've got the tourniquet and IV tubing out for this case — are these okay to use?",
 12:"Our latex-allergy patient is next in this room — is there anything we need to do first?",
 14:"This is my first latex-allergy case — what should I be watching for?",
 15:"Her pressure's tanking — get me epinephrine and open the fluids wide!",
 16:"This rash came out of nowhere — my first guess is one of the drugs.",
 17:"She's starting to flush — what do you need from us on the field?",
 20:"She's stable again — what do we change for the rest of this case?",
}
def toks(x): return re.findall(r"[a-z']+",x.lower().replace('’',"'"))
def grams(x,n): t=toks(x); return {' '.join(t[k:k+n]) for k in range(len(t)-n+1)}
for i,tg in TAG.items():
    s=M['situations'][i]
    lines=[(f'{i}.{j}',t['en']) for j,t in enumerate(s['sentences'])]+[(f'ord{k+1}',l['en']) for k,l in enumerate(s['order']['lines'])]
    hits=[(lab,sorted(grams(tg,3)&grams(en,3))) for lab,en in lines if grams(tg,3)&grams(en,3)]
    print(i,'3gram overlaps:',hits if hits else 'none')
