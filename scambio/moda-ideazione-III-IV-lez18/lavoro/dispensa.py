import sys,os,json,glob,io
sys.path.insert(0,'/tmp/claude-0/s/859877325679/scratchpad/w')
import render,plan,scenes as S,contenuti as C
from playwright.sync_api import sync_playwright
from PIL import Image
W=S.W;OUT=W+'disp/';os.makedirs(OUT,exist_ok=True)
CAP=[]   # (sezione, html, data, dur)
def fake(html,data,dur,out,**k):
    CAP.append((os.path.basename(out)[:-4],html,data,dur));return (0,0)
render.render_scene=fake;S.done=lambda o:False;S.fin=lambda o,r:None
S.cover();S.glossario();S.riepilogo();S.mappa_finale();S.spiegone();S.compiti()
for n in range(1,6): S.mappa(n);S.pillola(n)
for a in ['A1_COTONI','A1B_WATTEAU','A2_ROCOCO','A3_NEOCLASSICO','A3B_BAUTA','A4_SANSCULOTTES','A5_CONSOLATO']: S.appro(a)
sc=json.load(open(W+'scene_prof.json'))
for i in range(12):
    d=sc[str(i)];p0=plan.PS[str(('P',i))]
    for k,s in enumerate(d['slides']): s['page']=p0+k
    CAP.append(('P%d'%i,'prof.html',d,d.get('dur',0)))
def times(name,html,d,dur):
    if html=='prof.html': return [(s['t1']-0.4,s['page']) for s in d['slides']]
    ts=set()
    for it in d.get('items',[]):
        te=it.get('t2',it.get('t1')) if it.get('out') else None
        if te and te<dur-0.5: ts.add(round(te-0.15,2))
    ts.add(round(dur-0.6,2));pg=plan.PS.get(str(plan.key[name]))if hasattr(plan,'key') else None
    return [(t,None) for t in sorted(ts)]
KEY={'COVER':('cover',),'G':('G',),'RF':('RF',),'MF':('MF',),'S':('S',),'C':('C',)}
def pagekey(name):
    if name in KEY:return KEY[name]
    if name[0] in 'MR' and name[1:].isdigit():return (name[0],int(name[1:]))
    return ('A',name)
shots=[];ORD=[]
for e in plan.ALL:
    t=e[0]
    if t=='P': nm='P%d'%e[1]
    elif t=='A': nm=e[1]
    elif t in('M','R'): nm='%s%d'%(t,e[1])
    elif t=='cover': nm='COVER'
    elif t in('G','RF','MF','S','C'): nm=t
    else: continue
    ORD.append(nm)
cm={c[0]:c for c in CAP}
_,h,d,dur=cm['COVER']
it=[i for i in d['items'] if ('img' in i) or (i.get('html') in (C.MAT.upper(),C.TIT))]
for i in it: i['t']=0.1
cm['COVERD']=('COVERD',h,dict(d,items=it),3.0)
itm=it+[dict(html='MAPPE',x=100,y=390,w=1300,t=0.1,noslide=1,style='font:800 60px Bri;color:#C2410C')]
cm['COVERM']=('COVERM',h,dict(d,items=itm),3.0)
ORD.insert(0,'COVERD');ORD.remove('COVER');ORD.append('COVERM')
pdfp=[];maps=[]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path=render.EXE,args=['--no-sandbox','--allow-file-access-from-files']);pg=br.new_page(viewport={'width':1920,'height':1080})
    cur=None
    for nm in ORD:
        _,html,d,dur=cm[nm]
        pg.goto('file://'+W+'scene/'+html);pg.wait_for_timeout(300);cur=html
        pg.evaluate('setData(%s)'%json.dumps(d));pg.wait_for_timeout(700);pg.evaluate('document.fonts.ready.then(()=>1)');pg.evaluate('typeof relayout==="function"&&relayout()');pg.wait_for_timeout(200)
        for k,(t,_) in enumerate(times(nm,html,d,dur)):
            pg.evaluate('render(%f)'%t);pg.wait_for_timeout(120)
            f=OUT+'%s_%d.png'%(nm,k);pg.screenshot(path=f)
            if html=='prof.html':
                import subprocess;a0=json.load(open(W+'piano.json'))['pezzi'][int(nm[1:])]['a']
                tm=a0+(t if k==0 else t)-0.0;sl=d['slides'][k];tm=a0+(sl['t0']+sl['t1'])/2
                subprocess.run(['ffmpeg','-v','error','-y','-ss','%.3f'%tm,'-i',W+'prof_circ.mp4','-frames:v','1',W+'cf.png'],check=True)
                base=Image.open(f).convert('RGB');cf=Image.open(W+'cf.png').convert('RGB').resize((270,270));mk=Image.open(W+'mask270.png').convert('L').resize((270,270))
                base.paste(cf,(1560,120),mk);base.save(f)
            tx=pg.evaluate('document.body.innerText')
            pdfp.append((nm,f,tx))
            if nm[0]=='M' and nm[1:].isdigit() or nm=='MF': maps.append((nm,f,tx))
    br.close()
json.dump(dict(pages=pdfp,maps=maps),open(W+'disp.json','w'))
print(len(pdfp),'pagine',len(maps),'mappe')
