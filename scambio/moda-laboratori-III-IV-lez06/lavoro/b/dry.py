import sys,json; sys.path.insert(0,'/home/user/w/b')
from prof import *
cuts=[1.85,180.1,239.17,418.47,495.05,711.95,921.45,1618.25,1864.69,1971.75,2174.13,2633.39,2996.93,3242.41,3335.41]
o=[]
for i in range(14):
    r=prof_piece(f'D{i:02d}',cuts[i],cuts[i+1],'',1,cover={} if i==0 else None,dry=True); o.append((r['pages'],round(r['dur'],1)))
print(o,sum(d for p,d in o))
json.dump(o,open(f'{W}/dry.json','w'))
