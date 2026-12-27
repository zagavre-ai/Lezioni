import sys,os,json,subprocess
sys.path.insert(0,'/home/user/work/b')
from scena2 import *
from contenuti import *
from fig_tubo import build
PI=W+'p1/'; PC=PI+'pezzi/'; os.makedirs(PC,exist_ok=True)
FINAL_VOX=os.environ.get('VOX_FINALE')=='1'
FPS=20 if FINAL_VOX else 6
KIT_S='/home/user/Lezioni/kit/sigle/'
def sh(c): subprocess.run(c,check=True)
def done(f): return os.path.exists(f) and os.path.exists(f+'.ok')
def mark(f): open(f+'.ok','w').write('1')
TESTI={}
for t in T:
    n=t['n']; TESTI[f'AN_{n}']=t['an']; TESTI[f'RIP_{n}']=t['rip'][1]
    for i,(s,v) in enumerate(t['p'],1): TESTI[f'P_{n}_{i}']=v
for k,(a,v,s) in enumerate(GLOS1,1): TESTI[f'GLO1_{k}']=f'{a}. {v}'
for k,(a,v,s) in enumerate(GLOS2,1): TESTI[f'GLO2_{k}']=f'{a}. {v}'
TESTI['COV_BENVENUTO']=COV
TESTI['FIG_1_DIETRO']='x '*150; TESTI['FIG_1_DAVANTI']='x '*110
def scena(nome,props,voci,**kw):
    out=PI+nome+'.mp4'
    final_ok = FINAL_VOX or not voci   # senza voci reali, i pezzi con voci sono bozze
    if done(out) and (final_ok or os.path.exists(out+'.bozza')): return out
    props=dict(props); props['materia']=MATERIA
    d=fai(props,voci,out,testi=TESTI,fps=(20 if (final_ok) else 6),**kw)
    mark(out)
    if not final_ok: open(out+'.bozza','w').write('1')
    return out
def finish(src,dst,primo=False):
    if done(dst): return dst
    D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
    tot=D+0.8
    vf=f'tpad=start_duration=0.4:start_mode=clone:stop_duration=0.4:stop_mode=clone,fade=t=in:st=0:d=0.35,fade=t=out:st={tot-0.35:.3f}:d=0.35,fps=30,format=yuv420p'
    fc=f'[0:a]aformat=channel_layouts=stereo,aresample=48000,adelay=400|400,apad=pad_dur=0.5,atrim=0:{tot:.3f}[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,adelay=60|60,volume=0.7[t];[v][t]amix=inputs=2:normalize=0:duration=first[a]'
    sh(['ffmpeg','-v','error','-y','-i',src,'-i','/home/user/Lezioni/kit/suoni/trans.wav','-filter_complex',fc,'-vf',vf,'-map','0:v','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','16','-c:a','aac','-b:a','192k','-ar','48000','-t',f'{tot:.3f}',dst])
    mark(dst); return dst
def parte1():
    L=[]
    sig=KIT_S+'Sigla_Laboratori_moda_15s.mp4'; L.append(('SIG',sig,True))
    items=[f"{t['titolo']}" for t in T[:6]]
    L.append(('COV',scena('COV',{'mode':'cover','dark':True,'title':TITOLO,'img':'file:///home/user/work/scambio/caputi/kit_caputi/esempi_acquerello/Figurino_gonna_tubo_acquerello.png','items':items},['COV_BENVENUTO'],lead=1.0),False))
    for t in T[:6]:
        n=t['n']
        L.append((f'TIT{n}',scena(f'TIT{n}',{'mode':'title','dark':True,'title':t['titolo']},[],fixed=4.0,suoni=[(KIT+'titolo.wav',0.3)]),False))
        L.append((f'PROF{n}',W+f'o/prof_T{n}.mp4',False))
        if n==1:
            for kind,v,tt in (('dietro','FIG_1_DIETRO','Il tracciato del dietro'),('davanti','FIG_1_DAVANTI','Il tracciato del davanti')):
                st,fr=build(kind)
                L.append((f'FIG1{kind}',scena(f'FIG1_{kind}',{'mode':'fig','dark':False,'title':tt,'steps':st,'frac':fr},[v],lead=1.0,coda=1.5),False))
        img={1:'Figurino_gonna_tubo_acquerello'}.get(n)
        imgp=f'file:///home/user/work/img_t/{img}.png' if img else f'file:///home/user/work/img_t/IMG_T{n}.png'
        if not img and not os.path.exists(imgp[7:]): imgp='file:///home/user/work/scambio/caputi/kit_caputi/esempi_acquerello/Figurino_gonna_tubo_acquerello.png'  # segnaposto
        L.append((f'AN{n}',scena(f'AN{n}',{'mode':'approf','dark':False,'title':t['titolo'],'img':imgp,'chips':t['an_chip']},[f'AN_{n}'],lead=1.0,coda=1.5),False))
        L.append((f'PIL{n}',scena(f'PIL{n}',{'mode':'rows','dark':True,'kicker':'RIPASSO','title':t['titolo'],'rows':[x[0] for x in t['p']],'top':280,'h':150},[f'P_{n}_{i}' for i in range(1,5)],lead=1.0,coda=1.5,suoni=[(KIT+'repaso.wav',0.2)]),False))
        L.append((f'QUIZ{n}',scena(f'QUIZ{n}',{'mode':'quiz','dark':True,'title':t['titolo']},[],fixed=4.5,suoni=[(KIT+'quiz.wav',0.5)]),False))
    L.append(('GLO1',scena('GLO1',{'mode':'rows','dark':True,'kicker':'GLOSSARIO','title':'Le parole importanti','rows':[f'<span><b style="color:#FFE600">{a}</b> — {s}</span>' for a,v,s in GLOS1],'top':250,'fs':32,'gap':14},[f'GLO1_{k}' for k in range(1,7)],lead=1.0,coda=1.5),False))
    L.append(('RIP',scena('RIP',{'mode':'rows','dark':True,'kicker':'RIPASSO FINALE','title':'Argomento per argomento','rows':[t['rip'][0] for t in T[:6]],'top':250,'fs':34,'gap':14},[f'RIP_{n}' for n in range(1,7)],lead=1.0,coda=1.5),False))
    L.append(('FIN',KIT_S+'Sigla_finale_5s_con_avviso_diritti.mp4',False))
    out=[]
    for nome,f,first in L:
        if first: out.append(f); continue
        if nome=='FIN': out.append(f); continue
        out.append(finish(f,PC+nome+'.mp4'))
    open(PI+'lista.txt','w').write(''.join(f"file '{f}'\n" for f in out))
    return out
if __name__=='__main__':
    o=parte1(); print(len(o),'pezzi')
