import sys;sys.path.insert(0,'/tmp/w/b')
from lib import *; from slides import S
jobs=[]
for sid in S:
    for a in range(len(S[sid]['cards'])):
        nm=f'{sid}_{a}';write(nm,slide_body(sid,S,a,3));jobs.append(dict(html=f'{B}/html/{nm}.html',out=f'{B}/png/{nm}.png',meta=f'{B}/png/{nm}.json'))
render(jobs)
for sid in S:
    m=json.load(open(f'{B}/png/{sid}_0.json'));last=max(v[3] for k,v in m.items())
    print(sid,len(S[sid]['cards']),round(last),'OVER' if last>955 else '')
