import json
from scenes import *
import maps
def card(i,x,y,w,h,inner,extra=''):
    return f'<div class="r" id="r{i}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:20px;background:rgba(255,255,255,.08);border:3px solid rgba(157,185,242,.35);padding:10px 30px;display:flex;flex-direction:column;justify-content:center;color:#fff;opacity:0;box-sizing:border-box;{extra}">{inner}</div>'
HL='''function hl(i,M,N,t,dx){const e=document.getElementById('r'+i);const p=ease((t-M[i]+.15)/.5);const nx=i<N-1?M[i+1]:M[i]+1e3;const on=t>=M[i]&&t<nx-.05;
 e.style.opacity=p;e.style.transform='translateX('+(dx*(1-p))+'px)';e.style.background=on?'#FFE600':'rgba(255,255,255,.08)';e.style.color=on?'#0B1530':'#fff';e.style.borderColor=on?'#FFE600':'rgba(157,185,242,.35)'}'''
GL=[('Ristorazione commerciale','clientela varia, che sceglie in autonomia'),('Ristorazione collettiva','pubblico selezionato, categorie definite'),('Committente','ente o istituzione che richiede il servizio'),('Fornitore','impresa che presta il servizio'),('Commissionari','gruppo di persone che usufruisce dei pasti'),('Cook & chill','legame fresco-refrigerato: abbattimento a +3 °C e rigenerazione'),('Catering','alimenti e bevande preparati in cucine centralizzate'),('Banqueting','pasti per cerimonie, con attrezzature, tavoli e personale di sala'),('Buffet','vivande calde e fredde: i clienti si servono da soli'),('Gender gap','disparità tra i generi')]
def glossario():
    nm='GLOSSARIO';I=info(nm);dur=LEAD+I['dur']+TAIL+.6
    m=[LEAD+x for x in marks(nm,['Ristorazione commerciale','Ristorazione collettiva','Committente','Fornitore','Commissionari','Cook and chill','Catering','Banqueting','Buffet','Gender gap'])]
    cs=''
    for i,(a,b) in enumerate(GL):
        cs+=card(i,60+(i%2)*930,250+(i//2)*152,900,136,f'<div style="font:800 40px/1.1 Bri">{esc(a)}</div><div style="font:600 30px/1.2 FigS;margin-top:6px">{esc(b)}</div>')
    body=f'<div class="kk" style="top:96px">GLOSSARIO</div><div class="big" style="top:136px;font-size:62px">Le parole della lezione</div>{cs}'
    js=f'const M={json.dumps(m)};{HL}\nfunction render(t){{bgmove(t);for(let i=0;i<10;i++)hl(i,M,10,t,-30)}}'
    return pack(shell(body,js,dur=dur),dur,[('suono','repaso.wav',0.0),('voce',nm,LEAD)],None,'GLOSSARIO')
RF=["La ristorazione è commerciale (clientela varia) o collettiva (pubblico selezionato). La legge 287/1991 classifica i pubblici esercizi in quattro categorie.","Collettiva: tre figure (committente, fornitore, commissionari) e vari sistemi di produzione, sempre nel rispetto della catena del caldo e del freddo.","Il catering somministra cibi e bevande, il banqueting aggiunge servizi accessori. Un evento si organizza in tre fasi.","Parità di genere, buffet, eventi e prime colazioni."]
def ripasso_finale():
    nm='RIPASSO_FINALE';I=info(nm);dur=LEAD+I['dur']+TAIL+.6
    m=[LEAD+x for x in marks(nm,['Primo argomento','Secondo argomento','Terzo argomento','Quarto argomento'])]
    cs=''.join(card(i,100,250+i*190,1720,170,f'<div style="font:800 34px Bri;color:inherit;opacity:.85">ARGOMENTO {i+1}</div><div style="font:600 36px/1.22 FigS">{esc(RF[i])}</div>') for i in range(4))
    body=f'<div class="kk" style="top:96px">RIPASSO FINALE</div><div class="big" style="top:136px;font-size:62px">Che cosa abbiamo imparato</div>{cs}'
    js=f'const M={json.dumps(m)};{HL}\nfunction render(t){{bgmove(t);for(let i=0;i<4;i++)hl(i,M,4,t,-30)}}'
    return pack(shell(body,js,dur=dur),dur,[('suono','repaso.wav',0.0),('voce',nm,LEAD)],None,'RIPASSO_FINALE')
def mapframes(ns,x,y,sc):
    s=''
    for i,n in enumerate(ns):
        h=maps.mapscene(n,static=True)['html'].replace('<span>Pagina 0</span>','').replace('"','&quot;')
        s+=f'<iframe id="f{i}" srcdoc="{h}" style="position:absolute;left:{x}px;top:{y}px;width:1920px;height:1080px;border:0;transform:scale({sc});transform-origin:0 0;opacity:0;background:#fff" onload="this.contentWindow.init&&this.contentWindow.init();this.contentWindow.render(99)"></iframe>'
    return s
def mappa_finale():
    nm='MAPPA_FINALE';I=info(nm);dur=LEAD+I['dur']+4.0
    m=[LEAD+x for x in marks(nm,['Classificazione e tipologie','Ristorazione collettiva e sistemi','Catering, banqueting ed eventi','Eventi, colazioni e nuove professioni'])]
    body=f'<div style="position:absolute;inset:0;background:#fff"></div>'+mapframes([1,2,3,4],0,0,1)
    js=f'''const M={json.dumps(m)};document.getElementById('bg').style.display='none';
function render(t){{for(let i=0;i<4;i++){{const f=document.getElementById('f'+i);const nx=i<3?M[i+1]:1e9;f.style.opacity=(t>=M[i]-.2&&t<nx-.2)?1:0;if(f.contentWindow&&f.contentWindow.render)f.contentWindow.render(99)}}}}'''
    return pack(shell(body,js,dur=dur),dur,[('voce',nm,LEAD),('suono','trans.wav',LEAD+I['dur']+1.7)],None,'MAPPA_FINALE')
SPA=[("Pubblico esercizio e legge 287/1991: quattro categorie","Il ristorante è un pubblico"),("Commerciale: clientela varia · collettiva: pubblico selezionato","La ristorazione commerciale ha"),("Trattorie, osterie, pizzerie, agriturismi, bistrot, neoristorazione","Abbiamo visto"),("Committente, fornitore, commissionari","Le figure principali"),("Sette sistemi di produzione","I sistemi sono"),("Catena del caldo e del freddo: +65 °C, +3 °C, −18 °C","In ogni fase"),("Ambiti: aziendale, socio-sanitario, scolastico, comunitario, viaggiante","Gli ambiti")]
def spiegone():
    nm='SPIEGONE';I=info(nm);dur=LEAD+I['dur']+TAIL
    m=[LEAD+x for x in marks(nm,['Primo argomento']+[p for _,p in SPA[:3]]+['Secondo argomento']+[p for _,p in SPA[3:]])]
    # m: [prim, a,b,c, sec, d,e,f,g]
    ix=[1,2,3,5,6,7,8]
    cs=''.join(card(i,60,300+i*105 if i<3 else 300+(i-3)*105 if False else 0,860,92,f'<div style="font:600 30px/1.15 FigS">{esc(t)}</div>') for i,(t,_) in enumerate(SPA))
    # posizione: primo argomento righe 0-2, secondo 3-6
    cs=''
    for i,(t,_) in enumerate(SPA):
        y=330+(i if i<3 else i-3)*128
        cs+=card(i,60,y,760,112,f'<div style="font:600 32px/1.15 FigS">{esc(t)}</div>')
    body=f'<div class="kk" style="top:60px;left:60px;right:auto;text-align:left">RIPASSO DELLA PARTE PRECEDENTE</div><div id="ta" class="big" style="top:130px;left:60px;right:auto;text-align:left;font-size:54px;width:900px">{esc(ARGT[0])}</div><div id="tb" class="big" style="top:130px;left:60px;right:auto;text-align:left;font-size:54px;width:900px;opacity:0">{esc(ARGT[1])}</div>{cs}'+mapframes([1,2],840,300,.56)
    body=body.replace('transform:scale(.56)','transform:scale(.56);box-shadow:0 10px 30px rgba(0,0,0,.4)').replace('width:1920px;height:1080px;border:0','width:1920px;height:1080px;border:0;border-radius:0')
    js=f'''const M={json.dumps(m)};const IX={json.dumps(ix)};{HL}
function render(t){{bgmove(t);const two=t>=M[4]-.1;
 document.getElementById('ta').style.opacity=two?0:1;document.getElementById('tb').style.opacity=two?1:0;
 for(let i=0;i<7;i++){{const e=document.getElementById('r'+i);const mk=M[IX[i]];const sec=i>=3;const on0=t>=mk-.15;
  const vis=sec?two:!two;const p=ease((t-mk+.15)/.5);const nx=i<6?M[IX[i+1]]:1e9;const on=t>=mk&&t<nx-.05;
  e.style.opacity=vis?p:0;e.style.transform='translateX('+(-30*(1-p))+'px)';e.style.background=on?'#FFE600':'rgba(255,255,255,.08)';e.style.color=on?'#0B1530':'#fff';e.style.borderColor=on?'#FFE600':'rgba(157,185,242,.35)'}}
 for(let k=0;k<2;k++){{const f=document.getElementById('f'+k);f.style.opacity=(k==0?!two:two)?1:0;if(f.contentWindow&&f.contentWindow.render)f.contentWindow.render(99)}}}}'''
    return pack(shell(body,js,dur=dur),dur,[('voce',nm,LEAD)],None,'SPIEGONE')
FIN={'GLOSSARIO':glossario,'RIPASSO_FINALE':ripasso_finale,'MAPPA_FINALE':mappa_finale,'SPIEGONE':spiegone}
