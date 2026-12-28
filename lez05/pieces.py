import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
from lib import R
import vox
from PIL import Image
BG=OUT+'bg_dark.mp4'
VOX=SC+'vox'   # voci della master
def png(r,name,st,lit,p=1.0,alpha=True):
    f=OUT+'png/%s.png'%name
    if not os.path.exists(f):
        r.setup(st); r.shot(f,lit,p,alpha=alpha)
    return f
def anim_seq(r,name,st,lit,L,alpha=True,first=True):
    """ingresso 6 fotogrammi + tenuta per L fotogrammi (stato fisso)"""
    seq=[]
    if first:
        for q in range(6): seq.append((png(r,'%s_%d_a%d'%(name,lit,q),st,lit,(q+1)/6,alpha),1))
        L-=6
    if L>0: seq.append((png(r,'%s_%d_f'%(name,lit),st,lit,1.0,alpha),L))
    return seq
def mix(items,total,path):
    """items=[(wav,offset_s)] -> wav stereo 48k lungo total"""
    cmd=['ffmpeg','-y','-v','error']; fc=''
    for i,(w,o) in enumerate(items):
        cmd+=['-i',w]; fc+='[%d:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay=%d|%d[x%d];'%(i,int(o*1000),int(o*1000),i)
    fc+=''.join('[x%d]'%i for i in range(len(items)))+'amix=inputs=%d:duration=longest:normalize=0,atrim=0:%.3f[o]'%(len(items),total)
    sh(cmd+['-filter_complex',fc,'-map','[o]','-c:a','pcm_s16le',path]); return path
def titolo(n,title,page,sub=None):
    nm='T%d'%n
    if os.path.exists(OUT+'pezzi/%s.ok'%nm): return
    with R() as r:
        r.load(); st={'kind':'titolo','dark':True,'k':'ARGOMENTO %d'%n,'title':title,'sub':sub,'page':page}
        seq=anim_seq(r,nm,st,0,150)
    a=mix([(vox.bed(5.0,OUT+'pezzi/bed_150.wav'),0),(KIT+'suoni/titolo.wav',0)],5.0,OUT+'pezzi/%s_mix.wav'%nm)
    finish_piece(nm,'titolo',seq,a,bg='dark',bgvideo=BG); open(OUT+'pezzi/%s.ok'%nm,'w').write('1')
def slides_voice(nm,voice,slides,page,jingle='repaso.wav',v0=3.0,tail=1.2,sm=False,top=320,showall=False):
    """piu' schede scure (slides=[{label,title,rows,img}]) con righe accese dalla voce Kore"""
    if os.path.exists(OUT+'pezzi/%s.ok'%nm): return
    vw,vd=vox.prep_voice(voice,VOX); words=vox.words_of(vw)
    flat_rows=[(g,k,r) for g,s in enumerate(slides) for k,r in enumerate(s['rows'])]
    tt=vox.rows_times([r for _,_,r in flat_rows],words,vd)
    D=v0+vd+tail; T=nfr(D); seq=[]
    with R() as r:
        r.load()
        ev=[(i,(v0+tt[i]-0.25) if i else 0.0) for i in range(len(flat_rows))]
        for j,(i,t) in enumerate(ev):
            g,k,_=flat_rows[i]; s=slides[g]
            st={'kind':'rows','dark':True,'label':s['label'],'title':s['title'],'rows':s['rows'],'page':page,'top':s.get('top',top),'sm':s.get('sm',sm),'img':s.get('img'),'showall':showall}
            f0=nfr(t) if j else 0; nx=nfr(ev[j+1][1]) if j+1<len(ev) else T
            if nx>f0: seq+=anim_seq(r,'%s_s%d'%(nm,g),st,k,nx-f0)
    a=mix(([(KIT+'suoni/%s'%jingle,0)] if jingle else [(vox.bed(D,OUT+'pezzi/bed_%d.wav'%T),0)])+[(vw,v0)],D,OUT+'pezzi/%s_mix.wav'%nm)
    finish_piece(nm,'rows',seq,a,bg='dark',bgvideo=BG); open(OUT+'pezzi/%s.ok'%nm,'w').write('1')
    return D
def rows_voice(nm,label,title,rows,voice,page,**kw):
    return slides_voice(nm,voice,[{'label':label,'title':title,'rows':rows}],page,**kw)
def static_card(nm,st,steps,D,audio_items=None):
    """scheda scura senza voce: steps=[(lit,t)] ; audio = fondo + eventuale jingle"""
    if os.path.exists(OUT+'pezzi/%s.ok'%nm): return
    T=nfr(D); seq=[]
    with R() as r:
        r.load()
        for j,(i,t) in enumerate(steps):
            f0=nfr(t) if j else 0; nx=nfr(steps[j+1][1]) if j+1<len(steps) else T
            if nx>f0: seq+=anim_seq(r,'%s_x'%nm,st,i,nx-f0)
    items=[(vox.bed(D,OUT+'pezzi/bed_%d.wav'%T),0)]+(audio_items or [])
    a=mix(items,D,OUT+'pezzi/%s_mix.wav'%nm)
    finish_piece(nm,'rows',seq,a,bg='dark',bgvideo=BG); open(OUT+'pezzi/%s.ok'%nm,'w').write('1')
def quiz(n,title,items,page,nm=None,label=None,per=None):
    nm=nm or 'Q%d'%n
    if os.path.exists(OUT+'pezzi/%s.ok'%nm): return
    import random; rnd=random.Random(n)
    T=nfr(per*len(items) if per else 67.7); seq=[]
    with R() as r:
        r.load()
        for i,it in enumerate(items):
            o=[it['a']]+it['w']; rnd.shuffle(o)
            st={'kind':'quiz','dark':True,'label':label or ('METTITI ALLA PROVA · '+title.upper()),'idx':i,'tot':len(items),'q':{'p':it['p'],'o':o},'page':page}
            f0=round(i*T/len(items)); f1=round((i+1)*T/len(items))
            seq+=anim_seq(r,'%s_q%d'%(nm,i),st,0,f1-f0)
    D=T/FPS
    b=vox.bed(D,OUT+'pezzi/bed_%d.wav'%T)
    a=mix([(b,0),(KIT+'suoni/quiz.wav',0.5)],D,OUT+'pezzi/%s_mix.wav'%nm)
    finish_piece(nm,'quiz',seq,a,bg='dark',bgvideo=BG); open(OUT+'pezzi/%s.ok'%nm,'w').write('1')
def kitvideo(nm,src,kind):
    """sigle del kit: ricodificate a 1080p/30 con audio"""
    if os.path.exists(OUT+'pezzi/%s.ok'%nm): return
    D=dur(src); n=nfr(D); v=OUT+'pezzi/%s.mp4'%nm; a=OUT+'pezzi/%s.wav'%nm
    sh(['ffmpeg','-y','-v','error','-i',src,'-vf','scale=1920:1080:flags=lanczos,fps=30','-frames:v',str(n)]+x264()+['-an',v])
    sh(['ffmpeg','-y','-v','error','-i',src,'-af','aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur=%.6f,atrim=0:%.6f'%(n/FPS,n/FPS),'-c:a','pcm_s16le',a])
    f=OUT+'png/%s_first.png'%nm; l=OUT+'png/%s_last.png'%nm
    sh(['ffmpeg','-y','-v','error','-i',v,'-frames:v','1',f]); sh(['ffmpeg','-y','-v','error','-sseof','-0.1','-i',v,'-update','1','-frames:v','1',l])
    reg(nm,kind=kind,video=v,audio=a,frames=n,dur=n/FPS,first=f,last=l,bg='kit'); open(OUT+'pezzi/%s.ok'%nm,'w').write('1')
def flat(png_path,bg,out):
    """composito di un PNG (eventualmente con alpha) su bianco o sul fondo scuro"""
    if os.path.exists(out): return out
    if bg=='dark': sh(['ffmpeg','-y','-v','error','-ss','3','-i',BG,'-i',png_path,'-filter_complex','[0][1]overlay','-frames:v','1',out])
    else: sh(['ffmpeg','-y','-v','error','-f','lavfi','-i','color=c=white:s=1920x1080','-i',png_path,'-filter_complex','[0][1]overlay','-frames:v','1',out])
    return out
def tr(a,b,k):
    """transizione fra due pezzi: dissolvenza 0,6 s + trans.wav"""
    nm='TR%03d'%k; M=man()
    if os.path.exists(OUT+'pezzi/%s.ok'%nm): return nm
    A,B=M[a],M[b]
    def fr(p,which):
        src=A['last'] if which=='last' else B['first']; bg=(A if which=='last' else B)['bg']
        o=OUT+'png/%s_%s.png'%(nm,which)
        if bg=='kit': return src
        return flat(src,bg,o)
    fa=fr(a,'last'); fb=fr(b,'first')
    v=OUT+'pezzi/%s.mp4'%nm
    sh(['ffmpeg','-y','-v','error','-loop','1','-framerate','30','-t','2','-i',fa,'-loop','1','-framerate','30','-t','2','-i',fb,'-filter_complex','[0:v]scale=1920:1080,format=yuv420p[a];[1:v]scale=1920:1080,format=yuv420p[b];[a][b]xfade=transition=fade:duration=0.6:offset=0.4,format=yuv420p','-frames:v','60']+x264()+['-an',v])
    au=OUT+'pezzi/%s.wav'%nm
    sh(['ffmpeg','-y','-v','error','-i',KIT+'suoni/trans.wav','-af','aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur=2,atrim=0:2','-c:a','pcm_s16le',au])
    reg(nm,kind='tr',video=v,audio=au,frames=60,dur=2.0,first=fa,last=fb,bg='tr'); open(OUT+'pezzi/%s.ok'%nm,'w').write('1')
    return nm
import re
def sentences(t):
    p=re.split(r'(?<=[\.\?\!])\s+',t.strip()); return [x for x in p if x]
def zoom_bg(img,D,out):
    if os.path.exists(out): return out
    n=nfr(D)
    sh(['ffmpeg','-y','-v','error','-i',img,'-vf',"scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160,zoompan=z='1+0.05*on/%d':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=%d:s=1920x1080:fps=30"%(n,n),'-frames:v',str(n)]+x264(crf=20)+['-an',out])
    return out
def approf(nm,img,text,voice,tag='APPROFONDIMENTO',v0=0.9,tail=1.0):
    if os.path.exists(OUT+'pezzi/%s.ok'%nm): return
    vw,vd=vox.prep_voice(voice,VOX); words=vox.words_of(vw)
    S=sentences(text); tt=vox.rows_times(S,words,vd)
    D=v0+vd+tail; T=nfr(D)
    st={'kind':'cap','dark':True,'tag':tag,'caps':S}
    with R() as r:
        r.load(); seq=[]
        ev=[(i,(v0+tt[i]-0.25) if i else 0.0) for i in range(len(S))]
        for j,(i,t) in enumerate(ev):
            f0=nfr(t) if j else 0; nx=nfr(ev[j+1][1]) if j+1<len(ev) else T
            if nx>f0: seq+=anim_seq(r,'%s_c'%nm,st,i,nx-f0)
    bgv=zoom_bg(img,D,OUT+'pezzi/%s_bg.mp4'%nm)
    a=mix([(vw,v0)],D,OUT+'pezzi/%s_mix.wav'%nm)
    finish_piece(nm,'approf',seq,a,bg='dark',bgvideo=bgv,crf=22); open(OUT+'pezzi/%s.ok'%nm,'w').write('1')
def mappa(nm,mk,voice,page,hold=4.0,v0=0.8,tail=0.8):
    if os.path.exists(OUT+'pezzi/%s.ok'%nm): return
    from maps import MAPS,node_text
    m=MAPS[mk]; N=m['nodes']
    vw,vd=vox.prep_voice(voice,VOX); words=vox.words_of(vw)
    # la voce legge prima la domanda del titolo, poi i nodi: allineo i nodi
    texts=[node_text(n) for n in N]
    tt=vox.rows_times(texts,words,vd)
    D=v0+vd+tail+hold; T=nfr(D)
    st={'kind':'map','question':m['question'],'nodes':N,'page':page}
    seq=[]
    with R() as r:
        r.load(); r.setup(st)
        if m.get('qfs'): r.pg.evaluate("q=>{document.querySelector('.mapq').style.fontSize=q+'px'}",m['qfs'])
        def shot(key,lit,p):
            f=OUT+'png/%s_%s.png'%(nm,key)
            if not os.path.exists(f): r.shot(f,lit,p,alpha=False)
            return f
        ev=[(i,(v0+tt[i]-0.3) if i else 0.0) for i in range(len(N))]
        endv=nfr(v0+vd+tail)
        for j,(i,t) in enumerate(ev):
            f0=nfr(t) if j else 0; nx=nfr(ev[j+1][1]) if j+1<len(ev) else endv
            if nx<=f0: continue
            L=nx-f0; k=min(6,L)
            for q in range(k): seq.append((shot('%d_%d'%(i,q),i,(q+1)/6),1))
            if L>k: seq.append((shot('%d_f'%i,i,1.0),L-k))
        seq.append((shot('all',len(N),1.0),T-endv))
    a=mix([(vw,v0),(vox.bed(hold+tail,OUT+'pezzi/bed_%d.wav'%nfr(hold+tail)),v0+vd)],D,OUT+'pezzi/%s_mix.wav'%nm)
    # fondo bianco (la mappa ha sfondo bianco)
    finish_piece(nm,'mappa',seq,a,bg='white'); open(OUT+'pezzi/%s.ok'%nm,'w').write('1')
