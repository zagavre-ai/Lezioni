from scn import *
from maps import *
import re
IMG=W+'/img'          # acquerelli reali (ramo voci-) ; se mancano -> riquadro segnaposto
def imgtag(name,style):
    p=f'{IMG}/{name}.png'
    if os.path.exists(p): return f'<img src="file://{p}" style="{style}">'
    return f'<div style="{style};background:linear-gradient(135deg,#FDE7C8,#CFE8F7);border-radius:20px;display:flex;align-items:center;justify-content:center;font:600 28px FigS;color:#2060AF">acquerello in arrivo: {name}</div>'
def lead_for(v_first): return 1.6
# ---------- mappa ----------
def scene_map(k,pg):
    name=f'N{k}'; tl,lead,vend=map_timeline(k,name)
    tot=vend+0.6+4.0
    html=map_html(k,TEXTS[name],tl,pageno=pg)
    v=vox.get(name); r=vox.get(f'R{ {1:1,2:2,3:"3N",4:5,5:6}[k] }')
    # R: "Ripassiamo ... Guarda la mappa." prima della mappa: tra 1.6 e 1.6+r.dur ; la mappa parte dopo
    # per semplicita' la mappa inizia dopo R: sposto tutti i tempi
    shift=r['dur']+0.5
    tl2=json.loads(json.dumps(tl)); tl2['ctr']+=shift;tl2['ctrEnd']+=shift
    for b in tl2['br']:
        for i in range(3): b[i]+=shift
    html=map_html(k,TEXTS[name],tl2,pageno=pg)
    tot=tot+shift
    ev=[tl2['ctr']]+[x for b in tl2['br'] for x in b[:2]]
    layers=[(TRANS,0.0,0.7),(r['wav'],1.0,1.0),(v['wav'],lead+shift,1.0),(TRANS,vend+shift+2.1,0.5)]
    # still finale
    return finish(f'map{k}',html,ev,tot,layers,still=tot-1.0)
def map_final_png(k,pg):
    html=map_html(k,TEXTS[f'N{k}'],dict(ctr=0,ctrEnd=0,br=[[0,0,0]]*len(MAPS[k]['br'])),final_only=True,pageno=pg)
    p=write(f'mapfin{k}',html)
    from rend import browser
    pgx=browser().new_page(viewport={'width':1920,'height':1080}); pgx.goto('file://'+p); pgx.wait_for_timeout(500); pgx.evaluate('render(0)')
    pgx.screenshot(path=f'{OUT}/mapfin{k}.png'); pgx.close()
# ---------- schede blu: titolo / quiz / pillola ----------
def scene_title(k,pg=None):
    v=vox.get('TIT'); s0,s1=v['sents'][k-1]
    # il blocco TIT contiene 5 frasi: uso l'intero wav tagliato sulla frase k
    seg=f'{OUT}/tit{k}.wav'; subprocess.run(['ffmpeg','-v','error','-y','-i',v['wav'],'-ss',f'{s0-0.05:.3f}','-t',f'{s1-s0+0.1:.3f}','-c:a','pcm_s16le',seg],check=True)
    d=dur(seg); lead=1.2; tot=lead+d+1.3
    tt=ARGS[k-1]
    html=blue_head('''.big{position:absolute;left:100px;top:300px;width:1400px;font:400 120px/124px Bri;color:#fff;opacity:0}.sub{position:absolute;left:100px;top:210px;font:700 40px FigB;color:#9db8e0;opacity:0;letter-spacing:.1em}''')+f'''<div class="lab">ARGOMENTO {k}</div><div class="sub">{H.escape(MATERIA_UP[:0])}</div><div class="big" id="big">{H.escape(tt)}</div><div class="bfoot"><span>{MATERIA_UP}</span><span></span></div>
<script>{JS_EASE}{BLUE_JS}function render(t){{bg(t);const e=document.getElementById('big');const p=ease((t-0.4)/0.8);e.style.opacity=p;e.style.transform=`translateY(${{30*(1-p)}}px)`}}</script></body></html>'''
    return finish(f'title{k}',html,[0.4],tot,[(SND+'/titolo.wav',0.3,0.9),(seg,lead+0.5,1.0)],blue=True)
def scene_quiz(k,pg):
    v=vox.get('QZ'); lead=1.7; tot=lead+v['dur']+1.2
    html=blue_head('''.big{position:absolute;left:100px;top:250px;width:1500px;font:400 110px/116px Bri;color:#fff;opacity:0}.sub{position:absolute;left:100px;top:620px;font:600 44px/60px FigS;color:#fff;opacity:0}.sub b{color:#FFE600}''')+f'''<div class="lab">METTITI ALLA PROVA</div><div class="big" id="big">Quiz: {H.escape(ARGS[k-1])}</div><div class="sub" id="sub"><b>5 domande</b> · per continuare serve almeno l’<b>80%</b></div>
<div class="bfoot"><span>{MATERIA_UP}</span><span>Pagina {pg}</span></div><script>{JS_EASE}{BLUE_JS}function render(t){{bg(t);for(const [id,t0] of [['big',0.5],['sub',lead_s=1.4]]){{const e=document.getElementById(id);const p=ease((t-t0)/0.7);e.style.opacity=p;e.style.transform=`translateY(${{24*(1-p)}}px)`}}}}</script></body></html>'''
    return finish(f'quiz{k}',html,[0.5,1.4],tot,[(SND+'/quiz.wav',0.5,1.0),(v['wav'],lead,1.0)],blue=True)
PIL={1:['La luce si spiega con i fotoni e con le onde e si propaga a circa 300.000 km/s.','L’occhio vede lo spettro visibile, tra 4000 Å e 7000 Å.','Una sostanza che non assorbe nulla appare bianca; se assorbe tutto appare nera.','Con tre colori fondamentali si ottengono tutti i colori: è la tricromia.','I coni vedono i colori; i bastoncelli lavorano con poca luce.'],
2:['I pigmenti sono polveri insolubili, usate per vernici e smalti.','I coloranti sono sostanze organiche solubili, che si legano stabilmente alle fibre.','I gruppi cromofori assorbono le radiazioni luminose.','I gruppi auxocromi intensificano il colore e permettono il fissaggio.','La solidità è la resistenza della tinta ad acqua, detersivi, luce e calore.'],
3:['I coloranti naturali sono di origine animale o vegetale.','La porpora di Tiro era riservata alle classi sociali più elevate.','La cocciniglia contiene acido carminico e dà tinte scarlatte.','I coloranti sintetici si dividono secondo l’applicazione tintoriale: basici, acidi, diretti, a sviluppo, a mordente, al tino, reattivi, dispersi.','I coloranti dispersi sono specifici per le fibre sintetiche idrofobe, come il poliestere.'],
4:['La tintura trasforma il materiale tessile grezzo in un prodotto colorato.','Può essere a esaurimento di bagno o per foulardaggio.','Il rapporto di bagno è il rapporto tra il peso della merce e il volume del liquido.','Si può tingere in massa, in fiocco, in filo, in pezza o in capo.','La stampa applica motivi decorativi localizzati.'],
5:['L’analisi qualitativa identifica la classe chimica e tintoriale del colorante.','I saggi di solubilità dividono i composti in sette classi.','La purezza si valuta con l’analisi microscopica, il saggio su carta e la cromatografia su striscia.','La concentrazione assoluta si ottiene con titolazioni ossidoriduttive con tricloruro di titanio (TiCl<sub>3</sub>).','La concentrazione relativa si ottiene per via colorimetrica o spettrofotometrica.']}
def lines_scene(name,title,label,lines,vname,pg,jingle,first_prefix=1,size=46,blue=True,lead=1.9):
    v=vox.get(vname); S=TEXTS[vname]; tot=lead+v['dur']+1.4
    n=len(lines); idx=list(range(first_prefix,first_prefix+n))
    st=[lead+v['sents'][i][0]-0.1 for i in idx]; en=[lead+v['sents'][i][1]+0.1 for i in idx]
    rows=''.join(f'<div class="ln" id="l{i}"><span class="dot"></span><span>{l}</span></div>' for i,l in enumerate(lines))
    html=blue_head(f'''.tt{{position:absolute;left:100px;top:160px;width:1700px;font:400 84px/92px Bri;color:#fff;opacity:0}}
#ls{{position:absolute;left:100px;top:{330 if len(title)<40 else 360}px;width:1720px}}
.ln{{display:flex;gap:26px;align-items:flex-start;font:600 {size}px/{size+14}px FigS;color:#cfdcf2;margin-bottom:30px;opacity:0}}
.dot{{flex:0 0 22px;height:22px;border-radius:50%;margin-top:{(size+14-22)//2}px;background:#5a78b0}}
.ln.on{{color:#fff}}.ln.on .dot{{background:#FFE600;box-shadow:0 0 0 7px rgba(255,230,0,.35)}}.ln.on span:last-child{{background:linear-gradient(transparent 60%,rgba(255,230,0,.38) 60%)}}''')+f'''<div class="lab">{label}</div><div class="tt" id="tt">{H.escape(title)}</div><div id="ls">{rows}</div><div class="bfoot"><span>{MATERIA_UP}</span><span>Pagina {pg}</span></div>
<script>{JS_EASE}{BLUE_JS}const ST={json.dumps(st)},EN={json.dumps(en)};function render(t){{const F=t>1e5;bg(F?3:t);const e0=document.getElementById('tt');const p0=F?1:ease((t-0.5)/0.7);e0.style.opacity=p0;
for(let i=0;i<ST.length;i++){{const e=document.getElementById('l'+i);const p=F?1:ease((t-ST[i])/0.5);e.style.opacity=F?1:p*(t>=ST[i]&&t<EN[i]?1:0.75);e.style.transform=`translateX(${{30*(1-p)}}px)`;e.classList.toggle('on',!F&&t>=ST[i]&&t<EN[i])}}}}</script></body></html>'''
    layers=[(SND+'/'+jingle,0.3,0.85),(v['wav'],lead,1.0)]
    return finish(name,html,[0.5]+st,tot,layers,blue=True,still=1e6)
def scene_pill(k,pg):
    return lines_scene(f'pil{k}','Ripasso: '+ARGS[k-1],'PILLOLA DI RIPASSO',PIL[k],f'P{k}',pg,'repaso.wav',first_prefix=0,lead=2.1)
