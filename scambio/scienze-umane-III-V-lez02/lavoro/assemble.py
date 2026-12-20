# -*- coding: utf-8 -*-
from common import *
import build_all as BA, lez, pieces
from pieces import PD,done
def pdur(n): return float(open(PD+'/%s.ok'%n).read())
def pwav(n): return OUT+'/prof/%s.wav'%n if re.match(r'^A\d$',n) else PD+'/%s.wav'%n
def run(final):
    sq=BA.main()
    order=[];tl=[];t=0.0
    for i,(n,lab) in enumerate(sq):
        if i>0:
            tr=BA.transition(sq[i-1][0],n,i); order.append(tr); tl.append(['TR%03d'%i,round(t,3),0.9]); t+=0.9
        order.append(n); d=pdur(n) if done(n) else None
        if d is None:
            ok=OUT+'/prof/%s'%n
            d=round((__import__('slides').CLIPS[n][1]-__import__('slides').CLIPS[n][0])*30)/30
        tl.append([lab,round(t,3),round(d,4)]); t+=d
    json.dump(tl,open(OUT+'/timeline_raw.json','w'))
    # concat video e audio
    lv=OUT+'/lv.txt'; la=OUT+'/la.txt'
    open(lv,'w').write(''.join("file '%s'\n"%(PD+'/%s.mkv'%n if not re.match(r'^A\d$',n) else PD+'/%s.mkv'%n) for n in order))
    open(la,'w').write(''.join("file '%s'\n"%pwav(n) for n in order))
    ff(['-f','concat','-safe','0','-i',lv,'-c','copy',OUT+'/video_all.mkv'])
    ff(['-f','concat','-safe','0','-i',la,'-c','copy',OUT+'/audio_all.wav'])
    dv=dur(OUT+'/video_all.mkv'); da=dur(OUT+'/audio_all.wav'); print('video',dv,'audio',da,'timeline',t)
    # volume -16 LUFS sul tutto
    a=sh(['ffmpeg','-v','info','-i',OUT+'/audio_all.wav','-af','ebur128=peak=true','-f','null','-']).stderr
    I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',a)[-1]); g=-16-I; print('LUFS',I,'gain',g)
    ff(['-i',OUT+'/video_all.mkv','-i',OUT+'/audio_all.wav','-map','0:v','-map','1:a','-af','volume=%.2fdB,alimiter=limit=0.80:level=disabled'%g,
        '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-movflags','+faststart','-t','%.4f'%min(dv,da),final])
    return tl
if __name__=='__main__':
    tl=run(sys.argv[1]); json.dump(tl,open(sys.argv[2],'w'))
