import glob
R=[
("|needlestick|splash|sprain|rash","|needlestick|nosebleed|concussion|sunburn"),
("|lather|brush|sponge|towel","|lather|brush|sponge|cloth"),
("|glove|pack|towel|drape","|glove|pack|tray|drape"),
("|brush|towel|gown|glove","|brush|soap|razor|comb"),
("|needle|table|towel|monitor","|needle|bottle|cart|monitor"),
("|watch|mask|cap|shoes","|watch|pager|scarf|shoes"),
("|ring|badge|mask|cap","|ring|lanyard|apron|badge"),
("|sleeve|cap|mask|badge","|sleeve|shoe|chair|apron"),
("|cuff|mask|cap|shoe","|cuff|collar|apron|lanyard"),
("|glove|gown|mask|drape","|glove|gown|apron|drape"),
("|policy|schedule|count|chart","|policy|schedule|chart|roster"),
("|change|rest|talk|count","|change|rest|talk|eat"),
("|document|count|replace|measure","|document|replace|measure|weigh"),
("|injury|count|drill|alarm","|injury|drill|alarm|alert"),
("|document|count|time|measure","|document|time|measure|rehearse"),
("|towel|sponge|gown|brush","|towel|sponge|soap|brush"),
("|barrier|gown|table|light","|barrier|clock|light|alarm"),
("|sink|table|door|locker","|sink|desk|door|locker"),
("|skin|cuff|table|tray","|skin|cuff|cart|tray"),
("|latex-free|powder-free|sterile|used","|latex-free|powder-free|sterile|damaged"),
("|fresh|used|torn|wet","|fresh|used|torn|wet"),
("|bare|wet|long|tired","|bare|long|tired|wrinkled"),
]
for f in sorted(glob.glob('add_or-scrub-gowning_B_*.txt')):
    t=open(f,encoding='utf-8').read(); n=t
    for a,b in R: n=n.replace(a,b)
    if n!=t: open(f,'w',encoding='utf-8').write(n)
