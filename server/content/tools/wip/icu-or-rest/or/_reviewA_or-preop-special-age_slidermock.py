import yaml
from collections import Counter
W='/Users/ywyeom/private/forin/.claude/worktrees/2-9-or-batch9-10c051/server/content/tools/wip/icu-or-rest/or'
d=yaml.safe_load(open(f'{W}/or-preop-special-age.yaml'))
NEW={
 0:(["Repeat it exactly as before","Repeat it slowly, facing them","Repeat it again, very loudly"],1),
 1:(["No, parents are never allowed anywhere in the OR area","Let me confirm the plan with the anesthesia team","Yes, you'll be there the whole surgery, I promise you"],1),
 2:(["Rip the tape off fast, all in one go","Pull the tape straight up at a normal pace","Peel it low and slow while supporting the skin"],2),
 4:(["No, that's wrong. Try again — think harder.","That's okay. I'll note it for the team.","Don't worry about it at all — it doesn't matter."],1),
 5:(["It's just a sip, so leave it out","Mention she had some juice earlier","Tell anesthesia exactly what she had and when"],2),
 6:(["Flag it, and find its name and last dose","Just write 'blood thinner' and move on to the next one","Say it's probably fine for surgery, so no need to report"],0),
 7:(["Say nothing about it, and just keep him distracted","Say it may pinch, and you're helping him","Promise him it won't hurt even a little bit at all"],1),
 8:(["Lock the wheels first, then help them shift over","Just steady their arm as they shift over","Let them shift over while you watch from the door"],0),
 9:(["It won't hurt at all, I promise you, not even a little","It may pinch for a moment; I'll help you","It's going to hurt a lot, so you have to be brave"],1),
 12:(["Bring a warm blanket now, and tell the team","Have them wait until surgery to warm up","Say the OR is always cold anyway"],0),
 13:(["It's a secret, so I can't tell you anything","You'll breathe sleepy air through a mask","No needles at all today, I promise you that"],1),
 15:(["Hand her the form to sign now","Say the surgeon will go over consent first","Wait until he's well enough to sign for himself"],1),
 18:(["Tell the family everything looks fine","Recheck his vitals in fifteen minutes","Report the vitals and ask about fluids now"],2),
 20:(["Wait; swings are normal for preemies","Recheck her temperature in half an hour","Raise the room temperature and wrap her now"],2),
}
pos=Counter(); rank=Counter()
for si,s in enumerate(d['situations']):
    for n in s['nuance']:
        if n['kind']!='slider': continue
        sc,a = NEW.get(si,(n['scale'],n['answerAt']))
        ls=[len(x) for x in sc]; L=ls[a]
        r='longest' if L==max(ls) and ls.count(L)==1 else ('shortest' if L==min(ls) and ls.count(L)==1 else 'middle/tie')
        pos[a]+=1; rank[r]+=1
        print(si, 'NEW' if si in NEW else '   ', ls, a, r)
print(pos, rank)
