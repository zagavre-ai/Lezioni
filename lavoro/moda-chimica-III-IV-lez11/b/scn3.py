from scn2 import *
# ---------- copertina ----------
def cover_html(prof,pg=1,card=None,tcard=None):
    imgx='left:880px;top:200px;height:470px' if prof else 'left:960px;top:230px;width:880px;height:491px'
    extra=''
    if prof:
        extra=f'''<div id="ring" style="position:absolute;left:1535px;top:130px;width:240px;height:240px;box-sizing:border-box;border-radius:50%;border:6px solid #fff;box-shadow:0 0 0 4px #2060AF,0 10px 24px rgba(80,90,110,.35)"></div>
<div style="position:absolute;left:1450px;top:402px;width:410px;padding:10px 0;text-align:center;background:#FFE600;color:#0B1530;font:700 30px FigB;transform:rotate(-2deg);border-radius:4px">{DOCENTE}</div>
<div style="position:absolute;left:1450px;top:468px;width:410px;text-align:center;font:600 21px/27px FigS;color:#2060AF">{MATERIA}</div>'''
    cardh=f'<div class="card" id="cc" style="position:absolute;left:100px;top:700px;width:1290px;opacity:0">{H.escape(card)}</div>' if card else ''
    return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file://{W}/b/base.css"><style>
#k1{{position:absolute;left:100px;top:150px;width:760px;font:700 26px/36px FigB;letter-spacing:.12em;color:#2060AF}}
#t1{{position:absolute;left:96px;top:250px;width:760px;font:400 140px/146px Bri;opacity:0}}
#s1{{position:absolute;left:100px;top:560px;font:600 36px FigS;color:#2060AF;opacity:0}}
#im{{position:absolute;{imgx};opacity:0;border-radius:20px}}</style></head><body>
<div id="k1">{MATERIA_UP}</div><div id="t1">Coloranti e stampe</div><div id="s1">Tecnico Sistema Moda · III e IV anno</div>
{imgtag('IMG_COPERTINA','position:absolute;'+imgx+';opacity:0;border-radius:20px').replace('<img','<img id="im"').replace('<div style','<div id="im" style')}
{extra}{cardh}{FOOT(pg)}
<script>{JS_EASE}function sh(id,t0,t,d){{const e=document.getElementById(id);if(!e)return;const p=ease((t-t0)/(d||0.6));e.style.opacity=p;e.style.transform=`translateY(${{16*(1-p)}}px)`}}
const TC={tcard if tcard is not None else 99};
function render(t){{sh('t1',0.2,t,0.8);sh('s1',0.8,t);sh('im',0.4,t,1.2);const c=document.getElementById('cc');if(c){{const p=ease((t-TC)/0.45);c.style.opacity=p;c.style.transform=`translateY(${{16*(1-p)}}px)`;c.classList.toggle('on',t>=TC)}}}}
</script></body></html>'''
def scene_cover(pg=1):
    v=vox.get('BENV'); lead=1.0; tot=lead+v['dur']+1.3
    return finish('cover',cover_html(False,pg),[0.2,0.4,0.8],tot,[(v['wav'],lead,1.0)],still=tot-1.0)
# ---------- argomenti ----------
def scene_args(pg=2):
    v=vox.get('ARG'); lead=1.8; tot=lead+v['dur']+1.6
    rows=''.join(f'<div class="rw" id="r{i}"><span class="num">{i+1}</span><span>{H.escape(a)}</span></div>' for i,a in enumerate(ARGS))
    st=[lead+v['sents'][i+1][0]-0.1 for i in range(5)]; en=[lead+v['sents'][i+1][1]+0.1 for i in range(5)]
    html=f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file://{W}/b/base.css"><style>
#h{{position:absolute;left:100px;top:130px;font:400 90px/96px Bri;color:#2060AF;opacity:0}}
#rows{{position:absolute;left:100px;top:300px;width:1500px}}
.rw{{display:flex;align-items:center;gap:36px;font:400 64px/74px Bri;color:#0B1530;margin-bottom:34px;opacity:0;padding:10px 24px;border-radius:18px;border:3px solid transparent}}
.num{{flex:0 0 78px;height:78px;border-radius:50%;background:#EAF1FB;border:4px solid #2060AF;display:flex;align-items:center;justify-content:center;font:700 44px FigB;color:#2060AF}}
.rw.on{{background:#F4F6FA;border-color:#2060AF;box-shadow:0 0 0 7px #FFE600}}.rw.on .num{{background:#FFE600;border-color:#0B1530;color:#0B1530}}</style></head><body>
<div class="k">GLI ARGOMENTI DI OGGI</div><div class="rule"></div><div id="h">Che cosa vedremo</div><div id="rows">{rows}</div>{FOOT(pg)}
<script>{JS_EASE}const ST={json.dumps(st)},EN={json.dumps(en)};
function render(t){{const F=t>1e5;const h=document.getElementById('h');const p0=F?1:ease((t-0.8)/0.6);h.style.opacity=p0;
for(let i=0;i<5;i++){{const e=document.getElementById('r'+i);const p=F?1:ease((t-ST[i])/0.5);e.style.opacity=F?1:p*(t>=ST[i]&&t<EN[i]?1:0.7);e.style.transform=`translateX(${{40*(1-p)}}px)`;e.classList.toggle('on',!F&&t>=ST[i]&&t<EN[i])}}}}
</script></body></html>'''
    return finish('args',html,[0.8]+st,tot,[(TRANS,0.0,0.7),(v['wav'],lead,1.0)],still=1e6)
# ---------- approfondimento ----------
APPR={1:dict(t='Che colore ha una stoffa?',img=['IMG_A1_prisma']*7),
 2:dict(t='Pigmento o colorante?',img=None),
 3:dict(t='I colori della natura',img=['IMG_A3_murex','IMG_A3_murex','IMG_A3_cocciniglia','IMG_A3_indigofera','IMG_A3_zafferano']),
 4:dict(t='Tingere o stampare?',img=['IMG_A4_bagno']*4+['IMG_A4_stampa']*3),
 5:dict(t='Come si analizza un colorante?',img=['IMG_A5_cromatografia']*4)}
SCREEN={1:['Sai perché una stoffa appare rossa o blu?','Dipende dal suo comportamento verso la luce bianca.','Se non assorbe nessuna radiazione, appare bianca; se le assorbe tutte, appare nera.','Se ne assorbe solo alcune, appare colorata della miscela delle radiazioni riflesse.','Per esempio, se assorbe la radiazione corrispondente al rosso, la sostanza appare blu-verde.','Lo sapevi? Se un corpo colorato riflette meno del 20% della luce, l’occhio non distingue più le lunghezze d’onda e l’oggetto appare grigio o nero.','Con soli tre colori fondamentali (rosso magenta, giallo e blu-ciano) si possono ottenere tutti i colori: è la tricromia, formulata da Tommaso Young.'],
2:['Pigmento o colorante? Sembrano uguali, ma sono diversi.','Il pigmento è una polvere insolubile, usata per vernici e smalti.','Il colorante è una sostanza di origine organica, solubile, che si lega stabilmente alle fibre tessili.','Il segreto sta nella struttura della molecola.','I gruppi cromofori hanno doppi o tripli legami e assorbono la luce.','I gruppi auxocromi intensificano il colore e ne permettono il fissaggio.','Una molecola che contiene gruppi cromofori si chiama cromogena.'],
3:['Un colore riservato alle classi sociali più elevate: la porpora di Tiro.','Si ricava dalla ghiandola ipobranchiale di molluschi come il Murex brandaris: è un bromoindaco che diventa rosso-viola con la luce e il calore.','Un altro rosso viene da un insetto, il Coccus cacti: il suo principio colorante è l’acido carminico, e dà tinte scarlatte molto solide.','L’indaco naturale viene dalle piante del genere Indigofera: contenuto come glucoside, per fermentazione diventa indigotina.','E lo zafferano, Crocus sativus, dà la crocina, per tinte gialle.'],
4:['Tingere o stampare? Sono due operazioni diverse.','La tintura colora il materiale in modo uniforme.','Si può fare a esaurimento di bagno: il materiale resta immerso finché il colorante passa dalla soluzione alla fibra.','Oppure per foulardaggio: il materiale viene impregnato con il bagno di tintura, e il colore si fissa con calore o vapore.','La stampa, invece, applica motivi decorativi localizzati.','Con il floccaggio si distribuiscono microfibre su una resina adesiva, per un effetto vellutato.','Con la stampa ink-jet, a getto d’inchiostro, si fanno campionature e piccoli lotti.'],
5:['Come si scopre che cos’è un colorante?','Prima con i saggi di solubilità, che lo dividono in sette classi.','Poi si cercano i gruppi funzionali. Gli acidi carbossilici, per esempio, si confermano con il carbonato di sodio: provoca un’effervescenza, dovuta allo sviluppo di anidride carbonica.','E per la purezza? La cromatografia su striscia separa i componenti della miscela in base alla loro velocità di risalita capillare.']}
A2SVG='''<div id="vec" style="position:absolute;left:60px;top:190px;width:840px;height:810px;border-radius:20px;background:#F4F6FA;border:3px solid #CBD5E1">
<svg viewBox="0 0 840 810" width="840" height="810">
<g id="s0"><g transform="translate(70,150)"><path d="M0,0 L0,420 Q0,450 30,450 L270,450 Q300,450 300,420 L300,0" fill="#fff" stroke="#0B1530" stroke-width="6"/><rect x="3" y="140" width="294" height="305" fill="#DCEBFA"/>
<g fill="#C2410C">'''+''.join(f'<circle cx="{30+ (i*37)%240}" cy="{418+ (i%3)*8}" r="{7+(i%3)*2}"/>' for i in range(14))+'''</g></g>
<g transform="translate(470,150)"><path d="M0,0 L0,420 Q0,450 30,450 L270,450 Q300,450 300,420 L300,0" fill="#fff" stroke="#0B1530" stroke-width="6"/><rect x="3" y="140" width="294" height="305" fill="#F59E0B" opacity=".55"/></g>
<text x="220" y="655" text-anchor="middle" font-family="FigB" font-size="44" fill="#0B1530">Pigmento</text><text x="220" y="705" text-anchor="middle" font-family="FigS" font-size="36" fill="#2060AF">insolubile</text>
<text x="620" y="655" text-anchor="middle" font-family="FigB" font-size="44" fill="#0B1530">Colorante</text><text x="620" y="705" text-anchor="middle" font-family="FigS" font-size="36" fill="#2060AF">solubile</text></g>
<g id="s1" opacity="0"><rect x="120" y="180" width="600" height="300" rx="150" fill="#fff" stroke="#0B1530" stroke-width="6"/><text x="420" y="345" text-anchor="middle" font-family="Bri" font-size="52" fill="#0B1530">molecola</text>
<rect x="80" y="540" width="320" height="110" rx="20" fill="#D6ECFA" stroke="#3C9AD6" stroke-width="5"/><text x="240" y="610" text-anchor="middle" font-family="FigB" font-size="36" fill="#0B1530">gruppi cromofori</text>
<rect x="440" y="540" width="320" height="110" rx="20" fill="#FFF6C2" stroke="#D8B400" stroke-width="5"/><text x="600" y="610" text-anchor="middle" font-family="FigB" font-size="36" fill="#0B1530">gruppi auxocromi</text>
<path d="M240,540 L240,470" stroke="#0B1530" stroke-width="5"/><path d="M600,540 L600,470" stroke="#0B1530" stroke-width="5"/>
<text x="240" y="700" text-anchor="middle" font-family="FigS" font-size="34" fill="#2060AF">assorbono la luce</text><text x="600" y="700" text-anchor="middle" font-family="FigS" font-size="34" fill="#2060AF">intensificano il colore</text></g>
</svg></div>'''
def scene_appr(k,pg):
    name=f'A{k}'; v=vox.get(name); S=SCREEN[k]; lead=1.8; tot=lead+v['dur']+1.5
    n=len(S); st=[lead+v['sents'][i][0]-0.1 for i in range(n)]; en=[lead+v['sents'][i][1]+0.1 for i in range(n)]
    cards=''.join(f'<div class="ac" id="a{i}">'+(f'<span class="bdg">Lo sapevi?</span> {H.escape(s[len("Lo sapevi? "):])}' if s.startswith('Lo sapevi?') else H.escape(s))+'</div>' for i,s in enumerate(S))
    ims=APPR[k]['img']
    if ims: left=''.join(imgtag(im,'position:absolute;left:60px;top:190px;width:840px;height:810px;object-fit:contain;opacity:0').replace('<img','<img class="pic" data-i="%d"'%i).replace('<div style','<div class="pic" data-i="%d" style'%i) for i,im in enumerate(dict.fromkeys(ims)))
    else: left=A2SVG
    uniq=list(dict.fromkeys(ims)) if ims else []
    imap=[uniq.index(x) for x in ims] if ims else []
    html=f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file://{W}/b/base.css"><style>
#tt{{position:absolute;left:60px;top:92px;font:400 58px/66px Bri;color:#2060AF;opacity:0}}
#cs{{position:absolute;left:960px;top:200px;width:900px;height:800px}}
.ac{{position:absolute;left:0;width:900px;box-sizing:border-box;padding:18px 28px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;font:400 38px/54px Fig;color:#0B1530;opacity:0;box-shadow:0 6px 18px rgba(80,90,110,.16)}}
.ac.on{{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600}}.bdg{{display:inline-block;background:#FFE600;color:#0B1530;font:700 30px FigB;padding:0 14px;border-radius:8px;margin-right:6px}}
.pic{{border-radius:20px}}</style></head><body><div class="k">APPROFONDIMENTO</div><div class="rule"></div><div id="tt">{H.escape(APPR[k]['t'])}</div>{left}<div id="cs">{cards}</div>{FOOT(pg)}
<script>{JS_EASE}const ST={json.dumps(st)},EN={json.dumps(en)},IM={json.dumps(imap)},K={k};
function render(t){{const h=document.getElementById('tt');h.style.opacity=ease((t-0.5)/0.6);
 let cur=-1;for(let i=0;i<ST.length;i++)if(t>=ST[i])cur=i;
 // schede visibili: ultime 3
 const hs=[];const vis=[];for(let i=0;i<ST.length;i++){{const e=document.getElementById('a'+i);const idx=cur-i; if(idx>=0&&idx<3)vis.push(i)}}
 for(let i=0;i<ST.length;i++){{const e=document.getElementById('a'+i);const pos=cur-i;let o=0,y=0;
   if(pos>=0&&pos<3){{const p=ease((t-ST[i])/0.45);o=p*(pos==0?1:0.6);}}
   e.style.opacity=o;e.classList.toggle('on',pos==0&&t<EN[i]+0.0&&cur>=0);}}
 // posizionamento: impilo le visibili dall'alto (la piu' vecchia in cima)
 let y=0;const order=vis.slice().sort((a,b)=>a-b);order.forEach(i=>{{const e=document.getElementById('a'+i);e.style.top=y+'px';y+=e.offsetHeight+24;}});
 if(K==2){{const s1=cur>=3?1:0;document.getElementById('s0').setAttribute('opacity',1-ease((t-ST[3]+0.1)/0.5)*(cur>=3?1:0));document.getElementById('s1').setAttribute('opacity',cur>=3?ease((t-ST[3])/0.5):0)}}
 else{{document.querySelectorAll('.pic').forEach(p=>{{const i=parseInt(p.dataset.i);const target=cur>=0?IM[cur]:IM[0];const prev=cur>0?IM[cur-1]:target;let o=0;
   if(i==target){{o=(target==prev)?1:ease((t-ST[cur])/0.6)}} else if(i==prev&&target!=prev){{o=1-ease((t-ST[cur])/0.6)}}
   if(cur<0&&i==IM[0])o=ease((t-0.6)/0.8);p.style.opacity=o}})}}
}}</script></body></html>'''
    ev=[0.5]+st+[s+0.0 for s in st]
    return finish(f'appr{k}',html,ev,tot,[(TRANS,0.0,0.7),(v['wav'],lead,1.0)],still=tot-1.0)
