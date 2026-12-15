import json,sys,os,subprocess
from multiprocessing import Pool
sys.path.insert(0,'/home/user/w/prod')
import engine
from PIL import Image
W='/home/user/w/';O=W+'out/';os.makedirs(O,exist_ok=True)
pl=json.load(open(W+'prod/plan.json'))
def pages():
    """numero pagina di ogni slide D: Parte1 = argomenti 1-6, Parte2 = 7-10"""
    pg={};n=0
    for part,rng in ((1,range(1,7)),(2,range(7,11))):
        n=1 if part==1 else 2   # P1: COV=1 ; P2: COV=1,RCP=2
        for a in rng:
            n+=1 # T
            d=pl['D'][a-1]
            for j in range(len(d['slides'])):
                n+=1;pg[(a,j)]=n
            n+=3 # AN,P,Q
    return pg
PG=pages()
def job(a_j):
    a,j=a_j;d=pl['D'][a-1];s=d['slides'][j]
    out=f'{O}D{a}_{j}.mp4'
    cards=[dict(c) for c in s['cards']]
    import re
    for c in cards:
        c['text']=re.sub(r'\s+[-–]\s+(?=[A-Za-z0-9])','<br>– ',c['text'])
    for c in cards:
        if c.get('img'):
            im=Image.open(W+'prod/'+c['img']);c['iw'],c['ih']=im.size;c['img']='file://'+W+'prod/'+c['img']
    P={'titolo':d['titolo'],'cards':cards,'materia':pl['MAT']+' · '+pl['MAT_B'],'materia_breve':pl['MAT_B'],'pagina':PG[(a,j)],'prof':True}
    w=[c['wide'] for c in cards if c.get('wide')]
    if w:P['wide']='file://'+W+'prod/'+w[0]
    T=s['end']-s['start']
    json.dump({'html':'slide.html','P':P,'T':T},open(out.replace('.mp4','.spec.json'),'w'),ensure_ascii=False)
    if os.path.exists(out+'.ok'):return out
    engine.render_scene(W+'prod/html/slide.html',P,T,[0]+[c['t'] for c in cards],out)
    open(out+'.ok','w').write('1');return out
if __name__=='__main__':
    jobs=[(d['arg'],j) for d in pl['D'] for j in range(len(d['slides']))]
    if len(sys.argv)>1:jobs=jobs[:int(sys.argv[1])]
    with Pool(3) as p:
        for r in p.imap_unordered(job,jobs):print('ok',r,flush=True)
