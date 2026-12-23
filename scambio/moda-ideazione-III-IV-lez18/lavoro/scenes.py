import sys,os,json,re
sys.path.insert(0,'/tmp/claude-0/s/859877325679/scratchpad/w')
import voci,kore,maps,render,plan
import contenuti as C
W='/tmp/claude-0/s/859877325679/scratchpad/w/'
SU='/home/user/Lezioni/kit/suoni/'
IMG=W+'img/'
def foot(e): return C.MAT+' · Pagina %d'%plan.PS[str(e)]
def vox(name,lead,g=0): return dict(f=kore.VOX+name+'.wav',t=lead,fi=0.03,fo=0.04,g=g,d=kore.wav_dur(kore.VOX+name+'.wav'))
def jing(n,t,g=-4): return dict(f=SU+n+'.wav',t=t,g=g,fi=0,fo=0.05,d=kore.wav_dur(SU+n+'.wav'))
SIL=dict(f=W+'silence.wav',t=0,d=900,fi=0,fo=0)
def out(name): return W+'pz/'+name+'.mkv'
def done(o): return os.path.exists(o+'.ok')
def fin(o,r): open(o+'.ok','w').write(str(r))
def imgpath(n):
    for ext in ('.png','.jpg'):
        for d in (kore.W+'img_master/',IMG):
            if os.path.exists(d+n+ext): return d+n+ext
    return None
def placeholder_img(n):
    p=IMG+'ph_'+n+'.png'
    if not os.path.exists(p):
        from PIL import Image,ImageDraw
        im=Image.new('RGB',(1376,768),'#F4F6FA');d=ImageDraw.Draw(im);d.rectangle((10,10,1365,757),outline='#CBD5E1',width=6);d.text((60,60),'ACQUERELLO '+n+' (segnaposto)',fill='#2060AF');im.save(p)
    return p
def pic(n):
    return imgpath(n) or placeholder_img(n)
def pic_size(p):
    from PIL import Image
    return Image.open(p).size
def title(n):
    o=out(f'T{n}')
    if done(o): return o
    d=dict(kicker='ARGOMENTO',title=C.TOP[n],lines=[],foot='')
    r=render.render_scene('dark.html',d,4.7,o,audio=[SIL,jing('titolo',0.1,-3)]);fin(o,r);return o
def quiz(n):
    o=out(f'Q{n}')
    if done(o): return o
    d=dict(kicker='QUIZ',title='Mettiti alla prova',sub="5 domande · per continuare serve almeno l'80%",lines=[],foot='')
    r=render.render_scene('dark.html',d,3.6,o,audio=[SIL,jing('quiz',0.5,-2)],fade=(0.2,0.2));fin(o,r);return o
def pillola(n):
    o=out(f'R{n}');name=f'R{n}_PILLOLA'
    if done(o): return o
    S=kore.split_sents(voci.V[name]);vt,dv=kore.align(name,voci.V[name]);lead=1.2
    L=[dict(html=C.R[n][i],t=lead+vt[i][0],t1=lead+vt[i][1]+0.2) for i in range(len(S))]
    d=dict(kicker='RIPASSO',title=C.TOP[n],lines=L,foot=foot(('R',n)),lines_y=370,gap=18)
    dur=lead+dv+1.6
    r=render.render_scene('dark.html',d,dur,o,audio=[SIL,jing('repaso',0.1,-4),vox(name,lead)]);fin(o,r);return o
def mappa(n):
    o=out(f'M{n}');name=f'M{n}_MAPPA'
    if done(o): return o
    vt,dv=kore.align(name,voci.V[name]);lead=1.2
    vt=[(a+lead,b+lead) for a,b in vt]
    d,end=maps.build(n,vt);d['foot']=foot(('M',n))
    dur=end+4.0   # la mappa intera resta ferma 4 s
    r=render.render_scene('light.html',d,dur,o,audio=[SIL,jing('trans',0,-12),vox(name,lead)]);fin(o,r);return o
def appro(name):
    o=out(name)
    if done(o): return o
    tit,img,chips=C.A[name];S=kore.split_sents(voci.V[name]);vt,dv=kore.align(name,voci.V[name]);lead=1.2
    p=pic(img);w,h=pic_size(p);bw,bh=760,880;r_=min(bw/w,bh/h);iw,ih=w*r_,h*r_
    items=[dict(html='APPROFONDIMENTO',cls='',x=60,y=104,t=0.2,noslide=1,style='font:700 24px FigB;letter-spacing:.14em;color:#C2410C'),
           dict(html=tit,cls='',x=60,y=150,w=1000,t=lead+vt[0][0]-0.1,noslide=1,style='font:800 58px/1.12 Bri;color:#0B1530'),
           dict(img=p,x=1060+(bw-iw)/2,y=110+(bh-ih)/2,w=iw,h=ih,t=0.3,d=0.8,kb=dv+lead,noslide=1)]
    y=400
    for k,(si,tx) in enumerate(chips):
        t0=lead+vt[si][0];t1=lead+vt[min(si+1,len(S)-1)][0]-0.05 if k+1<len(chips) and chips[k+1][0]==si+1 else lead+vt[si][1]+0.6
        items.append(dict(html=tx,cls='card2',x=60,y=y,w=960,t=t0-0.1,t1=t1,hl=1));y+=190
    last=lead+vt[-1][0]
    items.append(dict(html='Torniamo dalla professoressa',cls='',x=60,y=900,w=1000,t=last,noslide=1,style='font:800 46px Bri;color:#2060AF'))
    d=dict(kicker='APPROFONDIMENTO',foot=foot(('A',name)),items=items)
    dur=lead+dv+1.5
    r=render.render_scene('light.html',d,dur,o,audio=[SIL,jing('trans',0,-12),vox(name,lead),dict(jing('trans',dur-1.7,-12),d=1.7,fo=0.3)]);fin(o,r);return o
def cover():
    o=out('COVER')
    if done(o): return o
    name='P1_BENVENUTO';S=kore.split_sents(voci.V[name]);vt,dv=kore.align(name,voci.V[name]);lead=1.0
    p=pic('IMG_COVER_DAMA');w,h=pic_size(p);bw,bh=520,900;r_=min(bw/w,bh/h)
    items=[dict(html=C.MAT.upper(),x=100,y=170,w=1300,t=0.3,noslide=1,style='font:700 26px FigB;letter-spacing:.14em;color:#2060AF'),
           dict(html=C.TIT,x=100,y=215,w=1300,t=0.6,noslide=1,style='font:800 132px/1.05 Bri;color:#0B1530'),
           dict(html='Tecnico Sistema Moda · III e IV anno',x=100,y=395,w=1300,t=0.9,noslide=1,style='font:600 38px FigS;color:#2060AF'),
           dict(img=p,x=1330+(bw-w*r_)/2,y=90+(bh-h*r_)/2,w=w*r_,h=h*r_,t=0.5,d=1.0,kb=dv+lead,noslide=1)]
    ts=[lead+vt[1][0]+0.2*i for i in range(5)]
    spread=(vt[2][1]-vt[1][0])/5
    for i,n in enumerate(range(1,6)):
        t0=lead+vt[1][0]+spread*i
        items.append(dict(html='<span style="display:inline-flex;width:56px;height:56px;border:3px solid #0B1530;border-radius:50%;align-items:center;justify-content:center;font:600 32px Fig;margin-right:18px">%d</span>%s'%(n,C.TOP[n]),x=100,y=520+i*84,w=1200,t=t0,noslide=1,style='font:400 40px Fig;color:#0B1530;display:flex;align-items:center'))
    d=dict(kicker='',foot='',items=items)
    r=render.render_scene('light.html',d,lead+dv+1.8,o,audio=[SIL,jing('trans',0,-12),vox(name,lead)]);fin(o,r);return o
def glossario():
    o=out('G')
    if done(o): return o
    name='G_GLOSSARIO';vt,dv=kore.align(name,voci.V[name]);lead=1.2
    items=[dict(html='GLOSSARIO',x=60,y=104,t=0.2,noslide=1,style='font:700 24px FigB;letter-spacing:.14em;color:#C2410C')]
    for i,(tm,df) in enumerate(C.GL):
        col,row=divmod(i,5);t0=lead+vt[i+1][0];t1=lead+vt[i+1][1]+0.2
        items.append(dict(html='<b>%s</b>: %s'%(tm,df),cls='card2',x=60+col*930,y=150+row*172,w=900,h=156,t=t0-0.1,t1=t1,hl=1,style='font:400 31px/1.3 Fig;padding:14px 24px;display:flex;align-items:center'))
    d=dict(kicker='',foot=foot(('G',)),items=items)
    r=render.render_scene('light.html',d,lead+dv+1.5,o,audio=[SIL,jing('trans',0,-12),vox(name,lead)]);fin(o,r);return o
def riepilogo():
    o=out('RF');name='RF_RIPASSO'
    if done(o): return o
    vt,dv=kore.align(name,voci.V[name]);lead=1.2;grp=[(1,2),(3,3),(4,4),(5,5),(6,6)]
    L=[dict(html='<b>%d</b> · %s'%(i+1,C.RF[i]),t=lead+vt[a][0],t1=lead+vt[b][1]+0.2) for i,(a,b) in enumerate(grp)]
    d=dict(kicker='RIPASSO FINALE',title=C.TIT,lines=L,foot=foot(('RF',)),lines_y=360,gap=22)
    r=render.render_scene('dark.html',d,lead+dv+1.8,o,audio=[SIL,jing('repaso',0.1,-4),vox(name,lead)]);fin(o,r);return o
def mappa_finale():
    o=out('MF');name='MF_MAPPA'
    if done(o): return o
    vt,dv=kore.align(name,voci.V[name]);lead=1.2;vt=[(a+lead,b+lead) for a,b in vt]
    items=[dict(html=C.TIT,cls='bx c pes',x=560,y=190,w=800,h=120,t=vt[0][0]-0.1,t1=vt[0][1],hl=1),dict(html='La mappa della lezione',x=60,y=96,t=0.2,noslide=1,style='font:800 40px Bri;color:#2060AF')]
    edges=[];xs=[(60,420),(540,420),(1020,420),(300,680),(780,680)]
    for i in range(5):
        x,y=xs[i];t=vt[i+1]
        w=560 if i<3 else 560
        if i>=3: x=[330,1020][i-3]
        xs[i]=(x,y)
        items.append(dict(html=C.TOP[i+1],cls='bx c pag',x=x,y=y,w=w if i<3 else 560,h=130,t=t[0]-0.1,t1=t[1]+0.1,hl=1))
        edges.append(dict(pts=[[960,310],[960,370],[x+(w if i<3 else 560)//2,370],[x+(w if i<3 else 560)//2,y]],t=t[0]-0.4,d=0.6))
    d=dict(kicker='MAPPA · '+C.TIT.upper(),legend=True,foot=foot(('MF',)),items=items,edges=edges)
    r=render.render_scene('light.html',d,max(t[1] for t in vt)+4.0,o,audio=[SIL,jing('trans',0,-12),vox(name,lead)]);fin(o,r);return o
def verifica_intro():
    o=out('V')
    if done(o): return o
    d=dict(kicker='VERIFICA DI SBARRAMENTO',title=C.TIT,sub="10 domande · per superarla serve almeno l'80%",lines=[],foot='')
    r=render.render_scene('dark.html',d,4.0,o,audio=[SIL,jing('quiz',0.5,-2)],fade=(0.2,0.2));fin(o,r);return o
def compiti_intro():
    o=out('CI')
    if done(o): return o
    d=dict(kicker='',title='Compiti',sub='',lines=[],foot='')
    r=render.render_scene('dark.html',d,3.5,o,audio=[SIL,jing('titolo',0.1,-3)],fade=(0.2,0.2));fin(o,r);return o
def compiti():
    o=out('C');name='C_COMPITI'
    if done(o): return o
    vt,dv=kore.align(name,voci.V[name]);lead=1.0
    # due schermate: compiti 1-3, poi 4-5 + frase finale
    items=[dict(html='COMPITI',x=60,y=104,t=0.2,noslide=1,style='font:700 24px FigB;letter-spacing:.14em;color:#C2410C')]
    t_split=lead+vt[3][0]-0.3
    ys=[150,150,150,150,150]
    # schermata A: 1..3 ; schermata B: 4..5
    def est(t): import math;return math.ceil(len(t)/58)*48+50
    y=150
    for i in (0,1,2):
        items.append(dict(html=C.COMPITI[i],cls='card2',x=60,y=y,w=1800,t=lead+vt[i][0]-0.1,t1=lead+vt[i][1]+0.2,hl=1,out=1,style='font:400 36px/1.4 Fig'));y+=est(C.COMPITI[i])+20
    # B
    y=150
    for i in (3,4):
        items.append(dict(html=C.COMPITI[i],cls='card2',x=60,y=y,w=1800,t=lead+vt[i][0]-0.1,t1=lead+vt[i][1]+0.2,hl=1,style='font:400 36px/1.4 Fig'));y+=est(C.COMPITI[i])+20
    items.append(dict(html="Svolgi i compiti qui sotto e premi <b>Consegna</b>: arrivano al docente nel tuo quaderno dei compiti",cls='',x=60,y=y+30,w=1800,t=lead+vt[5][0]-0.1,noslide=1,style='font:700 40px/1.3 FigB;color:#2060AF'))
    # le 3 prime escono quando comincia la 4a
    for it in items[1:4]: it['out']=1;it['t1']=t_split
    d=dict(kicker='',foot=foot(('C',)),items=items)
    r=render.render_scene('light.html',d,lead+dv+3.0,o,audio=[SIL,jing('trans',0,-12),vox(name,lead)]);fin(o,r);return o
def spiegone():
    o=out('S');name='S_SPIEGONE'
    if done(o): return o
    import subprocess
    S_=kore.split_sents(voci.V[name]);vt,dv=kore.align(name,voci.V[name]);lead=1.2
    sec=[(1,4),(5,7),(8,11)];tops=[1,2,3];ims=[]
    for n in tops:
        p=IMG+f'mapfr{n}.png'
        if not os.path.exists(p): subprocess.run(['ffmpeg','-v','error','-y','-sseof','-2.5','-i',out(f'M{n}'),'-frames:v','1',p],check=True)
        ims.append(p)
    items=[dict(html='RIPASSO DELLA PARTE PRECEDENTE',x=60,y=104,t=0.2,noslide=1,style='font:700 24px FigB;letter-spacing:.14em;color:#C2410C'),
           dict(html='Prima di continuare',x=60,y=150,w=1000,t=lead+vt[0][0]-0.1,noslide=1,style='font:800 58px/1.12 Bri;color:#0B1530')]
    for (a,b),n,p in zip(sec,tops,ims):
        t0=lead+vt[a][0]-0.2;t1=lead+vt[min(b+1,len(S_)-1)][0]-0.1
        items.append(dict(html=C.TOP[n],x=60,y=250,w=1000,t=t0,t1=t1,out=1,noslide=1,style='font:800 44px/1.15 Bri;color:#2060AF'))
        items.append(dict(img=p,x=1000,y=150,w=860,h=484,t=t0,t1=t1,out=1,d=0.6,noslide=1))
        y=340
        for i in range(a,b+1):
            ti=lead+vt[i][0];t1c=t1 if i==b else lead+vt[i+1][0]-0.05
            items.append(dict(html=C.SP[i],cls='card2',x=60,y=y,w=900,t=ti-0.1,t1=(lead+vt[i+1][0]-0.05) if i<b else lead+vt[i][1]+0.4,t2=t1,out=1,hl=1))
            y+=150
    d=dict(kicker='',foot=foot(('S',)),items=items)
    r=render.render_scene('light.html',d,lead+dv+1.2,o,audio=[SIL,jing('trans',0,-12),vox(name,lead)]);fin(o,r);return o
