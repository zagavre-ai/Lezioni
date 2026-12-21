import sys,json,base64
sys.path.insert(0,'.')
from anim import *
from vt import sentences
LEAD=1.5;TAIL=2.5
def tm(S,i,lead=LEAD): return S[i][1]+lead
def te(S,i,lead=LEAD): return S[i][2]+lead
def approf(n):
    S,D=sentences(f'A{n}_APPROF');dur=LEAD+D+TAIL;h=''
    if n==1:
        h=head('Approfondimento','Un fenomeno universale, quattro tipologie')
        h+=f'<div class="abs" data-in={tm(S,0):.2f} data-a={tm(S,0):.2f} data-b={te(S,2):.2f} style="left:96px;top:215px;width:1728px;font-weight:700;font-size:40px">Nessuna società umana senza una forma di religione</div>'
        T=[('Monoteistiche','Si crede in un solo dio',3),('Politeistiche','Si riconoscono più dei',4),('Animistiche','Ogni cosa è animata',5),('Panteistiche','La divinità si identifica con la natura',6)]
        pos=[(96,300),(1010,300),(96,650),(1010,650)]
        for (a,b,i),(x,y) in zip(T,pos): h+=tile(x,y,814,310,a,b,tm(S,i),tm(S,i),te(S,i))
    if n==2:
        h=head('Approfondimento','Weber: dalla predestinazione al capitalismo')
        st=[('Calvinismo',0,tm(S,0),te(S,0)),('Doppia predestinazione',1,tm(S,1),te(S,1)),('Segno del favore divino',2,tm(S,2),(tm(S,2)+te(S,2))/2),('Successo nel lavoro',2,(tm(S,2)+te(S,2))/2,te(S,2)),('Rinuncia e risparmio',3,tm(S,3),te(S,3)),('Capitale investito',4,tm(S,4),te(S,4)),('Capitalismo moderno',5,tm(S,5),te(S,5))]
        xs=[96,556,1016,1476,1476,1016,556];ys=[300,300,300,300,650,650,650]
        for k,((hd,i,a,b),x,y) in enumerate(zip(st,xs,ys)):
            h+=tile(x,y,400,230,hd,'',a,a,b,num=k+1)
        for k in range(6):
            x1,y1=xs[k],ys[k];x2,y2=xs[k+1],ys[k+1]
            if ys[k]==ys[k+1]:
                d=1 if x2>x1 else -1
                h+=arrow(x1+(405 if d>0 else -5),y1+115,x2+(-5 if d>0 else 405),y2+115,st[k+1][2])
            else: h+=arrow(x1+200,y1+232,x2+200,y2-4,st[k+1][2])
    if n==3:
        h=head('Approfondimento','Tre parole che non vanno confuse')
        T=[('Laicizzazione','Politica e scienza autonome da ogni credo religioso; tutte le religioni uguali davanti alla legge',1),('Globalizzazione','Accorcia le distanze culturali, offre nuovi canali ai messaggi religiosi, favorisce l\'incontro tra fedi',2),('Secolarizzazione','Cultura, valori e comportamenti si emancipano dal controllo delle istituzioni ecclesiastiche',3)]
        for k,(a,b,i) in enumerate(T): h+=tile(96+k*584,300,560,560,a,b,tm(S,i),tm(S,i),te(S,i))
    if n==4:
        h=head('Approfondimento','Internet e l\'esperienza religiosa')
        T=[('Religion online','Le religioni tradizionali usano la Rete: messaggi, documenti, oggetti sacri, celebrazioni in streaming',1),('Online religion','Una religiosità vissuta interamente nello spazio virtuale, che modifica il significato dell\'esperienza religiosa',2),('Spiritualità del cyberspazio','La Rete come luogo immateriale carico di significati spirituali, dove l\'immensità dei dati evoca l\'onniscienza',3)]
        for k,(a,b,i) in enumerate(T): h+=tile(96+k*584,300,560,600,a,b,tm(S,i),tm(S,i),te(S,i))
    return h,dur
def glossario():
    S,D=sentences('GLOSSARIO');dur=LEAD+D+TAIL
    h=head('Glossario','Le parole della lezione')
    for k,(s,a,b) in enumerate(S[1:]):
        term,df=s.split(': ',1)
        x=96 if k<5 else 1000;y=225+(k%5)*158
        h+=f'<div class=tile data-in={a+LEAD:.2f} data-a={a+LEAD:.2f} data-b={b+LEAD:.2f} style="left:{x}px;top:{y}px;width:824px;height:146px;padding:14px 26px"><p style="font-size:30px;line-height:1.22"><b style="color:#2060AF;font-size:34px">{term}</b>: {df}</p></div>'
    return h,dur
LOGO=base64.b64encode(open('/home/user/w/kit/kit/docenti/Telesio_logo_blu.svg','rb').read()).decode()
def cover(anim=True):
    S,D=sentences('BENV');dur=LEAD-0.5+D+1.0
    h=f'<img class=abs src="data:image/svg+xml;base64,{LOGO}" style="left:96px;top:40px;height:60px"><div class="abs k" style="left:96px;top:150px">Scienze umane · Videolezione</div>'
    h+='<div class="abs t" style="left:96px;top:205px;width:1260px;font-size:104px;color:#0B1530">LA RELIGIONE NELLA SOCIETÀ CONTEMPORANEA</div><div class=abs style="left:96px;top:520px;width:200px;height:8px;background:#0B1530;border-radius:6px"></div>'
    items=['La religione come fenomeno universale','La religione per i sociologi classici','La religione nella società di oggi','Il fondamentalismo e la religione nell\'epoca di Internet']
    h+='<div class=abs style="left:96px;top:580px;width:1260px;height:420px;border-radius:26px;background:#F3F6FB;box-shadow:0 10px 26px rgba(40,55,90,.12);padding:24px 36px"><div class=k style="font-size:24px;margin-bottom:14px">Argomenti</div>'
    for i,t in enumerate(items):
        a=0 if not anim else S[i+1][1]+1.0
        h+=f'<div data-in={a:.2f} style="font-weight:700;font-size:38px;line-height:1.2;margin-bottom:12px;position:relative;padding-left:44px"><span style="position:absolute;left:0;top:0;color:#FFB800">●</span>{t}</div>'
    return h+'</div>',dur
if __name__=='__main__':
    which=[w for w in sys.argv[1:] if w in ('A1','A2','A3','A4','GL','CV')]
    for w in which:
        if w[0]=='A': h,d=approf(int(w[1]));render(h,d,f'anim_{w}.mp4')
        elif w=='GL': h,d=glossario();render(h,d,'anim_GL.mp4')
        elif w=='CV': h,d=cover();render(h,d,'anim_CV.mp4')
        print(w,d,flush=True)

NODES=[ # id, testo, x,y,w, colore, genitore, frase
 ('C',"Cos'è la religione",30,520,340,'c',None,0),
 ('R0',"Tentativo più ambizioso di mettere ordine alla società, dal momento che pretende di definire tutte le piegature dell'esistenza umana e i legami sociali a partire da un principio unitario sovraordinato",410,107,620,'p','C',1),
 ('R1',"L'ordine per la religione si fonda su che è postulato al di sopra e al di fuori dell'ordine sociale",1070,70,810,'p','R0',2),
 ('R2',"Le religioni hanno fondato la loro forza morale e sociale sulla credenza dell'esistenza di un ordine, che rispecchia una volontà sovrumana, sovraordinate alle singole volontà umane",1070,227,810,'p','R0',3),
 ('S0',"Definizione sostantiva",410,520,360,'p','C',4),
 ('S1',"Che cos'è una religione",810,441,1070,'p','S0',5),
 ('S2',"Cerca di individuare i tratti dominanti che ne colgono l'essenza o la sostanza, pretende di cogliere gli aspetti specifici che distinguono la religione da altre forme di credenze umane",810,516,1070,'p','S0',6),
 ('F0',"Definizione funzionalista",410,829,360,'p','C',7),
 ('F1',"Descrivono le funzioni sociali che la religione svolge e le dimensioni che può assumere nella società",810,730,1070,'p','F0',8),
 ('F2',"Rischio = ridurre la religione a qualcos'altro e allargare il campo semantico al punto da non poter più distinguere in che cosa si differenzia un rituale non religioso da uno definito invece come tale",810,846,1070,'p','F0',9)]
MCSS="""<style>.node{position:absolute;border:5px solid;border-radius:22px;padding:10px 18px;font-weight:700;font-size:34px;line-height:1.2;text-align:center;opacity:0;display:flex;align-items:center;justify-content:center}
.node.c{background:#FFD6BF;border-color:#F2995C;font-size:42px}.node.p{background:#FFF3B0;border-color:#E3B800}
.node.on{background:#FFE600!important;border-color:#0B1530!important;box-shadow:0 0 0 6px rgba(255,230,0,.5)}
.chip{position:absolute;top:16px;height:40px;border-radius:20px;border:3px solid;font-weight:700;font-size:22px;display:flex;align-items:center;padding:0 16px}</style>"""
def mappa(S=None,D=None):
    if S is None: S,D=sentences('MAPPA')
    lead=1.0;dur=lead+D+4.0+0.3
    h=MCSS+'<div class="abs k" style="left:30px;top:20px;font-size:22px">Mappa · Cos\'è la religione?</div>'
    for x,t,c,b in [(760,"Concetto centrale",'#FFD6BF','#F2995C'),(1010,"Date e sequenze",'#CFE8FA','#6FA8D8'),(1230,"Parole chiave",'#FFF3B0','#E3B800'),(1420,"Esempi e opere",'#CDEFD9','#5DBB87'),(1620,"Conseguenze",'#E3D7F5','#9A7BCB')]:
        h+=f'<div class=chip style="left:{x}px;background:{c};border-color:{b}">{t}</div>'
    pos={n[0]:n for n in NODES}
    # arrows: dal genitore al figlio (centro-bordo)
    ids={n[0]:n for n in NODES}
    for (i,t,x,y,w,c,par,fr) in NODES:
        a=S[fr][1]+lead
        b=S[fr][2]+lead
        h+=f'<div class="node {c}" data-in={a:.2f} data-a={a:.2f} data-b={b:.2f} id={i} style="left:{x}px;top:{y}px;width:{w}px">{t}</div>'
    h+='<svg class=abs style="left:0;top:0" width=1920 height=1080 id=arr><defs><marker id=m viewBox="0 0 10 10" refX=8 refY=5 markerWidth=6 markerHeight=6 orient=auto><path d="M0 0L10 5L0 10z" fill="#0B1530"/></marker></defs></svg>'
    return h,dur,S,lead

POST="""(()=>{const P=%s;const svg=document.getElementById('arr');let bad=[];const R={};
for(const id in P){R[id]=document.getElementById(id).getBoundingClientRect()}
const ids=Object.keys(R);for(let i=0;i<ids.length;i++)for(let j=i+1;j<ids.length;j++){const a=R[ids[i]],b=R[ids[j]];if(a.left<b.right&&b.left<a.right&&a.top<b.bottom&&b.top<a.bottom)bad.push(ids[i]+'x'+ids[j])}
for(const id in P){const par=P[id][0];if(!par)continue;const a=R[par],b=R[id];const x1=a.right,y1=(a.top+a.bottom)/2,x2=b.left-4,y2=(b.top+b.bottom)/2;
 const L=Math.hypot(x2-x1,y2-y1)+20;const l=document.createElementNS('http://www.w3.org/2000/svg','path');
 const mx=(x1+x2)/2;l.setAttribute('d',`M${x1},${y1} C${mx},${y1} ${mx},${y2} ${x2},${y2}`);l.setAttribute('fill','none');l.setAttribute('stroke','#0B1530');l.setAttribute('stroke-width','4');l.setAttribute('marker-end','url(#m)');
 l.setAttribute('stroke-dasharray',L*1.3);l.setAttribute('stroke-dashoffset',L*1.3);l.dataset.line=P[id][1];l.dataset.len=L*1.3;svg.appendChild(l)}
let ob=[];for(const id in R){if(R[id].bottom>1070||R[id].right>1915)ob.push(id)}
return JSON.stringify({overlap:bad,fuori:ob,bottoms:Object.fromEntries(ids.map(i=>[i,Math.round(R[i].bottom)]))})})()"""
if __name__=='__main__' and 'MAP' in sys.argv[1:]:
    h,d,S,lead=mappa()
    par={n[0]:[n[6],S[n[7]][1]+lead-0.3] for n in NODES}
    render(h,d,'anim_MAP.mp4',post=POST%json.dumps(par));print('MAP',d)

def compiti():
    S,D=sentences('COMPITI');dur=1.0+D+2.5
    grp=[];cur=None
    for s,a,b in S:
        if s.startswith('Compito '): cur=[s,a,b];grp.append(cur)
        elif s.startswith('Svolgi'): grp.append(['@'+s,a,b]);cur=None
        else: cur[0]+=' '+s;cur[2]=b
    h=head('Compiti','I compiti del docente')
    for k,(t,a,b) in enumerate(grp):
        a+=1.0;b+=1.0
        if t.startswith('@'): hd,tx='Consegna',t[1:]
        else:
            hd,tx=t.split('. ',1)[0],t.split('. ',1)[1]
        nxt=grp[k+1][1]+1.0 if k+1<len(grp) else dur
        h+=f'<div class=tile data-in={a-0.1:.2f} data-a={a:.2f} data-b={b+0.3:.2f} data-out={nxt-0.1:.2f} style="left:96px;top:260px;width:1728px;padding:30px 44px"><h3 style="font-size:52px">{hd}</h3><p style="font-size:38px;line-height:1.3">{tx}</p></div>'
    return h,dur
if __name__=='__main__' and 'CP' in sys.argv[1:]:
    h,d=compiti();render(h,d,'anim_CP.mp4');print('CP',d)
