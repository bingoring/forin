import glob,re
R=[
("degree;pound;inch;inch","degree;pound;inch;gram"),
("affect;cause;replace;predict","affect;improve;replace;predict"),
("기록된 체중이 맞는지 확인할게요.|","X"),
]
R=R[:2]
# line-level replacements: (old, new)
R+=[
("기록된 신장이 맞는지 확인할게요.","기록된 체중이 맞는지 서명받을게요."),
("기록된 체중이 맞는지 확인할게요.|기록된 신장","?"),
("아이 체중을 마지막으로 잰 게 어디였나요?","아이 체중을 마지막으로 잰 곳이 어디였나요?"),
("아이 키를 마지막으로 잰 게 언제였나요?","아이 열을 마지막으로 잰 게 언제였나요?"),
("아이의 용량은 키가 아니라 체중으로 계산됩니다.","아이의 용량은 나이가 아니라 체중으로 기록됩니다."),
("아이가 잠들 때까지 바로 곁에 계실 수 없어요.","아이가 깰 때까지 바로 곁에 계실 수 있어요."),
# orders
("L|Let me confirm the weight we have on file.|check|기록된 체중이 맞는지 확인할게요|확인","L|So let me confirm the weight we have on file.|check|그러니 기록된 체중이 맞는지 확인할게요|확인"),
("L|Do you know what today's date is?|calendar|오늘 날짜가 며칠인지 아세요?|질문","L|Next one: do you know what today's date is?|calendar|다음은요, 오늘 날짜가 며칠인지 아세요?|질문"),
("L|Clear liquids and solids have different cutoff times.|board|맑은 액체와 고형식은 제한 시간이 달라요|설명","L|Clear liquids and solids have different cutoff times.|board|맑은 액체와 고형식은 제한 시간이 달라요|설명"),
("L|When did she get her last vaccination?|calendar|마지막 예방접종은 언제였나요?|질문","L|Thank you. When did she get her last vaccination?|calendar|감사합니다. 마지막 예방접종은 언제였나요?|질문"),
("L|We'll help him feel safe the whole time.|shield|내내 아이가 안전하다고 느끼게 도울게요|안심","L|Through all of that, we'll help him feel safe the whole time.|shield|그 모든 동안 내내 아이가 안전하다고 느끼게 도울게요|안심"),
("L|Let's make this feel like a calm, safe game for him.|star|차분하고 안전한 놀이처럼 느끼게 해줄게요|놀이","L|With the toy, let's make this feel like a calm, safe game for him.|star|장난감과 함께 차분하고 안전한 놀이처럼 느끼게 해줄게요|놀이"),
("L|Please don't try to move on your own — let us do the work.|bell|혼자 움직이려 하지 마세요, 저희가 할게요|요청","L|With the wheels locked, please don't try to move on your own — let us do the work.|bell|바퀴가 고정됐으니 혼자 움직이려 하지 마세요, 저희가 할게요|요청"),
("L|Keeping your glasses and hearing aids nearby helps.|bulb|안경과 보청기를 가까이 두면 도움이 돼요|안내","L|To lower it, keeping your glasses and hearing aids nearby helps.|bulb|그러려면 안경과 보청기를 가까이 두는 게 도움이 돼요|안내"),
("L|Older skin loses heat faster than you'd think.|faceWorried|나이 든 피부는 생각보다 열을 빨리 잃어요|이유","L|That's because older skin loses heat faster than you'd think.|faceWorried|그건 나이 든 피부가 생각보다 열을 빨리 잃기 때문이에요|이유"),
("L|I'll keep monitoring her temp every few minutes.|check|몇 분마다 체온을 계속 확인할게요|감시","L|I'll keep monitoring her temp every few minutes to see if it works.|check|효과가 있는지 몇 분마다 체온을 계속 확인할게요|감시"),
("L|Let's wrap her and use warmed fluids and gases.|bandage|아이를 감싸고 데운 수액과 가스를 쓰죠|보온","L|To hold that heat, let's wrap her and use warmed fluids and gases.|bandage|그 열을 지키려면 아이를 감싸고 데운 수액과 가스를 쓰죠|보온"),
("L|I'm raising the room and warmer temperature now.|fire|지금 병실과 보온기 온도를 올리고 있어요|조치","L|I'm raising the room and warmer temperature now.|fire|지금 병실과 보온기 온도를 올리고 있어요|조치"),
("L|Given that, I'm getting a fresh set of vitals and an EKG.|check|그러니 새로 활력징후와 심전도를 잴게요|측정\nL|Paging anesthesia and the surgeon to the bedside.|pager|마취과와 외과의를 침상으로 호출해요|호출","L|Given that, I'm paging anesthesia and the surgeon to the bedside.|pager|그러니 마취과와 외과의를 침상으로 호출해요|호출\nL|I'm getting a fresh set of vitals and an EKG for them.|check|그분들을 위해 새로 활력징후와 심전도를 잴게요|측정"),
("L|I'd also like anesthesia to weigh in on this plan.|speech|이 계획에 마취과 의견도 듣고 싶어요|의견","L|I'd like anesthesia to weigh in on that plan.|speech|그 계획에 마취과 의견도 듣고 싶어요|의견"),
("L|I'll draw up a weight-based fluid bolus now.|pill|체중 기반 수액 볼루스를 지금 뽑아둘게요|준비","L|For that, I'll draw up a weight-based fluid bolus now.|pill|그러니 체중 기반 수액 볼루스를 지금 뽑아둘게요|준비"),
("L|I'll apply positive pressure and jaw thrust now.|siren|양압 환기와 턱 밀어올리기를 지금 할게요|처치\nL|Succinylcholine is drawn up and ready.|pill|석시닐콜린은 뽑아뒀고 준비됐어요|준비\nL|I'm calling for backup and the difficult airway cart.|bell|지원과 어려운 기도 카트를 부르고 있어요|요청\nL|If his saturation keeps dropping, push the succinylcholine now.|monitor|산소포화도가 계속 떨어지면 지금 석시닐콜린을 투여하세요|지시",
 "L|His oxygen saturation is dropping fast — we need to act.|monitor|산소포화도가 빠르게 떨어져요, 바로 대응해야 해요|보고\nL|I'm calling for backup and the difficult airway cart.|bell|지원과 어려운 기도 카트를 부르고 있어요|요청\nL|To buy time, I'll apply positive pressure and jaw thrust now.|siren|시간을 벌려고 양압 환기와 턱 밀어올리기를 지금 할게요|처치\nL|If that doesn't break the spasm, succinylcholine is drawn up and ready.|pill|그래도 안 풀리면 석시닐콜린이 준비돼 있어요|준비"),
("마취유도 전에 외과의를 호출해 재평가하죠|제안","마취유도 전에 외과의를 호출해 재평가하죠|제안"),
]
for f in sorted(glob.glob('add_or-preop-special-age_B_*.txt')):
    t=open(f,encoding='utf-8').read(); o=t
    for a,b in R:
        t=t.replace(a,b)
    if t!=o: open(f,'w',encoding='utf-8').write(t)
