import glob
R=[
("금식 상태와 최근 활력징후는 모니터에 떴어요.","금식 상태와 최근 활력징후는 모니터에 떠요."),
# sit2 order
("L|Any changes to those since she was admitted?|magnify|입원한 뒤로 그것들에 변동이 있나요|질문\nL|Make sure the allergy band matches what we just said.|check|알레르기 밴드가 방금 한 말과 맞는지 확인하세요|확인",
 "L|Make sure the allergy band matches what we just said.|check|알레르기 밴드가 방금 한 말과 맞는지 확인하세요|확인\nL|Last, any changes to those since she was admitted?|magnify|마지막으로 입원한 뒤로 그것들에 변동이 있나요|질문"),
# sit1 L4
("L|Let me know which section needs the most detail.|magnify|어느 항목에 가장 자세한 설명이 필요한지 알려 주세요|요청","L|Once I'm done, let me know which section needs the most detail.|magnify|제가 끝나면 어느 항목에 가장 자세한 설명이 필요한지 알려 주세요|요청"),
# sit11 L3
("L|The specimen went to pathology, labeled and logged.|lab|검체는 라벨이 붙고 기록된 채 병리과로 갔어요|검체","L|After the count, the specimen went to pathology, labeled and logged.|lab|계수 뒤에 검체는 라벨이 붙고 기록된 채 병리과로 갔어요|검체"),
# sit14 L2
("L|Who can take the routine transfer?|handshake2|일반 전동은 누가 맡을 수 있나요|질문","L|Since she goes first, who can take the routine transfer?|handshake2|저 환자가 먼저니 일반 전동은 누가 맡을 수 있나요|질문"),
# sit16 L3
("L|I'll stay until you're comfortable with her.|handshake2|당신이 편안해질 때까지 함께 있을게요|곁 지킴","L|While we do that, I'll stay until you're comfortable with her.|handshake2|그러는 동안 당신이 편안해질 때까지 함께 있을게요|곁 지킴"),
# sit17 L3
("L|Let's reconcile the chart before anything else.|check|다른 무엇보다 먼저 차트를 대조해서 맞춥시다|제안","L|So let's reconcile the chart before anything else.|check|그러니 다른 무엇보다 먼저 차트를 대조해서 맞춥시다|제안"),
# sit18 L3
("L|Watch closely for signs it recurs.|magnify|재발 징후가 있는지 자세히 지켜보세요|관찰","L|Given the response, watch closely for signs it recurs.|magnify|그 대응을 감안해 재발 징후가 있는지 자세히 지켜보세요|관찰"),
]
for f in sorted(glob.glob('add_core-handoff-or_B_*.txt')):
    t=open(f,encoding='utf-8').read()
    for a,b in R: t=t.replace(a,b)
    open(f,'w',encoding='utf-8').write(t)
alltxt=''.join(open(f,encoding='utf-8').read() for f in sorted(glob.glob('add_core-handoff-or_B_*.txt')))
for a,b in R:
    if b not in alltxt: print('MISSING',b[:50])
