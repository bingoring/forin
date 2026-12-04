import sys,re
for a in sys.argv[1:]: print(len(re.sub(r'\s','',a)),a)
