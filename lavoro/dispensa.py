# -*- coding: utf-8 -*-
from post import *
from reportlab.lib.pagesizes import A4, landscape
PW,PH=landscape(A4)
def frame(t,out):
    subprocess.run(['ffmpeg','-v','error','-y','-ss','%.2f'%t,'-i',WD+'finale.mp4','-frames:v','1','-q:v','2',out],check=True); return out
def page(c,img,texts):
    h=PW*9/16; y=(PH-h)/2
    c.drawImage(ImageReader(img),0,y,PW,h)
    t=c.beginText(20,PH-20); t.setTextRenderMode(3); t.setFont('Helvetica',8)
    for l in texts: t.textLine(l[:150])
    c.drawText(t); c.showPage()
def build():
    tl=json.load(open(WD+'timeline_clips.json')); T={x['nome']:x for x in tl}
    pages=[]  # (png, [testi])
    # copertina: solo materia e titolo
    cv=Image.open(WD+'png/cover_empty.png').convert('RGBA'); cv.alpha_composite(Image.open(WD+'png/cover_title.png')); cvp=WD+'png/disp_cover.png'; cv.convert('RGB').save(cvp)
    pages.append((cvp,['Psicologia',spec.TITOLO]))
    fr=WD+'png/df_'; n=0
    def add(t,texts):
        nonlocal n; n+=1; pages.append((frame(t,fr+'%02d.jpg'%n),texts))
    c=T['Di cosa parliamo']; add(c['t0']+c['t1']-c['t0']-2.0,['Di cosa parliamo']+spec.ARGS)
    for k in (1,2,3,4):
        add(T['Argomento %d · titolo'%k]['t0']+2.5,['Argomento %d'%k,spec.ARGS_TITOLO[k-1]])
        key='A%d'%k; c=T['Argomento %d · docente'%k]; t0s,t1s=spec.PIECES[key]; t0=t0s-0.25; t1=t1s+0.3
        r,_=kept_ranges(t0,t1); m=mapper(r)
        # schermate come nel video (stesso split)
        probe_im=new(); pd=ImageDraw.Draw(probe_im)
        def probe(cards): return 290+sum(card_h(pd,x)+22 for x in cards)<=965
        for (title,cards,kw,ts,te,lits) in spec.SCREENS[key]:
            for (cc,l,a,b) in split_screen(cards,lits,ts,te,probe):
                # al momento dell'ultima card accesa della schermata
                tt=max(a+1,(l[-1][1]+min(l[-1][2],b))/2) if l else (a+b)/2
                add(c['t0']+m(min(tt,t1-0.5)),[title]+cc+kw)
        c=T['Argomento %d · approfondimento'%k]; add(c['t1']-1.8,['Approfondimento']+sents('A%d_APPROF'%k))
        shutil.copy(WD+'png/map%d_final.png'%k,WD+'png/map%d_disp.jpg'%k) if False else None
        mp=WD+'png/map%d_final.png'%k; pages.append((mp,[MAPS[k]['titolo']]+[v[4] for v in MAPS[k]['nodes'].values()]))
        c=T['Argomento %d · ripasso'%k]; add(c['t1']-1.8,['Pillola di ripasso']+spec.PILLOLE[k])
    c=T['Glossario']; 
    for j,fr_ in enumerate((0.34,0.67,0.97)): add(c['t0']+(c['t1']-c['t0'])*fr_,['Glossario']+['%s: %s'%x for x in spec.GLOSS[j]])
    c=T['Ripasso finale']; add(c['t1']-1.8,['Ripasso finale']+spec.RIPASSO)
    c=T['Compiti del docente']; add(c['t1']-1.8,['Compiti']+spec.COMPITI)
    cdoc=rl.Canvas(R+'Dispensa_Psicologia_Lez13.pdf',pagesize=landscape(A4)); cdoc.setTitle('Psicologia · '+spec.TITOLO)
    for im,tx in pages: page(cdoc,im,tx)
    cdoc.save()
    # mappe
    cm=rl.Canvas(R+'Mappe_Psicologia_Lez13.pdf',pagesize=landscape(A4)); cm.setTitle('Mappe · Psicologia · '+spec.TITOLO)
    mc=Image.open(WD+'png/cover_empty.png').convert('RGBA'); mc.alpha_composite(Image.open(WD+'png/cover_title.png'))
    d=ImageDraw.Draw(mc); d.text((80,190),'MAPPE',font=F('bri',64),fill=YEL if False else NAVY)
    mcp=WD+'png/mappe_cover.png'; mc.convert('RGB').save(mcp); page(cm,mcp,['MAPPE','Psicologia',spec.TITOLO])
    for k in (1,2,3,4): page(cm,WD+'png/map%d_final.png'%k,[MAPS[k]['titolo']]+[v[4] for v in MAPS[k]['nodes'].values()])
    cm.save()
    print(len(pages),'pagine dispensa')
if __name__=='__main__': build()
