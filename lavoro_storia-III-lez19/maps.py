import sys,os,json,html
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from slides import *
COL={'pesca':('#FFD9C7','#E8683C'),'celeste':('#D3E9FB','#2D8AD6'),'pagl':('#FFF3BF','#C9A400'),'menta':('#D5F2E3','#2DAA6E'),'lilla':('#E6DDF8','#7C5CC4')}
LEG=[('pesca','concetto centrale'),('celeste','date e sequenze'),('pagl','parole chiave'),('menta','esempi e opere'),('lilla','conseguenze')]
def N(i,x,y,w,h,t,c,b=False,fs=38): return dict(id=i,x=x,y=y,w=w,h=h,t=t,c=c,b=b,fs=fs)
MAPS={
'M1':dict(pag=PAG['M1'],title="Quali fasi segnano il potenziamento del Regno di Francia nel Seicento?",
 nodes=[N('C',960,380,760,96,"LA FRANCIA NEL XVII SECOLO",'pesca',True),
  N('R',560,570,320,84,"Richelieu",'pagl',True),N('Z',1500,570,340,84,"Mazzarino",'pagl',True),
  N('R1',330,770,500,128,"promuove l'economia del paese",'menta'),N('R2',860,770,500,128,"consolida i poteri dello Stato",'menta'),
  N('R1a',330,930,500,84,"i commerci internazionali",'menta'),N('R2a',860,930,500,84,"intendenti",'menta'),
  N('Z1',1500,770,500,128,"reprime le Fronde (1648-1653)",'celeste')],
 edges=[('C','R',"è governata da"),('C','Z',""),('R','R1',"che"),('R','R2',""),('R1','R1a',"e in particolare"),('R2','R2a',"con la creazione degli"),('Z','Z1',"che")],
 chunks=[("Quali fasi segnano il potenziamento del Regno di Francia nel Seicento?",[]),("La Francia nel diciassettesimo secolo",['C']),("è governata da Richelieu,",['R']),("che promuove l'economia del paese,",['R1']),("e in particolare i commerci internazionali,",['R1a']),("e che consolida i poteri dello Stato,",['R2']),("con la creazione degli intendenti.",['R2a']),("È governata anche da Mazzarino,",['Z']),("che reprime le Fronde, dal milleseicentoquarantotto al milleseicentocinquantatré.",['Z1'])]),
'M2':dict(pag=PAG['M2'],title="Quali ragioni portano al declino di Spagna e Italia?",
 nodes=[N('C',960,380,760,96,"LA SPAGNA NEL XVII SECOLO",'pesca',True),
  N('B1',360,600,540,150,"le ricchezze provenienti dalle Americhe",'menta'),N('B2',960,600,540,150,"il tentativo di riforma di Olivares",'pagl',True),N('B3',1560,600,360,96,"l'Italia",'pagl',True),
  N('B1a',360,850,540,130,"non avvia una crescita economica",'lilla'),N('B2a',960,850,540,170,"viene deposto dopo l'insurrezione di Catalogna e Portogallo",'lilla'),N('B3a',1560,850,500,170,"è danneggiata dalle tasse spagnole",'lilla')],
 edges=[('C','B1',"spreca"),('C','B2',"vede"),('C','B3',"domina su"),('B1','B1a',"e"),('B2','B2a',"che"),('B3','B3a',"che")],
 chunks=[("Quali ragioni portano al declino di Spagna e Italia?",[]),("La Spagna nel diciassettesimo secolo",['C']),("spreca le ricchezze provenienti dalle Americhe,",['B1']),("e non avvia una crescita economica.",['B1a']),("Vede il tentativo di riforma di Olivares,",['B2']),("che viene deposto dopo l'insurrezione di Catalogna e Portogallo.",['B2a']),("Domina sull'Italia,",['B3']),("che è danneggiata dalle tasse spagnole.",['B3a'])]),
'M3':dict(pag=PAG['M3'],title="Come nasce e come si conclude la guerra dei trent'anni?",
 nodes=[N('C',960,380,760,96,"LA GUERRA DEI TRENT'ANNI",'pesca',True),
  N('L1',340,610,560,190,"il tentativo dell'imperatore di imporre il cattolicesimo",'pagl',True),N('L2',340,880,520,130,"l'insurrezione della Boemia",'lilla'),
  N('F1',1060,570,480,92,"la Boemia (1618-1620)",'celeste'),N('F2',1060,690,480,92,"la Danimarca (dal 1625)",'celeste'),N('F3',1060,810,480,92,"la Svezia (dal 1630)",'celeste'),N('F4',1060,930,480,92,"la Francia (dal 1635)",'celeste'),
  N('P1',1620,610,500,150,"le paci di Vestfalia (1648)",'pagl',True),N('P2',1620,880,500,190,"l'inizio di una situazione di equilibrio europeo",'lilla',True)],
 edges=[('C','L1',"nasce da"),('L1','L2',"che provoca"),('C','F*',"vede intervenire"),('C','P1',"si conclude con"),('P1','P2',"che segnano")],
 chunks=[("Come nasce e come si conclude la guerra dei trent'anni?",[]),("La guerra dei trent'anni",['C']),("nasce dal tentativo dell'imperatore di imporre il cattolicesimo,",['L1']),("che provoca l'insurrezione della Boemia.",['L2']),("Vede intervenire la Boemia, dal milleseicentodiciotto al milleseicentoventi,",['F*','F1']),("la Danimarca, dal milleseicentoventicinque,",['F2']),("la Svezia, dal milleseicentotrenta,",['F3']),("e la Francia, dal milleseicentotrentacinque.",['F4']),("Si conclude con le paci di Vestfalia, del milleseicentoquarantotto,",['P1']),("che segnano l'inizio di una situazione di equilibrio europeo.",['P2'])]),
}
def svg_and_boxes(M,shown,active):
    nd={n['id']:n for n in M['nodes']}; svg=[];lab=[];box=[]
    def vis(i): return i in shown
    for a,b,l in M['edges']:
        if b=='F*':
            if 'F*' not in shown: continue
            A=nd[a]; x=760; y0=A['y']+A['h']//2; ys=[nd[f'F{k}']['y'] for k in (1,2,3,4)]
            svg.append(f'<path d="M{A["x"]-0} {y0} V{y0+40} H{x} V{ys[-1]}" fill="none" stroke="#0B1530" stroke-width="3"/>')
            for k,i in enumerate(('F1','F2','F3','F4')):
                if vis(i): svg.append(f'<path d="M{x} {nd[i]["y"]} H{nd[i]["x"]-nd[i]["w"]//2-4}" fill="none" stroke="#0B1530" stroke-width="3" marker-end="url(#ar)"/>')
            lab.append((x-90 if False else 960-200,y0+6,l)); continue
        if not vis(b): continue
        A,B=nd[a],nd[b]; ya=A['y']+A['h']//2; yb=B['y']-B['h']//2-3; bus=(ya+ (yb-ya)//2) if abs(A['x']-B['x'])>5 else None
        if bus is None: svg.append(f'<path d="M{A["x"]} {ya} V{yb}" fill="none" stroke="#0B1530" stroke-width="3" marker-end="url(#ar)"/>'); my=(ya+yb)//2
        else: svg.append(f'<path d="M{A["x"]} {ya} V{bus} H{B["x"]} V{yb}" fill="none" stroke="#0B1530" stroke-width="3" marker-end="url(#ar)"/>'); my=bus+ (yb-bus)//2
        if l: lab.append((B['x'],my if bus is None else my,l))
    for i in shown:
        if i=='F*': continue
        n=nd[i]; f,bc=COL[n['c']]; on=i in active
        box.append(f'<div style="position:absolute;left:{n["x"]-n["w"]//2}px;top:{n["y"]-n["h"]//2}px;width:{n["w"]}px;height:{n["h"]}px;border:4px solid {"#0B1530" if on else bc};background:{"#FFE600" if on else f};border-radius:20px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:{n["fs"]}px;line-height:1.2;font-weight:{700 if n["b"] else 500};padding:6px 16px;{"box-shadow:0 0 0 6px rgba(255,230,0,.55)" if on else ""}">{html.escape(n["t"])}</div>')
    labh=''.join(f'<div style="position:absolute;left:{x-260}px;width:520px;top:{y-22}px;text-align:center;font-size:34px;font-weight:500;color:#0B1530"><span style="background:#fff;padding:0 10px">{html.escape(t)}</span></div>' for x,y,t in lab)
    return '<svg style="position:absolute;left:0;top:0" width=1920 height=1080><defs><marker id=ar viewBox="0 0 10 10" refX=9 refY=5 markerWidth=7 markerHeight=7 orient=auto><path d="M0 0L10 5L0 10z" fill="#0B1530"/></marker></defs>%s</svg>'%''.join(svg)+labh+''.join(box)
def map_html(mid,k):
    M=MAPS[mid]; shown=[];active=[]
    ch=M['chunks']
    for j,(f,ns) in enumerate(ch):
        if k is None or j<=k:
            shown+=ns
            if j==k: active=ns
    h=frame('Mappa · '+ARGS[int(mid[1])-1] if False else 'Mappa concettuale',M['pag'],False)
    h+='<div style="position:absolute;left:80px;top:190px;width:1290px;font-family:BG;font-weight:800;font-size:46px;line-height:1.12;color:#2060AF">%s</div>'%html.escape(M['title'])
    leg=''.join('<div style="display:flex;align-items:center;gap:12px;margin-bottom:6px"><i style="width:30px;height:22px;border-radius:6px;background:%s;border:3px solid %s;display:block"></i><span style="font-size:26px;font-weight:700">%s</span></div>'%(COL[c][0],COL[c][1],t) for c,t in LEG)
    h+='<div style="position:absolute;left:1500px;top:148px;width:340px">%s</div>'%leg
    return h+svg_and_boxes(M,shown,active)
if __name__=='__main__':
    os.makedirs('mp',exist_ok=True); jobs=[]
    for mid,M in MAPS.items():
        for k in range(len(M['chunks'])): jobs.append((map_html(mid,k),f'mp/{mid}_{k}.png'))
        jobs.append((map_html(mid,None),f'mp/{mid}_fin.png'))
    render_states(jobs); print(len(jobs))
