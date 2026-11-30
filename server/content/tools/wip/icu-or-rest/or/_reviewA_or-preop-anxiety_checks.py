import yaml,json,sys,re,os,collections
sys.path.insert(0,'/Users/ywyeom/private/forin/.claude/worktrees/charming-maxwell-cf577d/server/content/tools')
import verify_lesson_content as v
d=yaml.safe_load(open('or-preop-anxiety.yaml'))
inp=json.load(open('in-or-preop-anxiety.json'))
kp={s['title']:s['keyPhrases'] for s in inp['situations']}
bank={w['id']:w for w in d['words']}
# nuance kinds
kinds=collections.Counter(n['kind'] for s in d['situations'] for n in s.get('nuance',[]))
print('kinds',kinds)
# slider answerAt distribution, swap answer idx, context ok:false idx
sl=collections.Counter(); sw=collections.Counter(); cx=collections.Counter()
for si,s in enumerate(d['situations']):
    for n in s['nuance']:
        if n['kind']=='slider': sl[n['answerAt']]+=1
        if n['kind']=='swap': sw[n['options'].index(n['answer'])]+=1
        if n['kind']=='context': cx[[i for i,x in enumerate(n['scenes']) if not x['ok']][0]]+=1
print('slider answerAt',sorted(sl.items()),'swap ans idx',sorted(sw.items()),'context bad idx',sorted(cx.items()))
# swap concat
print('--- swap concat')
for si,s in enumerate(d['situations']):
    for n in s['nuance']:
        if n['kind']=='swap':
            b=n['before']
            print(si, repr(b[0]), repr(b[2]), 'before1 in options:', b[1] in n['options'], '| answer:', n['answer'], '| ko:', n['ko'])
# context word presence
print('--- context word in scenes')
for si,s in enumerate(d['situations']):
    for n in s['nuance']:
        if n['kind']=='context':
            w=n['word']
            pres=[bool(re.search(r'\b'+re.escape(w.lower()), sc['en'].lower())) for sc in n['scenes']]
            print(si, w, n['ko'], pres, [sc['who'] for sc in n['scenes']], 'bad=',[i for i,x in enumerate(n['scenes']) if not x['ok']])
# slider lengths
print('--- slider lengths')
for si,s in enumerate(d['situations']):
    for n in s['nuance']:
        if n['kind']=='slider':
            L=[len(x) for x in n['scale']]
            print(si, n['answerAt'], L)
# ko containing ascii letters
print('--- ascii in ko / dKo')
for w in d['words']:
    for f in ['ko']:
        if re.search('[A-Za-z]', w[f]): print(w['id'], f, w[f], w['distractorsKo'])
# duplicate ko in bank
print('--- duplicate ko')
c=collections.defaultdict(list)
for w in d['words']: c[w['ko']].append(w['id'])
for k,ids in c.items():
    if len(ids)>1: print(k, ids)
# word usage per sentence
print('--- word usage (sentences tagged)')
use=collections.defaultdict(list)
for si,s in enumerate(d['situations']):
    for i,x in enumerate(s['sentences']):
        for wid in x['words']: use[wid].append(f'{si}.{i}')
for w in d['words']:
    print(w['id'], w['en'], w['ko'], use[w['id']])
# distractorsEn that appear as other bank words
print('--- dEn that are bank words')
bank_en={w['en'].lower():w['id'] for w in d['words']}
for w in d['words']:
    for x in w['distractorsEn']:
        if x.lower() in bank_en: print(w['id'], x, '->', bank_en[x.lower()])
# dKo equal to other words' ko
print('--- dKo equal to bank ko')
bank_ko={w['ko']:w['id'] for w in d['words']}
for w in d['words']:
    for x in w['distractorsKo']:
        if x in bank_ko: print(w['id'], x, '->', bank_ko[x])
# example not among sentences
allsent={x['en'] for s in d['situations'] for x in s['sentences']}
print('--- example not a sentence')
for w in d['words']:
    if w['example'] not in allsent: print(w['id'], w['example'])
