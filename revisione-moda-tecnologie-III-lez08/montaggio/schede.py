import json,sys,os,re,unicodedata
sys.path.insert(0,'/home/user/work/build')
from lib import *
VOX=W+'/scambio/moda-tecnologie-III-lez08/vox'
ASR=W+'/voxasr'
SND=KIT+'/suoni'
BLU_CSS='''body{background:transparent}.t1{position:absolute;left:120px;right:120px;color:#fff}
.lab{font:700 34px FigB;letter-spacing:.18em;color:#FFE600}
.big{font:800 118px/1.08 Bri;color:#fff}
.line{display:block;margin-top:28px;width:260px;height:10px;background:#FFE600;border-radius:5px}
.bc{position:absolute;left:160px;right:160px;padding:20px 34px;border-radius:18px;border:3px solid rgba(255,255,255,.35);background:rgba(255,255,255,.08);color:#fff;font:400 44px/1.35 Fig;opacity:.55}
.bc.on{opacity:1;border-color:#FFE600;box-shadow:0 0 0 6px rgba(255,230,0,.55);background:rgba(255,255,255,.16)}
.bc b{font:700 44px FigB;color:#FFE600}
.sub{font:400 46px/1.4 Fig;color:#fff}
.chip{display:inline-block;margin-top:26px;padding:14px 30px;border-radius:40px;background:#FFE600;color:#0B1530;font:700 38px FigB}
'''
def nz(s):
    s=unicodedata.normalize('NFD',s.lower());return re.sub(r'[^a-z0-9]','',''.join(c for c in s if unicodedata.category(c)!='Mn'))
def line_times(voice,lines):
    """tempi di inizio (s, relativi alla voce) di ogni riga, dalle parole trascritte"""
    a=json.load(open(f'{ASR}/{voice}.json'));ws=[]
    for s in a:
        cur=None
        for t,tok in s['parole']:
            if tok.startswith(' ') or cur is None:
                if cur:ws.append(cur)
                cur=[t,tok.strip()]
            else:cur[1]+=tok
        if cur:ws.append(cur)
    d=dur(f'{VOX}/{voice}.wav');res=[];c=0;tot=sum(len(l) for l in lines);cum=0
    for l in lines:
        k=nz(l.split()[0])[:3];f=None
        for j in range(c,len(ws)):
            if k in nz(ws[j][1]) : f=j;break
        if f is None: res.append(d*cum/tot)
        else:res.append(max(0,ws[f][0]-0.1));c=f+1
        cum+=len(l)
    return res
def titolo_png(r,n,tit,path):
    return r.shot(f'<div class="t1" style="top:330px"><div class="lab">ARGOMENTO {n}</div><div class="big" style="margin-top:18px">{esc(tit)}</div><span class="line"></span></div>',path,True,BLU_CSS)
def quiz_png(r,n,tit,path):
    return r.shot(f'<div class="t1" style="top:250px"><div class="lab">METTITI ALLA PROVA</div><div class="big" style="margin-top:18px">Quiz</div><span class="line"></span><div class="sub" style="margin-top:36px">{esc(tit)}</div><div class="chip">5 domande · serve almeno l\'80% per continuare</div></div>',path,True,BLU_CSS)
def righe_png(r,lab,titolo,lines,active,path,top=300,h=None):
    n=len(lines);hh=h or min(130,int(640/n))
    body=f'<div class="t1" style="top:90px"><div class="lab">{esc(lab)}</div><div class="big" style="font-size:76px;margin-top:10px">{esc(titolo)}</div></div>'
    for i,l in enumerate(lines):
        y=top+i*(hh+14)
        body+=f'<div class="bc{" on" if i==active else ""}" style="top:{y}px">{l}</div>'
    return r.shot(body,path,True,BLU_CSS)

# ---------- fondo blu animato (loop 10 s) ----------
BG_HTML='''<div id="b" style="position:absolute;inset:0"></div><script>
function render(t){const a=t/10*2*Math.PI;const x=(k,p)=>50+30*Math.sin(a*k+p),y=(k,p)=>50+30*Math.cos(a*k+p);
document.getElementById('b').style.background=`radial-gradient(circle at ${x(1,0)}% ${y(1,1)}%,#1C3A78 0,transparent 45%),radial-gradient(circle at ${x(1,2.1)}% ${y(1,3)}%,#12306A 0,transparent 50%),radial-gradient(circle at ${x(2,4)}% ${y(1,5)}%,#1A2F66 0,transparent 40%),#0B1530`}
</script>'''
def fondo():
    out=OUT+'/bg.mp4'
    if os.path.exists(out): return out
    with R() as r:
        open(OUT+'/_bg.html','w').write(f'<!doctype html><html><head><style>html,body{{margin:0;width:1920px;height:1080px;overflow:hidden}}</style></head><body>{BG_HTML}</body></html>')
        r.pg.goto('file://'+OUT+'/_bg.html')
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(300):
            r.pg.evaluate(f'render({i/30})');ff.stdin.write(r.pg.screenshot(type='jpeg',quality=92))
        ff.stdin.close();ff.wait()
    return out
def vox16(n):
    o=f'{OUT}/v16_{n}.wav'
    if not os.path.exists(o):
        src=n if n.startswith('/') else f'{VOX}/{n}.wav'
        sh(['ffmpeg','-v','error','-y','-i',src,'-af','loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000','-ac','1',o])
    return o
ENC=['-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-ac','2']
def scheda(out,states,total,audio,fade_col='0B1530'):
    """states: [(png,t_start)] overlay trasparente su fondo blu; audio: [(wav,t_start,gain_db)]"""
    if os.path.exists(out): return out
    L=[];fr=[round(t*30) for t,_ in states];tf=round(total*30)
    for k,(t,p) in enumerate(states):
        n=(fr[k+1] if k+1<len(states) else tf)-fr[k]
        if n>0:L.append(f"file '{p}'\nduration {n/30:.5f}")
    L.append(f"file '{states[-1][1]}'");lst=out+'.txt';open(lst,'w').write('\n'.join(L))
    ins=['-stream_loop','-1','-i',OUT+'/bg.mp4','-f','concat','-safe','0','-i',lst]
    fl=f"[1:v]fps=30,format=rgba[o];[0:v][o]overlay=format=auto,format=yuv420p,fade=t=in:st=0:d=0.4:color=0x{fade_col},fade=t=out:st={total-0.4:.3f}:d=0.4:color=0x{fade_col}[v]"
    am=[]
    for k,(w,t,g) in enumerate(audio):
        ins+=['-i',w];ms=int(t*1000)
        am.append(f"[{k+2}:a]aformat=sample_fmts=fltp:channel_layouts=stereo,aresample=48000,volume={g}dB,afade=t=in:d=0.02,afade=t=out:st={max(0,dur(w)-0.04):.3f}:d=0.04,adelay={ms}|{ms}[a{k}]")
    if audio:
        fl+=';'+';'.join(am)+';'+''.join(f'[a{k}]' for k in range(len(audio)))+f'amix=inputs={len(audio)}:normalize=0,apad,atrim=0:{total}[a]'
    else:
        fl+=f';anullsrc=r=48000:cl=stereo,atrim=0:{total}[a]'
    sh(['ffmpeg','-v','error','-y']+ins+['-filter_complex',fl,'-map','[v]','-map','[a]','-t',f'{total:.3f}']+ENC+[out])
    return out
