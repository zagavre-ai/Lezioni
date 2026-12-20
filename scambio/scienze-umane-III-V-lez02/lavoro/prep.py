# -*- coding: utf-8 -*-
# Prepara: audio pulito del prof (-16 LUFS), clip webcam 412x309, maschera, voci
from common import *
import slides
def prep_prof():
    os.makedirs(OUT+'/prof',exist_ok=True)
    # maschera rettangolo arrotondato
    from PIL import Image,ImageDraw
    if not os.path.exists(B+'/mask.png'):
        m=Image.new('L',(412,309),0); ImageDraw.Draw(m).rounded_rectangle((0,0,411,308),16,fill=255); m.save(B+'/mask.png')
    # guadagno unico per tutto il parlato: misura sul filtrato
    flt='highpass=f=80,afftdn=nr=6:nf=-45:tn=0'
    g=OUT+'/prof/gain.txt'
    if not os.path.exists(g):
        a=sh(['ffmpeg','-v','info','-i',W+'/lez.mp4','-vn','-af',flt+',ebur128=peak=true','-f','null','-']).stderr
        I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',a)[-1]); open(g,'w').write(str(-16-I)); print('LUFS prof filtrato',I)
    gain=float(open(g).read())
    for k,(s,e) in slides.CLIPS.items():
        wav=OUT+'/prof/%s.wav'%k; cam=OUT+'/prof/%s_cam.mkv'%k
        d=round((e-s)*FPS)/FPS
        if not os.path.exists(wav):
            ff(['-ss',str(s),'-t',str(d),'-i',W+'/lez.mp4','-vn','-af',flt+',volume=%.2fdB,alimiter=limit=0.85:level=disabled,aresample=48000,apad=whole_dur=%.4f'%(gain,d),'-ac','2','-c:a','pcm_s16le',wav])
        if not os.path.exists(cam):
            ff(['-ss',str(s),'-t',str(d),'-i',W+'/lez.mp4','-an','-vf','crop=185:139:855:341,scale=412:309:flags=lanczos,unsharp=5:5:0.6,eq=contrast=1.04:saturation=1.06,fps=30,format=yuv444p','-c:v','libx264','-preset','ultrafast','-crf','12',cam])
if __name__=='__main__': prep_prof()
