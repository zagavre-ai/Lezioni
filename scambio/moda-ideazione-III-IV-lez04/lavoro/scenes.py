import json,os,subprocess,re,html as H,math,sys
sys.path.insert(0,'/tmp/lez/work')
import eng
W='/tmp/lez/work'; MAT='Ideazione, progettazione e industrializzazione dei prodotti di moda'
SND='/home/user/Lezioni/kit/suoni'
VT={v['nome']:v['testo'] for v in json.load(open('/tmp/lez/voci/testi_voci.json'))}
def words(t): return len(re.findall(r"\w+",t))
def vpath(n): return f'{W}/vox/{n}.wav'
def vdur(n):
    p=vpath(n)
    if not os.path.exists(p):
        d=words(VT[n])/2.55+0.6   # segnaposto: durata stimata
        subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=48000:cl=mono','-t',f'{d:.2f}',p],check=True)
        open(p+'.placeholder','w').write('1')
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
def is_ph(n): return os.path.exists(vpath(n)+'.placeholder')
def sent_starts(n,sents):
    """tempi di inizio (s, relativi alla voce) di ciascuna frase/riga: proporzionale alle parole (voce vera: poi si usa la trascrizione)"""
    j=f'{W}/vox/{n}.times.json'
    if os.path.exists(j) and not is_ph(n):
        t=json.load(open(j))
        if len(t)==len(sents): return t
    d=vdur(n); wl=[max(words(s),1) for s in sents]; tot=sum(wl); acc=0; out=[]
    for w in wl: out.append(round(d*0.02+(d*0.96)*acc/tot,3)); acc+=w
    return out
def img(name):
    p=f'{W}/img_ia/{name}.png'
    if os.path.exists(p):
        c=f'{W}/img_ia/{name}_c.png'
        if not os.path.exists(c):
            from PIL import Image,ImageChops
            im=Image.open(p).convert('RGB'); bg=Image.new('RGB',im.size,(255,255,255))
            d=ImageChops.difference(im,bg).convert('L').point(lambda v:255 if v>30 else 0); bb=d.getbbox()
            m=int(0.04*max(im.size)); bb=(max(bb[0]-m,0),max(bb[1]-m,0),min(bb[2]+m,im.size[0]),min(bb[3]+m,im.size[1]))
            im.crop(bb).save(c)
        return c
    ph=f'{W}/img_ia/{name}_ph.png'
    if not os.path.exists(ph):
        from PIL import Image,ImageDraw
        sz=(600,960) if name in ('IMG_COPERTINA','IMG_UOMO_CRETESE','IMG_DONNA_MICENEA','IMG_SOLDATO_MICENEO') else (1100,800)
        im=Image.new('RGB',sz,'#F4F6FA'); d=ImageDraw.Draw(im); d.rectangle((6,6,sz[0]-7,sz[1]-7),outline='#CBD5E1',width=4); im.save(ph)
    return ph
def mix(out,vid,items,dur):
    """items: [(file,offset_s,gain_db)] -> aggiunge audio al video muto"""
    ins=[];fl=[];k=0
    for f,off,g in items:
        ins+=['-i',f]; fl.append(f'[{k+1}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,afade=t=in:d=0.02,adelay={int(off*1000)}|{int(off*1000)}[a{k}]'); k+=1
    if k==0:
        subprocess.run(['ffmpeg','-v','error','-y','-i',vid,'-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',f'{dur:.3f}','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k',out],check=True); return
    fc=';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(k))+f'amix=inputs={k}:normalize=0:duration=longest,apad,atrim=0:{dur:.3f}[a]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',vid]+ins+['-filter_complex',fc,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',f'{dur:.3f}',out],check=True)
_gain={}
def vgain(n):
    """guadagno per portare la voce Kore a circa -16 LUFS"""
    if n in _gain: return _gain[n]
    if is_ph(n): _gain[n]=0; return 0
    r=subprocess.run(['ffmpeg','-nostats','-i',vpath(n),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    m=re.findall(r'I:\s+(-?[\d.]+) LUFS',r); g=-16-float(m[-1]) if m else 0; _gain[n]=max(min(g,12),-12); return _gain[n]
def finish(name,html,dur,events,voices,jingles=(),pad=0.0):
    """renderizza + audio. voices: [(nome,offset)] ; jingles [(wav,offset)]"""
    v=f'{W}/out/{name}_m.mp4'; eng.render_scene(html,dur,events,v)
    items=[(vpath(n),o,vgain(n)) for n,o in voices]+[(f'{SND}/{w}',o,-4) for w,o in jingles]
    mix(f'{W}/out/{name}.mp4',v,items,dur)
    eng.render_scene(html,0,[],f'{W}/out/{name}.png',still=-1)
    os.remove(v); return dur
BG='''<div id="bg" style="position:absolute;inset:0;overflow:hidden"></div>'''
DKJS='''function bgf(t){const b=document.getElementById('bg');if(!b.dataset.i){b.dataset.i=1;for(let i=0;i<7;i++){const d=document.createElement('div');d.style.cssText=`position:absolute;border-radius:50%;background:rgba(255,230,0,${0.05+0.03*(i%3)});width:${260+i*70}px;height:${260+i*70}px;left:${(i*330)%1900}px;top:${(i*170)%900}px`;b.appendChild(d)}}
[...b.children].forEach((d,i)=>{d.style.transform=`translate(${Math.sin(t*0.5+i)*50}px,${Math.cos(t*0.4+i*1.7)*40}px)`})}'''
def scene_T(n,titolo,page,dur=3.6):
    body=f'''<div class="dk" style="position:absolute;inset:0"></div>{BG}<div id="a" style="position:absolute;left:140px;top:300px;font:700 30px FigB;letter-spacing:.16em;color:#FFE600;opacity:0">ARGOMENTO {n} DI 4</div>
<div id="t" style="position:absolute;left:136px;top:370px;width:1500px;font:800 112px/1.05 Bri;color:#fff;opacity:0">{H.escape(titolo)}</div>
<div style="position:absolute;left:60px;bottom:22px;font:700 20px FigB;color:#9DB4E6;letter-spacing:.04em">{MAT} · Pagina {page}</div>'''
    js=DKJS+'function render(t){if(t<0)t=3;bgf(t);show("a",0.3,t,0.6);show("t",0.6,t,0.8)}'
    p=eng.write_html(f'T{n}',body,js); return finish(f'T{n}',p,dur,[0],[],[('titolo.wav',0)])
def scene_Q(n,titolo,page,dur=4.0):
    body=f'''<div class="dk" style="position:absolute;inset:0"></div>{BG}<div id="a" style="position:absolute;left:140px;top:330px;font:700 34px FigB;letter-spacing:.16em;color:#FFE600;opacity:0">QUIZ</div>
<div id="t" style="position:absolute;left:136px;top:400px;width:1500px;font:800 120px/1.05 Bri;color:#fff;opacity:0">Mettiti alla prova</div>
<div id="s" style="position:absolute;left:140px;top:640px;width:1500px;font:600 42px FigS;color:#CFE0FF;opacity:0">{H.escape(titolo)} · 5 domande: per continuare serve almeno l'80%</div>
<div style="position:absolute;left:60px;bottom:22px;font:700 20px FigB;color:#9DB4E6;letter-spacing:.04em">{MAT} · Pagina {page}</div>'''
    js=DKJS+'function render(t){if(t<0)t=3;bgf(t);show("a",0.5,t,0.5);show("t",0.6,t,0.7);show("s",1.2,t,0.6)}'
    p=eng.write_html(f'Q{n}',body,js); return finish(f'Q{n}',p,dur,[0],[],[('quiz.wav',0.5)])
def scene_PON(n,page):
    d=vdur('PONTE'); dur=d+1.0
    body=f'''<div class="dk" style="position:absolute;inset:0"></div>{BG}<div id="t" style="position:absolute;left:140px;top:430px;width:1600px;font:800 104px/1.05 Bri;color:#fff;opacity:0">Torniamo dalla professoressa</div>'''
    js=DKJS+'function render(t){if(t<0)t=2;bgf(t);show("t",0.2,t,0.6)}'
    p=eng.write_html(f'PON{n}',body,js); return finish(f'PON{n}',p,dur,[0],[('PONTE',0.3)])
def scene_R(n,titolo,lines,page,tail=1.8):
    vn=f'R{n}'; d=vdur(vn); st=sent_starts(vn,['Ripassiamo:']+lines)[1:]
    off=0.9; dur=off+d+tail
    li=''.join(f'<div id="l{i}" style="margin:0 0 18px;padding:14px 34px;border-radius:16px;border:3px solid rgba(255,255,255,.25);background:rgba(255,255,255,.08);font:500 44px/1.3 FigM;color:#fff;opacity:0;width:1500px">{H.escape(x)}</div>' for i,x in enumerate(lines))
    body=f'''<div class="dk" style="position:absolute;inset:0"></div>{BG}<div id="a" style="position:absolute;left:140px;top:120px;font:700 30px FigB;letter-spacing:.16em;color:#FFE600;opacity:0">RIPASSO</div>
<div id="t" style="position:absolute;left:136px;top:170px;width:1500px;font:800 70px/1.05 Bri;color:#fff;opacity:0">{H.escape(titolo)}</div>
<div style="position:absolute;left:140px;top:300px">{li}</div>
<div style="position:absolute;left:60px;bottom:22px;font:700 20px FigB;color:#9DB4E6;letter-spacing:.04em">{MAT} · Pagina {page}</div>'''
    S=[off+x for x in st]; E=S[1:]+[off+d+0.5]
    js=DKJS+f'''const S={json.dumps(S)},E={json.dumps(E)};function render(t){{const still=t<0;if(still)t=1e3;bgf(t);show("a",0.2,t,0.5);show("t",0.4,t,0.6);
S.forEach((s,i)=>{{const e=document.getElementById('l'+i);const p=ease((t-s+0.2)/0.45);e.style.opacity=still?1:p;e.style.transform=`translateY(${{14*(1-p)}}px)`;
const on=!still&&t>=s&&t<E[i];e.style.borderColor=on?'#FFE600':'rgba(255,255,255,.25)';e.style.background=on?'rgba(255,230,0,.16)':'rgba(255,255,255,.08)';e.style.boxShadow=on?'0 0 0 5px rgba(255,230,0,.55)':'none'}})}}'''
    p=eng.write_html(f'R{n}',body,js); ev=[0.2]+S+E
    return finish(f'R{n}',p,dur,ev,[(vn,off)],[('repaso.wav',0)])

def scene_cover(page=1):
    d=vdur('BENV'); off=1.0; dur=off+d+1.8
    args=[('La civiltà cretese e la sua società',''),("L'abbigliamento della civiltà minoica",''),('La civiltà micenea e il suo costume civile',''),("L'equipaggiamento militare miceneo",'')]
    sn=['Benvenuti','Oggi parliamo','Vedremo la civiltà cretese','l\'abbigliamento','la civiltà micenea','e l\'equipaggiamento']
    li=''.join(f'<div id="l{i}" style="margin:0 0 6px;opacity:0;font:400 40px/1.6 Fig"><span style="display:inline-block;width:54px;height:54px;border:3px solid #0B1530;border-radius:50%;text-align:center;line-height:48px;margin-right:14px;font-size:34px">{i+1}</span><b style="font-family:FigB">{H.escape(a[0])}</b></div>' for i,a in enumerate(args))
    body=f'''<div id="k1" style="position:absolute;left:100px;top:150px;font:700 26px FigB;letter-spacing:.12em;color:#2060AF;opacity:0;width:1300px">IDEAZIONE, PROGETTAZIONE E INDUSTRIALIZZAZIONE DEI PRODOTTI DI MODA</div>
<div id="t1" style="position:absolute;left:96px;top:215px;font:800 150px Bri;opacity:0">Il costume egeo</div>
<div id="s1" style="position:absolute;left:100px;top:420px;font:600 34px FigS;color:#2060AF;opacity:0">Tecnico Sistema Moda · III e IV anno</div>
<div style="position:absolute;left:100px;top:520px;width:1250px">{li}</div>
<img id="fig" src="file://{img('IMG_COPERTINA')}" style="position:absolute;right:120px;top:60px;height:960px;opacity:0">
<div class="foot">{MAT} · Pagina {page}</div>'''
    st=sent_starts('BENV',['a','b','c','d','e','f'])
    # le quattro voci dell'elenco: ultime quattro "frasi" della voce (proporzionali)
    T=[off+x for x in st[2:]]
    js=f'''const T={json.dumps(T)};function render(t){{const still=t<0;if(still)t=1e3;show('k1',0.1,t,0.6);show('t1',0.3,t,0.8);show('s1',0.9,t);document.getElementById('fig').style.opacity=still?1:ease((t-0.4)/1.2);
['l0','l1','l2','l3'].forEach((id,i)=>show(id,T[i]-0.3,t,0.5))}}'''
    p=eng.write_html('cover',body,js); return finish('cover',p,dur,[0.1,0.3,0.9]+T,[('BENV',off)],[])
def scene_A(n,titolo,cards,imgs,page,key):
    """cards: testi (1 per frase della voce); imgs: nome immagine per ogni card"""
    d=vdur(key); sents=re.split(r'(?<=[.?!])\s+',VT[key].strip()); assert len(sents)==len(cards),(key,len(sents),len(cards))
    st=sent_starts(key,sents); off=0.8; dur=off+d+1.2
    S=[off+x for x in st]; E=S[1:]+[off+d+0.6]
    groups=[];g=[]
    for i in range(len(cards)):
        g.append(i)
        if len(g)==3: groups.append(g); g=[]
    if g: groups.append(g)
    ch=''.join(f'<div class="card" id="c{i}" style="position:absolute;left:960px;width:900px;font-size:40px;opacity:0">{H.escape(c)}</div>' for i,c in enumerate(cards))
    ims=''.join(f'<img id="im{k}" src="file://{img(nm)}" style="position:absolute;left:60px;top:190px;width:860px;height:820px;object-fit:contain;opacity:0;border-radius:10px">' for k,nm in enumerate(dict.fromkeys(imgs)))
    iid={nm:k for k,nm in enumerate(dict.fromkeys(imgs))}
    body=f'''<div class="k">APPROFONDIMENTO</div><div class="rule"></div><div class="ttl">{H.escape(titolo)}</div>{ims}{ch}<div class="foot">{MAT} · Pagina {page}</div>'''
    js=f'''const S={json.dumps(S)},E={json.dumps(E)},G={json.dumps(groups)},IM={json.dumps([iid[x] for x in imgs])},NI={len(iid)};
function render(t){{const still=t<0;
 for(let k=0;k<NI;k++){{const e=document.getElementById('im'+k);let v=0;IM.forEach((m,i)=>{{if(m==k){{const a=S[i]-0.3,b=(i+1<S.length?S[i+1]-0.3:1e9);if(still?(i==IM.indexOf(k)):(t>=a&&t<b+0.0))v=1}}}});
  if(still){{e.style.opacity=(k==0)?1:0;continue}}
  let o=0;IM.forEach((m,i)=>{{if(m==k){{const a=S[i]-0.3;const b=(i+1<S.length?S[i+1]-0.3:1e9);if(t>=a-0.2&&t<b+0.3)o=Math.max(o,Math.min(ease((t-a+0.2)/0.5),1-ease((t-b)/0.3)))}}}});e.style.opacity=o}}
 G.forEach(g=>{{const gs=S[g[0]]-0.4,ge=(g[g.length-1]+1<S.length?S[g[g.length-1]+1]-0.4:1e9);let y=190;
  g.forEach(i=>{{const e=document.getElementById('c'+i);const hh=e.offsetHeight;e.style.top=y+'px';y+=hh+24;
   if(still){{e.style.opacity=(g==G[0])?1:0;return}}
   const inG=t>=gs&&t<ge;const p=inG?ease((t-S[i]+0.3)/0.45)*(t<ge-0.3?1:1-ease((t-ge+0.3)/0.3)):0;
   e.style.opacity=(t<S[i]-0.3)?0:p;e.style.transform=`translateY(${{14*(1-ease((t-S[i]+0.3)/0.45))}}px)`;const on=t>=S[i]&&t<E[i];e.classList.toggle('on',on);if(!on)e.style.color='#5B6578';else e.style.color='#0B1530';
   if(on&&!e.querySelector('.dot')){{const dd=document.createElement('span');dd.className='dot';e.insertBefore(dd,e.firstChild)}}if(!on){{const dd=e.querySelector('.dot');if(dd)dd.remove()}}}})}})}}'''
    p=eng.write_html(f'A{n}',body,js); ev=[0]+S+E
    return finish(f'A{n}',p,dur,ev,[(key,off)],[])
MAPS={}
BES={'c':('#FFDCC6','#C2410C'),'d':('#DCEEFB','#1D4ED8'),'k':('#FFF3BF','#A16207'),'e':('#DDF3E4','#15803D'),'q':('#EBDDF7','#7E22CE')}
def scene_M(n,titolo,center,nodes,key,page,tail=4.0):
    """nodes: lista di dict(id,x,y,w,h,col,text(html),parent, ns=n.frasi) in ordine di lettura; center=dict"""
    d=vdur(key); sents=re.split(r'(?<=[.?!])\s+',VT[key].strip())
    units=[('title',1),('center',2-1)]  # frase 0 = domanda; frase 1 = "Al centro: ..."
    order=[center]+nodes
    ns=[1]+[x.get('ns',1) for x in order]   # frasi per unità (domanda,centro,...)
    ns[1]=1
    tot=sum(ns); assert tot==len(sents),(key,tot,len(sents),[s[:20] for s in sents])
    st=sent_starts(key,sents); off=0.8; dur=off+d+4.3
    # tempo di inizio e fine di ogni nodo
    idx=1;NT=[]
    for k,x in enumerate(order):
        a=st[idx]; b=st[idx+ns[k+1]] if idx+ns[k+1]<len(st) else d+0.3; NT.append([off+a,off+b]); idx+=ns[k+1]
    def box(x,i):
        bg,bd=BES[x['col']]
        big=(i==0)
        fs=x.get('fs',34)
        return f'<div class="n" id="N{i}" style="left:{x["x"]}px;top:{x["y"]}px;width:{x["w"]}px;height:{x["h"]}px;background:{bg};border:5px solid {bd};font-size:{fs+(8 if big else 0)}px;{"font-family:Bri;font-weight:800;" if (big or x.get("hd")) else ""}">{x["text"]}</div>'
    boxes=''.join(box(x,i) for i,x in enumerate(order))
    lines=''.join(f'<path id="L{i}" d="{x["path"]}" stroke="#0B1530" stroke-width="5" fill="none" marker-end="url(#ar)" opacity="0"/>' for i,x in enumerate(order) if x.get('path'))
    leg=''.join(f'<span><i style="background:{BES[c][0]};border-color:{BES[c][1]}"></i>{t}</span>' for c,t in [('c','concetto centrale'),('d','date e sequenze'),('k','parole chiave'),('e','esempi e opere'),('q','conseguenze')])
    css='''.n{position:absolute;display:flex;align-items:center;justify-content:center;text-align:center;padding:10px 18px;border-radius:16px;font:400 34px/1.3 Fig;color:#0B1530;opacity:0;line-height:1.28}.n.hl{box-shadow:0 0 0 9px #FFE600}.n b{font-family:FigB}
.leg{position:absolute;right:60px;top:26px;display:flex;gap:16px;font:600 20px FigS}.leg span{display:flex;align-items:center;gap:6px}.leg i{display:inline-block;width:24px;height:18px;border-radius:4px;border:3px solid}
.n ul{margin:0;padding-left:30px;text-align:left}.n li{margin:1px 0}'''
    body=f'''<div class="k">MAPPA</div><div class="rule"></div><div class="leg">{leg}</div><div class="ttl" id="tt" style="top:92px;font-size:42px;opacity:0">{H.escape(titolo)}</div>
<svg width="1920" height="1080" style="position:absolute;left:0;top:0"><defs><marker id="ar" markerUnits="userSpaceOnUse" markerWidth="24" markerHeight="24" refX="20" refY="12" orient="auto"><path d="M0,2 L22,12 L0,22 z" fill="#0B1530"/></marker></defs>{lines}</svg>{boxes}<div class="foot">{MAT} · Pagina {page}</div>'''
    ids=[i for i,x in enumerate(order) if x.get('path')]
    js=f'''const NT={json.dumps(NT)},HP={json.dumps(ids)};function render(t){{const still=t<0;show('tt',0.2,still?1e3:t,0.6);
 NT.forEach((s,i)=>{{const e=document.getElementById('N'+i);const p=still?1:ease((t-s[0]+0.25)/0.4);e.style.opacity=p;e.style.transform=`translateY(${{still?0:12*(1-p)}}px)`;e.classList.toggle('hl',!still&&t>=s[0]-0.05&&t<s[1]);
 const l=document.getElementById('L'+i);if(l)l.setAttribute('opacity',still?1:ease((t-s[0]+0.55)/0.4))}})}}'''
    p=eng.write_html(f'M{n}',body,js,css); ev=[0.2]+[x for s in NT for x in s]
    return finish(f'M{n}',p,dur,ev,[(key,off)],[('repaso.wav',off+d+0.2)])

def conn(a,b):
    """tratto da riquadro a a riquadro b, tagliato sui bordi"""
    ax,ay=a['x']+a['w']/2,a['y']+a['h']/2; bx,by=b['x']+b['w']/2,b['y']+b['h']/2
    def clip(r,cx,cy,tx,ty):
        dx,dy=tx-cx,ty-cy; ts=[]
        if dx: ts+= [((r['x']+(r['w'] if dx>0 else 0))-cx)/dx]
        if dy: ts+= [((r['y']+(r['h'] if dy>0 else 0))-cy)/dy]
        t=min(x for x in ts if x>0); return cx+dx*t,cy+dy*t
    x1,y1=clip(a,ax,ay,bx,by); x2,y2=clip(b,bx,by,ax,ay)
    # accorcia la fine per la punta
    return f'M{x1:.0f},{y1:.0f} L{x2:.0f},{y2:.0f}'
def mk_nodes(center,spec):
    """spec: lista di (parent_index_in_order, dict). Ritorna nodes con path"""
    order=[center]+[s for _,s in spec]
    for k,(par,s) in enumerate(spec): s['path']=conn(order[par],s)
    return [s for _,s in spec]
def ul(items,cols=1):
    st=f' style="columns:{cols};column-gap:30px"' if cols>1 else ''
    return f'<ul{st}>'+''.join(f'<li>{H.escape(i)}</li>' for i in items)+'</ul>'
def mapdefs():
    M={}
    C=dict(x=660,y=440,w=600,h=130,col='c',text='Civiltà cretese (minoica): storia e cultura',hd=1)
    n=mk_nodes(C,[
     (0,dict(x=60,y=620,w=590,h=70,col='d',text='Cronologia',hd=1,fs=34)),
     (1,dict(x=60,y=715,w=590,h=300,col='d',text=ul(['Fioritura tra 2500 a.C. e 1200 a.C.','Isola di Creta','Periodi: prepalaziale, primi palazzi, secondi palazzi']),ns=1)),
     (0,dict(x=665,y=620,w=590,h=70,col='k',text='Società e religione',hd=1)),
     (3,dict(x=665,y=715,w=590,h=300,col='k',text=ul(['Potere del re-sacerdote','Grandi palazzi non fortificati','Culto della Grande Madre','Religione legata alla zoolatria']))),
     (0,dict(x=1270,y=620,w=590,h=70,col='e',text='Materiali utilizzati',hd=1)),
     (5,dict(x=1270,y=715,w=590,h=300,col='e',text=ul(['Lana (fibra principale)','Lino per tessuti trasparenti','Pelle e cuoio per cinture e corazze']))),
     (0,dict(x=1300,y=440,w=560,h=80,col='q',text='Caratteristiche del costume',hd=1)),
     (7,dict(x=1000,y=160,w=860,h=240,col='q',text=ul(['Ricerca estetica e decorativa','Linee rigide e geometriche','Simmetria e ritmo delle decorazioni'])))])
    # sistemo i parent: indici relativi a order=[C]+spec -> usa posizione in lista
    M[1]=('Che cosa sappiamo della civiltà cretese?',C,n)
    C2=dict(x=610,y=480,w=700,h=120,col='c',text='Abbigliamento della civiltà minoica',hd=1)
    n2=mk_nodes(C2,[
     (0,dict(x=60,y=620,w=590,h=70,col='k',text='Abbigliamento femminile',hd=1)),
     (1,dict(x=60,y=715,w=590,h=300,col='k',text=ul(['Gonna aderente sui fianchi e svasata sul fondo','Corpetto aderente','Scollo che lascia scoperto il seno','Maniche corte']))),
     (0,dict(x=665,y=620,w=590,h=70,col='d',text='Evoluzione della gonna',hd=1)),
     (3,dict(x=665,y=715,w=590,h=300,col='d',text=ul(['Linea a campana','Decorazioni a losanghe','Volants sovrapposti','Tuniche con grembiule nel periodo più tardo']))),
     (0,dict(x=1270,y=620,w=590,h=70,col='q',text='Acconciature e ornamenti',hd=1)),
     (5,dict(x=1270,y=715,w=590,h=300,col='q',text=ul(['Capelli lunghi a spirale','Tiare e copricapi','Gioielli in oro','Trucco marcato (labbra rosse, occhi contornati)']))),
     (0,dict(x=1340,y=450,w=520,h=76,col='k',text='Abbigliamento maschile',hd=1)),
     (7,dict(x=990,y=150,w=870,h=250,col='k',text=ul(['Busto nudo','Perizoma o gonnellino','Cintura stretta','Mantelli di lana o pelle','Sandali o stivali','Corpo depilato e capelli lunghi'],2))),
     (0,dict(x=100,y=455,w=440,h=76,col='e',text="Opere d'arte",hd=1)),
     (9,dict(x=60,y=145,w=460,h=295,col='e',text='<div><b>Dea dei serpenti</b>'+ul(['Gonna rigida a campana','Corpetto aperto','Alta cintura','Copricapo a calotta'])+'</div>',ns=1)),
     (9,dict(x=540,y=145,w=430,h=295,col='e',text='<div><b>Principe dei gigli</b>'+ul(['Fascia drappeggiata ai fianchi','Corona con piume e gigli','Bracciali e collana'])+'</div>',ns=1))])
    M[2]=("Com'era l'abbigliamento della civiltà minoica?",C2,n2)
    C3=dict(x=610,y=512,w=700,h=118,col='c',text='Civiltà micenea: storia e costume civile',hd=1)
    n3=mk_nodes(C3,[
     (0,dict(x=60,y=650,w=590,h=66,col='d',text='Cronologia',hd=1)),
     (1,dict(x=60,y=730,w=590,h=285,col='d',text=ul(['Popolazione indoeuropea (Achei)','Peloponneso','Tra 1400 a.C. e 1200 a.C.']))),
     (0,dict(x=665,y=650,w=590,h=66,col='k',text='Organizzazione',hd=1)),
     (3,dict(x=665,y=730,w=590,h=285,col='k',text=ul(['Città-stato fortificate','Acropoli con mura ciclopiche',"Dominio dell'aristocrazia guerriera"]))),
     (0,dict(x=1270,y=650,w=590,h=66,col='k',text='Religione',hd=1)),
     (5,dict(x=1270,y=730,w=590,h=285,col='k',text=ul(['Riprende elementi cretesi','Divinità più guerriere','Atena armata','Zeus']))),
     (0,dict(x=665,y=428,w=590,h=66,col='k',text='Abbigliamento femminile',hd=1)),
     (7,dict(x=610,y=150,w=700,h=265,col='k',text=ul(['Corpetto aderente','Profonda scollatura','Ampie gonne con volants bicolori','Capelli intrecciati','Copricapi con pennacchio']))),
     (0,dict(x=1340,y=428,w=520,h=66,col='k',text='Abbigliamento maschile',hd=1)),
     (9,dict(x=1330,y=150,w=530,h=265,col='k',text=ul(['Gonnellino con balze e frange','Pantaloncini aderenti','Mantelline corte','Tuniche cerimoniali','Tuniche talari per sacerdoti']))),
     (0,dict(x=60,y=428,w=520,h=66,col='e',text='Oreficeria',hd=1)),
     (11,dict(x=60,y=150,w=520,h=265,col='e',text=ul(['Collane','Orecchini','Bracciali',"Gioielli d'oro per uomini e donne"])))])
    M[3]=("Com'erano la civiltà micenea e il suo costume civile?",C3,n3)
    C4=dict(x=660,y=440,w=600,h=130,col='c',text='Equipaggiamento militare miceneo',hd=1)
    n4=mk_nodes(C4,[
     (0,dict(x=60,y=620,w=590,h=70,col='k',text='Corazze e difese',hd=1)),
     (1,dict(x=60,y=715,w=590,h=300,col='k',text=ul(['Corazze in bronzo','Cotte di maglia','Cuoio borchiato','Schinieri protettivi']))),
     (0,dict(x=665,y=620,w=590,h=70,col='k',text='Elmi',hd=1)),
     (3,dict(x=665,y=715,w=590,h=300,col='k',text=ul(['Cuoio con zanne di cinghiale','Elmi metallici con cimiero']))),
     (0,dict(x=1270,y=620,w=590,h=70,col='k',text='Scudi',hd=1)),
     (5,dict(x=1270,y=715,w=590,h=300,col='k',text=ul(['A forma di otto','A torre','Rotondi e maneggevoli']))),
     (0,dict(x=1300,y=440,w=560,h=80,col='e',text='Vaso dei guerrieri',hd=1)),
     (7,dict(x=1000,y=160,w=860,h=250,col='e',text='<div><b>Rappresenta:</b>'+ul(['Corsetto in cuoio borchiato','Elmo con cimiero','Scudo convesso','Schinieri','Calzari stringati','Lancia'],2)+'</div>'))])
    M[4]=("Com'era l'equipaggiamento militare miceneo?",C4,n4)
    return M

GLT=[("Civiltà minoica","la civiltà cretese, dal nome del mitico re Minosse"),("Zoolatria","attribuzione di caratteri divini ad animali, come il toro e il serpente"),("Lineare A","scrittura sillabica non ancora decifrata, incisa su tavolette d'argilla"),("Lineare B","scrittura più tarda, sillabica e ideografica, decifrata"),("Astuccio penico","elemento primordiale dell'abbigliamento maschile cretese"),("Perizoma","gonnellino avvolto intorno alla vita"),("Volants","le balze della gonna"),("Gonna a campana","la gonna più antica, resa rigida da telai interni in metallo o giunchi"),("Acropoli","la parte più alta della città, dove sorge il palazzo reale"),("Tholos","tomba sotterranea a cupola, per i sovrani"),("Schinieri","protezioni delle gambe, in feltro, cuoio o bronzo")]
def scene_GL(page):
    d=vdur('GL'); sents=re.split(r'(?<=[.?!])\s+',VT['GL'].strip()); assert len(sents)==1+len(GLT),len(sents)
    st=sent_starts('GL',sents)[1:]; off=0.8; dur=off+d+1.8
    S=[off+x for x in st]; E=S[1:]+[off+d+0.6]
    cs=''.join(f'<div class="card" id="g{i}" style="position:absolute;width:880px;padding:8px 22px;font-size:28px;line-height:1.2;opacity:0;left:{60+(i//6)*940}px;top:{185+(i%6)*140}px;height:130px"><b style="font:700 32px FigB;color:#2060AF">{H.escape(t)}</b><br>{H.escape(x[0].upper()+x[1:])}.</div>' for i,(t,x) in enumerate(GLT))
    body=f'<div class="k">GLOSSARIO</div><div class="rule"></div><div class="ttl">Le parole chiave della lezione</div>{cs}<div class="foot">{MAT} · Pagina {page}</div>'
    js=f'''const S={json.dumps(S)},E={json.dumps(E)};function render(t){{const still=t<0;S.forEach((s,i)=>{{const e=document.getElementById('g'+i);const p=still?1:ease((t-s+0.3)/0.45);e.style.opacity=p;e.style.transform=`translateY(${{still?0:14*(1-p)}}px)`;const on=!still&&t>=s&&t<E[i];e.classList.toggle('on',on);e.style.color=on||still?'#0B1530':'#5B6578'}})}}'''
    p=eng.write_html('GL',body,js); return finish('GL',p,dur,[0]+S+E,[('GL',off)],[('repaso.wav',0)])
def scene_RF(n,titolo,page,mapfile):
    vn=f'R{n}'; d=vdur(vn); off=0.8; dur=off+d+1.5
    body=f'''<div style="position:absolute;left:0;top:0;width:1920px;height:1020px;overflow:hidden;background:#fff"><img id="m" src="file://{mapfile}" style="position:absolute;left:0;top:0;width:1920px;height:1080px;opacity:0"></div>
<div style="position:absolute;left:0;top:0;width:700px;height:56px;background:#fff"></div><div class="k">RIPASSO FINALE</div><div class="foot">{MAT} · Pagina {page}</div>'''
    js="function render(t){const s=t<0;document.getElementById('m').style.opacity=s?1:ease((t-0.3)/0.6)}"
    p=eng.write_html(f'RF{n}',body,js); return finish(f'RF{n}',p,dur,[0.3],[(vn,off)],[('repaso.wav',0)])
def scene_card(name,label,titolo,sub,page,jingle,joff,dur):
    body=f'''<div class="dk" style="position:absolute;inset:0"></div>{BG}<div id="a" style="position:absolute;left:140px;top:330px;font:700 34px FigB;letter-spacing:.16em;color:#FFE600;opacity:0">{label}</div>
<div id="t" style="position:absolute;left:136px;top:400px;width:1600px;font:800 120px/1.05 Bri;color:#fff;opacity:0">{H.escape(titolo)}</div>
<div id="s" style="position:absolute;left:140px;top:640px;width:1500px;font:600 42px FigS;color:#CFE0FF;opacity:0">{H.escape(sub)}</div>
<div style="position:absolute;left:60px;bottom:22px;font:700 20px FigB;color:#9DB4E6;letter-spacing:.04em">{MAT} · Pagina {page}</div>'''
    js=DKJS+'function render(t){if(t<0)t=3;bgf(t);show("a",0.4,t,0.5);show("t",0.5,t,0.7);show("s",1.1,t,0.6)}'
    p=eng.write_html(name,body,js); return finish(name,p,dur,[0],[],[(jingle,joff)])
COMP=["Quali erano le caratteristiche principali dell'abbigliamento maschile minoico e in che modo l'astuccio penico e il perizoma o gonnellino venivano configurati funzionalmente?","Come si componeva il costume femminile cretese e quali erano le principali linee di sviluppo della gonna e del corpetto aderente?","Quali elementi strutturali e iconografici caratterizzano la celebre statuetta votiva della «Dea dei serpenti» rinvenuta a Creta?","In che modo la civiltà micenea assimilò e modificò la moda cretese, e quali erano le differenze principali tra l'abbigliamento delle due culture?","Quali componenti formavano l'equipaggiamento militare dei soldati micenei, come documentato anche dal celebre Vaso dei guerrieri?"]
FINEC="Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti."
def scene_COMPITI(page):
    d=vdur('COMPITI'); sents=re.split(r'(?<=[.?!])\s+',VT['COMPITI'].strip())
    # frasi: 0 intro, poi (etichetta, domanda) x5, poi finale
    assert len(sents)==1+10+1,len(sents)
    st=sent_starts('COMPITI',sents); off=0.8; dur=off+d+1.8
    S=[off+st[2+2*i-1+0] for i in range(5)]  # inizio etichetta "Primo compito."
    S=[off+st[1+2*i] for i in range(5)]
    fin=off+st[11]; E=S[1:]+[fin]
    pages=[[0,1,2],[3,4]]
    cs=''.join(f'<div class="card" id="k{i}" style="position:absolute;left:60px;width:1560px;font-size:38px;opacity:0"><b style="font:700 30px FigB;color:#2060AF">COMPITO {i+1}</b><br>{H.escape(c)}</div>' for i,c in enumerate(COMP))
    fc=f'<div class="card" id="kf" style="position:absolute;left:60px;width:1560px;font-size:40px;opacity:0;background:#FFF9C4">{FINEC}</div>'
    body=f'<div class="k">COMPITI</div><div class="rule"></div><div class="ttl">Rispondi alle seguenti domande</div>{cs}{fc}<div class="foot">{MAT} · Pagina {page}</div>'
    js=f'''const S={json.dumps(S)},E={json.dumps(E)},FIN={fin},P={json.dumps(pages)};function render(t){{const still=t<0;let y=0;
 P.forEach((g,gi)=>{{const gs=gi==0?0:S[g[0]]-0.4,ge=gi==0?S[3]-0.4:1e9;let yy=190;g.forEach(i=>{{const e=document.getElementById('k'+i);e.style.top=yy+'px';yy+=e.offsetHeight+24;
  const inG=still?gi==0:(t>=gs&&t<ge);const p=inG?ease((t-S[i]+0.3)/0.45)*(t<ge-0.3?1:1-ease((t-ge+0.3)/0.3)):0;e.style.opacity=still?(gi==0?1:0):((t<S[i]-0.3)?0:p);
  const on=!still&&t>=S[i]&&t<E[i];e.classList.toggle('on',on);e.style.color=on||still?'#0B1530':'#5B6578';
  if(on&&!e.querySelector('.dot')){{const dd=document.createElement('span');dd.className='dot';e.insertBefore(dd,e.firstChild)}}if(!on){{const dd=e.querySelector('.dot');if(dd)dd.remove()}}}});
  if(gi==1){{const f=document.getElementById('kf');f.style.top=yy+'px';f.style.opacity=still?0:(t>=FIN-0.3?ease((t-FIN+0.3)/0.5):0);const on=!still&&t>=FIN;f.classList.toggle('on',on)}}}})}}'''
    p=eng.write_html('COMPITI',body,js); return finish('COMPITI',p,dur,[0]+S+E+[fin],[('COMPITI',off)],[])
