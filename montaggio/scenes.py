import json,os
from lib import *
from scena2 import *
from vt import *
IMGD=W+'/img'
def img(n):
    f=f'{IMGD}/{n}.png'
    return 'file://'+f if os.path.exists(f) else None
def imgtag(n,style):
    u=img(n)
    if u: return f'<img src="{u}" style="{style};object-fit:contain">'
    return f'<div style="{style};background:#E8EEF9;border:3px dashed #9DB9F2;border-radius:24px;display:flex;align-items:center;justify-content:center;font:700 30px FigB;color:#2060AF">illustrazione {n}</div>'
LEAD=0.7;TAIL=1.0
def pack(html,dur,audio,anim=None,name=''):
    return {'html':html,'dur':dur,'audio':audio,'anim':anim,'name':name}
def shell(body,js,css='',dur=10):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{BLUE}{css}</style></head><body><div id="bg"></div>{body}<script>{BLUEJS}const DUR={dur};{js}</script></body></html>'
def fade(expr_a,expr_b=''):
    return expr_a
# ---------- cover
def cover():
    I=info('BENVENUTO');dur=LEAD+I['dur']+TAIL+0.5
    body=f'''<div class="kk" style="top:96px;left:90px;right:auto;text-align:left;font-size:26px" id="m">{esc(MATERIA.upper())}</div>
<div id="t" class="t" style="position:absolute;left:90px;top:260px;width:900px;font:800 130px/1.02 Bri;color:#fff">La ristorazione</div>
<div id="s" style="position:absolute;left:94px;top:660px;width:860px;font:600 40px/1.4 FigS;color:#cfe0ff">Classificazione e tipologie · ristorazione collettiva · catering, banqueting e buffet</div>
<div id="bar" style="position:absolute;left:94px;top:620px;height:8px;width:0;background:#FFE600;border-radius:4px"></div>
<div id="im" style="position:absolute;left:1010px;top:150px;width:820px;height:780px;background:#fff;border-radius:28px;box-shadow:0 14px 40px rgba(0,0,0,.35);overflow:hidden;display:flex;align-items:center;justify-content:center;opacity:0">{imgtag('IMG_COPERTINA','width:100%;height:100%')}</div>'''
    js='''function render(t){bgmove(t);const e=x=>ease(x);
 document.getElementById('m').style.opacity=e((t-.1)/.6);
 const T=document.getElementById('t');T.style.opacity=e((t-.2)/.7);T.style.transform='translateY('+(30*(1-e((t-.2)/.7)))+'px)';
 document.getElementById('bar').style.width=(520*e((t-.7)/.8))+'px';
 const s=document.getElementById('s');s.style.opacity=e((t-1.0)/.7);
 const im=document.getElementById('im');im.style.opacity=e((t-.5)/.9);im.style.transform='scale('+(.96+.04*e((t-.5)/.9))+')'}'''
    return pack(shell(body,js,dur=dur),dur,[('voce','BENVENUTO',LEAD)],None,'COVER')
# ---------- argomenti
ARGT=["Classificazione e tipologie della ristorazione","La ristorazione collettiva e i sistemi di produzione","Catering, banqueting e organizzazione degli eventi","Donne in cucina, buffet, eventi e colazioni"]
def argomenti():
    I=info('ARGOMENTI');dur=LEAD+I['dur']+TAIL
    m=[LEAD+x for x in marks('ARGOMENTI',['Primo','Secondo','Terzo','Quarto'])]
    rows=''.join(f'<div class="r" id="r{i}" style="position:absolute;left:150px;right:150px;top:{330+i*150}px;height:116px;border-radius:20px;background:rgba(255,255,255,.08);border:3px solid rgba(157,185,242,.35);display:flex;align-items:center;font:700 46px FigB;color:#fff;opacity:0"><span style="width:96px;text-align:center;font:800 64px Bri;color:#FFE600">{i+1}</span><span>{esc(ARGT[i])}</span></div>' for i in range(4))
    body=f'<div class="kk" style="top:110px">GLI ARGOMENTI DELLA LEZIONE</div><div class="big" style="top:160px;font-size:80px">Che cosa vedremo</div>{rows}'
    js=f'''const M={json.dumps(m)};const END=M[M.length-1]+99;
function render(t){{bgmove(t);for(let i=0;i<4;i++){{const e=document.getElementById('r'+i);const a=M[i]-0.1;const p=ease((t-a)/.5);
 const nx=i<3?M[i+1]:1e9;const on=t>=M[i]&&t<nx-0.05;
 e.style.opacity=p;e.style.transform='translateX('+(-40*(1-p))+'px)';e.style.background=on?'#FFE600':'rgba(255,255,255,.08)';e.style.color=on?'#0B1530':'#fff';e.style.borderColor=on?'#FFE600':'rgba(157,185,242,.35)'}}}}'''
    js=js.replace("e.style.color=on?'#0B1530':'#fff'","e.style.color=on?'#0B1530':'#fff';e.firstChild.style.color=on?'#0B1530':'#FFE600'")
    return pack(shell(body,js,dur=dur),dur,[('voce','ARGOMENTI',LEAD)],None,'ARGOMENTI')
# ---------- titolo argomento
def titolo(n):
    dur=3.6
    body=f'<div class="kk" style="top:330px">ARGOMENTO {n}</div><div class="big" style="top:400px;font-size:86px" id="b">{esc(ARGT[n-1])}</div><div id="bar" style="position:absolute;left:660px;top:380px;height:8px;width:0;background:#FFE600;border-radius:4px"></div>'
    js='''function render(t){bgmove(t);const b=document.getElementById('b');const p=ease((t-.25)/.7);b.style.opacity=p;b.style.transform='translateY('+(30*(1-p))+'px)';
 document.getElementById('bar').style.width=(600*ease((t-.15)/.7))+'px';document.getElementById('bar').style.left=(960-300*ease((t-.15)/.7))+'px'}'''
    return pack(shell(body,js,dur=dur),dur,[('suono','titolo.wav',0.3)],None,f'TITOLO{n}')
# ---------- ritorno
def ritorno():
    I=info('RITORNO');dur=LEAD+I['dur']+0.8
    body='<div class="big" style="top:420px;font-size:80px" id="b">Ora torniamo<br>dalla <span class="yel">professoressa</span></div>'
    js='''function render(t){bgmove(t);const b=document.getElementById('b');const p=ease((t-.2)/.6);b.style.opacity=p;b.style.transform='scale('+(.95+.05*p)+')'}'''
    return pack(shell(body,js,dur=dur),dur,[('voce','RITORNO',LEAD)],None,'RITORNO')
# ---------- quiz
def quiz(n):
    I=info('QUIZ');dur=0.5+I['dur']+1.2
    body=f'<div class="kk" style="top:300px">ARGOMENTO {n}</div><div class="big" style="top:350px;font-size:150px" id="b">Quiz</div><div id="s" style="position:absolute;left:200px;right:200px;top:560px;text-align:center;font:600 44px/1.4 FigS;color:#cfe0ff">{esc(ARGT[n-1])}</div><div id="r" style="position:absolute;left:0;right:0;top:720px;text-align:center;font:700 40px FigB;color:#FFE600">5 domande · per continuare serve almeno l’80%</div>'
    js='''function render(t){bgmove(t);const b=document.getElementById('b');const p=ease((t-.45)/.5);b.style.opacity=p;b.style.transform='scale('+(.8+.2*p)+')';
 document.getElementById('s').style.opacity=ease((t-.9)/.6);document.getElementById('r').style.opacity=ease((t-1.3)/.6)}'''
    return pack(shell(body,js,dur=dur),dur,[('suono','quiz.wav',0.5),('voce','QUIZ',0.5)],None,f'QUIZ{n}')
def verifica():
    I=info('VERIFICA');dur=0.5+I['dur']+1.2
    body='<div class="kk" style="top:300px">VERIFICA DI SBARRAMENTO</div><div class="big" style="top:350px;font-size:130px" id="b">Verifica finale</div><div id="r" style="position:absolute;left:0;right:0;top:640px;text-align:center;font:700 44px FigB;color:#FFE600">10 domande · per superarla serve almeno l’80%</div>'
    js='''function render(t){bgmove(t);const b=document.getElementById('b');const p=ease((t-.45)/.5);b.style.opacity=p;b.style.transform='scale('+(.8+.2*p)+')';document.getElementById('r').style.opacity=ease((t-1.1)/.6)}'''
    return pack(shell(body,js,dur=dur),dur,[('suono','quiz.wav',0.5),('voce','VERIFICA',0.5)],None,'VERIFICA')
# ---------- pillola di ripasso
PIL={1:["Il ristorante è un pubblico esercizio: pasti completi dietro pagamento","La legge 287/1991 classifica i pubblici esercizi in quattro categorie","Ristorazione commerciale: clientela varia, pasto consumato dove è prodotto","Ristorazione collettiva: pubblico selezionato, categorie definite","Il cuoco è versatile e sceglie l’ambiente in base alle proprie abilità"],
2:["Gruppi omogenei: servono continuità e sistematicità","Tre figure: committente, fornitore, commissionari","Sistemi: cook & serve, just in time, differito e veicolato, cook & hold, cook & chill, cook & freeze, buoni pasto","La catena del caldo e del freddo non va mai interrotta","Ambiti: aziendale, socio-sanitaria, scolastica, comunitaria, viaggiante, catering"],
3:["Catering: solo somministrazione di cibi e bevande","Banqueting: anche attrezzature, tavoli e personale di sala","Inside banqueting in hotel e ristoranti, outside in luoghi non nati per la ristorazione","Un evento ha tre fasi: tecnica, operativa, amministrativa e commerciale","Nuove figure: banqueting manager, event planner, home chef"],
4:["Gender gap: disparità tra i generi; la certificazione UNI/PdR 125:2022 aiuta a ridurla","Buffet: i clienti si servono da soli, con dinamicità e velocità","Buffet freddi, caldi, misti; allestimento fisso o mobile","Eventi: coffee break, brunch, cocktail party, lunch e dinner","Prima colazione: continentale o anglosassone"]}
PILK={1:["Il ristorante è un pubblico esercizio","La legge duecentottantasette","La ristorazione commerciale ha","La ristorazione collettiva si rivolge","Il cuoco deve"],
2:["La ristorazione collettiva si rivolge a gruppi","Le figure principali","I sistemi di produzione","La catena del caldo","Gli ambiti sono"],
3:["Il catering prevede","Il banqueting aggiunge","L'inside banqueting","Un evento ha","Tra le nuove figure"],
4:["Il gender gap","Il buffet permette","I buffet sono","Tra gli eventi","La prima colazione"]}
def pillola(n):
    name=f'RIPASSO_{n}';I=info(name);dur=LEAD+I['dur']+TAIL+0.6
    m=[LEAD+x for x in marks(name,PILK[n])]
    L=PIL[n]
    rows=''.join(f'<div class="r" id="r{i}" style="position:absolute;left:150px;right:150px;top:{250+i*140}px;min-height:108px;border-radius:20px;background:rgba(255,255,255,.08);border:3px solid rgba(157,185,242,.35);display:flex;align-items:center;padding:12px 40px 12px 36px;font:600 38px/1.25 FigS;color:#fff;opacity:0"><i style="flex:none;width:22px;height:22px;border-radius:50%;background:#9DB9F2;margin-right:28px"></i><span>{esc(x)}</span></div>' for i,x in enumerate(L))
    body=f'<div class="kk" style="top:96px">RIPASSO · ARGOMENTO {n}</div><div class="big" style="top:136px;font-size:62px">{esc(ARGT[n-1])}</div>{rows}'
    js=f'''const M={json.dumps(m)};
function render(t){{bgmove(t);for(let i=0;i<5;i++){{const e=document.getElementById('r'+i);const p=ease((t-M[i]+.15)/.5);const nx=i<4?M[i+1]:M[4]+1e3;const on=t>=M[i]&&t<nx-.05;
 e.style.opacity=p;e.style.transform='translateX('+(-40*(1-p))+'px)';e.style.background=on?'#FFE600':'rgba(255,255,255,.08)';e.style.color=on?'#0B1530':'#fff';e.style.borderColor=on?'#FFE600':'rgba(157,185,242,.35)';e.firstChild.style.background=on?'#0B1530':'#9DB9F2'}}}}'''
    return pack(shell(body,js,dur=dur),dur,[('suono','repaso.wav',0.0),('voce',name,LEAD)],None,f'RIPASSO{n}')
