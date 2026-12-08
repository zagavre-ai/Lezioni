import html as H, sys
sys.path.insert(0,'/home/user/w/b')
from gfx import *
import piano
E=H.escape
def cover(dark=True,n_arg=0,docente=False):
    """copertina: titolo esatto + argomenti (n_arg = quanti argomenti sono già comparsi)"""
    args=''.join(f"<div class='ar{' sh' if i<n_arg else ''}'><span>{i+1:02d}</span>{E(t)}</div>" for i,(k,t) in enumerate(piano.ARG))
    if dark:
        css=f""".ct{{position:absolute;left:120px;top:210px;font-family:'Bricolage Grotesque';font-weight:800;font-size:124px;line-height:1.02;color:#fff;width:1500px}}
        .ar{{font-weight:600;font-size:40px;padding:14px 0;color:#fff;opacity:0;transition:none}} .ar.sh{{opacity:1}} .ar span{{color:{GIALLO};font-weight:800;margin-right:26px}}
        .box{{position:absolute;left:120px;top:660px;width:1500px;border-left:8px solid {GIALLO};padding-left:40px}}
        .bl{{font-weight:700;letter-spacing:.2em;color:{GIALLO};font-size:26px;margin-bottom:10px}}"""
        return dark_(f"<div class='k' style='left:120px;top:150px;font-size:28px'>STORIA · VIDEOLEZIONE</div><div class='ct'>{E(piano.TITOLO)}</div><div class='box'><div class='bl'>ARGOMENTI</div>{args}</div>",css)
    css=f""".ct{{position:absolute;left:80px;top:200px;width:1290px;font-family:'Bricolage Grotesque';font-weight:800;font-size:92px;line-height:1.04;color:{NOTTE}}}
    .ar{{font-weight:600;font-size:34px;padding:9px 0}} .ar span{{color:{BLU};font-weight:800;margin-right:22px}}
    .box{{position:absolute;left:80px;top:620px;width:1290px;background:#F4F7FC;border:3px solid #DCE3EE;border-radius:20px;padding:22px 36px;box-shadow:0 10px 26px rgba(60,70,90,.10)}}
    .bl{{font-weight:700;letter-spacing:.2em;color:{BLU};font-size:24px;margin-bottom:8px}}"""
    body=f"<div class='logo'>{LOGO_BLU}</div><div class='hl'></div><div class='lab'>STORIA · VIDEOLEZIONE</div><div class='ct'>{E(piano.TITOLO)}</div><div class='box'><div class='bl'>ARGOMENTI</div>{args.replace('class=\"ar\"','class=\"ar sh\"')}</div><div class='cam'></div><div class='band'><div class='n'>{DOC}</div><div class='r'>{RUOLO}</div></div><div class='foot'></div><div class='fl'>{MATERIA}</div><div class='fr'>Pagina 1</div>"
    return page(body.replace("class='ar'","class='ar'"),css+".ar{opacity:1}")
def dark_(body,css=''):
    return dark(body,css)
def titolo(n,t):
    return dark_(f"<div class='k' style='left:120px;top:330px;font-size:44px'>ARGOMENTO {n}</div><div class='big' style='top:410px;font-size:112px'>{E(t)}</div><div class='fl2'>STORIA</div>")
def quiz(n,t):
    return dark_(f"<div class='k' style='left:120px;top:250px;font-size:38px'>ARGOMENTO {n} · {E(t.upper())}</div><div class='big' style='top:330px;font-size:230px'>QUIZ</div><div class='sub' style='top:640px;font-size:56px;color:#fff;font-weight:700'>Cinque domande</div><div class='sub' style='top:730px'>Per continuare serve almeno l'80% di risposte giuste.</div><div class='fl2'>STORIA</div>")
def righe(label,titolo_,lines,on,top=330,fs=44):
    ls=''.join(f"<div class='line{' on' if i==on else (' done' if on is not None and i<on else '')}' style='font-size:{fs}px;{'visibility:hidden' if on is None or i>on else ''}'><span class='d'></span>{l}</div>" for i,l in enumerate(lines))
    return dark_(f"<div class='k' style='left:120px;top:150px;font-size:34px'>{E(label)}</div><div class='big' style='top:200px;font-size:72px'>{E(titolo_)}</div><div style='position:absolute;left:120px;right:120px;top:{top}px'>{ls}</div><div class='fl2'>STORIA</div>")
def glossario(terms,k):
    cells=''
    for i,(t,d) in enumerate(terms):
        vis='visible' if i<=k else 'hidden'
        on=' on' if i==k else ''
        cells+=f"<div class='gc{on}' style='visibility:{vis}'><div class='gt'>{E(t)}</div><div class='gd'>{E(d)}</div></div>"
    css=f""".g{{position:absolute;left:100px;right:100px;top:250px;display:grid;grid-template-columns:1fr 1fr;gap:18px 26px}}
    .gc{{background:rgba(255,255,255,.07);border:4px solid rgba(255,255,255,.16);border-radius:16px;padding:12px 26px;min-height:150px}} .gc.on{{border-color:{GIALLO};background:rgba(255,230,0,.13)}}
    .gt{{font-family:'Bricolage Grotesque';font-weight:800;font-size:40px;color:{GIALLO}}} .gd{{font-weight:500;font-size:30px;line-height:1.22;color:#fff;margin-top:4px}}"""
    return dark_(f"<div class='k' style='left:120px;top:130px;font-size:30px'>PAROLE IMPORTANTI</div><div class='big' style='top:170px;font-size:68px'>Glossario</div><div class='g'>{cells}</div><div class='fl2'>STORIA</div>",css)
def semplice(label,big,sub=''):
    return dark_(f"<div class='k' style='left:120px;top:330px;font-size:40px'>{E(label)}</div><div class='big' style='top:400px;font-size:150px'>{E(big)}</div>"+(f"<div class='sub' style='top:640px'>{E(sub)}</div>" if sub else '')+"<div class='fl2'>STORIA</div>")
def compiti(testi,k,fine=False):
    if fine:
        body=f"<div class='k' style='left:120px;top:300px;font-size:38px'>COMPITI</div><div class='big' style='top:380px;font-size:70px;line-height:1.15'>Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.</div>"
    else:
        t=testi[k]
        dots=''.join(f"<span style='display:inline-block;width:22px;height:22px;border-radius:50%;margin-right:12px;background:{GIALLO if i==k else '#4A5C86'}'></span>" for i in range(len(testi)))
        body=f"<div class='k' style='left:120px;top:140px;font-size:36px'>COMPITO {k+1} DI {len(testi)}</div><div style='position:absolute;left:120px;top:200px'>{dots}</div><div style='position:absolute;left:120px;right:120px;top:270px;border:8px solid {GIALLO};border-radius:22px;background:rgba(255,255,255,.07);padding:36px 46px;font-weight:600;font-size:42px;line-height:1.32;color:#fff'>{E(t)}</div>"
    return dark_(body+"<div class='fl2'>STORIA</div>")
# ---- mappa del docente (bianca, colori BES)
COL={'pesca':'#FFD9C0','celeste':'#CFE8FA','paglierino':'#FFF4B8','menta':'#CDEFD9','lilla':'#E4D8F5'}
BORD={'pesca':'#F08A4B','celeste':'#3B9AD9','paglierino':'#E3B800','menta':'#3FB57A','lilla':'#8A63C7'}
LEG={'pesca':'concetto centrale','celeste':'date e sequenze','paglierino':'parole chiave','menta':'esempi e opere','lilla':'conseguenze'}
NODI=[ # id, testo, colore, cx, cy, w, h, genitore, etichetta arco
 ('r',"LA CULTURA ITALIANA",'pesca',960,290,640,110,None,None),
 ('n1',"nell'Umanesimo (dalla fine del XIV secolo)",'celeste',330,520,560,150,'r',"si esprime"),
 ('n2',"nel Rinascimento (dal XV secolo)",'celeste',960,520,560,150,'r',"si esprime"),
 ('n3',"stampa a caratteri mobili",'paglierino',1590,520,560,150,'r',"si diffonde grazie alla"),
 ('n4',"riscopre classici latini e greci",'paglierino',330,740,560,150,'n1',"che"),
 ('n5',"vede un progresso delle arti",'paglierino',960,740,560,150,'n2',"che"),
 ('n6',"Gutenberg",'menta',1590,740,560,150,'n3',"inventata da"),
 ('n7',"trova in essi una nuova visione del genere umano",'lilla',330,960,560,150,'n4',"e"),
 ('n8',"pittura, scultura, architettura e urbanistica",'menta',960,960,560,170,'n5',"in particolare"),
 ('n9',"stampa la prima Bibbia (1455)",'celeste',1590,960,560,150,'n6',"che"),
]
ORDINE_MAPPA=['r','n1','n4','n7','n2','n5','n8','n3','n6','n9']
def mappa(k,fine=False):
    """k = numero di nodi mostrati (in ORDINE_MAPPA); il k-esimo (ultimo) è acceso in giallo salvo fine"""
    vis=ORDINE_MAPPA[:k]; svg='';box='';lab=''
    pos={n[0]:n for n in NODI}
    for id_,t,c,cx,cy,w,h,par,et in NODI:
        if id_ not in vis: continue
        if par:
            p=pos[par]; x1,y1=p[3],p[4]+p[6]/2; x2,y2=cx,cy-h/2
            ym=(y1+y2)/2
            if p[0]=='r' and id_ in('n1','n2'): ym=y1+36
            svg+=f"<path d='M{x1},{y1} L{x1},{ym} L{x2},{ym} L{x2},{y2-14}' fill='none' stroke='{NOTTE}' stroke-width='4'/><path d='M{x2-11},{y2-18} L{x2},{y2-3} L{x2+11},{y2-18}' fill='none' stroke='{NOTTE}' stroke-width='4'/>"
            lx=(x1+x2)/2 if p[0]!='r' else (x2 if id_=='n3' else 645)
            ly=ym-4 if p[0]!='r' else (ym-8 if id_!='n3' else ym-8)
            if p[0]!='r': lx=x2+22; ly=(y1+y2)/2-18; 
            if not (p[0]=='r' and id_=='n2'): lab+=f"<div class='el' style='left:{lx}px;top:{ly}px'>{E(et)}</div>" if p[0]!='r' else f"<div class='el' style='left:{lx}px;top:{ly-34}px;transform:translateX(-50%)'>{E(et)}</div>"
        on=(id_==vis[-1] and not fine)
        bg=GIALLO if on else COL[c]
        box+=f"<div class='nd' style='left:{cx-w/2}px;top:{cy-h/2}px;width:{w}px;height:{h}px;background:{bg};border-color:{BORD[c]}'><span>{E(t)}</span></div>"
    used={n[2] for n in NODI}
    leg=''.join(f"<div class='lg'><i style='background:{COL[c]};border-color:{BORD[c]}'></i>{LEG[c]}</div>" for c in ['pesca','celeste','paglierino','menta','lilla'] if c in used)
    css=f""".mt{{position:absolute;left:80px;top:70px;width:1100px;font-family:'Bricolage Grotesque';font-weight:800;font-size:58px;line-height:1.05;color:{BLU}}}
    .nd{{position:absolute;border:5px solid;border-radius:22px;display:flex;align-items:center;justify-content:center;text-align:center;padding:8px 18px;font-family:'Figtree';font-weight:600;font-size:38px;line-height:1.12;color:{NOTTE};box-shadow:0 8px 18px rgba(60,70,90,.14)}}
    .nd:first-of-type{{}} .el{{position:absolute;font-weight:600;font-size:34px;color:{NOTTE};background:#fff;padding:0 10px;white-space:nowrap}}
    .lgd{{position:absolute;right:70px;top:60px;background:#fff;border:3px solid #DCE3EE;border-radius:16px;padding:12px 22px}} .lg{{font-weight:600;font-size:26px;margin:5px 0;display:flex;align-items:center}} .lg i{{display:inline-block;width:34px;height:24px;border:4px solid;border-radius:7px;margin-right:14px}}"""
    return page(f"<div class='mt'>Che cosa sono l'Umanesimo e il Rinascimento?</div><div class='lgd'>{leg}</div><svg width='1920' height='1080' style='position:absolute;left:0;top:0'>{svg}</svg>{lab}{box}",css)
