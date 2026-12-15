from scn3 import *
GL=[('Fotone','Particella o quanto di luce che si muove ad altissima velocità.'),('Tricromia','Con tre colori fondamentali si ottengono tutti i colori.'),('Pigmento','Polvere insolubile usata per vernici e smalti.'),('Colorante','Sostanza organica solubile che si lega stabilmente alla fibra.'),('Cromoforo','Gruppo con doppi o tripli legami capace di assorbire radiazioni luminose.'),('Auxocromo','Gruppo che intensifica il colore e permette il fissaggio.'),('Solidità','Resistenza della tinta ad acqua, detersivi, luce e calore.'),('Foulardaggio','Impregnazione con il bagno di tintura e fissaggio con calore o vapore.'),('Stampa','Applicazione di motivi decorativi localizzati sul materiale tessile.')]
def scene_gloss(pg):
    v=vox.get('GL1'); lead=1.9; tot=lead+v['dur']+1.6
    st=[lead+v['sents'][i+1][0]-0.1 for i in range(9)]; en=[lead+v['sents'][i+1][1]+0.1 for i in range(9)]
    cards=''.join(f'<div class="gc" id="g{i}"><div class="gt">{H.escape(a)}</div><div class="gd">{H.escape(b)}</div></div>' for i,(a,b) in enumerate(GL))
    html=f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file://{W}/b/base.css"><style>
#h{{position:absolute;left:60px;top:92px;font:400 58px/66px Bri;color:#2060AF;opacity:0}}
#gr{{position:absolute;left:60px;top:200px;width:1800px;display:grid;grid-template-columns:repeat(3,1fr);gap:26px}}
.gc{{box-sizing:border-box;height:244px;padding:18px 26px;border-radius:18px;background:#F4F6FA;border:3px solid #CBD5E1;box-shadow:0 6px 18px rgba(80,90,110,.16);opacity:0}}
.gt{{font:400 46px/54px Bri;color:#2060AF}}.gd{{font:400 34px/44px Fig;margin-top:8px;color:#0B1530}}
.gc.on{{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600}}</style></head><body><div class="k">GLOSSARIO</div><div class="rule"></div><div id="h">Le parole chiave della lezione</div><div id="gr">{cards}</div>{FOOT(pg)}
<script>{JS_EASE}const ST={json.dumps(st)},EN={json.dumps(en)};
function render(t){{const F=t>1e5;document.getElementById('h').style.opacity=F?1:ease((t-0.8)/0.6);
for(let i=0;i<9;i++){{const e=document.getElementById('g'+i);const p=F?1:ease((t-ST[i])/0.5);e.style.opacity=F?1:p*(t>=ST[i]&&t<EN[i]?1:0.7);e.style.transform=`translateY(${{18*(1-p)}}px)`;e.classList.toggle('on',!F&&t>=ST[i]&&t<EN[i])}}}}</script></body></html>'''
    return finish('gloss',html,[0.8]+st,tot,[(TRANS,0.0,0.7),(v['wav'],lead,1.0)],still=1e6)
RF=['Il colore dipende dal comportamento della materia verso la luce: lo spettro visibile e la tricromia lo descrivono.','I coloranti sono sostanze organiche solubili con gruppi cromofori e auxocromi; possono essere naturali o sintetici.','I gruppi tintoriali (basici, acidi, diretti, al tino, reattivi e dispersi) si scelgono secondo la fibra.','La tintura colora in modo uniforme, a esaurimento di bagno o per foulardaggio; la stampa applica motivi localizzati.','L’analisi qualitativa usa saggi di solubilità e ricerca dei gruppi funzionali; quella quantitativa misura la concentrazione.']
def scene_ripf(pg):
    return lines_scene('ripf','Ricapitoliamo la lezione','RIPASSO FINALE',RF,'RF1',pg,'repaso.wav',first_prefix=1,size=44,lead=2.1)
MFB=[('La luce e il colore','Il colore nasce dall’interazione tra luce e materia.','celeste'),('Coloranti: struttura e classificazione','I coloranti hanno gruppi cromofori e auxocromi e sono naturali o sintetici.','paglierino'),('Coloranti naturali e sintetici','I gruppi tintoriali dipendono dalla fibra.','menta'),('Tintura e stampa tessile','La tintura colora in modo uniforme, la stampa in modo localizzato.','lilla'),('Analisi dei coloranti','L’analisi identifica il colorante e ne misura purezza e concentrazione.','celeste')]
def scene_mapf(pg):
    MAPS[9]=dict(q='Che cosa abbiamo visto in questa lezione?',c='Coloranti e stampe',br=[(h,c,['• '+d]) for h,d,c in MFB])
    v=vox.get('MF'); lead=1.9
    br=[]
    for i in range(5):
        t0,t1=v['sents'][i+1]; br.append([lead+t0-0.2,lead+t0+0.6,lead+t1+0.1])
    c0,c1=v['sents'][0]; tl=dict(ctr=lead+c0-0.1,ctrEnd=lead+c1+0.1,br=br)
    tot=lead+v['dur']+0.6+4.0
    html=map_html(9,TEXTS['MF'],tl,pageno=pg)
    ev=[tl['ctr']]+[x for b in tl['br'] for x in b[:2]]
    return finish('mapf',html,ev,tot,[(TRANS,0.0,0.7),(v['wav'],lead,1.0),(TRANS,lead+v['dur']+0.9,0.5),(TRANS,lead+v['dur']+2.5,0.5)],still=tot-1.0)
def scene_ver(pg):
    v=vox.get('VER'); lead=1.7; tot=lead+v['dur']+1.4
    html=blue_head('''.big{position:absolute;left:100px;top:250px;font:400 120px/126px Bri;color:#fff;opacity:0}.sub{position:absolute;left:100px;top:520px;font:600 44px/60px FigS;color:#fff;opacity:0}.sub b{color:#FFE600}''')+f'''<div class="lab">VERIFICA DI SBARRAMENTO</div><div class="big" id="big">Verifica finale</div><div class="sub" id="sub"><b>10 domande</b> · per continuare serve almeno l’<b>80%</b></div>
<div class="bfoot"><span>{MATERIA_UP}</span><span>Pagina {pg}</span></div><script>{JS_EASE}{BLUE_JS}function render(t){{bg(t);for(const [id,t0] of [['big',0.5],['sub',1.4]]){{const e=document.getElementById(id);const p=ease((t-t0)/0.7);e.style.opacity=p;e.style.transform=`translateY(${{24*(1-p)}}px)`}}}}</script></body></html>'''
    return finish('ver',html,[0.5,1.4],tot,[(SND+'/quiz.wav',0.5,1.0),(v['wav'],lead,1.0)],blue=True)
def scene_compintro():
    tot=2.8
    html=blue_head('''.big{position:absolute;left:0;top:380px;width:1920px;text-align:center;font:400 150px/156px Bri;color:#fff;opacity:0}''')+f'''<div class="big" id="big">Compiti</div><script>{JS_EASE}{BLUE_JS}function render(t){{bg(t);const e=document.getElementById('big');const p=ease((t-0.3)/0.7);e.style.opacity=p;e.style.transform=`scale(${{0.9+0.1*p}})`}}</script></body></html>'''
    return finish('compintro',html,[0.3],tot,[(SND+'/titolo.wav',0.2,0.9)],blue=True)
COMPITI_TXT=None
def scene_comp(pg):
    v=vox.get('COMPITI'); S=TEXTS['COMPITI']; lead=0.5; tot=lead+v['dur']+2.0
    st=[lead+v['sents'][i][0]-0.1 for i in range(len(S))]; en=[lead+v['sents'][i][1]+0.1 for i in range(len(S))]
    cards=''.join(f'<div class="cc" id="c{i}">{H.escape(S[i+1])}</div>' for i in range(5))
    html=f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file://{W}/b/base.css"><style>
#h{{position:absolute;left:60px;top:92px;font:400 58px/66px Bri;color:#2060AF}}
#cl{{position:absolute;left:60px;top:190px;width:1800px}}
.cc{{box-sizing:border-box;padding:14px 28px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;font:400 35px/46px Fig;margin-bottom:16px;opacity:0;box-shadow:0 6px 18px rgba(80,90,110,.16)}}
.cc.on{{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600}}
#fin{{position:absolute;left:60px;top:940px;width:1800px;box-sizing:border-box;padding:14px 28px;border-radius:16px;background:#0B1530;color:#fff;font:600 34px/44px FigS;opacity:0}}#fin b{{color:#FFE600}}</style></head><body>
<div class="k">COMPITI</div><div class="rule"></div><div id="h">Rispondi alle seguenti domande</div><div id="cl">{cards}</div>
<div id="fin">Svolgi i compiti qui sotto e premi <b>Consegna</b>: arrivano al docente nel tuo quaderno dei compiti.</div>{FOOT(pg)}
<script>{JS_EASE}const ST={json.dumps(st)},EN={json.dumps(en)};
function render(t){{const F=t>1e5;for(let i=0;i<5;i++){{const e=document.getElementById('c'+i);const s=ST[i+1],n=EN[i+1];const p=F?1:ease((t-s)/0.5);e.style.opacity=F?1:p*(t>=s&&t<n?1:0.7);e.style.transform=`translateY(${{16*(1-p)}}px)`;e.classList.toggle('on',!F&&t>=s&&t<n)}}
const f=document.getElementById('fin');const p=F?1:ease((t-ST[6])/0.5);f.style.opacity=p}}</script></body></html>'''
    return finish('comp',html,st,tot,[(v['wav'],lead,1.0)],still=1e6)
