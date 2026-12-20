# -*- coding: utf-8 -*-
import os, sys, json, subprocess
from PIL import Image, ImageDraw
import lib, core, cards, mappe, voices, schermi, contenuto as c
from lib import font, FB, FR, BR, NOTTE, BLU, GIALLO, wrap_rich
LAV=core.LAV; OUT=core.OUT; S=cards.S
R='/home/user/Lezioni/'
def have(n): return os.path.exists(OUT+n+'.mp4') and not os.environ.get('FORCE')
# ---- pagine
def assign_pages():
    pages={'cover':1}; n=1
    order=[]
    def add(k):
        nonlocal n
        if k not in pages: n+=1; pages[k]=n
    for a in range(1,6):
        pk='P%d'%a; evs=schermi.PEZZI[pk][2]
        for ev in sorted(evs,key=lambda e:e[0]): add(ev[1])
        for mk in c.MAPPE_ORDINE[a]: add('map_'+mk)
    return pages
PAGES=assign_pages()
def cover(lit,cam):
    img=lib.base_white(1,None); d=ImageDraw.Draw(img)
    if cam: lib.cam_frame(img); d=ImageDraw.Draw(img)
    lib.text(d,(80,168),'SCIENZE UMANE  ·  VIDEOLEZIONE',font(FB,26),BLU,track=5,anchor='lm')
    y=215
    for ln in ['SISTEMI ECONOMICI','E POLITICI']:
        d.text((80,y),ln,font=font(BR,112),fill=NOTTE); y+=124
    d.rectangle((80,y+6,165,y+12),fill=BLU); y+=44
    items=[t for _,t in c.ARGS]
    lib.shadow(img,(80,y,1000,y+len(items)*74+84),r=24,off=(0,10),blur=20,alpha=40); d=ImageDraw.Draw(img)
    d.rounded_rectangle((80,y,1000,y+len(items)*74+84),24,fill=(255,255,255,255),outline=(224,228,236),width=2)
    lib.text(d,(112,y+36),'ARGOMENTI',font(FB,22),BLU,track=4,anchor='lm')
    yy=y+74
    for i,t in enumerate(items):
        on=(i==lit)
        if on: d.rounded_rectangle((100,yy-2,980,yy+64),16,outline=GIALLO,width=5)
        d.ellipse((124,yy+22,142,yy+40),fill=GIALLO if on else BLU)
        d.text((166,yy+31),t,font=font(FB,38),fill=NOTTE if (on or lit is None) else NOTTE,anchor='lm'); yy+=74
    return img
def build_cover():
    v=voices.info('COPERTINA'); D=0.7+v['dur']+1.0
    st=[(0,core.save_state(cover(None,False).convert('RGB'),'w_cover_nocam'))]
    a=core.piece('copertina',D,st,base='white',audio=[(cards.TRS,0,-6),(v['path'],0.7,0),(cards.TRS,D-0.9,-8)],fout=0.4)
    return a
def build_P(k):
    pk='P%d'%k; s,e,ev=schermi.PEZZI[pk]
    clip=core.prof_clip(pk,s,e); D=lib.dur(clip); st=[]
    for x in ev:
        t,key,lit=x[:3]; kw=x[3] if len(x)>3 else None
        v=schermi.SC[key]; img,o=lib.slide(v['title'],v['cards'],lit,PAGES[key],v['label'],kw or v['kw']); assert not o,(key,lit)
        st.append((t-s,core.save_state(img.convert('RGB'),f"w_{key}_{lit}_{'kw' if kw else ''}")))
    return core.piece(pk,D,st,base='white',cam=clip,audio=[(cards.TRS,0,-8)])
def build_P0():
    s,e=0.0,72.2
    clip=core.prof_clip('P0',s,e); D=lib.dur(clip)
    st=[(0,core.save_state(cover(None,True).convert('RGB'),'w_cover_cam_n')),(37,core.save_state(cover(0,True).convert('RGB'),'w_cover_cam_0')),
        (45,core.save_state(cover(None,True).convert('RGB'),'w_cover_cam_n')),(51,core.save_state(cover(4,True).convert('RGB'),'w_cover_cam_4'))]
    return core.piece('P0',D,st,base='white',cam=clip,audio=[],fin=0.3)
def transcode(src,name,vol=0):
    out=OUT+name+'.mp4'
    core.sh(['ffmpeg','-v','error','-y','-i',src,'-vf','fps=30,scale=1920:1080,format=yuv420p','-af',f'volume={vol}dB,aresample=48000,aformat=channel_layouts=stereo,alimiter=limit=0.85:level=disabled','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-movflags','+faststart',out]); return out
def run(name,fn):
    if have(name): print('ok',name,flush=True); return OUT+name+'.mp4'
    print('build',name,flush=True); r=fn(); return r if isinstance(r,str) else r[0]
def sequence():
    seq=[]
    seq.append(('sigla',lambda:transcode(R+'scambio/mazzotti/sigle/Sigla_Scienze_umane_15s.mp4','sigla')))
    seq.append(('copertina',build_cover)); seq.append(('P0',build_P0))
    for k,t in c.ARGS:
        seq.append((f'titolo{k}',lambda k=k,t=t:cards.title_card(k,t)))
        seq.append((f'P{k}',lambda k=k:build_P(k)))
        seq.append((f'approf{k}',lambda k=k:cards.approf(k)))
        for mk in c.MAPPE_ORDINE[k]:
            seq.append((f'mappa_{mk}',lambda mk=mk:mappe.mappa(mk,PAGES['map_'+mk])))
        seq.append((f'pillola{k}',lambda k=k:cards.pillola(k)))
        seq.append((f'quiz{k}',lambda k=k:cards.quiz(k)))
    seq+= [('glossario',cards.gloss),('ripasso',cards.ripasso),('verifica',cards.verifica),
           ('finale5',lambda:transcode(R+'kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4','finale5')),
           ('compiti_intro',cards.compiti_intro),('compiti',cards.compiti)]
    return seq
if __name__=='__main__':
    only=sys.argv[1:] 
    for name,fn in sequence():
        if only and name not in only: continue
        run(name,fn)
