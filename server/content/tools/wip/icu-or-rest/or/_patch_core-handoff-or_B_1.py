import glob
R=[
("수술이 시작되기 전에 SBAR로 말씀해 주세요.","마취 전에 SBAR로 말씀해 주세요."),
("금식 상태와 최근 활력징후는 차트에 있어요.","금식 상태와 최근 활력징후는 방금 모니터에 떴어요."),
("알레르기 이력을 말씀해 주시게 환자 밴드부터 봐 주세요.","알레르기 이력을 말씀하시기 전에 환자 밴드를 봐 주세요."),
("시작하기 전에 알레르기 이력은 팔찌에도 있어요.","시작하기 전에 알레르기 이력은 팔찌에도 나와요."),
("상황을 나중에 말하고 그 앞이 배경입니다.","상황을 먼저 말하고 그다음은 권고입니다."),
("자정부터 금식했고 환자도 알고 있어요.","자정부터 금식했고 환자도 알아요."),
("알레르기 밴드가 일치하는지 확인하게 목록을 가져오세요.","알레르기 밴드가 일치하는지 확인하기 전에 목록을 가져오세요."),
("표시가 동의서와 일치하는지 확인하게 일정표를 가져오세요.","표시가 동의서와 일치하는지 확인하러 일정표를 가져와요."),
("동의서와 일정표는 수술장 앞에 놓여 있어요.","동의서와 일정표는 수술장 앞에 놓였어요."),
("환자는 복강경 담낭절제술 수술 후이고, 발관했고 깨어 있어요.","환자는 복강경 담낭절제술 수술 후이고, 발관했고 깨어났어요."),
("약과 마지막 진통제를 되읽게 차트를 펴 주세요.","약과 마지막 진통제를 되읽기 전에 투약표를 펴 주세요."),
("투여 중인 약과 마지막 진통제는 기록지에 있어요.","투여 중인 약과 마지막 진통제는 펌프 화면에 떠요."),
("용량과 시각을 확인하게 투약 기록을 펴세요.","진통제 용량과 시각을 확인하러 약장으로 가세요."),
("진통제 용량과 마지막 투여 시각은 처방전에 있어요.","진통제 용량과 마지막 투여 시각은 앞 장에 붙었어요."),
("회복실 퇴실 기준을 확인했어요.","회복실 퇴실 기준을 적었어요."),
("라인, 배액관, 활동 지시를 확인했어요.","라인, 배액관, 활동 지시를 챙겼어요."),
("회복실 인계에 그 내용을 다시 확인할게요.","회복실 인계에 그 내용을 다시 읽어 드릴게요."),
("향후 영상 촬영을 위해 제조사를 확인하세요.","향후 영상 촬영을 위해 제조사를 문의하세요."),
("로트번호가 일치하는지 확인하게 기기 카드를 가져오세요.","로트번호를 기기 카드와 확인하기 전에 포장을 열어 주세요."),
("로트번호는 기기 카드와 상자에 모두 있어요.","로트번호는 기기 카드와 상자에 모두 찍혀요."),
("의뢰서가 맞는지 확인하게 라벨을 주세요.","의뢰서가 맞는지 확인하기 전에 라벨을 보여 주세요."),
("검체 라벨이 일치하는지 확인하게 의뢰서를 주세요.","검체 라벨이 일치하는지 확인하러 의뢰서를 가져와요."),
("검체 라벨과 의뢰서는 같은 봉투에 있어요.","검체 라벨과 의뢰서는 같은 봉투에 담겨요."),
("수술과 부위는 동의서에 적혀 있어요.","수술과 부위는 동의서에 먼저 나와요."),
("빠진 부분이 있어요, 혈액희석제 처방이 없어요.","빠진 부분이 있어요, 혈액희석제 중단 언급이 없어요."),
("항응고제에 대한 처방이 어디에도 안 보여요.","항응고제에 대한 이력이 어디에도 안 보여요."),
("가장 불안정한 환자의 보고가 항상 적혀 있어요.","가장 불안정한 환자의 보고는 항상 따로 해요."),
("중요한 항목은 위에 표시돼 있어요.","중요한 항목은 위에 표시돼요."),
("다른 무엇보다 먼저 처방을 대조해서 맞춥시다.","다른 무엇보다 먼저 정보를 대조해서 맞춥시다."),
("처방에는 다르게 적혀 있는데 다르게 말씀하시네요.","일정표에는 다르게 적혀 있는데 다르게 말씀하시네요."),
("충돌하는 처방을 대조할 때까지 멈춥니다.","충돌하는 약물을 대조할 때까지 멈춥니다."),
("출혈이 심했지만 확인했어요.","출혈이 심했지만 사진을 남겼어요."),
# blanks
("controlled;rated;logged;coded","controlled;reported;recorded;reviewed"),
("complications;incisions;dressings;sutures","complications;instructions;medications;restrictions"),
("anticoagulation;antibiotic;insurance;interpreter","anticoagulation;hypertension;anesthesia;immunization"),
("comfortable;nervous;bored;tired","comfortable;impatient;available;frustrated"),
("significant;minimal;mild;slight","significant;occasional;irregular;superficial"),
("now;here;fast;first","now;here;again;early"),
("note;fold;sell;bill","anesthesia;surgery;pharmacy;radiology"),
("site;date;time;price","site;date;time;name"),
("item;page;price;photo","item;page;total;photo"),
("|the form|","|the cart|"),
]
import re
for f in sorted(glob.glob('add_core-handoff-or_B_*.txt')):
    t=open(f,encoding='utf-8').read(); o=t
    for a,b in R:
        if a in t: t=t.replace(a,b); 
    open(f,'w',encoding='utf-8').write(t)
alltxt=''.join(open(f,encoding='utf-8').read() for f in sorted(glob.glob('add_core-handoff-or_B_*.txt')))
for a,b in R:
    if b not in alltxt: print('MISSING',b)
