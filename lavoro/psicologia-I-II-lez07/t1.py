import sys,json;sys.path.insert(0,'/tmp/w/b')
from g import *
os.makedirs('/tmp/w/g/h',exist_ok=True)
jobs=[]
for sid,lit in [('s5a',0),('s3a',1),('s8',-1)]:
    p=f'/tmp/w/g/h/test_{sid}_{lit}.html';open(p,'w').write(slide_html(sid,lit,5,pk=ARG[0][2]))
    jobs.append({'html':p,'png':p.replace('.html','.png').replace('/h/','/../png/')})
json.dump(jobs,open('/tmp/w/g/m.json','w'))
