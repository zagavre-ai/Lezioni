# -*- coding: utf-8 -*-
import sys,os,json,re,base64,io,glob
sys.path.insert(0,'/tmp/claude-0/s/518906046507/scratchpad/lav/py')
from lib import *
from dark import *
import kspec as K, voci as VO, plan as P, slide as SL
import schede as SC
OUT=f'{LAV}/out'; SND=f'{KIT}/suoni'; VOX=f'{LAV}/vox'; IMGD=f'{LAV}/img'
os.makedirs(f'{OUT}/png',exist_ok=True); os.makedirs(VOX,exist_ok=True); os.makedirs(IMGD,exist_ok=True)
LEAD=1.0; TAIL=0.7
def sents(t): return re.split(r'(?<=[.?!])\s+(?=[A-ZÀ-Ý«])',t.strip())
def find_vox(name):
    for e in ('wav','mp3','flac','m4a','ogg'):
        for d in (VOX,):
            f=f'{d}/{name}.{e}'
            if os.path.exists(f): return f
    return None
def prep_voice(name):
    """voce reale -> out/v_NAME.wav (tagliata ai bordi, dissolvenze 30 ms), ritorna (wav,dur,t0_sentence_starts) oppure stima"""
    S_=sents(VO.V[name]); n=[len(s) for s in S_]
    src=find_vox(name)
    if not src:
        d=sum(n)/13.5+0.4*len(S_); st=[];c=0.0
        for k in n: st.append(c); c+=k/13.5+0.4
        return None,d,st
    wav=f'{OUT}/v_{name}.wav'
    r=sh(['ffmpeg','-hide_banner','-i',src,'-af','silencedetect=noise=-38dB:d=0.12','-f','null','-']).stderr
    ss=[float(x) for x in re.findall(r'silence_start: (-?[\d.]+)',r)]; se=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',r)]
    D=dur(src)
    sil=list(zip(ss,se+[D]*(len(ss)-len(se))))
    s0=0.0; e1=D
    if sil and sil[0][0]<=0.02: s0=sil[0][1]; sil=sil[1:]
    if sil and sil[-1][1]>=D-0.02: e1=sil[-1][0]; sil=sil[:-1]
    s0=max(0,s0-0.04); e1=min(D,e1+0.08)
    if not os.path.exists(wav) or os.path.getmtime(wav)<os.path.getmtime(src):
        L=e1-s0
        sh(['ffmpeg','-y','-v','error','-i',src,'-af',f'atrim={s0:.3f}:{e1:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={L-0.04:.3f}:d=0.04,aresample=48000,aformat=channel_layouts=stereo','-c:a','pcm_s16le',wav])
    L=e1-s0; tot=sum(n); st=[0.0]; cum=0; prev=0.0
    cand=[(a+b)/2-s0 for a,b in sil if 0<(a+b)/2-s0<L]
    for k in range(1,len(S_)):
        cum+=n[k-1]; exp=cum/tot*L
        best=None
        for c in cand:
            if c>prev+0.3 and abs(c-exp)<0.22*L/len(S_)*1.0+0.8:
                if best is None or abs(c-exp)<abs(best-exp): best=c
        t=best if best is not None else exp
        t=max(t,prev+0.3); st.append(t); prev=t
    return wav,L,st
def b64(path,maxw=620,maxh=720):
    im=Image.open(path).convert('RGB'); im.thumbnail((maxw,maxh),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'JPEG',quality=90); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def imgpath(name):
    if not name: return None
    for e in ('png','jpg','jpeg','webp'):
        f=f'{IMGD}/{name}.{e}'
        if os.path.exists(f): return f
    f=f'{OUT}/png/{name}.png'
    return f if os.path.exists(f) else None
def sentence_state(st,t):
    k=0
    for i,x in enumerate(st):
        if t>=x-1e-9: k=i
    return k
def finish(name,states,total,wav,vstart,jingle=None,light=True,bed=True,extra=None):
    mp4=f'{OUT}/{name}.mp4'
    if light: comp=Comp(states,total,xf=0.3,fade_in=0.5,fade_out=0.4)
    else: comp=CompD(states,total,xf=0.3,fade_in=0.5,fade_out=0.4)
    (run_piece(comp,mp4,log=f'{OUT}/{name}.log') if light else run_dark(comp,mp4,log=f'{OUT}/{name}.log'))
    items=[]
    if jingle: items.append(jingle)
    if wav: items.append((wav,vstart,1.0))
    mix_audio(f'{OUT}/{name}.wav',total,items,bed=bed,bedgain=0.010)
    d=dict(total=total,real=bool(wav)); d.update(extra or {})
    json.dump(d,open(f'{OUT}/{name}.json','w')); open(mp4+'.ok','w').write('real' if wav else 'est')
# ---------------- STEPS (inserti, approfondimenti, spiegone) ----------------
CSS_ST="""
.bdg{position:absolute;left:60px;top:30px;padding:6px 18px;background:#FFE600;border-radius:8px;font:700 24px FigB;letter-spacing:.14em;color:#0B1530}
.tit2{position:absolute;left:60px;top:92px;width:1160px;font:800 56px/1.08 Bri;color:#2060AF}
.st{position:absolute;left:60px;top:250px;width:1130px}
.it{position:relative;margin-bottom:16px;padding:14px 26px 14px 60px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1}
.it b{display:block;font:700 38px/1.2 FigB;color:#0B1530}
.it i{display:block;font-style:normal;font:400 32px/1.3 Fig;color:#0B1530;margin-top:4px}
.it.dim{opacity:.62}
.it.on{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600;background:#fff;opacity:1}
.it.on:before{content:"";position:absolute;left:20px;top:24px;width:20px;height:20px;border-radius:50%;background:#FFE600;border:3px solid #2060AF}
.pic{position:absolute;right:60px;top:230px;border-radius:18px;box-shadow:0 10px 30px rgba(40,55,90,.28)}
"""
def steps_body(spec,vis,lit,page,img,wide=False):
    its=spec['items']
    html_=f'<div class="bdg">{esc(spec["badge"])}</div><div class="tit2" style="{"width:1800px" if wide else ""}">{esc(spec["title"])}</div><div class="st" style="{"width:1800px" if wide else ""}">'
    for k in vis:
        it=its[k]; cls='on' if k==lit else ('dim' if lit is not None else '')
        html_+=f'<div class="it {cls}"><b>{esc(it[1])}</b>'+(f'<i>{esc(it[2])}</i>' if it[2] else '')+'</div>'
    html_+='</div>'
    if img: html_+=f'<img class="pic" src="{img}">'
    html_+=f'<div class="foot">{esc(MATERIA)} · Pagina {page}</div>'
    return html_
def make_steps(sh,name,spec,page,force=False,vname=None):
    mp4=f'{OUT}/{name}.mp4'
    wav,L,st=prep_voice(vname or name)
    if os.path.exists(mp4+'.ok') and not force and (open(mp4+'.ok').read()=='real' or not wav and False): return
    if os.path.exists(mp4+'.ok') and not force and not wav: return
    total=LEAD+L+TAIL
    sh.css=SL.CSS+CSS_ST
    its=spec['items']; idx=[i[0] for i in its]
    ipath=imgpath(spec.get('img')); wide=(ipath is None and not any(len(i)>3 for i in its))
    imgs={}
    def im(k):
        n=(its[k][3] if k is not None and len(its[k])>3 else spec.get('img'))
        p=imgpath(n); return b64(p) if p else None
    # stati: per frase
    states=[]; times=[]
    for s in range(len(st)):
        vis=[k for k,i in enumerate(its) if i[0]<=s]
        lit=None
        if vis and not (spec.get('close') is not None and s>=spec['close']): lit=vis[-1]
        # se troppo alto, mostra solo le ultime schede
        vis2=vis
        while True:
            h=sh.measure(steps_body(spec,vis2,lit,page,None,wide),css=CSS_FONT+SL.CSS+CSS_ST+".st{position:static}",js="document.querySelector('.st').getBoundingClientRect().height")
            if h<=740 or len(vis2)<=1: break
            vis2=vis2[1:]
        im_k=lit if lit is not None else (vis[-1] if vis else None)
        f=f'{OUT}/png/{name}_{s}.png'; sh.png(steps_body(spec,vis2,lit,page,im(im_k),wide),f); states.append(((LEAD+st[s]) if s>0 else 0.0,load(f)))
    # pagina per dispensa: tutte le schede, nessuna accesa
    fa=f'{OUT}/png/{name}_all.png'; sh.png(steps_body(spec,list(range(len(its))),None,page,im(0),wide),fa)
    states=[(max(t,0.0),a) for t,a in states]
    finish(name,states,total,wav,LEAD,jingle=(f'{SND}/trans.wav',0.0,0.9),extra=dict(pages=[fa],sent=st,L=L,voff=LEAD,vname=vname or name))
# ---------------- DARK listings (pillola, ripasso, glossario, compiti) ----------------
CSSD2="""
.k{position:absolute;left:90px;top:56px;font:700 26px FigB;letter-spacing:.16em;color:#FFE600}
.ln{position:relative;width:1740px;margin-bottom:20px;padding:20px 30px 20px 76px;border-radius:18px;background:rgba(255,255,255,.10);border:2px solid rgba(255,255,255,.30);font:500 40px/1.3 FigM;color:#fff}
.ln.dim{opacity:.6}
.ln.on{border:4px solid #FFE600;background:rgba(255,255,255,.18);box-shadow:0 0 0 6px rgba(255,230,0,.35);opacity:1}
.ln:before{content:"";position:absolute;left:28px;top:32px;width:22px;height:22px;border-radius:50%;background:rgba(255,255,255,.4)}
.ln.on:before{background:#FFE600}
.ln b{color:#FFE600;font-family:FigB;font-weight:700}
"""
def dark_list(label,title,rows,lit,page,fs=40,top=250):
    body=f'<div class="k">{esc(label)}</div><div style="position:absolute;left:90px;top:100px;width:1740px;font:800 66px/1.1 Bri;color:#fff">{esc(title)}</div><div style="position:absolute;left:90px;top:{top}px">'
    for k,(a,b) in enumerate(rows):
        cls='on' if k==lit else ('dim' if lit is not None else '')
        body+=f'<div class="ln {cls}" style="font-size:{fs}px">'+(f'<b>{esc(a)}</b> ' if a else '')+esc(b)+'</div>'
    body+=f'</div><div class="foot">{esc(MATERIA)} · Pagina {page}</div>'
    return body
def make_dark_list(sh,name,label,title,rows,page,vname=None,jingle=None,voff=None,fs=40,top=250,first_sent=1,force=False,sent_idx=None):
    """rows: [(grassetto, testo)] — la frase first_sent+k illumina la riga k"""
    mp4=f'{OUT}/{name}.mp4'; vname=vname or name
    wav,L,st=prep_voice(vname)
    if os.path.exists(mp4+'.ok') and not force and not wav: return
    vs=voff if voff is not None else LEAD
    total=vs+L+TAIL
    sh.css=''
    states=[]
    sent_idx=sent_idx or [first_sent+k for k in range(len(rows))]
    # stato 0: titolo senza righe
    f0=f'{OUT}/png/{name}_s.png'; sh.png(dark_list(label,title,[],None,page,fs,top)+'',f0,css=CSSD+CSSD2,transparent=True)
    states.append((0.0,f0))
    for k,si in enumerate(sent_idx):
        f=f'{OUT}/png/{name}_{k}.png'
        sh.png(dark_list(label,title,rows[:k+1],k,page,fs,top),f,css=CSSD+CSSD2,transparent=True)
        states.append((vs+st[si],f))
    fa=f'{OUT}/png/{name}_all.png'
    sh.png(dark_list(label,title,rows,None,page,fs,top),fa,css=CSSD+CSSD2,transparent=True)
    finish(name,states,total,wav,vs,jingle=jingle or (f'{SND}/trans.wav',0.0,0.9),light=False,extra=dict(pages=[fa],sent=st,L=L,voff=vs,vname=vname))
# ---------------- MAPPE ----------------
CSS_MAP="""
.q{position:absolute;left:50px;top:16px;width:1820px;font:800 40px/1.1 Bri;color:#2060AF}
.lg{position:absolute;right:40px;top:68px;display:flex;gap:24px;font:600 22px/1.2 FigS;color:#0B1530;z-index:5}
.lg div{display:flex;align-items:center}.lg span{display:inline-block;width:34px;height:20px;border-radius:6px;margin-right:8px;border:3px solid}
#m{position:absolute;left:40px;top:108px;width:1840px;height:950px}
.root{position:absolute;left:0;width:292px;padding:12px 2px;border-radius:16px;font:700 34px/1.12 FigB;text-align:center;border:5px solid;background:#FFE0CF;border-color:#E8803B;color:#0B1530;}
.br{position:relative;margin-left:330px;display:flex;align-items:center;margin-bottom:var(--mb,5px)}
.cat{width:340px;flex:none;padding:8px 4px;border-radius:14px;font:700 var(--cs,34px)/1.12 FigB;text-align:center;border:5px solid;background:#FFF3C4;border-color:#D9A400;color:#0B1530;}
.stk{margin-left:50px;width:1120px;display:flex;flex-direction:column;gap:var(--gp,4px)}
.bx{padding:var(--bp,2px) 14px;border-radius:12px;font:500 var(--fs,34px)/1.1 FigM;border:3px solid;color:#0B1530}
.hid{visibility:hidden}
.lit{box-shadow:0 0 0 7px #FFE600}
svg{position:absolute;left:0;top:0;pointer-events:none}
"""
FOOT=".foot{position:absolute;left:60px;bottom:14px;font:600 20px FigS;color:#2060AF;letter-spacing:.05em;text-transform:uppercase}"
def map_body(spec,question,vis,lit,page,prof=None):
    cols={'PE':'#FFE0CF','CE':'#D6EEFB','PA':'#FFF3C4','ME':'#D8F3E2','LI':'#E9DBF7'}
    leg=''.join(f'<div><span style="background:{bg};border-color:{bc}"></span>{t}</div>' for (bg,bc),t in [(K.PESCA,'Concetto centrale'),(K.CEL,'Date e sequenze'),(K.PAGL,'Parole chiave'),(K.MENTA,'Esempi e opere'),(K.LILLA,'Conseguenze')])
    pr=prof or {}; b=f'<div class="q">{esc(question)}</div><div class="lg">{leg}</div><div id="m" style="--fs:{pr.get("fs",34)}px;--cs:{pr.get("cs",34)}px;--gp:{pr.get("gp",4)}px;--mb:{pr.get("mb",5)}px;--bp:{pr.get("bp",2)}px;top:{108+pr.get("off",0)}px">'
    b+=f'<div class="root {"lit" if lit=="root" else ""}" id="root">{esc(spec["root"])}</div>'
    for bi,br in enumerate(spec['br']):
        cid=f'c{bi}'; chid='' if cid in vis else 'hid'
        b+=f'<div class="br"><div class="cat {chid} {"lit" if lit==cid else ""}" id="{cid}">{esc(br["cat"])}</div><div class="stk">'
        for xi,(si,tx,cl) in enumerate(br['box']):
            bid=f'b{bi}_{xi}'; h='' if bid in vis else 'hid'
            b+=f'<div class="bx {h} {"lit" if lit==bid else ""}" id="{bid}" data-p="{cid}" style="background:{cl[0]};border-color:{cl[1]}">{esc(tx)}</div>'
        b+='</div></div>'
    b+='<svg id="sv" width="1840" height="950"><defs><marker id="ar" markerUnits="userSpaceOnUse" markerWidth="14" markerHeight="14" refX="12" refY="7" orient="auto"><path d="M0,0 L14,7 L0,14 z" fill="#0B1530"/></marker></defs></svg></div>'
    b+=f'<div class="foot">{esc(MATERIA)} · Pagina {page}</div>'
    JS="""<script>(function(){var m=document.getElementById('m'),mr=m.getBoundingClientRect(),sv=document.getElementById('sv'),NS='http://www.w3.org/2000/svg';
var brs=m.querySelectorAll('.br');var top=brs[0].offsetTop,last=brs[brs.length-1];var bot=last.offsetTop+last.offsetHeight;var root=document.getElementById('root');
root.style.top=((top+bot)/2-root.offsetHeight/2)+'px';
function R(e){var r=e.getBoundingClientRect();return {l:r.left-mr.left,r:r.right-mr.left,y:(r.top+r.bottom)/2-mr.top,vis:getComputedStyle(e).visibility!='hidden'}}
function L(a,b){var p=document.createElementNS(NS,'path');var mx=(a.x+b.x)/2;p.setAttribute('d','M'+a.x+','+a.y+' C'+mx+','+a.y+' '+mx+','+b.y+' '+(b.x-3)+','+b.y);p.setAttribute('stroke','#0B1530');p.setAttribute('stroke-width','4');p.setAttribute('fill','none');p.setAttribute('marker-end','url(#ar)');sv.appendChild(p)}
var rr=R(root);
m.querySelectorAll('.cat').forEach(function(c){var cr=R(c);if(cr.vis)L({x:rr.r,y:rr.y},{x:cr.l,y:cr.y})});
m.querySelectorAll('.bx').forEach(function(x){var br=R(x);if(!br.vis)return;var c=R(document.getElementById(x.dataset.p));L({x:c.r,y:c.y},{x:br.l,y:br.y})});
window.__H=bot;})();</script>"""
    return b+JS
def make_map(sh,key,vname,spec,page,force=False):
    name=key; mp4=f'{OUT}/{name}.mp4'
    wav,L,st=prep_voice(vname)
    if os.path.exists(mp4+'.ok') and not force and not wav: return
    q=sents(VO.V[vname])[0]
    total=LEAD+L+4.0+0.4
    sh.css=''
    PRO={}
    sh.png(map_body(spec,q,set(),'root',page,PRO),f'{OUT}/png/_t.png',css=CSS_MAP+FOOT); H0=sh.pg.evaluate("window.__H")
    if H0<500: PRO=dict(fs=44,cs=44,gp=24,mb=22,bp=12)
    elif H0<760: PRO=dict(fs=38,cs=38,gp=12,mb=12,bp=6)
    if PRO:
        sh.png(map_body(spec,q,set(),'root',page,PRO),f'{OUT}/png/_t.png',css=CSS_MAP+FOOT); H1=sh.pg.evaluate("window.__H")
        if H1>940: PRO={}; H1=H0
    else: H1=H0
    PRO['off']=max(0,int((950-H1)/2-30)) if H1<880 else 0
    vis=set(); states=[]
    f=f'{OUT}/png/{name}_s.png'; sh.png(map_body(spec,q,vis,'root',page,PRO),f,css=CSS_MAP+FOOT); states.append((0.0,load(f)))
    H=sh.pg.evaluate("window.__H"); 
    seq=[]
    for bi,br in enumerate(spec['br']):
        for xi,(si,tx,cl) in enumerate(br['box']): seq.append((si,bi,xi))
    seq.sort()
    for n,(si,bi,xi) in enumerate(seq):
        vis.add(f'c{bi}'); vis.add(f'b{bi}_{xi}')
        f=f'{OUT}/png/{name}_{n}.png'
        sh.png(map_body(spec,q,vis,f'b{bi}_{xi}',page,PRO),f,css=CSS_MAP+FOOT)
        H=max(H,sh.pg.evaluate("window.__H")); states.append((LEAD+st[si],load(f)))
    ff=f'{OUT}/png/{name}_final.png'
    sh.png(map_body(spec,q,vis,None,page,PRO),ff,css=CSS_MAP+FOOT)
    states.append((LEAD+L+0.5,load(ff)))
    print(key,'altezza mappa',H,'(max 880)',flush=True)
    finish(name,states,total,wav,LEAD,jingle=(f'{SND}/trans.wav',0.0,0.9),extra=dict(pages=[ff],sent=st,H=H,L=L,voff=LEAD,vname=vname))
# ---------------- copertina, D0, schede a carte singole ----------------
TITOLO_LEZ="Bevande"
def cover_png(sh,page=1):
    img=imgpath('IMG_COPERTINA')
    pic=f'<img src="{b64(img,720,620)}" style="position:absolute;right:70px;bottom:70px;border-radius:20px;box-shadow:0 10px 30px rgba(0,0,0,.35)">' if img else ''
    args=''.join(f'<div style="margin-bottom:16px;padding:14px 26px;border-radius:16px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.35);font:600 38px/1.2 FigS;color:#fff"><span style="color:#FFE600;font-family:FigB;font-weight:700;margin-right:14px">{i+1}</span>{esc(a["titolo"])}</div>' for i,a in enumerate(P.ARGS))
    body=(f'<div class="k">VIDEOLEZIONE</div><div style="position:absolute;left:90px;top:110px;font:800 150px/1.0 Bri;color:#fff">{esc(TITOLO_LEZ)}</div>'
          f'<div style="position:absolute;left:90px;top:300px;font:600 42px FigS;color:#C9D6F2">{esc(MATERIA)}</div><div style="position:absolute;left:90px;top:372px;width:1020px">{args}</div>{pic}'
          f'<div class="foot">{esc(MATERIA)} · Pagina {page}</div>')
    f=f'{OUT}/png/COV.png'; sh.png(body,f,css=CSSD,transparent=True); return f
def make_cov(sh,force=False):
    name='COV'; mp4=f'{OUT}/{name}.mp4'; wav,L,st=prep_voice('B0_BENVENUTO')
    if os.path.exists(mp4+'.ok') and not force and not wav: return
    f=cover_png(sh); total=LEAD+L+TAIL
    finish(name,[(0.0,f)],total,wav,LEAD,jingle=(f'{SND}/trans.wav',0.0,0.9),light=False,extra=dict(pages=[f],sent=st,L=L,voff=LEAD,vname='B0_BENVENUTO'))
def make_d0(sh,force=False):
    import prof_render as PR
    name='D0'; mp4=f'{OUT}/{name}.mp4'
    if os.path.exists(mp4+'.ok') and not force: return
    plan,_=P.assign(); p=next(x for x in plan if x['name']=='D0')
    f=cover_png(sh); ks=p['keep']; speech=sum(b-a for a,b in ks); total=PR.BR+speech
    PR.mask_png()
    comp=CompD([(0.0,f)],total,xf=0.2,fade_in=0.35,fade_out=0.35)
    fc=PR.build_filter(ks,total).replace('overlay=x=1569:y=144:eof_action=pass:format=auto[vo]','overlay=x=1569:y=144:eof_action=pass:format=auto[vo0]')
    bd=f'{OUT}/png/D0_band.png'
    sh.css=SL.CSS; sh.png(f'<div class="band"><b>{DOCENTE}</b><i>{MATERIA}</i></div>',bd,transparent=True)
    fc+=f";[4:v]format=yuva420p,fade=t=in:st=0:d=0.25:alpha=1,setpts=PTS+{PR.BR}/TB[bdd];[vo0][bdd]overlay=0:0:eof_action=pass:format=auto[vo]"
    run_piece(comp,mp4,extra_in=['-i',PR.SRC,'-i',f'{OUT}/mask.png','-i',f'{KIT}/suoni/trans.wav','-loop','1','-framerate','30','-t',str(total),'-i',bd],filter_complex=fc,maps=['[vo]','[ao]'],aout=f'{OUT}/{name}.wav',log=f'{OUT}/{name}.log')
    json.dump(dict(total=total,pages=[f],keep=ks),open(f'{OUT}/{name}.json','w')); open(mp4+'.ok','w').write('1')
CSS_CARD="""
.cc{position:absolute;left:150px;top:260px;width:1620px;padding:50px 70px;border-radius:26px;background:rgba(255,255,255,.12);border:5px solid #FFE600;box-shadow:0 0 0 8px rgba(255,230,0,.30)}
.cc h2{margin:0 0 24px;font:800 82px/1.05 Bri;color:#FFE600}
.cc p{margin:0;font:500 46px/1.32 FigM;color:#fff}
.cnt{position:absolute;right:90px;top:62px;font:700 26px FigB;letter-spacing:.12em;color:#C9D6F2}
"""
def card_body(label,head,text,n,N,page,fs=46):
    return (f'<div class="k">{esc(label)}</div><div class="cnt">{n} / {N}</div><div class="cc"><h2>{esc(head)}</h2><p style="font-size:{fs}px">{esc(text)}</p></div>'
            f'<div class="foot">{esc(MATERIA)} · Pagina {page}</div>')
def make_cards(sh,name,vname,label,cards,starts,page,jingle=None,final=None,fs=46,force=False,pages=1):
    """cards: [(head,text)]; starts: indice frase in cui la scheda si accende; final: (frase, testo) riga finale"""
    mp4=f'{OUT}/{name}.mp4'; wav,L,st=prep_voice(vname)
    if os.path.exists(mp4+'.ok') and not force and not wav: return
    total=LEAD+L+TAIL; states=[]; pgs=[]
    N=len(cards)
    f=f'{OUT}/png/{name}_s.png'; sh.png(f'<div class="k">{esc(label)}</div><div style="position:absolute;left:90px;top:420px;font:800 110px Bri;color:#fff">{esc(label.title())}</div><div class="foot">{esc(MATERIA)} · Pagina {page}</div>',f,css=CSSD,transparent=True); states.append((0.0,f))
    for k,((h,t),si) in enumerate(zip(cards,starts)):
        f=f'{OUT}/png/{name}_{k}.png'; sh.png(card_body(label,h,t,k+1,N,page+(k if pages>1 else 0),fs),f,css=CSSD+CSS_CARD,transparent=True)
        states.append((LEAD+st[si],f)); pgs.append(f)
    if final:
        f=f'{OUT}/png/{name}_f.png'
        sh.png(f'<div class="k">{esc(label)}</div><div class="cc" style="top:330px;border-color:#fff"><h2 style="font-size:70px">{esc(final[1][0])}</h2><p>{esc(final[1][1])}</p></div><div class="foot">{esc(MATERIA)} · Pagina {page+(N-1 if pages>1 else 0)}</div>',f,css=CSSD+CSS_CARD,transparent=True)
        states.append((LEAD+st[final[0]],f)); pgs.append(f)
    finish(name,states,total,wav,LEAD,jingle=jingle or (f'{SND}/trans.wav',0.0,0.9),light=False,extra=dict(pages=pgs,sent=st,L=L,voff=LEAD,vname=vname))
def make_mf(sh,force=False):
    """mappa finale della lezione: le cinque mappe intere, 4,5 s ciascuna"""
    name='MF'; mp4=f'{OUT}/{name}.mp4'
    if os.path.exists(mp4+'.ok') and not force: return
    keys=['M1','M2','M4','M3','M5']; per=4.5
    states=[]
    for i,k in enumerate(keys): states.append((i*per,load(f'{OUT}/png/{k}_final.png')))
    total=per*len(keys)
    comp=Comp(states,total,xf=0.4,fade_in=0.4,fade_out=0.4)
    run_piece(comp,mp4,log=f'{OUT}/{name}.log')
    mix_audio(f'{OUT}/{name}.wav',total,[(f'{SND}/trans.wav',i*per,0.7) for i in range(len(keys))],bed=True,bedgain=0.012)
    json.dump(dict(total=total,pages=[f'{OUT}/png/{k}_final.png' for k in keys]),open(f'{OUT}/{name}.json','w')); open(mp4+'.ok','w').write('1')
# ---------------- driver ----------------
def pages_of():
    pp={p['name']:p['page0'] for p in json.load(open(f'{OUT}/plan_pagine.json'))}
    tab=json.load(open(f'{OUT}/tab_pagine.json'))
    return pp,tab
def run_all(only=None,force=False):
    pp,tab=pages_of(); sh=Shot()
    want=lambda n:(not only or n in only)
    try:
        if want('COV'): make_cov(sh,force)
        if want('D0'): make_d0(sh,force)
        for nm,sp in K.INS.items():
            if want(nm): make_steps(sh,nm,sp,pp[nm],force)
        for k in ['M1','M2','M4','M3','M5']:
            if want(k): make_map(sh,k,k,K.MAPS[k],pp[k],force)
        for i,(k,(t,rows)) in enumerate(VO.PIL.items()):
            if want(k): make_dark_list(sh,k,'RIPASSO',t,[(None,r[0]) for r in rows],pp[k],jingle=(f'{SND}/repaso.wav',0.0,0.9),voff=2.0,fs=40,force=force)
        if want('MF'): make_mf(sh,force)
        if want('G0'):
            ss=sents(VO.V['G0_GLOSSARIO']); make_cards(sh,'G0','G0_GLOSSARIO','GLOSSARIO',[(t,d[0].upper()+d[1:]+'.') for _,t,d in K.GLOSS],list(range(1,len(K.GLOSS)+1)),tab['G'],force=force)
        if want('Z1'): make_dark_list(sh,'Z1','RIPASSO FINALE','Ripasso finale',[(a+'.',b) for _,a,b in K.RIPASSO],tab['Z'],vname='Z1_RIPASSO',fs=32,top=210,force=force)
        if want('S2'):
            sp=dict(img=None,badge='RIPASSO DELLA PARTE PRECEDENTE',title='Prima di continuare',close=5,items=[(i,a,b,im) for (i,a,b),im in zip(K.SPIEGONE,['M1_final','IMG_BIBITE','M2_final','IMG_UVA','IMG_COPERTINA'])])
            make_steps(sh,'S2',sp,tab['K']+5,force,vname='S2_SPIEGONE')
        if want('K0'):
            ss=sents(VO.V['K0_COMPITI']); starts=[i for i,s in enumerate(ss) if re.match(r'(Primo|Secondo|Terzo|Quarto|Quinto) compito\.',s)]
            fin=next(i for i,s in enumerate(ss) if s.startswith('Svolgi'))
            cards=[(f'Compito {k+1}',VO.COMPITI[k]) for k in range(len(VO.COMPITI))]
            make_cards(sh,'K0','K0_COMPITI','COMPITI',cards,starts,tab['K'],fs=36,final=(fin,('Consegna','Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.')),force=force,pages=5)
    finally: sh.close()
if __name__=='__main__':
    a=sys.argv[1:]; force='--force' in a; only=[x for x in a if not x.startswith('--')]
    run_all(only or None,force)
