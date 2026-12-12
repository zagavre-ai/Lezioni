# -*- coding: utf-8 -*-
import json, os, subprocess, sys, shutil
from core import Browser, fa, FPS, frame_times, scrivi_concat
import pezzi as PZ
from slides_prof import ARGN
from ordine import PAG
MATERIA="Chimica applicata e nobilitazione dei materiali per i prodotti della moda"
R=json.load(open('slides_prof.json'))['R']
P=PZ.costruisci()
CIRC=dict(x=1505,y=100)  # posizione del tondo (290 px con anello): tondo 280 dentro
ABSP=os.path.abspath
def sh(c,**k): return subprocess.run(c,check=True,**k)
def dati_slide(nome,k,slide,start,dur,ultimo,pagina,f):
    p=P[nome]; cards=slide['cards']
    lab=ARGN[p['arg']].upper()
    cd=[]
    for j,c in enumerate(cards):
        t0=round(c['to']-start,2)
        t1=round((cards[j+1]['to']-start) if j+1<len(cards) else dur+1,2)
        cd.append({'html':c['html'],'t0':max(0.2,t0),'t1':t1})
    kw=[];kwt=[]
    for j,c in enumerate(cards):
        for q in sorted(c['kw'],key=lambda s:0 if '=' in s else 1):
            if q not in kw and len(kw)<5: kw.append(q); kwt.append(cd[j]['t0']+0.2)
    d={'label':lab,'foot':f'{MATERIA} · Pagina {pagina}','cards':cd,'kw':kw,'kwt':kwt,'fade_out':None if ultimo else round(dur-0.3,2),'imgs':[],'fig':False}
    ids=[c['i'] for c in cards]
    if 38 in ids:
        d['fig']=True; d['imgs']=[{'src':'file://'+ABSP('img_proc/elica_alfa.png'),'x':960,'y':130,'w':330,'h':797,'t':cd[0]['t0']+0.2,'cap':'Forma α (ad elica)'}]
    if 39 in ids:
        d['imgs']=[{'src':'file://'+ABSP('img_proc/foglio_beta.png'),'x':60,'y':520,'w':1290,'h':297,'t':cd[0]['t0']+0.3,'cap':'Forma β (a foglio pieghettato)'}]
    return d
def piani_slide(nome):
    r=R[nome]; p=P[nome]; f,dur=PZ.mappa_tempo(p['iv']); dur=fa(dur)
    sl=[]
    for s in r['slides']: sl.append({'cards':s['cards'],'start':None,'fig':False})
    # slide solo-immagini (D1b): dopo la slide con la card 40, da src 920.4
    if nome=='D1b':
        idx=[i for i,s in enumerate(sl) if any(c['i']==40 for c in s['cards'])][0]
        sl.insert(idx+1,{'cards':[],'start':round(f(920.4),2),'fig':True})
    for i,s in enumerate(sl):
        if s['start'] is None: s['start']=0.0 if i==0 else round(s['cards'][0]['to']-0.35,2)
    return sl,dur
def render_frames(nome,pag0,wd):
    sl,dur=piani_slide(nome); os.makedirs(wd,exist_ok=True)
    f,_=PZ.mappa_tempo(P[nome]['iv'])
    frames=[]
    with Browser() as B:
        B.load('scene/slide.html')
        for k,s in enumerate(sl):
            end=sl[k+1]['start'] if k+1<len(sl) else dur
            sd=round(end-s['start'],3); ultimo=(k+1==len(sl))
            if s['fig']:
                d={'label':ARGN[P[nome]['arg']].upper(),'foot':f'{MATERIA} · Pagina {pag0+k}','cards':[],'kw':['Forma α','Forma β'],'kwt':[0.3,0.3],'fade_out':None if ultimo else round(sd-0.3,2),'fig':False,
                   'imgs':[{'src':'file://'+ABSP('img_proc/elica_alfa.png'),'x':150,'y':130,'w':330,'h':797,'t':0.3,'cap':'Forma α (ad elica)'},{'src':'file://'+ABSP('img_proc/foglio_beta.png'),'x':560,'y':330,'w':820,'h':189,'t':0.8,'cap':'Forma β (a foglio pieghettato)'}]}
            else: d=dati_slide(nome,k,s,s['start'],sd,ultimo,pag0+k,f)
            B.pg.evaluate("d=>setData(d)",d)
            ev=[0.0]+[c['t0'] for c in d['cards']]+[t+0.0 for t in d['kwt']]+[i['t'] for i in d['imgs']]
            if d['fade_out'] is not None: ev.append(d['fade_out']-0.1)
            ts=frame_times(ev,sd,pre=0.05,post=0.8)
            for t in ts:
                fn=f'{wd}/s{k:02d}_{int(round(t*FPS)):05d}.png'
                if not os.path.exists(fn):
                    B.pg.evaluate(f"render({t})"); B.pg.screenshot(path=fn)
                frames.append((s['start']+t,fn))
    frames.sort(key=lambda x:x[0])
    # elimina duplicati di istante
    uniq=[];
    for t,fn in frames:
        if uniq and abs(uniq[-1][0]-t)<1e-6: uniq[-1]=(t,fn)
        else: uniq.append((t,fn))
    scrivi_concat(uniq,dur,f'{wd}/lista.txt')
    return dur
def monta(nome,pag0,wd='out'):
    wd=f'{wd}/{nome}'; dur=render_frames(nome,pag0,wd)
    iv=P[nome]['iv']; n=len(iv)
    vf=[];af=[]
    for k,(a,b) in enumerate(iv):
        vf.append(f"[1:v]trim=start={a:.5f}:end={b:.5f},setpts=PTS-STARTPTS[v{k}]")
        af.append(f"[2:a]atrim=start={a:.5f}:end={b:.5f},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={b-a-0.012:.5f}:d=0.012[a{k}]")
    cv=''.join(f'[v{k}]' for k in range(n)); ca=''.join(f'[a{k}]' for k in range(n))
    fc=';'.join(vf+af)
    fc+=f";{cv}concat=n={n}:v=1:a=0[vc];{ca}concat=n={n}:v=0:a=1[ac]"
    fc+=";[vc]crop=62:62:779:406,scale=280:280:flags=lanczos,unsharp=5:5:0.7:5:5:0,eq=contrast=1.05:saturation=1.08:gamma=1.03,format=rgba[cc];[3:v]format=gray[mk];[cc][mk]alphamerge[circ]"
    fc+=f";[0:v]format=yuv420p,fps=30[sl];[sl][circ]overlay=x={CIRC['x']+5}:y={CIRC['y']+5}:shortest=0:eof_action=pass,fade=t=in:st=0:d=0.3:color=white,fade=t=out:st={dur-0.3:.3f}:d=0.3:color=white,trim=duration={dur:.4f}[vo]"
    fc+=f";[ac]pan=stereo|c0=c0|c1=c0,atrim=duration={dur:.4f}[ao]"
    out=f'{wd}/pezzo.mp4'
    cmd=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{wd}/lista.txt','-i','src.mp4','-i','pulita.wav','-loop','1','-i','img_proc/maschera_tondo.png','-filter_complex',fc,'-map','[vo]','-map','[ao]',
         '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-t',f'{dur:.4f}',out]
    sh(cmd); print(nome,'ok',dur,out)
    return out,dur
if __name__=='__main__':
    nome=sys.argv[1]; monta(nome,PAG[nome])
