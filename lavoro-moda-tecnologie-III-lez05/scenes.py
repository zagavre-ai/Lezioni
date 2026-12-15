import json, os, re, subprocess, sys, wave
sys.path.insert(0,'/tmp/claude-0/s/025261202947/scratchpad/lez05/build')
from lib import *
from ins import INS
from playwright.sync_api import sync_playwright
R='/tmp/claude-0/s/025261202947/scratchpad/lez05'
VOX='/tmp/claude-0/s/025261202947/scratchpad/wt_voci/scambio/moda-tecnologie-III-lez05/vox'
SND='/home/user/Lezioni/kit/suoni'
FPS=30
def vdur(n,text=None):
    p=f'{VOX}/{n}.wav'
    if os.path.exists(p):
        w=wave.open(p); return w.getnframes()/w.getframerate()
    tx=text if text is not None else ''
    return len(tx.split())/2.5+0.5   # stima, solo per il segnaposto
VTXT={}
import json as _j
for v in _j.load(open(f'{B}/testi_voci.json')): VTXT[v['nome']]=v['testo']
def D(n): return vdur(n,VTXT.get(n,''))
def has(n): return os.path.exists(f'{VOX}/{n}.wav')
NAVYJS='''
const E=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
function bg(t){const c=document.querySelectorAll('.bl');c.forEach((e,i)=>{const a=t*(0.18+i*0.05)+i*1.7;e.style.transform=`translate(${Math.sin(a)*140}px,${Math.cos(a*0.8)*90}px)`;});}
function fadeall(t,D){const f=Math.max(1-E(t/0.3),E((t-(D-0.3))/0.3));document.getElementById('fd').style.opacity=f;}
'''
NAVYCSS='''<style>html,body{background:#0B1530!important;color:#fff}
.bl{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(32,96,175,.55),rgba(32,96,175,0) 68%)}
#fd{position:fixed;left:0;top:0;width:1920px;height:1080px;background:#fff;opacity:1;z-index:99}
.lab{position:absolute;left:100px;top:90px;font:700 30px FigB;letter-spacing:.16em;color:#FFE600}
.foot{color:#9DB7E3!important}
</style>'''
def navy_base(extra=''):
    return f'<!doctype html><meta charset=utf-8><link rel=stylesheet href="file://{B}/common.css">{NAVYCSS}<body>'\
      '<div class=bl style="left:-200px;top:-150px;width:900px;height:900px"></div><div class=bl style="left:1000px;top:300px;width:1100px;height:1100px"></div><div class=bl style="left:500px;top:-300px;width:700px;height:700px;opacity:.7"></div>'\
      +extra+f'<div class=foot><div>{MAT}</div><div></div></div><div id=fd></div>'
def html_titolo(a):
    h=navy_base(f'<div class=lab id=l>ARGOMENTO {a["n"]}</div><div id=t style="position:absolute;left:100px;top:300px;width:1600px;font:800 110px/1.08 Bri;color:#fff">{esc(a["titolo"])}</div><div id=u style="position:absolute;left:100px;top:700px;width:240px;height:10px;background:#FFE600;border-radius:5px"></div>')
    h+=f'<script>window.DUR=DATA.dur;{NAVYJS}function render(t){{bg(t);const e=E((t-0.15)/0.6);l.style.opacity=e;t_=document.getElementById("t");t_.style.opacity=E((t-0.3)/0.6);t_.style.transform="translateY("+(30*(1-E((t-0.3)/0.6)))+"px)";u.style.width=(240+900*E((t-0.8)/1.2))+"px";fadeall(t,DUR);}}</script>'
    return h
def html_righe(lab,titolo,righe,pages,steps,def_=None):
    """righe = [(testo, def|None)], steps = [[t0,t1]], pages = lista di liste di indici"""
    h=navy_base(f'<div class=lab>{esc(lab)}</div><div style="position:absolute;left:100px;top:140px;width:1700px;font:800 72px/1.05 Bri;color:#fff">{esc(titolo)}</div><div id=rows style="position:absolute;left:100px;top:250px;width:1720px"></div>')
    h+='<script>'+NAVYJS+'''
const R=DATA.righe, ST=DATA.steps, PG=DATA.pages; const box=document.getElementById('rows');
R.forEach((r,i)=>{const d=document.createElement('div');d.className='row';d.id='r'+i;d.innerHTML='<div class=h>'+r[0]+'</div>'+(r[1]?'<div class=d>'+r[1]+'</div>':'');box.appendChild(d);});
function render(t){bg(t);
 let pg=0;PG.forEach((p,k)=>{if(t>=ST[p[0]][0]-0.2)pg=k});
 R.forEach((r,i)=>{const d=document.getElementById('r'+i);const inpg=PG[pg].includes(i);d.style.display=inpg?'block':'none';
  if(!inpg)return;const s=ST[i];const on=t>=s[0]&&t<s[1]+0.15;const sh=t>=s[0]-0.1;
  d.style.opacity=sh?(on?1:0.72):0;d.style.transform='translateX('+(40*(1-E((t-s[0])/0.4)))+'px)';d.classList.toggle('on',on);});
 fadeall(t,DATA.dur);}
</script><style>.row{margin:0 0 12px;padding:10px 28px;border-radius:18px;border:3px solid rgba(255,255,255,.25);font-size:44px;line-height:1.2;color:#fff}
.row .h{font:600 46px/1.2 FigS}.row .d{font:400 34px/1.25 Fig;margin-top:6px;color:#DCE6F7}
.row.on{background:#FFE600;color:#0B1530;border-color:#FFE600;box-shadow:0 0 0 6px rgba(255,230,0,.35)}.row.on .d{color:#0B1530}
.row.on .h{color:#0B1530}</style>'''
    return h
def html_quiz(a_title, n):
    h=navy_base(f'<div class=lab>QUIZ DI RIPASSO</div><div id=t style="position:absolute;left:100px;top:330px;font:800 170px/1 Bri;color:#fff">Quiz</div><div style="position:absolute;left:100px;top:560px;width:1700px;font:600 48px/1.25 FigS;color:#DCE6F7" id=s>{esc(a_title)}</div><div id=r style="position:absolute;left:100px;top:760px;padding:14px 30px;border-radius:40px;background:#FFE600;color:#0B1530;font:700 40px FigB">5 domande · serve almeno l\'80% per continuare</div>')
    h+=f'<script>{NAVYJS}function render(t){{bg(t);t_=document.getElementById("t");t_.style.opacity=E((t-0.45)/0.5);t_.style.transform="scale("+(0.9+0.1*E((t-0.45)/0.5))+")";s.style.opacity=E((t-0.8)/0.5);r.style.opacity=E((t-1.2)/0.5);fadeall(t,DATA.dur);}}</script>'
    return h
def html_fine(txt):
    h=navy_base(f'<div id=t style="position:absolute;left:0;top:420px;width:1920px;text-align:center;font:800 130px/1 Bri;color:#fff">{esc(txt)}</div>')
    h+=f'<script>{NAVYJS}function render(t){{bg(t);document.getElementById("t").style.opacity=E((t-0.4)/0.8);fadeall(t,DATA.dur);}}</script>'
    return h
def html_insert(q,chips,imgs,times,dur,page=None):
    """times = istanti d'ingresso dei riquadri; imgs cambiano a metà tra i riquadri"""
    h=f'<!doctype html><meta charset=utf-8><link rel=stylesheet href="file://{B}/common.css"><body>'
    h+='<style>#fd{position:fixed;left:0;top:0;width:1920px;height:1080px;background:#fff;opacity:1;z-index:99}.ch{position:absolute;left:60px;width:880px;padding:18px 26px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;font:600 36px/1.25 FigS;opacity:0;box-shadow:0 6px 16px rgba(80,90,110,.18)}.ch.on{border-color:#FFE600;box-shadow:0 0 0 6px #FFE600}.pic{position:absolute;left:980px;top:230px;width:880px;height:560px;overflow:hidden;border-radius:20px;background:#fff;box-shadow:0 8px 24px rgba(80,90,110,.25)}.pic img{position:absolute;left:0;top:0;width:880px;height:560px;object-fit:contain;opacity:0}</style>'
    h+=f'<div class=k>APPROFONDIMENTO</div><div class=rule></div><div class=tt style="font-size:60px">{esc(q)}</div>'
    for i,c in enumerate(chips): h+=f'<div class=ch id=c{i}>{esc(c)}</div>'
    h+='<div class=pic>'+''.join(f'<img id=i{j} src="file://{imgpath(n)}">' for j,n in enumerate(imgs))+'</div>'
    h+=f'<div class=foot><div>{MAT}</div><div></div></div><div id=fd></div>'
    h+='<script>const E=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};const TT=DATA.times,NI=DATA.nimg,DUR=DATA.dur;'
    h+='''let y0=Math.max(260,document.querySelector('.tt').offsetTop+document.querySelector('.tt').offsetHeight+34);
const cs=[...document.querySelectorAll('.ch')];let y=y0;cs.forEach(c=>{c.style.top=y+'px';y+=c.offsetHeight+26;});
function render(t){let on=-1;TT.forEach((s,i)=>{if(t>=s)on=i});
 cs.forEach((c,i)=>{const e=E((t-TT[i])/0.45);c.style.opacity=e*(i==on?1:0.72);c.style.transform='translateY('+(18*(1-e))+'px)';c.classList.toggle('on',i==on)});
 // immagini: la prima dall'inizio, le altre quando entra il riquadro a loro assegnato
 for(let j=0;j<NI;j++){const t0=j==0?0:TT[Math.floor(j*TT.length/NI)]-0.2;const t1=j==NI-1?1e9:TT[Math.floor((j+1)*TT.length/NI)]-0.2;
   const im=document.getElementById('i'+j);const a=E((t-t0)/0.6)*(1-E((t-t1)/0.6));im.style.opacity=a;
   const z=1.0+0.06*Math.min(1,Math.max(0,(t-t0)/Math.max(6,(Math.min(t1,DUR)-t0))));im.style.transform='scale('+z+')'}
 const f=Math.max(1-E(t/0.3),E((t-(DUR-0.3))/0.3));document.getElementById('fd').style.opacity=f;}
</script>'''
    return h
def html_cop_ben(dur):
    h=copertina_html(False,hi=-1)
    h=h.replace('<div id=x></div>','')
    h+='<div id=fd style="position:fixed;left:0;top:0;width:1920px;height:1080px;background:#fff;opacity:1;z-index:99"></div>'
    h+='''<script>const E=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
const big=document.querySelector('.big'),subs=document.querySelectorAll('.sub'),lis=document.querySelectorAll('.li'),fig=document.querySelector('.fig');
function render(t){big.style.opacity=E((t-0.3)/0.7);subs.forEach((s,i)=>{s.style.opacity=E((t-0.8-i*0.3)/0.6)});
 lis.forEach((l,i)=>{const e=E((t-2.0-i*0.45)/0.5);l.style.opacity=e*0.9;l.style.transform='translateX('+(30*(1-e))+'px)'});
 fig.style.opacity=E((t-0.6)/1.0);fig.style.transform='translateY('+(20*(1-E((t-0.6)/1.0)))+'px)';
 const f=Math.max(1-E(t/0.3),E((t-(DATA.dur-0.3))/0.3));document.getElementById('fd').style.opacity=f;}</script>'''
    return h
def render_scene(html, data, out, dur):
    f=f'{B}/pieces/{os.path.basename(out)}.html'; open(f,'w').write(html)
    n=int(round(dur*FPS)); data=dict(data); data['dur']=n/FPS
    with sync_playwright() as p:
        b=browser(p); pg=b.new_page(viewport={'width':1920,'height':1080})
        pg.add_init_script('window.DATA='+json.dumps(data)); pg.goto('file://'+f); pg.wait_for_timeout(500)
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-frames:v',str(n),'-r','30','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-an',out],stdin=subprocess.PIPE)
        for i in range(n):
            pg.evaluate(f'render({i/FPS})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=93))
        ff.stdin.close(); ff.wait(); b.close()
    return n
def fr(t): return int(round(t*FPS))
# ---------------- definizione dei pezzi ----------------
def piece(pid):
    """restituisce (frames, eventi_audio, html, data)"""
    ev=[]  # (offset_s, kind, file)
    if pid=='BEN':
        d=1.2+D('BEN')+1.6; ev=[(1.2,'voce','BEN')]
        return fr(d),ev,html_cop_ben(d),{}
    m=re.match(r'T(\d)$',pid)
    if m:
        a=ARG[int(m[1])-1]; d=4.0; ev=[(1.0,'jingle','titolo.wav')]
        return fr(d),ev,html_titolo(a),{}
    m=re.match(r'AN(\d)$',pid)
    if m:
        k=int(m[1]); a=ARG[k-1]; I=INS[k]; vd=D(f'A{k}_APPROF'); lead=1.3
        d=lead+vd+1.3; ev=[(lead,'voce',f'A{k}_APPROF')]
        # istanti d'ingresso dei riquadri in proporzione alle frasi della voce
        sents=re.split(r'(?<=[.?!])\s+',VTXT[f'A{k}_APPROF']); tot=sum(len(s) for s in sents)
        cum=[0]
        for s in sents: cum.append(cum[-1]+len(s))
        n=len(I['chips']); times=[]
        for i in range(n):
            si=min(len(sents)-1,int(round(i*len(sents)/n))); times.append(lead+vd*cum[si]/tot+(0.0 if i else 0.3))
        times=[max(0.6,t) for t in times]
        return fr(d),ev,html_insert(I['q'],I['chips'],I['imgs'],times,d),{'times':times,'nimg':len(I['imgs'])}
    m=re.match(r'R(\d)$',pid)
    if m:
        k=int(m[1]); a=ARG[k-1]; lead=3.5; t=lead; steps=[]; ev=[(0.3,'jingle','repaso.wav')]
        for i,(s,v) in enumerate(a['pil']):
            dd=D(f'A{k}_PIL{i+1}'); steps.append([t,t+dd]); ev.append((t,'voce',f'A{k}_PIL{i+1}')); t+=dd+0.55
        d=t+0.6
        righe=[[s,None] for s,v in a['pil']]
        return fr(d),ev,html_righe('RIPASSO',a['titolo'],righe,None,steps),{'righe':righe,'steps':steps,'pages':[list(range(len(righe)))]}
    m=re.match(r'Q(\d)$',pid)
    if m:
        k=int(m[1]); a=ARG[k-1]; ev=[(0.5,'jingle','quiz.wav')]; d=4.0
        if k==1 and has('QUIZ_INTRO'):
            d=4.0+0.1+D('QUIZ_INTRO')+0.6; ev.append((3.9,'voce','QUIZ_INTRO'))
        return fr(d),ev,html_quiz(a['titolo'],k),{}
    if pid=='GL':
        lead=3.5; t=lead; steps=[]; ev=[(0.3,'jingle','repaso.wav')]
        for i in range(len(GLOS)):
            dd=D(f'GL{i+1}'); steps.append([t,t+dd]); ev.append((t,'voce',f'GL{i+1}')); t+=dd+0.5
        righe=[[a,b] for a,b in GLOS]
        return fr(t+0.6),ev,html_righe('GLOSSARIO','Le parole della lezione',righe,None,steps),{'righe':righe,'steps':steps,'pages':[list(range(0,5)),list(range(5,10))]}
    if pid=='RF':
        lead=3.5; t=lead; steps=[]; ev=[(0.3,'jingle','repaso.wav')]
        for i,(s,v) in enumerate(RIP):
            dd=D(f'RIP{i+1}') if has(f'RIP{i+1}') else 1.0; steps.append([t,t+dd]); ev.append((t,'voce',f'RIP{i+1}')); t+=dd+0.5
        righe=[[f'{i+1}  {s}',None] for i,(s,v) in enumerate(RIP)]
        return fr(t+0.6),ev,html_righe('RIPASSO FINALE','Che cosa abbiamo visto',righe,None,steps),{'righe':righe,'steps':steps,'pages':[list(range(len(righe)))]}
    if pid=='VF':
        ev=[(0.5,'jingle','quiz.wav')]; d=4.0
        if has('VER_INTRO'): d=4.0+0.1+D('VER_INTRO')+0.6; ev.append((3.9,'voce','VER_INTRO'))
        a={'titolo':'Verifica finale'}
        h=html_quiz('Verifica finale di sbarramento',0).replace('QUIZ DI RIPASSO','VERIFICA FINALE').replace('>Quiz<','>Verifica<').replace('5 domande','7 domande').replace('font:800 170px','font:800 150px')
        return fr(d),ev,h,{}
    if pid=='FIN':
        return fr(5.4),[(0.1,'jingle','finale.wav')],html_fine('Fine della lezione'),{}
    if pid=='CI':
        return fr(3.5),[(0.3,'jingle','titolo.wav')],html_fine('Compiti'),{}
    if pid=='CO':
        st=compiti_tempi(); d=D('COMPITI'); lead=0.5
        steps=[lead+x for x in st]
        return fr(lead+d+0.8),[(lead,'voce','COMPITI')],html_compiti(steps),{'testi':[e['testo'] for e in COMP]+[FINALE_C],'steps':steps}
    raise KeyError(pid)

COMP=json.load(open('/tmp/claude-0/s/025261202947/scratchpad/wt_voci/scambio/moda-tecnologie-III-lez05/compiti.json'))['esercizi']
FINALE_C='Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.'
def compiti_tempi():
    """inizio di ogni compito (5) e della riga finale, in secondi dall'inizio della voce"""
    p=f'{B}/compiti_tempi.json'
    if os.path.exists(p): return json.load(open(p))
    tx=[e['testo'] for e in COMP]+[FINALE_C]; n=[len(x) for x in tx]; tot=D('COMPITI'); t=0; out=[]
    for k in n: out.append(round(t,2)); t+=tot*k/sum(n)
    return out
def html_compiti(steps):
    h=navy_base('<div class=lab>COMPITI</div><div id=cnt style="position:absolute;left:100px;top:150px;font:800 64px/1.05 Bri;color:#fff"></div><div id=box style="position:absolute;left:100px;top:300px;width:1720px;min-height:420px;padding:36px 44px;border-radius:24px;border:6px solid #FFE600;background:rgba(255,255,255,.07);box-shadow:0 0 0 8px rgba(255,230,0,.3);font:600 46px/1.3 FigS;color:#fff"></div><div id=dots style="position:absolute;left:100px;top:880px;font:700 36px FigB;color:#DCE6F7"></div>')
    h+='<script>'+NAVYJS+'''
const TX=DATA.testi, ST=DATA.steps;
function render(t){bg(t);let k=-1;ST.forEach((s,i)=>{if(t>=s-0.1)k=i});
 const b=document.getElementById('box'),c=document.getElementById('cnt'),d=document.getElementById('dots');
 if(k<0){b.style.opacity=0;c.textContent='';d.textContent='';}
 else{const last=k>=TX.length-1;b.textContent=TX[k];
  const e=E((t-ST[k])/0.5);b.style.opacity=e;b.style.transform='translateY('+(24*(1-e))+'px)';
  c.textContent=last?'Consegna':'Compito '+(k+1)+' di '+(TX.length-1);
  d.textContent=last?'':TX.slice(0,-1).map((x,i)=>i===k?'● ':'○ ').join('');
  b.style.fontSize=last?'54px':'44px';}
 fadeall(t,DATA.dur);}
</script>'''
    return h
def build(pid):
    n,ev,h,data=piece(pid)
    out=f'{B}/pieces/{pid}_v.mp4'; render_scene(h,data,out,n/FPS)
    json.dump({'id':pid,'frames':n,'sec':n/FPS,'eventi':ev},open(f'{B}/pieces/{pid}.json','w'))
    print(pid,'ok',n/FPS,flush=True)
if __name__=='__main__':
    for pid in sys.argv[1:]: build(pid)
