# -*- coding: utf-8 -*-
import json,yaml
fl=json.load(open('_flags_or-preop-meds_B.json'))
d=yaml.safe_load(open('or-preop-meds.B.yaml',encoding='utf-8'))
k=0;non=[];F=[]
for si,s in enumerate(d['situations']):
    for j,_ in enumerate(s['sentences']):
        (F if fl[k]=='F' else non).append('%d.%d'%(si,j)); k+=1
lines=["# notes — or-preop-meds B","","번호는 상황(0부터).문장(0부터).","",
"## 문장 en/ko 판단 거리 (고치지 않음)",
"- 12.2 Stay with me -> 제 곁에 계세요: 환자에게는 정신 놓지 마세요 쪽이 맞음(TASK 7번).",
"- blood thinner 번역이 혈액 희석제(0.0, 0.2)와 항응고제(7.0, 14.0 등)로 갈리고, 5.0의 blood-thinning pill은 항혈소판제로 옮겨져 있음 - 용어 통일 필요.",
"- 15.4 Let's get blood products ready가 준비해 둘게요(혼자 하겠다는 말투)로 옮겨져 있음 - 준비해 봐요가 원문에 가까움.",
"- 19.1 That's too high to proceed safely today: 진행 여부 판단은 마취과·집도의 몫이라 간호사 단정으로 들릴 수 있음.",
"- 5.2 Your number looks good - let me tell you what it is: 결과를 말하기 전에 좋아 보인다고 앞세워 잘못된 안심이 될 수 있음.",
"- 2.2 You did the right thing by skipping them: 환자가 실제로 중단했는지 확인하기 전의 칭찬이라 order에는 쓰지 않음.","",
"## 오답 둘 다 사실문(F)인 문장 (%d)"%len(F),
"약 이름·용량·시점·확인 주체·호출 대상이 문장의 핵심이라 안전하게 바꿀 세부가 없어 둘 다 참인 사실문으로 둠: "+', '.join(F),"",
"## 같은 모양 오답이 하나 이상 있는 문장 (%d)"%len(non),', '.join(non),""]
open('notes-or-preop-meds-B.md','w',encoding='utf-8').write('\n'.join(lines))
print(len(F),len(non))
