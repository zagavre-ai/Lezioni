import sys,json,os,shutil
sys.path.insert(0,'/home/user/w/b')
from lib import *
from voices import *
IMG=f'{W}/img'; os.makedirs(IMG,exist_ok=True)
SND='/home/user/Lezioni/kit/suoni'
def img(n):
    f=f'{IMG}/{n}.png'
    if not os.path.exists(f):
        from PIL import Image,ImageDraw,ImageFilter
        import random; random.seed(hash(n)%1000)
        im=Image.new('RGB',(1200,1200),'white'); d=ImageDraw.Draw(im)
        for i in range(14):
            x,y=random.randint(100,1000),random.randint(100,1000); r=random.randint(120,320)
            c=random.choice([(250,214,190),(190,225,245),(255,243,191),(206,236,214),(228,214,246)])
            d.ellipse((x-r,y-r,x+r,y+r),fill=c)
        im=im.filter(ImageFilter.GaussianBlur(40)); im.save(f)
    return f
def fin(name,T,voice=None,vlead=0.6,jingle=None,joff=0.0,extra_audio=()):
    """aggiunge audio (voce con dissolvenza 30 ms, jingle) al muto"""
    out=f'{OUT}/{name}.mp4'; ins=[];fl=[];k=0
    ins+=['-i',f'{OUT}/{name}_muto.mp4']
    parts=[]
    if voice:
        ins+=['-i',placeholder(voice)]; d=vdur(voice)
        fl.append(f'[{1+len(parts)}:a]aresample=48000,afade=t=in:d=0.03,afade=t=out:st={max(0,d-0.03):.3f}:d=0.03,adelay={int(vlead*1000)}|{int(vlead*1000)}[x{len(parts)}]'); parts.append(1)
    if jingle:
        ins+=['-i',f'{SND}/{jingle}.wav']
        fl.append(f'[{1+len(parts)}:a]aresample=48000,adelay={int(joff*1000)}|{int(joff*1000)}[x{len(parts)}]'); parts.append(1)
    if not parts:
        fl=['anullsrc=r=48000:cl=mono[x0]']; n=1
    else: n=len(parts)
    fc=';'.join(fl)+';'+''.join(f'[x{i}]' for i in range(n))+f'amix=inputs={n}:normalize=0:dropout_transition=0,apad,atrim=0:{T:.3f},aformat=channel_layouts=stereo[a]'
    sh(['ffmpeg','-v','error','-y']+ins+['-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',f'{T:.3f}',out])
    os.remove(f'{OUT}/{name}_muto.mp4')
    return {'file':out,'dur':T}
def scena(name,data,T,voice=None,jingle=None,joff=0.0,sample=6,vlead=0.6):
    data=dict(data); data['T']=T
    ev=[b[0]-0.2 for b in data.get('beats',[])]+[b[1] for b in data.get('beats',[])]+[T-0.4,0.0]
    render_scene(f'{B}/kore.html',data,T,ev,name,anim=0.55,every=max(1,int(30/sample)))
    return fin(name,T,voice,vlead,jingle,0.0 if joff is None else joff)
