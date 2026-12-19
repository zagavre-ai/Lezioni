import json, os, subprocess, hashlib
def rend(items):
    """items: list of (png_path, html, transparent). salta quelli già pronti con stesso contenuto"""
    jobs=[]
    for png,h,t in items:
        hp=png[:-4]+'.html'
        old=open(hp).read() if os.path.exists(hp) else None
        if old==h and os.path.exists(png): continue
        open(hp,'w').write(h); jobs.append({'html':os.path.abspath(hp),'png':os.path.abspath(png),'t':t})
    if jobs:
        json.dump(jobs,open('/tmp/w/b/jobs.json','w'))
        r=subprocess.run(['node','/tmp/w/b/render.js','/tmp/w/b/jobs.json'],capture_output=True,text=True,cwd='/tmp/w/b',env=dict(os.environ,NODE_PATH=subprocess.run(['npm','root','-g'],capture_output=True,text=True).stdout.strip()))
        print(r.stdout,r.stderr[-500:])
