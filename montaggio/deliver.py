import json,sys,re,subprocess
from lib import *
part=sys.argv[1];tl=json.load(open(W+f'/tl{part}.json'))['tl']
out=[];k=0
for n,t,d in tl:
    m=re.match(r'TITOLO(\d)',n);q=re.match(r'QUIZ(\d)',n)
    if m:n='T'+m.group(1)
    elif q:n='Q'+q.group(1)
    elif n in('PI','A1a','A1b','A2a','A2b','A3a','A3b','A4a','A4b'):n='D_'+n
    out.append([n,t,d])
json.dump(out,open(f'{W}/out/timeline_Parte{part}.json','w'))
