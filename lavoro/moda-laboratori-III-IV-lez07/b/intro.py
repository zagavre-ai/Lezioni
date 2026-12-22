import sys,json,os,math
sys.path.insert(0,'/home/user/w/b')
from scenes import *
import prof
from prof import FR,SRC
ARGS=['Il confezionamento industriale','Punti di cucitura e cuciture','Macchine da cucire e automazione','I componenti standardizzati','Il ciclo di confezione e la qualità']
TITLE='Confezionamento'
IM=W+'vox/img/IMG_COPERTINA.png'
def cover():
    d=vdur('B_BENVENUTO'); lead=0.9
    ws=vwords('B_BENVENUTO')
    # ogni argomento si accende quando la voce lo dice: proporzionale sulle parole dopo 'oggi vediamo'
    st=[lead+x for x in (10.6,13.2,15.7,18.5,20.4)]
    steps=[[a,(st[i+1] if i+1<5 else lead+d)+0.2] for i,a in enumerate(st)]
    D={'kind':'cover','tag':'','title':TITLE,'lines':ARGS,'steps':steps,'img':IM,'imgw':700,'imgT':[0.5,0],'hh':300}
    au=vox_ev('B_BENVENUTO',lead)+[(J('titolo'),0.1,-8)]
    return scene('COVER',D,lead+d+1.5,au,au,[0]+[s[0] for s in steps])
def cover_prof(i0=0,i1=1,lead=0.7,tail=0.5):
    A=max(FR[i0]['a']-0.15,0); B=min(FR[i1]['b']+0.35,FR[i1+1]['a']-0.15)
    dur=math.ceil((lead+B-A+tail)*30)/30
    D={'kind':'cover','tag':'','title':TITLE,'lines':ARGS,'steps':[[0,0]]*5,'img':None,'hh':300,'prof':True,'foot':FOOT}
    h=open(W+'b/scheda.html').read().replace('/*DATA*/','const D='+json.dumps(D,ensure_ascii=False)+';')
    html=OUT+'COVER_PROF.html'; open(html,'w').write(h)
    track=OUT+'COVER_PROF_track.mp4'; render_track(html,[0],dur,track,W+'tmp_CP')
    fc=(f"[0:v]trim=start=0:end={B-A:.4f},setpts=PTS-STARTPTS[cv];[0:a]atrim=start=0:end={B-A:.4f},asetpts=PTS-STARTPTS[ca];"
        f"[cv]tpad=start_duration={lead}:start_mode=clone,crop=58:58:781:408,scale=270:270:flags=lanczos,eq=brightness=0.02:contrast=1.04:saturation=1.08,format=rgba[tv];"
        f"[1:v]format=gray[mk];[tv][mk]alphamerge[tc];"
        f"[2:v][tc]overlay=1545:128:shortest=0,fade=t=in:st=0:d=0.4,fade=t=out:st={dur-0.4:.3f}:d=0.4,format=yuv420p[ov];"
        f"[ca]adelay={int(lead*1000)}|{int(lead*1000)},highpass=f=80,afftdn=nr=6:nf=-50,apad=whole_dur={dur:.4f}[oa]")
    vid=OUT+'COVER_PROF.mp4'; wav=OUT+'COVER_PROF.wav'
    sh(f"ffmpeg -v error -y -ss {A:.5f} -i '{SRC}' -loop 1 -t {dur:.3f} -i {W}mask270.png -i {track} -filter_complex \"{fc}\" -map '[ov]' -t {dur:.4f} -c:v libx264 -preset veryfast -crf 18 -r 30 {vid} -map '[oa]' -t {dur:.4f} -ac 1 -ar 48000 {wav}")
    json.dump({'id':'COVER_PROF','dur':dur,'iv':[[A,B]],'fine':FR[i1]['t'][-70:],'fine_src':FR[i1]['b']},open(OUT+'COVER_PROF.json','w'),ensure_ascii=False)
    return dur
if __name__=='__main__':
    for w in sys.argv[1:]: print(w,{'cover':cover,'prof':cover_prof}[w]())
