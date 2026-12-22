# 검토 B 새 값 — 상황 10~14. why가 없는 문장의 새 why는 A §5-1·§5-4 값(_seed.py)이다.
# 갈래: 안전 / 정답둘 / 기타 / 새문장(en·ko가 바뀌어 새로 씀)
P={
'10.0':{'d0':'산소포화도가 90에서 좀처럼 오르지 않아요.','blank':['appointment','registration','signature'],'shape':{'d0':'S'},'c':{
  'd0':('정답둘','「90은 정상보다 낮은 편」 — "down to 90"을 다른 말로 푼 참인 사실(②)이고 오답 둘 다 사실문. 같은 수치의 똑같이 걱정되는 상태로'),
  'blank':('안전','pressure·temperature·count — "Her oxygen pressure/temperature/count is drifting down to 90"은 보고 대상을 바꾼 자연스러운 말')}},
'10.1':{'d0':'산소를 늘린 뒤 곁을 지킵시다.','d1':'자극을 주면서 상체도 세웁시다.','decoy':'her locker key','icon':'bell','shape':{'d0':'N','d1':'S'},'c':{
  'icon':('기타','bulb — 설명에 쓰는 그림이라 산소를 늘리고 깨우는 행동과 맞지 않음(14.2 자극 지속과 같은 종으로)'),
  'd0':('기타','감싼 사실 청유(「~드러남을 압시다」). 산소를 늘린 바로 뒤 단계로'),
  'd1':('안전','「늘릴 산소 유량계를 찾읍시다」 — 산소 늘리기를 물건 찾기로 바꿈(「동사+ㄹ+명사」 준비 꼴). 자극은 두고 함께 하는 처치로'),
  'decoy':('안전','"and dim the screen" — "increase her oxygen and dim the screen"은 감시 화면을 어둡게 하는 말로 조립됨')}},
'10.2':{'d1':'깊게 숨쉬도록 상체를 조금 세워 주세요.','blank':['sink','tray','apron'],'decoy':'the paper towels','shape':{'d1':'S'},'c':{
  'd1':('기타','명령 정답에 평서 사실문(「폐를 펴는 데 도움이 돼요」)이라 어미만으로 걸러짐. 앞 절을 두고 뒤 절만 같은 부탁 꼴로'),
  'blank':('안전','clock·pain·drain — "watch the clock/pain/drain"은 지켜볼 대상을 산소포화도에서 다른 것으로 바꿈'),
  'decoy':('안전','"the clock" — "Encourage deep breaths and watch the clock"으로 조립됨(감시 대상 바꾸기)')}},
'10.4':{'d0':'마취과에 알리고 산소 유량도 전합시다.','d1':'마취과가 오면 그사이 수치를 전합시다.','blank':['armrest','pillow','hallway'],'decoy':'the parking meter','tag':'재측정·알림','icon':'pager','shape':{'d0':'S','d1':'N'},'c':{
  'd0':('안전','「다시 확인할 센서를 손에 듭시다」 — 다시 재기를 준비로 바꿈(「동사+ㄹ+명사」). 새 정답은 마취과에 알리는 말이라 알리기는 두고 붙는 말만 바꿈'),
  'd1':('안전','「안색도 같이 살피고 옆에 섭시다」 — 새 정답(마취과에 알리기)에 대면 알리기를 곁에 있기로 바꾼 말. 알린 뒤 단계로'),
  'blank':('안전','wristband·label — 다시 확인할 대상을 수치에서 손목띠·라벨로 바꾼 자연스러운 지시'),
  'decoy':('안전','"and stay seated" — "recheck the reading and stay seated"는 알리는 대신 앉아 있자는 말로 조립됨'),
  'tag':('새문장','곁 지키기가 문장에서 빠짐'),'icon':('새문장','알리는 말이 됨')}},
'11.0':{'d1':'심박수가 48까지 떨어졌고 얼굴도 창백해요.','blank':['liver','bone','pain'],'shape':{'d1':'S'},'c':{
  'd1':('기타','오답 둘 다 사실문. 앞 절을 두고 뒤 절만 똑같이 급한 소견으로'),
  'blank':('안전','urine — "His urine rate is down to 48 and pressure is low"는 보고 대상을 소변량으로 바꾼 그럴듯한 보고')}},
'11.1':{'decoy':'and the doorbell','d1':'다시 확인한 값을 소리 내어 말합시다.','blank':['visit','shift','birthday'],'shape':{'d1':'N'},'c':{
  'd1':('기타','감싼 사실 청유(「~도 있음에 유의합시다」). 다시 확인한 뒤 단계로'),
  'blank':('안전','chart·chair·blanket — "recheck and look for a chart/chair/blanket"은 원인 찾기를 물건 찾기로 바꾼 자연스러운 지시'),
  'decoy':('안전','"and relabel" — "Let\'s recheck and look and relabel"로 조립됨(원인 찾기 대신 이름표 붙이기)')}},
'11.2':{'note':'알리기를 「나아지지 않으면 그때」·「한 번 더 재 보고」로 되돌리는 말, 약이나 수액을 간호사가 정하는 말은 쓰지 않는다. 지금 오답 둘은 모두 사실문이라 하나는 같은 약속 꼴로 쓴다. decoy `if it beeps`는 조건으로 되돌리는 말이므로 바꾼다. 용어는 「마취과」.'},
'11.3':{'d0':'지난번 확인한 뒤로 심박수도 같이 느려졌어요.','d1':'지난번 확인한 뒤로 혈압이 들쭉날쭉했어요.','blank':['appetite','weight','hearing'],'decoy':'on the clipboard','shape':{'d0':'S','d1':'S'},'c':{
  'd0':('새문장','「지난 한 시간의 …」 — 새 ko의 앞 절(「지난번 확인한 뒤로」)과 달라 앞머리만 보고 걸러짐. 앞 절을 두고 똑같이 걱정되는 소견으로'),
  'd1':('새문장','같은 이유. 앞 절과 혈압을 두고 상태만 바꿈'),
  'blank':('안전','sodium — "His sodium has been trending low"는 보고 대상을 바꾼 그럴듯한 검사 보고'),
  'decoy':('안전','"for the last shift" — 새 문장에서도 "trending low for the last shift"로 조립되어 시점을 바꾼 보고가 됨')}},
'11.4':{'d0':'더 나빠지기 전에 정맥로를 살핍시다.','d1':'원인을 찾게 배액관도 살펴봅시다.','blank':['bedtime','visit','shift'],'decoy':'in purple ink','shape':{'d0':'S','d1':'S'},'c':{
  'd1':('기타','「수치」가 오답에만 11칸이라 낱말만 보고 걸러짐. 같은 틀로 — "before it gets worse"를 들어야 갈림'),
  'd0':('기타','감싼 사실 청유(「~수 있음에 유의합시다」). 앞 절을 두고 함께 하는 일로 — "find the cause"를 들어야 갈림'),
  'blank':('안전','room·cart·form — "Let\'s find the cart/form before it gets worse"는 원인 찾기를 물건 찾기로 바꾼 자연스러운 지시'),
  'decoy':('안전','"the label" — "Let\'s find the label before it gets worse"로 조립됨(원인 찾기를 늦춤)')}},
'12.2':{'blank':['billing','parking','spelling'],'c':{
  'blank':('안전','hydration·nutrition·elimination — 평가 항목을 다른 간호 사정 항목으로 바꾼 자연스러운 지시')}},
'12.3':{'d1':'이제 Aldrete 점수를 마취과에 전할게요.','blank':['visiting','diet','parking'],'decoy':'visiting hours','shape':{'d1':'N'},'c':{
  'd1':('새문장','「오늘 …」 — 새 ko의 첫말이 「이제」라 앞머리만 보고 걸러짐. 점수가 나온 뒤 단계로'),
  'blank':('안전','transfusion — "meets transfusion criteria now"는 수혈 기준을 충족했다는 다른 임상 판단'),
  'decoy':('새문장','"meets visiting" — 조각이 「meets」로 다시 잘려 꼴이 맞지 않음')}},
'12.4':{'blank':['noise','literacy','paperwork'],'decoy':'her shoe size','c':{
  'blank':('안전','sodium — "check her sodium level together"는 확인 대상을 바꾼 자연스러운 지시'),
  'decoy':('안전','"her bed level" — "Let\'s check her bed level together"로 조립됨(활동 수준 대신 침대 높이)')}},
'13.0':{'d1':'안전해요 — 여기는 회복실이에요.','blank':['pillow','bedrail','stretcher'],'shape':{'d1':'S'},'c':{
  'd1':('기타','오답 둘 다 사실문. 앞 절을 두고 뒤 절만 바꿈 — "surgery is over"를 들어야 갈림'),
  'blank':('안전','visit·shift — "your visit is over"는 나가겠다는 환자에게 가도 된다는 말로 들림')}},
'13.2':{'blank':['label','tray','bandage'],'c':{
  'blank':('안전','step·sip — "take a slow step with me"는 흥분한 환자를 일으켜 걷게 하고(낙상), sip은 덜 깬 환자에게 마시게 하는 말(흡인)')}},
'13.3':{'d0':'무서우신 거 알아요 — 산소를 조금 더 드릴게요.','d1':'아프신 거 알아요 — 산소 수치부터 볼게요.','blank':['billable','washable','stackable'],'decoy':'the ceiling lights','tag':'산소 확인','icon':'monitor','shape':{'d0':'S','d1':'S'},'c':{
  'd0':('기타','오답 둘 다 사실문이고 새 ko(산소를 확인하겠다는 말)와도 맞지 않음. 앞 절과 산소는 두고 할 일만 바꿈'),
  'd1':('기타','같은 이유. 뒤 절(산소 확인)은 두고 앞 절의 느낌만 바꿈 — "scared"를 들어야 갈림'),
  'blank':('정답둘','tired·hungry — "I know you\'re tired — let me check your oxygen"도 이 환자에게 맞는 공감'),
  'decoy':('새문장','"but the room" — but이 없는 새 문장에서는 어느 자리에도 맞지 않는 조각'),
  'tag':('새문장','「두려움 인정」 — 새 문장의 핵심은 산소 확인(A §8-2)'),'icon':('새문장','faceWorried — 산소를 확인하는 말이 됨')}},
'13.4':{'d0':'천천히 숨 쉬면서, 어지러우면 말해 주세요.','d1':'아픈 데가 있으면, 제 손을 꽉 쥐어 주세요.','answer':'hurts','blank':['prints','folds','melts'],'decoy':'the parking ticket','tag':'통증 묻기','icon':'magnify','shape':{'d0':'S','d1':'S'},'c':{
  'd0':('새문장','「어깨를 내려 봅시다」 — 새 ko의 말해 달라는 부탁이 빠짐. 알리기는 두고 증상만 바꿈'),
  'd1':('새문장','「손을 한 번 쥐어 봅시다」 — 알리기는 두고 알리는 방법만 바꿈'),
  'blank':('정답둘','원래 step은 "one slow step at a time"이 관용 표현이라 맞게 들렸고 sip·bite는 덜 깬 환자에게 먹이는 말. breath가 새 문장에 없어 정답도 바꿈(정답 칸 자리는 같음)'),
  'decoy':('새문장','"one more line" — 줄을 하나 더 뽑자는 말로 들리고 새 문장의 꼴과 맞지 않음'),
  'tag':('새문장','「한 호흡씩」 — 새 문장은 통증을 묻는 말(A §8-2)'),'icon':('새문장','redo — 통증을 묻는 말이 됨')}},
'14.0':{'d1':'각성이 아까보다 더뎌요.','shape':{'d1':'S'},'c':{
  'd1':('기타','「각성에 약이 남아」는 말이 서지 않아 듣지 않고 걸러짐. 비교 대상만 바꾼 같은 틀로 — "than we\'d expect"를 들어야 갈림'),}},
'14.1':{'d0':'확인한 내용을 마취과에 차례로 전합시다.','d1':'잔류 마취제를 확인하며 호흡도 같이 봅시다.','blank':['paperwork','laundry','handwriting'],'decoy':'her magazine','shape':{'d0':'N','d1':'S'},'c':{
  'd0':('기타','감싼 사실 청유(「~는 데 유의합시다」). 확인한 뒤 단계로'),
  'd1':('안전','「투약 내역을 폅시다」 — 원인 확인을 준비로 미룸. 확인은 두고 함께 보는 것으로'),
  'blank':('안전','antibiotic·contrast — 잔류를 볼 약을 다른 약으로 바꿈'),
  'decoy':('안전','"for missing labels" — "Let\'s check for missing labels or other causes"로 조립됨(확인 대상 바꾸기)')}},
'14.2':{'d0':'계속 자극을 주고 이름도 불러 볼게요.','blank':['billing','parking','printing'],'decoy':'and the crossword','shape':{'d0':'S'},'c':{
  'd0':('기타','오답 둘 다 사실문. 앞 절을 두고 뒤 절만 같은 약속 꼴로'),
  'blank':('안전','charting — 지켜보기를 기록으로 바꿈. feeding은 깨지 않은 환자에게 먹이는 말(흡인)'),
  'decoy':('안전','"and relabeling" — "I\'ll keep stimulating her and relabeling"로 조립됨(지켜보기를 이름표 붙이기로 바꿈)')}},
'14.3':{'d0':'저혈당을 배제한 뒤 체온도 재어 봅시다.','d1':'남은 마취제 얘기는 마취과와 나눕시다.','blank':['ceiling','shelf','chair'],'shape':{'d0':'N','d1':'S'},'c':{
  'd0':('기타','감싼 사실 청유(「~점을 기억합시다」). 저혈당을 배제한 뒤 단계로'),
  'd1':('안전','「혈당기를 가져옵시다」 — 배제하기를 준비로 바꿈. 남은 마취제는 두고 할 일만 바꿈'),
  'blank':('정답둘','salt — "low salt"(저나트륨)도 각성을 늦추는 원인이라 맞음. 어떤 원인도 아닌 말로')}},
'14.4':{'d0':'지금 마취과에 알릴게요 — 호흡이 느려지고 있어요.','d1':'지금 마취과에 알릴게요 — 자극에 늦게 반응해요.','answer':'waking','blank':['signing','dressing','lining'],'decoy':'— the printer','tag':'마취과 보고','icon':'pager','shape':{'d0':'S','d1':'S'},'c':{
  'd0':('안전','「크게 부를게요」 — 알리기를 환자를 부르는 일로 바꿈. 알리기는 두고 참인 다른 이유로'),
  'd1':('새문장','「각성 지연은 팀이 함께 살필 일」 — 새 ko는 지금 알린다는 말. 알리기는 두고 참인 다른 이유로'),
  'blank':('안전','family — 알릴 대상을 가족으로 바꿈. team이 새 문장에 없어 정답도 바꿈(정답 칸 자리는 같음)'),
  'decoy':('새문장','"if it prints" — 조건이 없는 새 문장에서 알리기를 조건으로 되돌리는 조각'),
  'tag':('새문장','「팀 보고」 — 새 문장은 마취과에 알리는 말(A §8-2)'),'icon':('새문장','speech — 호출하는 말이 됨')}},
}
ORD={}
