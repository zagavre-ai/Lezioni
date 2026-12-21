import json,re,os,math,subprocess,sys,glob
sys.path.insert(0,'/home/user/w/b')
from cards import cards,FR,clean
from eng import render_track,sh
W='/home/user/w/'; K='/home/user/Lezioni/kit/'
SRC=W+'src/Lezione 7/Lezione 7 - Confezionamento.mp4'
MAT='Laboratori tecnologici ed esercitazioni'
FOOT='LABORATORI TECNOLOGICI ED ESERCITAZIONI'
PAGINE=json.load(open(W+'pagine.json'))   # [t,pagina,d] ogni 3 s
import pptx_imgs
def page_at(t):
    k=min(len(PAGINE)-1,int(t//3)); return PAGINE[k][1]
SIL=None
def silences():
    global SIL
    if SIL is None:
        f=W+'sil.json'
        if not os.path.exists(f):
            r=subprocess.run(f"ffmpeg -v info -i {W}audio16.wav -af silencedetect=noise=-34dB:d=1.0 -f null - 2>&1 | grep -E 'silence_(start|end)'",shell=True,capture_output=True,text=True).stdout
            s=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',r)]; e=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',r)]
            json.dump(list(zip(s,e)),open(f,'w'))
        SIL=json.load(open(f))
    return SIL
G=1/30
def snap(t): return round(t/G)*G
def keep_intervals(A,B,bounds):
    """intervalli da tenere in [A,B]: accorcia a 0.6 s le pause >1.2 s tra due frasi (bounds=tempi di inizio frasi)"""
    cuts=[]
    for s,e in silences():
        if s>=A+0.1 and e<=B-0.1 and e-s>1.2 and any(s-0.7<=b<=e+0.7 for b in bounds):
            cuts.append((snap(s+0.3),snap(e-0.3)))
    iv=[];cur=snap(A)
    for a,b in cuts:
        if a>cur+G: iv.append((cur,a)); cur=b
    iv.append((cur,snap(B)))
    return iv
def mapper(iv,lead):
    acc=lead; tab=[]
    for a,b in iv: tab.append((a,b,acc)); acc+=b-a
    def m(t):
        for a,b,o in tab:
            if a-1e-6<=t<=b+1e-6: return o+(t-a)
        # in un taglio: porta al punto più vicino
        best=min(tab,key=lambda x:min(abs(t-x[0]),abs(t-x[1])))
        return best[2]+(0 if abs(t-best[0])<abs(t-best[1]) else best[1]-best[0])
    return m,acc
def est_h(text,fs,wpx=1300):
    cpl=wpx/(fs*0.50); lines=sum(max(1,math.ceil(len(p)/cpl)) for p in text.split('\n'))
    return lines*fs*1.4+44
def group(cs,area_h_noimg=790,area_h_img=400,page_of=lambda t:0):
    slides=[];cur=None
    for c in cs:
        a=c['a']; pg=page_of(a); imgs=pptx_imgs.images_for(pg)
        def fits(cards,imgs):
            H=area_h_img if imgs else area_h_noimg; mx=2 if imgs else 3
            if len(cards)>mx: return None
            for fs in (40,36,32,30):
                if sum(est_h(x['text'],fs) for x in cards)+22*(len(cards)-1)<=H: return fs
            return None
        if cur and cur['imgs']==imgs and c['t0']-cur['t0']<70:
            fs=fits(cur['cards']+[c],imgs)
            if fs: cur['cards'].append(c); cur['fs']=fs; continue
        fs=fits([c],imgs)
        if not fs and imgs: imgs=[]; fs=fits([c],imgs)
        cur={'t0':c['t0'],'imgs':imgs,'cards':[c],'fs':fs or 30}; slides.append(cur)
    return slides
def html_for(slides,title,kw,dur,page0,out,intro=False):
    D=dict(slides=slides,title=title,kw=kw,dur=dur,page0=page0,intro=intro)
    h=open(W+'b/slide.html').read().replace('/*DATA*/','const D='+json.dumps(D,ensure_ascii=False)+';')
    open(out,'w').write(h)
def build(pid,i0,i1,title,kw,page0,lead=0.7,tail=0.5,intro_cover=False,outdir=W+'out/'):
    os.makedirs(outdir,exist_ok=True)
    cs=cards(i0,i1)
    A=FR[i0]['a']-0.15
    B=FR[i1]['b']+0.35
    if i1+1<len(FR): B=min(B,FR[i1+1]['a']-0.15)
    A=max(A,FR[i0-1]['b']+0.05) if i0>0 else max(A,0)
    iv=keep_intervals(A,B,[c[0] for c in cs])
    m,tot=mapper(iv,lead); dur=math.ceil((tot+tail)*30)/30
    C=[]
    for k,c in enumerate(cs):
        t0=m(c[0]); nxt=m(cs[k+1][0]) if k+1<len(cs) else dur
        C.append({'a':c[0],'t0':t0,'t1':nxt,'text':c[2]})
    slides=group(C,page_of=page_at)
    for s in slides: s['t1']=s['cards'][-1]['t1']
    for i,s in enumerate(slides): s['t1']=slides[i+1]['t0'] if i+1<len(slides) else dur
    slides[0]['t0']=0
    html=outdir+f'{pid}.html'; html_for(slides,title,kw,dur,page0,html)
    ev=[0]+[s['t0'] for s in slides]+[c['t0'] for s in slides for c in s['cards']]
    track=outdir+f'{pid}_track.mp4'; render_track(html,ev,dur,track,W+f'tmp_{pid}')
    # composizione: tondo + audio
    n=len(iv); A0=iv[0][0]
    fv=''.join(f"[0:v]trim=start={a-A0:.5f}:end={b-A0:.5f},setpts=PTS-STARTPTS[v{i}];[0:a]atrim=start={a-A0:.5f}:end={b-A0:.5f},asetpts=PTS-STARTPTS[a{i}];" for i,(a,b) in enumerate(iv))
    cat=''.join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[cv][ca];"
    fc=fv+cat+(f"[cv]tpad=start_duration={lead}:start_mode=clone,crop=58:58:781:408,scale=270:270:flags=lanczos,eq=brightness=0.02:contrast=1.04:saturation=1.08,format=rgba[tv];"
        f"[1:v]format=gray[mk];[tv][mk]alphamerge[tc];"
        f"[2:v][tc]overlay=1545:128:shortest=0,fade=t=in:st=0:d=0.4:color=white,fade=t=out:st={dur-0.4:.3f}:d=0.4:color=white,format=yuv420p[ov];"
        f"[ca]adelay={int(lead*1000)}|{int(lead*1000)},highpass=f=80,afftdn=nr=6:nf=-50,apad=whole_dur={dur:.4f}[oa]")
    vid=outdir+f'{pid}.mp4'; wav=outdir+f'{pid}.wav'
    sh(f"ffmpeg -v error -y -ss {A0:.5f} -i '{SRC}' -loop 1 -t {dur:.3f} -i {W}mask270.png -i {track} -filter_complex \"{fc}\" -map '[ov]' -t {dur:.4f} -c:v libx264 -preset veryfast -crf 18 -r 30 {vid} -map '[oa]' -t {dur:.4f} -ac 1 -ar 48000 {wav}")
    json.dump({'id':pid,'dur':dur,'iv':iv,'cards':[(c['t0'],c['text']) for s in slides for c in s['cards']],'slides':[(s['t0'],len(s['cards']),s['fs'],[os.path.basename(i) for i in s['imgs']]) for s in slides],'fine':FR[i1]['t'][-70:],'fine_src':FR[i1]['b']},open(outdir+f'{pid}.json','w'),ensure_ascii=False)
    return len(slides),dur
