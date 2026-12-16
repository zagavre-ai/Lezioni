import json
from scenes import *
WCSS=FONTCSS+'''
*{box-sizing:border-box}
.k{position:absolute;left:60px;top:34px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF}
.pill{position:absolute;left:60px;top:78px;padding:6px 18px;border-radius:30px;background:#FFE600;font:800 22px FigB;letter-spacing:.1em}
#tt{position:absolute;left:60px;top:132px;width:1500px;font:800 48px/1.08 Bri;color:#0B1530}
.foot{position:absolute;left:60px;right:60px;bottom:22px;font:600 20px FigS;color:#2060AF;letter-spacing:.05em}
'''
def oimg(n,style):
    u=img(n);return f'<img src="{u}" style="{style};object-fit:contain">' if u else ''
def wshell(body,js,dur):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{WCSS}</style></head><body>{body}<div class="foot">{esc(MATERIA.upper())}</div><script>const ease=x=>{{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)}};const DUR={dur};{js}</script></body></html>'
def head(title,n):
    return f'<div class="k">APPROFONDIMENTO · ARGOMENTO {n}</div><div class="pill" style="display:none"></div><div id="tt">{esc(title)}</div>'
def A1():
    nm='APPROF_1';I=info(nm);dur=LEAD+I['dur']+TAIL
    ph=['La prima si chiama','Si rivolge a una clientela','che sceglie in autonomia','e il pasto si consuma','La seconda si chiama','È destinata a un pubblico','degenti carcerati studenti','I pasti sono preparati','Sono due settori']
    m=[LEAD+x for x in marks(nm,ph)]
    def col(x,color,fill,tt,sub,i0):
        rows=''.join(f'<div class="rw" id="w{i0+k}" style="margin-top:22px;padding:22px 28px;border-radius:18px;background:#fff;border:3px solid {color};font:600 38px/1.25 FigS;opacity:0">{esc(t)}</div>' for k,t in enumerate(TXT[i0//10]))
        return f'<div class="col" id="h{i0}" style="position:absolute;left:{x}px;top:250px;width:850px;opacity:0"><div style="padding:22px 30px;border-radius:22px;background:{fill};border:4px solid {color}"><div style="font:800 54px/1.05 Bri">{tt}</div><div style="font:600 32px FigS;color:#0B1530;margin-top:6px">{sub}</div></div>{rows}</div>'
    TXT=[['Clientela varia','Sceglie in autonomia dove e cosa mangiare','Pasto consumato dove viene prodotto'],['Pubblico selezionato, categorie definite','Degenti, carcerati, studenti','Di solito servito in un luogo diverso']]
    body=head("Ristorazione commerciale e collettiva: che differenza c'è?",1)+col(60,'#2B7FD4','#D6ECFF','Ristorazione commerciale','detta anche gastronomica',0)+col(1010,'#25A25A','#D3F3E1','Ristorazione collettiva','detta anche di necessità',10)
    body=body.replace('id="w0"','id="w0"').replace('id="w10"','id="w10"')
    body+='<div id="bn" style="position:absolute;left:60px;right:60px;top:900px;padding:22px 30px;border-radius:20px;background:#FFE600;font:800 44px/1.2 Bri;text-align:center;opacity:0">Due settori diversi: non bastano la sola parola «ristorante»</div>'
    body+=oimg('IMG_A1_tipologie','position:absolute;right:60px;top:20px;width:260px;height:190px')
    js=f'''const M={json.dumps(m)};
function put(id,a,dx){{const e=document.getElementById(id);const p=ease((_t-a)/.5);e.style.opacity=p;e.style.transform='translate('+(dx*(1-p))+'px,0)'}}
let _t=0;function render(t){{_t=t;put('h0',M[0],-40);put('w0',M[1],-40);put('w1',M[2],-40);put('w2',M[3],-40);put('h10',M[4],40);put('w10',M[5],40);put('w11',M[6],40);put('w12',M[7],40);
 const b=document.getElementById('bn');const p=ease((t-M[8])/.5);b.style.opacity=p;b.style.transform='scale('+(.96+.04*p)+')'}}'''
    return pack(wshell(body,js,dur),dur,[('voce',nm,LEAD)],None,'APPROF1')
def A2():
    nm='APPROF_2';I=info(nm);dur=LEAD+I['dur']+TAIL
    ph=['evitare gli sbalzi','Nel sistema cook and hold','Nel cook and chill','Nel cook and freeze','Quando serve la rigenerazione']
    m=[LEAD+x for x in marks(nm,ph)]
    # scala: y(+90)=300 .. y(-20)=900
    Y=lambda v:int(280+(90-v)/110*480)
    marksd=[(65,'+65 °C','cook & hold','i pasti caldi non scendono mai sotto questa temperatura','#E2733B'),(3,'+3 °C','cook & chill','abbattimento rapido, poi rigenerazione','#2B7FD4'),(-18,'−18 °C','cook & freeze','surgelazione: conservazione più lunga','#7A4FD0'),(80,'≈ +80 °C','rigenerazione','temperatura interna da raggiungere','#C9A400')]
    SY=[480,620,760,330]
    lab=''
    for i,(v,t_,n_,d,c) in enumerate(marksd):
        lab+=f'<div id="l{i}" style="position:absolute;left:560px;top:{SY[i]-48}px;width:1100px;height:96px;border-radius:18px;background:#fff;border:4px solid {c};opacity:0;display:flex;align-items:center;padding:0 28px;gap:26px"><span style="font:800 52px Bri;color:{c};width:230px">{t_}</span><span><b style="font:800 36px FigB">{n_}</b><br><span style="font:500 30px Fig">{d}</span></span></div><div id="d{i}" style="position:absolute;left:300px;top:{Y(v)-14}px;width:28px;height:28px;border-radius:50%;background:{c};border:4px solid #fff;opacity:0"></div><svg id="t{i}" style="position:absolute;left:0;top:0;opacity:0" width="1920" height="1080"><polyline points="340,{Y(v)} 440,{Y(v)} 500,{SY[i]} 560,{SY[i]}" fill="none" stroke="{c}" stroke-width="5"/></svg>'
    body=head("La catena del caldo e del freddo",2)
    body+=f'<div style="position:absolute;left:230px;top:{Y(90)-30}px;width:140px;height:{Y(-20)-Y(90)+80}px;border-radius:70px;background:#EEF2FA;border:6px solid #0B1530"></div><div id="hg" style="position:absolute;left:262px;width:76px;border-radius:38px;background:#E2733B"></div><div style="position:absolute;left:222px;top:{Y(-20)+10}px;width:156px;height:156px;border-radius:50%;background:#E2733B;border:6px solid #0B1530"></div>'
    body+=lab+'<div id="nb" style="position:absolute;left:1000px;top:60px;padding:14px 26px;border-radius:16px;background:#FFE600;font:800 36px Bri;opacity:0">Niente sbalzi termici: requisiti igienico-sanitari</div>'
    body+=oimg('IMG_A2_mensa','position:absolute;right:60px;top:880px;width:220px;height:150px')
    js=f'''const M={json.dumps(m)};const V=[65,3,-18,80];const Y=v=>{Y(0) and 300}+(90-v)/110*480;
function tv(t){{ // livello del mercurio nel tempo
 let cur=-18+0,pts=[[0,65]];for(let i=0;i<4;i++)pts.push([M[1+i],V[i]]);pts=[[0,20]].concat(pts.slice(1));
 let v=20;for(let i=1;i<pts.length;i++){{const a=pts[i-1],b=pts[i];if(t>=b[0]){{v=b[1]}}else if(t>b[0]-.01){{v=b[1]}}else{{const p=ease((t-(b[0]-.8))/.8);if(p>0){{v=a[1]+(b[1]-a[1])*p}};break}}}}
 return v}}
function render(t){{const nb=document.getElementById('nb');nb.style.opacity=ease((t-M[0])/.5);
 for(let i=0;i<4;i++){{const a=M[1+i];const p=ease((t-a+.2)/.5);for(const k of ['l','d','t']){{const e=document.getElementById(k+i);e.style.opacity=p}};document.getElementById('l'+i).style.transform='translateX('+(40*(1-p))+'px)'}}
 const v=tv(t);const top=Y(v);const h=document.getElementById('hg');h.style.top=top+'px';h.style.height=(Y(-20)+60-top)+'px'}}'''
    js=js.replace('{Y(0) and 300}+(90-v)/110*480','280+(90-v)/110*480')
    return pack(wshell(body,js,dur),dur,[('voce',nm,LEAD)],None,'APPROF2')
def A3():
    nm='APPROF_3';I=info(nm);dur=LEAD+I['dur']+TAIL
    ph=['Primo la partita IVA','Secondo la SCIA','Terzo','Poi le autorizzazioni','Si aprono anche','la vendita di alcolici','Infine serve']
    m=[LEAD+x for x in marks(nm,ph)]
    it=[('Partita IVA','imposta sul valore aggiunto'),('SCIA','segnalazione certificata di inizio attività, al comune'),('Registro delle imprese','iscrizione'),('Autorizzazioni sanitarie ASL','azienda sanitaria locale'),('Posizioni INPS e INAIL','previdenza sociale · infortuni sul lavoro'),('Agenzia delle dogane','comunicazione della vendita di alcolici'),('Abilitazione SAB','somministrazione di alimenti e bevande o requisiti professionali')]
    rows=''.join(f'<div id="r{i}" style="position:absolute;left:60px;top:{232+i*112}px;width:1300px;height:96px;border-radius:18px;background:#F4F6FA;border:3px solid #CBD5E1;display:flex;align-items:center;padding:0 26px;opacity:0"><span id="c{i}" style="flex:none;width:56px;height:56px;border-radius:50%;border:4px solid #25A25A;margin-right:26px;display:flex;align-items:center;justify-content:center;font:800 40px FigB;color:#fff"></span><span><b style="font:800 38px FigB">{a}</b><br><span style="font:500 28px Fig;color:#334155">{b}</span></span></div>' for i,(a,b) in enumerate(it))
    body=head("Come si apre un'attività di banqueting",3)+rows+oimg('IMG_A3_planning','position:absolute;right:60px;top:240px;width:440px;height:400px')+f'<div id="nb" style="position:absolute;left:1400px;top:700px;width:460px;padding:22px 26px;border-radius:18px;background:#FFE600;font:800 38px/1.2 Bri;opacity:0">7 obblighi amministrativi</div>'
    js=f'''const M={json.dumps(m)};
function render(t){{for(let i=0;i<7;i++){{const p=ease((t-M[i]+.1)/.5);const r=document.getElementById('r'+i);r.style.opacity=p;r.style.transform='translateX('+(-40*(1-p))+'px)';
 const nx=i<6?M[i+1]:1e9;const on=t>=M[i]&&t<nx;r.style.background=on?'#FFF6B0':'#F4F6FA';r.style.borderColor=on?'#C9A400':'#CBD5E1';
 const c=document.getElementById('c'+i);const q=ease((t-M[i]-.5)/.4);c.style.background=q>.05?'#25A25A':'transparent';c.textContent=q>.5?'✓':''}}
 document.getElementById('nb').style.opacity=ease((t-M[6]-.6)/.6)}}'''
    return pack(wshell(body,js,dur),dur,[('voce',nm,LEAD)],None,'APPROF3')
def A4():
    nm='APPROF_4';I=info(nm);dur=LEAD+I['dur']+TAIL
    ph=['Il tavolo lineare','I lineari doppi','Il free flow','Nella disposizione a caffetteria','In ogni caso i tavoli']
    m=[LEAD+x for x in marks(nm,ph)]
    def panel(i,x,y,title,inner):
        return f'<div id="p{i}" style="position:absolute;left:{x}px;top:{y}px;width:860px;height:320px;border-radius:22px;background:#F4F6FA;border:3px solid #CBD5E1;opacity:0"><div style="position:absolute;left:26px;top:14px;font:800 36px Bri">{title}</div><div style="position:absolute;left:30px;top:70px;width:800px;height:230px;border-radius:14px;background:#fff;border:3px dashed #CBD5E1">{inner}</div></div>'
    tb=lambda x,y,w,h,t='':f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:10px;background:#FFE0B8;border:4px solid #E2733B;display:flex;align-items:center;justify-content:center;font:700 26px FigB">{t}</div>'
    P0=tb(150,100,500,60,'tavolo lungo')
    P1=tb(150,70,500,50)+tb(150,150,500,50)
    P2=tb(60,40,170,70,'antipasti')+tb(260,40,170,70,'primi')+tb(460,40,170,70,'secondi')+tb(640,40,140,70,'dolci')+tb(260,150,260,50,'bevande')
    P3=tb(250,95,300,70,'operatori')
    body=head("Come si dispongono i tavoli del buffet",4)+panel(0,60,250,'Lineare',P0)+panel(1,990,250,'Lineare doppio',P1)+panel(2,60,600,'Free flow, a isola',P2)+panel(3,990,600,'Caffetteria',P3)
    body+=f'<div id="nb" style="position:absolute;left:60px;top:945px;font:800 34px Bri;color:#0B1530;opacity:0">Tavoli non sovraccaricati: rimpiazzo facile delle vivande</div>'
    body+=oimg('IMG_A4_buffet','position:absolute;right:60px;top:20px;width:300px;height:200px')
    js=f'''const M={json.dumps(m)};
function render(t){{for(let i=0;i<4;i++){{const p=ease((t-M[i]+.1)/.6);const e=document.getElementById('p'+i);e.style.opacity=p;e.style.transform='scale('+(.92+.08*p)+')';
 const nx=i<3?M[i+1]:M[4];const on=t>=M[i]&&t<nx;e.style.borderColor=on?'#C9A400':'#CBD5E1';e.style.boxShadow=on?'0 0 0 6px #FFE600':'none'}}
 document.getElementById('nb').style.opacity=ease((t-M[4])/.5)}}'''
    return pack(wshell(body,js,dur),dur,[('voce',nm,LEAD)],None,'APPROF4')
APPROF={1:A1,2:A2,3:A3,4:A4}
