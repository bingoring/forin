import glob
R=[
("다시 말해드려야 할 것이 있으면 말씀해 주세요.|다시 보여드려야","다시 읽어드려야 할 것이 있으면 말씀해 주세요.|다시 보여드려야"),
("피부가 예전보다 조금 건조해지신 것 같아요.|피부가 예전보다 조금 얇아지신 것 같아요.","피부가 예전보다 조금 건조해지신 것 같아요.|피부가 예전보다 조금 어두워지신 것 같아요."),
("|기록된 체중이 맞는지 확인할게요.|기록된 체중이 맞는지 서명받을게요.|","|기록된 체중이 맞는지 설명할게요.|기록된 체중이 맞는지 서명받을게요.|"),
("|on your own|혼자 움직이려","|with your family|혼자 움직이려"),
("|if you feel|어지럽거나","|if you have|어지럽거나"),
("부르려고 문 쪽을 보고 있어요.","부르려고 해요."),
("체중 기반 수액 볼루스를 뽑아두려고 지금 라인을 열어둘게요.","체중 기반 수액 볼루스를 뽑으려고 라인을 열게요."),
("호출하려고 번호를 찾고 있어요.","호출하려고 해요."),
("올리려고 설정을 보고 있어요.","올리려고 설정을 봐요."),
("fragile;warm;clean;pale","fragile;swollen;clean;pale"),
("sore;dry;warm;pale","sore;dry;itchy;pale"),
("dry;warm;full;calm","dry;pale;full;calm"),
("throughout;before;after;beside","temperature;pressure;rhythm;oxygen"),
("delay;wait;skip;hurry","delay;hurry;rush;start"),
("아이의 용량은 나이가 아니라 체중으로 확인됩니다.","아이의 용량은 나이가 아니라 체중으로 저장됩니다."),
("지금 상태를 확인해서 나중에","지금 상태를 설명해서 나중에"),
("마취 전 확인이 더 쉽습니다.","마취 전 준비가 더 쉽습니다."),
("제가 확인한 내용을 마취팀에","제가 본 내용을 마취팀에"),
("기록에 정확히 확인해 둘게요.","기록에 정확히 설명해 둘게요."),
("위험성을 확인하도록 할게요.","위험성을 검토하도록 할게요."),
]
for f in sorted(glob.glob('add_or-preop-special-age_B_*.txt')):
    t=open(f,encoding='utf-8').read(); o=t
    for a,b in R: t=t.replace(a,b)
    if t!=o: open(f,'w',encoding='utf-8').write(t)
