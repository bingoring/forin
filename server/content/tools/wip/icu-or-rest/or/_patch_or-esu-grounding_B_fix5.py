import yaml
p='fix_or-esu-grounding_B_2.yaml'
d=yaml.safe_load(open(p,encoding='utf-8'))
def s(k,i,t): d[k]['dk'][i]=t
s("14.4",1,"들뜬 패드를 떼고 살갗 상태를 보세요.")
s("16.4",0,"시작 전에 장치 기록을 봅니다.")
s("19.1",1,"ICD 설정은 장치 담당 팀이 직접 따로 봅니다.")
s("1.4",1,"그래도 작동하는 가장 낮은 설정을 말해 둘게요.")
s("6.1",0,"뼈 위는 평평한 면이 드물어 붙기 어렵습니다.")
s("6.4",0,"흉터 조직은 혈류가 부족해 전도가 나쁩니다.")
s("12.0",0,"그 알람은 불빛과 함께 크게 울립니다.")
s("12.4",1,"고치고 나면 알람을 완전히 끌 수 있습니다.")
s("15.1",0,"화상은 붙였던 곳에서 가장 잘 생깁니다.")
s("17.3",1,"연기 냄새가 나는 곳은 대개 소작이 이뤄지는 부위 가까이입니다.")
yaml.safe_dump(d,open(p,'w',encoding='utf-8'),allow_unicode=True,sort_keys=False,width=1000,default_flow_style=None)
