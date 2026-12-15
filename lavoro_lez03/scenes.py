import json,os,subprocess,glob,re
from lib import *
from gen_html import MAT
VOX=B+'vox/'; NEW=B+'vox_new/'
def vpath(n):
    for d in (NEW,VOX):
        if os.path.exists(d+n+'.wav'): return d+n+'.wav'
def vinfo(n,sents):
    """durata e inizio di ogni frase; se la voce manca: stima (segnaposto)"""
    p=vpath(n)
    tot=sum(len(s) for s in sents)
    if not p: d=tot/14.0+0.5*len(sents); st=[];a=0
    else: d=dur(p)
    if not p:
        st=[];a=0.0
        for s in sents: st.append(a); a+=len(s)/14.0+0.5
        return d,st,False
    j=json.load(open(B+'vt/'+n+'.json')) if os.path.exists(B+'vt/'+n+'.json') else None
    if not j: 
        st=[];a=0.0
        for s in sents: st.append(a); a+=d*len(s)/tot
        return d,st,True
    ws=[(w[0],re.sub(r'[^a-z0-9àèéìòù]','',w[1].lower())) for sg in j for w in sg['parole']]
    # tempo cumulativo per carattere
    cum=[];c=0
    for tm,w in ws: cum.append((c,tm)); c+=len(w)
    tc=max(1,c); st=[]; a=0
    for s in sents:
        target=a/tot*tc; t0=next((tm for cc,tm in cum if cc>=target),ws[-1][0]); st.append(max(0,t0-0.05)); a+=len(s)
    st[0]=max(0,ws[0][0]-0.05)
    return d,st,True
def audio(items,total,out):
    """items: [(file,start_s)]; scrive wav 48k stereo lungo total"""
    ins=[];fl=[]
    for k,(f,st) in enumerate(items):
        ins+=['-i',f]; d=dur(f)
        fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.025,afade=t=out:st={max(0,d-0.04):.3f}:d=0.04,adelay={int(st*1000)}|{int(st*1000)}[a{k}]')
    if items:
        fc=';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(len(items)))+f'amix=inputs={len(items)}:normalize=0,apad,atrim=0:{total:.3f}[a]'
    subprocess.run(['ffmpeg','-v','error','-y']+ins+(['-filter_complex',fc,'-map','[a]'] if items else ['-f','lavfi','-i',f'anullsrc=r=48000:cl=stereo','-t',f'{total:.3f}'])+['-ar','48000','-ac','2',out],check=True)
def scene(name,spec,events,total,voices=(),pg=None):
    """spec -> mp4 muto + wav; total=durata s (arrotondata a fotogrammi)"""
    nfr=round(total*FPS); total=nfr/FPS; spec=dict(spec,dur=total)
    pg.evaluate('(s)=>setScene(s)',spec)
    runs=frames(pg,total,events,f'{B}fr/{name}',full=bool(spec.get('dark')))
    tot=sum(n for _,n in runs)
    if tot!=nfr: runs[-1]=(runs[-1][0],runs[-1][1]+nfr-tot)
    seq_to_video(runs,f'{B}out/{name}.mp4'); audio(list(voices),total,f'{B}out/{name}.wav')
    return total
