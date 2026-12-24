import sys,json,subprocess,os,html as H
sys.path.insert(0,'/home/user/w/pr2')
from eng import *
MAT='Ideazione, progettazione e industrializzazione dei prodotti di moda'
CSS='''
@font-face{font-family:Br;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}
*{box-sizing:border-box}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530;font-family:Figtree}
body.dk{background:linear-gradient(135deg,#0B1530 0%,#13296A 100%);color:#fff}
.orb{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(96,150,255,.35),rgba(96,150,255,0) 70%)}
[data-in]{opacity:0}
.k{position:absolute;left:60px;top:36px;font:700 22px Figtree;letter-spacing:.14em;color:#2060AF}
.dk .k{color:#FFE600}
.rule{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#CBD5E1}
.foot{position:absolute;left:60px;bottom:24px;font:700 20px Figtree;color:#2060AF;letter-spacing:.04em}
.H{font-family:Br;font-weight:800}
.card{padding:18px 28px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;font:400 38px/1.3 Figtree;color:#0B1530}
.dk .card{background:rgba(255,255,255,.09);border-color:rgba(255,255,255,.28);color:#fff}
.card.on{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600;background:#fff;color:#0B1530}
.dk .card.on{border-color:#FFE600;background:rgba(255,230,0,.14);color:#fff;box-shadow:0 0 0 5px #FFE600}
.n{padding:12px 20px;border-radius:16px;font:400 38px/1.17 Figtree;color:#0B1530;border:5px solid}
.n b{font-weight:700}
.n.on{box-shadow:0 0 0 8px #FFE600}
.pes{background:#FFDCC6;border-color:#C2410C;font:800 46px/1.1 Br;text-align:center}
.pag{background:#FFF3BF;border-color:#A16207;font:800 38px/1.1 Br;text-align:center;padding:12px 16px}
.men{background:#DDF3E4;border-color:#15803D}.cel{background:#DCEEFB;border-color:#1D4ED8}.lil{background:#EBDDFB;border-color:#7E22CE}
.grp:has(.lh){break-inside:avoid}.c2{column-count:2;column-gap:24px}.n ul{margin:0;padding-left:30px}.n li{margin:0}.n .lh{font-weight:700;margin-top:4px}
.leg{position:absolute;right:50px;top:24px;display:flex;gap:16px;font:600 20px Figtree;color:#0B1530}
.leg span{display:flex;align-items:center;gap:6px}.leg i{display:inline-block;width:22px;height:16px;border-radius:4px;border:3px solid}
'''
JS='''
const ease=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
const E=[...document.querySelectorAll('[data-in]')];const KB=[...document.querySelectorAll('[data-kb]')];const OR=[...document.querySelectorAll('.orb')];
function render(t){
 E.forEach(e=>{const a=+e.dataset.in;let p=ease((t-a)/0.45);if(e.dataset.out)p*=1-ease((t-(+e.dataset.out))/0.35);
  e.style.opacity=p;if(!e.dataset.still&&e.tagName!='path')e.style.transform=(e.dataset.tf||'')+` translateY(${18*(1-p)}px)`;
  if(e.dataset.hl0!==undefined){e.classList.toggle('on',t>=+e.dataset.hl0&&t<+e.dataset.hl1)}});
 KB.forEach(e=>{const d=+e.dataset.kb;e.style.transform=`scale(${1+0.06*Math.min(1,t/d)})`});
 OR.forEach((o,i)=>{o.style.transform=`translate(${Math.sin(t*0.3+i*2)*80}px,${Math.cos(t*0.25+i*1.7)*60}px)`});
}
function lineTo(p,c,mode){const r=document.getElementById('cv').getBoundingClientRect();const a=p.getBoundingClientRect(),b=c.getBoundingClientRect();let d;
 if(mode=='dn'){const x1=a.left+a.width/2,y1=a.bottom,x2=b.left+b.width/2,y2=b.top,m=(y1+y2)/2;d=`M${x1} ${y1}V${m}H${x2}V${y2}`}
 else{const x1=a.left+a.width/2,y1=a.top,x2=b.left+b.width/2,y2=b.bottom,m=(y1+y2)/2;d=`M${x1} ${y1}V${m}H${x2}V${y2}`}
 return d}
'''
def doc(body,dark=False,extra=''):
    orbs=''.join(f'<div class="orb" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px"></div>' for x,y,s in [(100,80,700),(1200,500,800),(700,-200,600)]) if dark else ''
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{extra}</style></head><body class="{"dk" if dark else ""}">{orbs}{body}<script>{JS}</script></body></html>'
def e(s):return H.escape(s)
def at(t,hl=None,out=None,still=False):
    s=f'data-in="{t:.3f}"'
    if hl:s+=f' data-hl0="{hl[0]:.3f}" data-hl1="{hl[1]:.3f}"'
    if out:s+=f' data-out="{out:.3f}"'
    if still:s+=' data-still="1"'
    return s
LEAD=0.8
def run(name,html,total,audio,wins=None,step=1):
    """audio: [(file,t,gain)] ; wins: [(a,b)] finestre da rendere; None = continuo"""
    out=OUT+name+'.mp4'
    if os.path.exists(out+'.ok'):return
    open(OUT+name+'.html','w').write(html)
    N=int(round(total*30)); last=None
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',OUT+name+'_m.mp4'],stdin=subprocess.PIPE)
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']);pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+OUT+name+'.html');pg.wait_for_timeout(500)
        for i in range(N):
            t=i/30
            need=last is None or (wins is None and i%step==0) or (wins is not None and any(a<=t<=b for a,b in wins))
            if need:
                pg.evaluate(f'render({t})');last=pg.screenshot(type='jpeg',quality=95)
            ff.stdin.write(last)
        ff.stdin.close();ff.wait();br.close()
    ins=[];fl=[]
    for k,(f,t,g) in enumerate(audio):
        ins+=['-i',f];fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g},adelay={int(t*1000)}|{int(t*1000)}[a{k}]')
    fc=';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(len(audio)))+f'amix=inputs={len(audio)}:normalize=0:dropout_transition=0,apad,atrim=0:{total:.3f}[a]'
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-i',OUT+name+'_m.mp4','-filter_complex',fc,'-map',f'{len(audio)}:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-shortest',out],check=True)
    os.remove(OUT+name+'_m.mp4');open(out+'.ok','w').close();print('ok',name,round(total,1),flush=True)
def fade_audio_voice(n,t): return (VOX+n+'.wav',t,1.0)
# ---------------- scene ----------------
def sc_titolo(n):
    body=f'<div class="H" {at(0.2)} style="position:absolute;left:160px;top:330px;font-size:34px;color:#FFE600;letter-spacing:.2em;font-family:Figtree;font-weight:700">ARGOMENTO</div><div class="H" {at(0.5)} style="position:absolute;left:160px;top:400px;width:1560px;font-size:110px;line-height:1.05">{e(TIT[n])}</div><div {at(0.9)} style="position:absolute;left:160px;top:380px;width:240px;height:8px;background:#FFE600"></div>'
    return doc(body,True)
def sc_quiz(n):
    body=f'<div {at(0.4)} style="position:absolute;left:160px;top:380px;font:700 34px Figtree;letter-spacing:.2em;color:#FFE600">METTITI ALLA PROVA</div><div class="H" {at(0.6)} style="position:absolute;left:160px;top:450px;font-size:130px">Quiz</div><div {at(0.9)} style="position:absolute;left:160px;top:620px;font:400 48px Figtree;width:1500px">{e(TIT[n])}</div>'
    return doc(body,True)
def sc_cover():
    items=''.join(f'<div class="card" {at(2.5+i*0.5)} style="margin-bottom:12px;font-size:34px;padding:12px 24px">{e(TIT[i+1])}</div>' for i in range(6))
    body=f'<div {at(0.3)} style="position:absolute;left:100px;top:90px;font:700 30px Figtree;letter-spacing:.14em;color:#FFE600">{e(MAT.upper())}</div><div class="H" {at(0.6)} style="position:absolute;left:100px;top:180px;font-size:150px;line-height:1">Il costume greco</div><div style="position:absolute;left:100px;top:440px;width:780px">{items}</div><img {at(1.0)} data-still="1" src="file://{IMGP}IMG_COPERTINA.png" style="position:absolute;right:60px;top:400px;width:960px;border-radius:20px;box-shadow:0 14px 40px rgba(0,0,0,.45)"><div {at(0.8)} style="position:absolute;left:100px;top:360px;font:400 36px Figtree;color:#cfe0ff">Tecnico Sistema Moda · III-IV anno</div>'
    return doc(body,True)
def sc_approf(n):
    d=APPROF[n];nm=f'A{n}_APPROF';D=dur(nm);tl=times(nm,[l[1] for l in d['L']])
    cards='';T=[]
    for i,((t,k),a) in enumerate(zip(d['L'],tl)):
        b=tl[i+1] if i+1<len(tl) else D+1
        cards+=f'<div class="card" {at(LEAD+a-0.2,(LEAD+a-0.1,LEAD+b-0.1))}>{e(t)}</div>'
    imgs=''
    ik=[times(nm,[x[1]])[0] if x[1] else 0 for x in d['img']]
    for j,(f,k) in enumerate(d['img']):
        s=LEAD+ik[j]-0.2 if k else 0.3; o=(LEAD+ik[j+1]-0.2) if j+1<len(d['img']) else None
        imgs+=f'<img data-in="{s:.3f}"{f" data-out=\"{o:.3f}\"" if o else ""} data-still="1" data-kb="{D+3}" src="file://{IMGP}{f}" style="position:absolute;left:0;top:0;width:940px;height:529px;object-fit:cover;transform-origin:center">'
    body=f'<div class="k">APPROFONDIMENTO</div><div class="rule"></div><div class="H" {at(0.2)} style="position:absolute;left:60px;top:100px;font-size:60px;color:#2060AF;width:1790px">{e(d["h"])}</div><div style="position:absolute;left:60px;top:230px;width:940px;height:529px;overflow:hidden;border-radius:18px;box-shadow:0 12px 30px rgba(60,70,90,.35)">{imgs}</div><div style="position:absolute;left:1040px;top:230px;width:820px;display:flex;flex-direction:column;gap:12px">{cards}</div>'
    return doc(body),D+LEAD+1.0,[(VOX+nm+'.wav',LEAD,1.0)]
def mapbox(cls,inner,i,at_):
    return f'<div class="n {cls}" id="{i}" {at_}>{inner}</div>'
def leaf_html(lines):
    out='';ul=False;g=False
    for k,t in lines:
        if k=='h':
            if ul:out+='</ul>';ul=False
            if g:out+='</div>'
            out+='<div class="grp"><div class="lh">'+e(t)+'</div>';g=True
        else:
            if not g:out+='<div class="grp">';g=True
            if not ul:out+='<ul>';ul=True
            out+=f'<li>{e(t)}</li>'
    if ul:out+='</ul>'
    if g:out+='</div>'
    return out
def sc_mappa(n):
    M=MAPS[n];nm=f'A{n}_MAPPA';D=dur(nm);f,_,_=clock(nm);txt=TEXTS[nm]
    q=txt.index('?')+1
    tr=f(q+1)  # root dopo la domanda
    hk=times(nm,[h[1] for h in M['heads']],start=q)
    B=[('r',tr)];
    for i,h in enumerate(M['heads']):B.append((f'h{i}',hk[i]));B.append((f'l{i}',hk[i]+1.1))
    ends={}
    order=[b[0] for b in B]
    # highlight: root fino alla testa 0; testa fino alla foglia; foglia fino alla prossima testa
    tm=dict(B)
    nxt=lambda i:tm[order[i+1]] if i+1<len(order) else D
    hl={o:(tm[o],nxt(k)) for k,o in enumerate(order)}
    A=lambda i:at(LEAD+tm[i]-0.15,(LEAD+hl[i][0]-0.1,LEAD+hl[i][1]-0.1))
    heads=''
    for i,(ht,_,lines,col) in enumerate(M['heads']):
        heads+=f'<div class="col" id="c{i}"><div class="n pag" id="h{i}" {A(f"h{i}")}>{e(ht)}</div><div class="gp" style="height:46px"></div><div class="n {col}" id="l{i}" {A(f"l{i}")}>{leaf_html(lines)}</div></div>'
    root=f'<div class="n pes" id="r" {A("r")}>{e(M["root"][0])}</div>'
    k=len(M['heads'])
    if M.get('m5'):
        cells=[f'<div class="cell" id="c{i}" style="display:flex;flex-direction:column;height:100%;{'justify-content:flex-end' if i in (3,4,5) else ''}">'+(f'<div class="n {c}{' c2' if i==5 else ''}" id="l{i}" {A(f"l{i}")}>{leaf_html(ln)}</div><div style="height:8px"></div><div class="n pag" id="h{i}" {A(f"h{i}")}>{e(ht)}</div>' if i in (3,4,5) else f'<div class="n pag" id="h{i}" {A(f"h{i}")}>{e(ht)}</div><div style="height:8px"></div><div class="n {c}{' c2' if i==0 else ''}" id="l{i}" {A(f"l{i}")}>{leaf_html(ln)}</div>')+'</div>' for i,(ht,_,ln,c) in enumerate(M['heads'])]
        # riga alta: capelli(3),cura(4),altri(5) ; riga bassa: accessori(0),copricapi(1),calzature(2)
        grid=f'<div class="g5" style="position:absolute;left:60px;top:112px;width:1800px;display:grid;grid-template-columns:760px 560px 420px;column-gap:30px;row-gap:16px;grid-template-rows:auto 60px auto"><div style="grid-column:1;grid-row:1">{cells[5]}</div><div style="grid-column:2;grid-row:1">{cells[3]}</div><div style="grid-column:3;grid-row:1">{cells[4]}</div><div style="grid-column:1/4;grid-row:2;justify-self:center;display:flex;align-items:center">{root.replace("class=\"n pes\"","class=\"n pes\" style=\"font-size:38px;padding:8px 40px\"")}</div><div style="grid-column:1;grid-row:3">{cells[0]}</div><div style="grid-column:2;grid-row:3">{cells[1]}</div><div style="grid-column:3;grid-row:3">{cells[2]}</div></div>'
        top=f'<div class="H" {at(0.1)} style="position:absolute;left:60px;top:52px;font-size:34px;color:#2060AF;width:1800px;white-space:nowrap">{e(M["q"])}</div>'
        lay=top+grid
        conn=''.join(f'(()=>{{const p=document.getElementById("r"),c=document.getElementById("h{i}");P.push([lineTo(p,c,"{"up" if i in (3,4,5) else "dn"}"),"h{i}"]);}})();' for i in range(6))
        conn+=''.join(f'(()=>{{const p=document.getElementById("h{i}"),c=document.getElementById("l{i}");P.push([lineTo(p,c,"{"up" if i in (3,4,5) else "dn"}"),"l{i}"]);}})();' for i in range(6))
    else:
        top=f'<div class="H" {at(0.1)} style="position:absolute;left:60px;top:64px;font-size:40px;color:#2060AF;width:1500px;line-height:1.1">{e(M["q"])}</div>'
        lay=top+f'<div style="position:absolute;left:{960-480}px;top:175px;width:960px;display:flex;justify-content:center">{root.replace("class=\"n pes\"","class=\"n pes\" style=\"width:960px\"")}</div><div style="position:absolute;left:60px;top:{370 if k>2 else 340}px;width:1800px;display:flex;gap:40px;align-items:flex-start">{heads}</div>'
        conn=''.join(f'(()=>{{const p=document.getElementById("r"),c=document.getElementById("h{i}");P.push([lineTo(p,c,"dn"),"h{i}"]);}})();(()=>{{const p=document.getElementById("h{i}"),c=document.getElementById("l{i}");P.push([lineTo(p,c,"dn"),"l{i}"]);}})();' for i in range(k))
    leg='<div class="leg" '+at(0.1)+'><span><i style="background:#FFDCC6;border-color:#C2410C"></i>concetto centrale</span><span><i style="background:#DCEEFB;border-color:#1D4ED8"></i>date e sequenze</span><span><i style="background:#FFF3BF;border-color:#A16207"></i>parole chiave</span><span><i style="background:#DDF3E4;border-color:#15803D"></i>esempi e opere</span><span><i style="background:#EBDDFB;border-color:#7E22CE"></i>conseguenze</span></div>'
    if M.get('m5'): leg=leg.replace('top:24px','top:14px;right:30px;font-size:18px;gap:12px')
    svg='<svg id="cv" width="1920" height="1080" style="position:absolute;left:0;top:0"><g id="pp" stroke="#0B1530" stroke-width="5" fill="none"></g></svg>'
    js='<script>const P=[];window.addEventListener("load",()=>{'+conn+'const g=document.getElementById("pp");P.forEach(([d,id])=>{const p=document.createElementNS("http://www.w3.org/2000/svg","path");p.setAttribute("d",d);p.dataset.in=(+document.getElementById(id).dataset.in)-0.05;g.appendChild(p)});E.length=0;[...document.querySelectorAll("[data-in]")].forEach(x=>E.push(x));render(0)});</script>'
    body=svg+lay+leg+js
    return doc(body,False,'.col{flex:1;display:flex;flex-direction:column}.col .n{width:100%}'),D+LEAD+4.0,[(VOX+nm+'.wav',LEAD,1.0)],tm

def sc_ripasso(n):
    nm=f'A{n}_RIPASSO';D=dur(nm);L=RIP[n];ks=[f'{k}:' for k in RIPK[n]]
    tl=times(nm,ks);cards=''
    for i,(t,a) in enumerate(zip(L,tl)):
        b=tl[i+1] if i+1<len(tl) else D
        cards+=f'<div class="card" {at(LEAD+a-0.2,(LEAD+a-0.1,LEAD+b-0.1))} style="font-size:44px">{e(t)}</div>'
    body=f'<div class="k">RIPASSIAMO</div><div class="H" {at(0.2)} style="position:absolute;left:100px;top:110px;font-size:70px">{e(TIT[n])}</div><div style="position:absolute;left:100px;top:260px;width:1720px;display:flex;flex-direction:column;gap:18px">{cards}</div>'
    return doc(body,True),D+LEAD+1.2,[(SND+'repaso.wav',0.2,1.0),(VOX+nm+'.wav',LEAD+0.8,1.0)]
def sc_glossario():
    nm='GLOSSARIO';D=dur(nm);ks=[g[0]+':' for g in GLOS];tl=times(nm,ks);cards=''
    for i,((t,dd,_),a) in enumerate(zip(GLOS,tl)):
        b=tl[i+1] if i+1<len(tl) else D
        col=i%2;row=i//2
        cards+=f'<div class="card" {at(LEAD+a-0.2,(LEAD+a-0.1,LEAD+b-0.1))} style="position:absolute;left:{80+col*900}px;top:{190+row*110}px;width:860px;font-size:32px;padding:10px 20px;line-height:1.2"><b style="color:#FFE600;font-size:36px">{e(t)}</b> · {e(dd)}</div>'
    body=f'<div class="k">GLOSSARIO</div><div class="H" {at(0.2)} style="position:absolute;left:80px;top:90px;font-size:64px">Le parole della lezione</div>{cards}'
    return doc(body,True),D+LEAD+1.5,[(SND+'repaso.wav',0.2,1.0),(VOX+nm+'.wav',LEAD+0.8,1.0)]
MAPPNG='/home/user/w/sc/mapfin/'
def sc_rf():
    nm='RIPASSO_FINALE';D=dur(nm);tl=times(nm,[f'{r[1]}:' for r in RF]);body='<div class="k">RIPASSO FINALE</div>'
    for i,((t,lab,n),a) in enumerate(zip(RF,tl)):
        b=tl[i+1] if i+1<len(tl) else D+1
        s=LEAD+a-0.2;o=LEAD+b-0.2 if i+1<len(tl) else None
        src=(f'file://{MAPPNG}{n if n!=5 else 6}.png') if n!=5 else f'file://{IMGP}IMG_A5_CALZATURE.png'
        if n==6: src=f'file://{MAPPNG}6.png'
        oo=f' data-out="{o:.3f}"' if o else ''
        body+=f'<div data-in="{s:.3f}"{oo} data-still="1" style="position:absolute;left:0;top:0;width:1920px;height:1080px"><div class="H" style="position:absolute;left:100px;top:90px;font-size:56px;width:1700px"><span style="color:#FFE600;font-size:30px;font-family:Figtree;letter-spacing:.14em;display:block">{e(lab.upper())}</span>{e(t)}</div><div style="position:absolute;left:260px;top:240px;width:1400px;height:787px;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 12px 40px rgba(0,0,0,.5)"><img src="{src}" style="width:1400px;height:787px;object-fit:contain"></div></div>'
    return doc(body,True),D+LEAD+1.5,[(SND+'repaso.wav',0.2,1.0),(VOX+nm+'.wav',LEAD+0.8,1.0)]
def sc_spiegone():
    nm='SPIEGONE';D=dur(nm);tl=times(nm,[s[1] for s in SP]);body='<div class="k">PRIMA DI CONTINUARE: RIPASSIAMO</div>'
    for i,((t,k,n),a) in enumerate(zip(SP,tl)):
        b=tl[i+1] if i+1<len(tl) else D+1
        s=LEAD+a-0.3;o=LEAD+b-0.3 if i+1<len(tl) else None;oo=f' data-out="{o:.3f}"' if o else ''
        im=['IMG_A1_TELAIO','IMG_A2_PEPLO','IMG_A3_CHITONE','IMG_A4_SOLDATO'][i]
        body+=f'<div data-in="{s:.3f}"{oo} data-still="1" style="position:absolute;left:0;top:0;width:1920px;height:1080px"><div class="H" style="position:absolute;left:80px;top:90px;font-size:60px;width:1760px">{e(t)}</div><img src="file://{IMGP}{im}.png" style="position:absolute;left:80px;top:260px;width:800px;height:450px;object-fit:cover;border-radius:16px;box-shadow:0 10px 30px rgba(0,0,0,.5)"><div style="position:absolute;left:940px;top:260px;width:900px;height:506px;background:#fff;border-radius:16px;overflow:hidden"><img src="file://{MAPPNG}{n}.png" style="width:900px;height:506px;object-fit:contain"></div></div>'
    return doc(body,True),D+LEAD+1.5,[(SND+'repaso.wav',0.2,1.0),(VOX+nm+'.wav',LEAD+0.8,1.0)]
def sc_verifica():
    D=dur('VERIFICA');body=f'<div {at(0.4)} style="position:absolute;left:160px;top:370px;font:700 34px Figtree;letter-spacing:.2em;color:#FFE600">ULTIMO PASSO</div><div class="H" {at(0.6)} style="position:absolute;left:160px;top:440px;font-size:110px;width:1600px;line-height:1.05">Verifica di sbarramento</div><div {at(1.0)} style="position:absolute;left:160px;top:700px;font:400 48px Figtree">Per continuare serve almeno l\'80% di risposte esatte</div>'
    return doc(body,True),D+LEAD+1.2,[(SND+'quiz.wav',0.5,1.0),(VOX+'VERIFICA.wav',LEAD+0.6,1.0)]
def sc_compiti_intro():
    body=f'<div class="H" {at(0.3)} style="position:absolute;left:160px;top:420px;font-size:170px">Compiti</div><div {at(0.7)} style="position:absolute;left:160px;top:640px;width:340px;height:8px;background:#FFE600"></div>'
    return doc(body,True),3.5,[(SND+'titolo.wav',0.3,1.0)]
CT=[ "Quali sono le categorie fondamentali in cui si suddividono le vesti greche (endymata ed epiblemata) e come si differenziavano strutturalmente dal punto di vista sartoriale?","Che cos'è il peplo dorico, quali varianti (chiuso o aperto) presentava e quali particolari caratteristiche aveva il peplo indossato dalle ragazze spartane?","Quali erano le differenze principali tra il chitone ionico e il peplo, e in quali varianti strutturali si articolava il chitone femminile basandosi sulle modalità di cucitura o unione dei teli?","Quale ruolo e significato rivestiva l'himation nell'abbigliamento greco e in che modo le differenti modalità di drappeggio comunicavano lo status sociale o l'educazione del cittadino?","Quali erano le calzature tipiche dell'antica Grecia (come il krepis, l'embades, l'endromis e il coturno) e quali copricapi o acconciature completavano l'aspetto di uomini e donne?"]
def sc_compiti():
    D=dur('COMPITI');T=json.load(open(VOX+'COMPITI_tempi.json'));cards='';last=times('COMPITI',['Svolgi i compiti'])[0]
    for i,t in enumerate(CT):
        s=T[1+i]['inizio_s'];f_=T[1+i]['fine_s'];a=LEAD+s
        cards+=f'<div class="card" {at(a-0.2,(a-0.1,LEAD+(last if i==4 else f_)+0.2))} style="font-size:33px;line-height:1.22;padding:12px 24px"><b style="color:#FFE600">Compito {i+1}</b> · {e(t)}</div>'
    last=times('COMPITI',['Svolgi i compiti'])[0]
    cards+=f'<div class="card" {at(LEAD+last-0.2,(LEAD+last-0.1,LEAD+D))} style="font-size:34px;padding:12px 24px">Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.</div>'
    body=f'<div class="k">I COMPITI</div><div style="position:absolute;left:80px;top:100px;width:1760px;display:flex;flex-direction:column;gap:14px">{cards}</div>'
    return doc(body,True),D+LEAD+1.5,[(VOX+'COMPITI.wav',LEAD,1.0)]
