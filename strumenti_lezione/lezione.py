import json,os,re,subprocess,sys,math,shutil
sys.path.insert(0,'/tmp/claude-0/w/build')
from PIL import Image,ImageDraw
from gfx import *
from content import S
from scene import render_scene,run
from trovatempo import trova
B='/tmp/claude-0/w/build';SC=B+'/sc';os.makedirs(SC,exist_ok=True);IMG=B+'/img';os.makedirs(IMG,exist_ok=True)
VOX=os.environ.get('VOX',B+'/vox');PH=B+'/segnaposto';os.makedirs(PH,exist_ok=True)
SUONI='/home/user/Lezioni/kit/suoni/'
TESTI={t['nome']:t['testo'] for t in json.load(open(B+'/testi_voci.json'))}
TITOLO='Psicologia ambientale e società dei consumi'
ARG=['Introduzione alla psicologia ambientale','La nascita della società dei consumi','Il ruolo persuasivo della pubblicità','Consumismo, sostenibilità ed economia circolare']
ATOMI=json.load(open(B+'/atomi.json'))
def dur_of(p):return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
# ---- voci -------------------------------------------------
def voce(nome):
    p=f'{VOX}/{nome}.wav'
    if os.path.exists(p):return p,True
    q=f'{PH}/{nome}.wav'
    if not os.path.exists(q):
        d=len(TESTI[nome].split())/2.4+0.6
        run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=48000:cl=mono','-t',f'{d:.2f}','-c:a','pcm_s16le',q])
    return q,False
_g={}
def gain(path,target=-16.0):
    if path in _g:return _g[path]
    r=subprocess.run(['ffmpeg','-v','info','-i',path,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    m=re.findall(r'I:\s+(-?[\d.]+) LUFS',r);g=0.0
    if m and float(m[-1])>-60:g=target-float(m[-1])
    _g[path]=g;return g
def frasi_tempi(nome):
    """inizio (s) di ogni frase della voce: dalle pause se tornano i conti, altrimenti proporzionale"""
    p,real=voce(nome);d=dur_of(p)
    fr=[f for f in re.split(r'(?<=[.?!])\s+',TESTI[nome]) if f]
    if real:
        r=subprocess.run(['ffmpeg','-v','info','-i',p,'-af','silencedetect=noise=-35dB:d=0.22','-f','null','-'],capture_output=True,text=True).stderr
        e=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',r)]
        st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',r)]
        cut=[x for x in e if x<d-0.3]
        if len(cut)==len(fr)-1:return [0.0]+cut,d
    tot=sum(len(f) for f in fr);t=0;out=[]
    for f in fr:out.append(t);t+=d*len(f)/tot
    return out,d
# ---- tempi del prof ---------------------------------------
def ptime(nome,src):
    t=0
    for a,b in ATOMI[nome]['atomi']:
        if a<=src<=b:return t+src-a
        if src<a:return t
        t+=b-a
    return t
PDUR=lambda n:ATOMI[n]['durata']
# ---- livelli blu -------------------------------------------
def L(path,t0,t1=None,fi=0.4,fo=0.0,up=None):
    d=dict(png=path,t0=t0,fi=fi,fo=fo)
    if t1 is not None:d['t1']=t1
    if up:d['up']=up
    return d
def save(im,name):
    p=f'{IMG}/{name}.png';im.save(p);return p
def titolo_wrap(d,txt,sz,w,font='titolo'):
    return wrap_rich(d,txt,sz,w,(font,font))
def blue_title(n,txt):
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    d.text((160,330),f'ARGOMENTO {n}',font=F('xbold',40),fill=GIALLO)
    y=400
    for ln in titolo_wrap(d,txt,112,1500):
        d.text((160,y),' '.join(w for w,_,_ in ln),font=F('titolo',112),fill=BIANCO);y+=128
    d.rectangle((160,y+14,160+220,y+24),fill=GIALLO);logo(im,64,40,240,'bianco')
    d.text((160,1010),'PSICOLOGIA',font=F('xbold',24),fill=(170,190,230));return im
def blue_head(label,sub=None):
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    logo(im,64,40,240,'bianco');d.text((160,150),label,font=F('xbold',40),fill=GIALLO)
    if sub:
        y=205
        for ln in titolo_wrap(d,sub,64,1600):
            d.text((160,y),' '.join(w for w,_,_ in ln),font=F('titolo',64),fill=BIANCO);y+=76
    d.text((160,1010),'PSICOLOGIA',font=F('xbold',24),fill=(170,190,230));return im
def lista(label,sub,items,sz=40,y0=330,lh=None,w=1560,gap=26):
    """base opaca-trasparente con le righe attenuate + un livello 'acceso' per ogni riga"""
    base=blue_head(label,sub);d=ImageDraw.Draw(base);boxes=[];y=y0
    dd=ImageDraw.Draw(Image.new('RGBA',(10,10)))
    for it in items:
        lines=wrap_rich(dd,it,sz,w-90);h=len(lines)*int(sz*1.4)+44;boxes.append((y,h,lines));y+=h+gap
    for (y,h,lines) in boxes:
        d.rounded_rectangle((160,y,160+w,y+h),22,fill=(255,255,255,26),outline=(255,255,255,50),width=2)
        draw_rich(d,160+60,y+22,lines,int(sz*1.4),(255,255,255,120))
    lits=[]
    for (y,h,lines) in boxes:
        im=Image.new('RGBA',(W,H),(0,0,0,0));dl=ImageDraw.Draw(im)
        dl.rounded_rectangle((160,y,160+w,y+h),22,fill=(255,255,255,235),outline=GIALLO,width=6)
        dl.ellipse((160+18,y+h//2-11,160+40,y+h//2+11),fill=GIALLO,outline=NOTTE,width=2)
        draw_rich(dl,160+60,y+22,lines,int(sz*1.4),NOTTE);lits.append(im)
    return base,lits,boxes[-1][0]+boxes[-1][1]
BG=B+'/bg_blu.mp4'
TL=[];T=[0.0]  # timeline
SCENE=[]       # (prefisso, durata)
def aggiungi(nome,pref,dur,voce_non_reale=False):
    import scene as _s
    dur=round(dur_of(pref+'.wav')*30)/30
    SCENE.append((nome,pref,dur,[a for a in _s.LAST.get('aud',[]) if a[0] in TESTI]));TL.append([nome,round(T[0],3),round(dur,3)]);T[0]+=dur
def nome_pref(n):return f'{SC}/{n}'
