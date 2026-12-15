from scn import *
from PIL import ImageFont
FS=ImageFont.truetype('/root/.fonts/Figtree-SemiBold.ttf',34); FB=ImageFont.truetype('/root/.fonts/Figtree-Bold.ttf',36)
COL={'pesca':('#FFE0CC','#E8864A'),'celeste':('#D6ECFA','#3C9AD6'),'paglierino':('#FFF6C2','#D8B400'),'menta':('#D8F3E3','#2FA66A'),'lilla':('#E8DDF7','#8A5CD0')}
MAPS={
1:dict(wt=[1.5,1,1.05,1.45,1.2],q='Come viene a costituirsi il colore?',c='La luce e il colore',br=[
 ('Natura della luce','paglierino',['• Corpuscolare → fotoni','• Ondulatoria → onde elettromagnetiche']),
 ('Spettro visibile','celeste',['• Compreso tra 4000 Å e 7000 Å','• Corrisponde ai 7 colori dell’iride']),
 ('Grandezze fisiche','paglierino',['• Lunghezza d’onda','• Frequenza','• Ampiezza','• Numero d’onda']),
 ('Comportamento delle sostanze','menta',['• Bianco → nessun assorbimento','• Nero → assorbimento totale','• Colore → assorbimento selettivo e riflessione delle radiazioni residue']),
 ('Percezione umana','lilla',['• Coni → visione a colori','• Bastoncelli → visione acromatica','• Tricromia (Young) → rosso, giallo, blu-ciano'])]),
2:dict(q='Quali sono le sostanze coloranti e come sono fatti i coloranti?',c='Coloranti: struttura e classificazione',br=[
 ('Sostanze coloranti','paglierino',['Pigmenti','• Insolubili','• Usati in vernici e smalti','Coloranti','• Solubili','• Si fissano alle fibre']),
 ('Struttura chimica','menta',['Cromogeno','• Molecola che contiene gruppi cromofori','Gruppi cromofori','• Azo','• Nitro','• Carbonile','Gruppi auxocromi','• Amminici','• Solfonici','Funzione:','• Intensificano il colore','• Favoriscono il fissaggio'])]),
3:dict(q='Come si distinguono i coloranti a seconda della loro origine?',c='Coloranti naturali e sintetici',br=[
 ('Coloranti naturali','menta',['Origine animale','• Porpora','• Chermes','• Cocciniglia','Origine vegetale','• Alizarina','• Indaco naturale','• Henné','• Curcumina','• Clorofilla','• Carotenoidi']),
 ('Coloranti sintetici','paglierino',['• Basici (cationici)','• Acidi (anionici)','• Diretti','• A sviluppo','• A mordente','• Al tino','• Reattivi','• Dispersi']),
 ('Applicazioni','lilla',['• Lana','• Seta','• Cellulosa','• Fibre sintetiche'])]),
4:dict(q='Che cosa sono la tintura e la stampa tessile?',c='Tintura e stampa tessile',br=[
 ('Tintura','celeste',['Modalità','• Ad esaurimento','• Per foulardaggio','Fasi possibili','• In massa','• In fiocco','• In filo','• In pezza','• In capo','Parametro','• Rapporto di bagno']),
 ('Stampa','menta',['Tecniche','• Diretta','• A corrosione','• A riserva']),
 ('Effetti speciali','paglierino',['Floccaggio (effetto velluto)']),
 ('Tecnologie','lilla',['• Transfer','• Ink-jet','• Serigrafia','• Cilindri incisi'])]),
5:dict(q='Come viene condotta l’analisi qualitativa di un colorante?',c='Analisi dei coloranti',br=[
 ('Analisi qualitativa','paglierino',['Saggi di solubilità','• Classificazione in 7 gruppi','Ricerca gruppi funzionali','• Alcoli','• Fenoli','• Aldeidi','• Acidi carbossilici']),
 ('Valutazione della purezza','menta',['• Analisi microscopica','• Solubilizzazione su carta','• Cromatografia su striscia']),
 ('Analisi quantitativa','celeste',['Assoluta','• Tricloruro di titanio (TiCl<sub>3</sub>)','Relativa','• Metodi colorimetrici','• Metodi spettrofotometrici'])])}
def wrap_n(text,font,width):
    import re
    t=re.sub('<[^>]+>','',text); n=1;cur=0
    for w in t.split():
        ww=font.getlength(w+' ')
        if ww>width-12: n+=int(ww//(width-12)); cur=ww%(width-12); continue
        if cur+ww>width-12 and cur>0: n+=1;cur=ww
        else: cur+=ww
    return n
def layout(m):
    n=len(m['br']); gap=24; wt=m.get('wt',[1]*n); unit=(1800-(n-1)*gap)/sum(wt); xs=60
    nodes=[];edges=[]
    cw=min(1000,max(640,FB.getlength(m['c'])*1.5+60)); cx=(1920-cw)/2
    nodes.append(dict(id='C',x=cx,y=188,w=cw,h=104,col='pesca',html=m['c'],cls='ctr'))
    bus=292+44; hy=bus+40
    for i,(h,col,lines) in enumerate(m['br']):
        w=unit*wt[i]; x=xs; xs+=w+gap
        hl=wrap_n(h,FB,w-50); hh=hl*46+26
        nodes.append(dict(id=f'H{i}',x=x,y=hy,w=w,h=hh,col=col,html=h,cls='hd'))
        dy=hy+hh+44
        dl=sum(wrap_n(l.lstrip('• '),FS,w-50-(34 if l.startswith('•') else 0)) for l in lines); dh=dl*44+30
        two=(len(lines)>=10 and w>=800)
        if two: dh=((len(lines)+1)//2)*44+30
        nodes.append(dict(id=f'D{i}',x=x,y=dy,w=w,h=dh,col=col,html=''.join(('<div class="li">'+l[2:]+'</div>') if l.startswith('•') else '<div class="lb">'+l+'</div>' for l in lines),cls='dt'+(' two' if two else '')))
        edges.append(('C',f'H{i}',bus)); edges.append((f'H{i}',f'D{i}',None))
    return nodes,edges
def map_html(k,sents,tl,final_only=False,pageno=0):
    """tl: dict con tempi: 'ctr':t, 'br':[(t_header,t_detail,t_end)] ; ritorna html"""
    m=MAPS[k]; nodes,edges=layout(m)
    N={n['id']:n for n in nodes}
    box=''
    for n in nodes:
        f,b=COL[n['col']]
        box+=f'<div class="nd {n["cls"]}" id="n{n["id"]}" style="left:{n["x"]:.0f}px;top:{n["y"]}px;width:{n["w"]:.0f}px;height:{n["h"]}px;background:{f};border-color:{b}">{n["html"]}</div>'
    svg=''
    for i,(a,bn,bus) in enumerate(edges):
        A=N[a];B=N[bn]
        ax=A['x']+A['w']/2; ay=A['y']+A['h']
        bx=B['x']+B['w']/2; by=B['y']
        if a=='C': pth=f'M{ax:.0f},{ay} V{bus} H{bx:.0f} V{by-6}'
        else: pth=f'M{ax:.0f},{ay} V{by-6}'
        svg+=f'<path id="e{bn}" d="{pth}" fill="none" stroke="#0B1530" stroke-width="4" stroke-linejoin="round"/><path id="a{bn}" d="M{bx-11:.0f},{by-16} L{bx:.0f},{by-2} L{bx+11:.0f},{by-16} Z" fill="#0B1530"/>'
    leg=''.join(f'<span><i style="background:{COL[c][0]};border-color:{COL[c][1]}"></i>{t}</span>' for c,t in [('pesca','Concetto centrale'),('celeste','Date e sequenze'),('paglierino','Parole chiave'),('menta','Esempi e opere'),('lilla','Conseguenze')])
    return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file://{W}/b/base.css"><style>
.leg{{position:absolute;right:60px;top:26px;display:flex;gap:18px;font:600 18px FigS}}.leg span{{display:flex;align-items:center;gap:7px}}.leg i{{display:inline-block;width:24px;height:17px;border-radius:5px;border:3px solid}}
#q{{position:absolute;left:60px;top:92px;width:1800px;font:400 50px/60px Bri;color:#2060AF}}
.nd{{position:absolute;box-sizing:border-box;border:5px solid;border-radius:20px;padding:12px 18px;font:600 34px/44px FigS;color:#0B1530;opacity:0;overflow:hidden;overflow-wrap:anywhere}}
.nd.ctr{{font:400 50px/80px Bri;text-align:center;padding:10px}}.nd.hd{{font:700 36px/46px FigB}}
.nd.lit{{box-shadow:0 0 0 9px #FFE600;background:#FFF176!important}}
svg{{position:absolute;left:0;top:0}}.li{{padding-left:34px;text-indent:-34px}}.li::before{{content:'•';display:inline-block;width:34px;text-indent:0;text-align:left}}.lb{{font-weight:700;font-family:FigB;break-inside:avoid}}.nd.two{{column-count:2;column-gap:30px}}.li{{break-inside:avoid}}
</style></head><body><div class="k">MAPPA CONCETTUALE</div><div class="leg">{leg}</div><div class="rule"></div>
<div id="q">{H.escape(m['q'])}</div><svg width="1920" height="1080">{svg}</svg>{box}{FOOT(pageno)}
<script>{JS_EASE}const TL={json.dumps(tl)};const IDS={json.dumps([n['id'] for n in nodes])};const FIN={1 if final_only else 0};
function nodeT(id){{ if(id=='C') return TL.ctr; const i=parseInt(id.slice(1)); return id[0]=='H'?TL.br[i][0]:TL.br[i][1]; }}
function nodeE(id){{ if(id=='C') return TL.ctrEnd; const i=parseInt(id.slice(1)); return id[0]=='H'?TL.br[i][1]:TL.br[i][2]; }}
function render(t){{ if(FIN) t=1e6;
 IDS.forEach(id=>{{const e=document.getElementById('n'+id);const t0=nodeT(id);const p=ease((t-t0)/0.5);e.style.opacity=p;e.style.transform=`translateY(${{14*(1-p)}}px)`;
   e.classList.toggle('lit',!FIN&&t>=t0&&t<nodeE(id));
   if(id!='C'){{const pe=document.getElementById('e'+id),pa=document.getElementById('a'+id);const L=pe.getTotalLength();const q=ease((t-t0+0.45)/0.5);pe.style.strokeDasharray=L;pe.style.strokeDashoffset=L*(1-q);pa.style.opacity=q>0.97?1:0}}
 }})}}
</script></body></html>'''
def map_timeline(k,name):
    """tempi del clip (lead 1.6): da voce N<k>"""
    v=vox.get(name); S=TEXTS[name]; lead=1.6
    m=MAPS[k]; br=[]
    for i,(h,col,lines) in enumerate(m['br']):
        si=i+1; t0,t1=v['sents'][si]; s=S[si]
        import re
        hdr=re.split(r'[:.]',s,1)[0]; nw=len(hdr.split())
        th=vox.wordsplit(name,si,nw)
        br.append([lead+t0-0.25, lead+th+0.2, lead+t1+0.1])
    c0,c1=v['sents'][0]
    return dict(ctr=lead+c0-0.1,ctrEnd=lead+c1+0.1,br=br),lead,lead+v['dur']
