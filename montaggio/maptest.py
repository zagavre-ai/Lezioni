import sys,json,subprocess,os;sys.path.insert(0,'/tmp/w/build')
import importlib,mapdata,tpl
os.makedirs('/tmp/w/build/html',exist_ok=True);os.makedirs('/tmp/w/build/png',exist_ok=True)
jobs=[]
for k,M in mapdata.MAPPE.items():
    allb=set(M['boxes'])|set(M['arrows'])
    h=tpl.mappa(M['title'],M['boxes'],M['arrows'],allb,None,1)
    p=f'/tmp/w/build/html/test_{k}.html';open(p,'w').write(h);jobs.append(dict(html=p,out=f'/tmp/w/build/png/test_{k}.png'))
json.dump(jobs,open('/tmp/w/build/jobs_t.json','w'))
r=subprocess.run(['node','/tmp/w/build/render.js','/tmp/w/build/jobs_t.json'],env=dict(os.environ,NODE_PATH='/opt/node22/lib/node_modules'),capture_output=True,text=True);print(r.stderr[-500:]);print(open('/tmp/w/build/jobs_t.json.rep').read())
