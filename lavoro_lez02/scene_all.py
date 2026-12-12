# -*- coding: utf-8 -*-
import json, os, sys, subprocess
from core import fa, FPS
from kscene import render_kscene
import kore
from ordine import PAG
MATERIA="Chimica applicata e nobilitazione dei materiali per i prodotti della moda"
SND='/home/user/Lezioni/kit/suoni/'
ARG=['Struttura e composizione della lana','Lana sucida e proprietà','Reattività chimica e manutenzione','Classificazioni e analisi di laboratorio']
QSUB='Per continuare serve almeno l’80%'
import re as _re
PILL6={1:["Fibra proteica animale: circa il 90% delle fibre naturali animali","Vello: giarra (rigida, impermeabilizzante) e borra (sottile, morbida, isolante)","Fibra: punta e stelo (all'esterno), radice (nel follicolo)","Tre strati: cuticola a scaglie, cortice (circa 90% del peso), canale midollare","Cortice: ortocortice (più reattivo, ricco di cistina) e paracortice (più inerte)","Cheratina circa 85%, con legami intercatena e intracatena"],
2:["Lana sucida: grezza, con sabbia, terriccio e residui vegetali","Suint idrosolubile · lanolina insolubile, ma emulsionabile con i tensioattivi","Lanolina: grasso giallastro; assorbe acqua oltre il doppio del proprio peso","Elasticità fino all'80% (umido) · igroscopicità fino al 30% del peso · coibenza","Feltrabilità: compattamento irreversibile · plasticità: si modella con il vapore","Anfotera: punto isoelettrico a pH 4,8-5 (pH = misura dell'acidità)"],
3:["Acidi diluiti: non attaccano · nitrico: ingiallisce · solforico caldo: degrada","Basi più aggressive: la soda caustica può sciogliere la fibra (soluzione al 10%)","Ossidanti: sbiancamento e irrestringibilità, con controllo del pH (acidità)","Solventi organici comuni, come l'acetone: la lana resiste","Manutenzione: detergenti delicati, acqua fredda o tiepida, risciacquo con aceto","Conservazione: difendere da tignole, tarme, batteri; rischio di autoaccensione"],
4:["Merino (Australia, Nuova Zelanda): fibre fini, lunghe, soffici · Shetland, incrociata, ordinaria","Peli speciali: mohair, cashmere, alpaca, vigogna, cammello, angora","Lana vergine: da animale vivo · lana rigenerata: da scarti e vecchi indumenti","Per pulizia: sucida, saltata, lavata · per tosatura: annuale, bistosa, morta","Analisi qualitative: microscopio, acido nitrico, lampada di Wood, soda caustica","Analisi quantitative: percentuali nei tessuti misti, per solubilità selettiva"]}
def cifre(t):
    for a,b in (('quattro virgola otto e cinque','4,8 e 5'),('diciotto e venticinque micron','18 e 25 micron'),('novanta per cento','90%'),('ottantacinque per cento','85%'),('trenta per cento','30%'),('ottanta per cento','80%'),('dieci per cento','10%'),('settantacinque per cento','75%'),('nove domande','9 domande')):
        t=t.replace(a,b)
    t=_re.sub(r'\bpH\b(?!\s*\()','pH (misura dell’acidità)',t,count=1) if 'misura' not in t and 'acidità' not in t else t
    return t
def foot(p): return f'{MATERIA} · Pagina {p}'
def V(n): return kore.prepara(n)   # wav, dur, starts, reale
def legenda(c=('c','h','d')):
    L={'c':('#FFDCC6','#C2410C','Concetto centrale'),'h':('#FFF3BF','#A16207','Parole chiave'),'d':('#DDF3E4','#15803D','Esempi e dettagli')}
    return ''.join(f'<span><i style="background:{L[k][0]};border-color:{L[k][1]}"></i>{L[k][2]}</span>' for k in c)
def esc(s): return s.replace('&','&amp;')
# ---------- carte titolo
def titolo(k,wd='out'):
    d={'dark':1,'kick':f'ARGOMENTO {k}','title':ARG[k-1],'ttop':380,'tsize':110,'foot':foot(PAG[f'T{k}']),'sub':'','stop':700}
    return render_kscene(f'T{k}',d,5.0,[],[(SND+'titolo.wav',0.2,0)],[0.1,0.3,1.0],wd)
# ---------- pillola
def pillola(k,wd='out'):
    w,D,st,real=V(f'S{k}'); 
    n=len(st); lines=[];off=3.0
    t=[s+off for s in st]; end=off+D
    for i in range(1,n):
        txt=PILL6[k][i-1]
        lines.append({'html':esc(txt),'t0':t[i]-0.1,'t1':(t[i+1]-0.1 if i+1<n else end)})
    dur=end+1.2
    d={'dark':1,'kick':'RIPASSO','title':ARG[k-1],'tsize':64,'ttop':135,'ltop':250,'lsize':34,'lwidth':1720,'lines':[dict(l,always=True) for l in lines],'foot':foot(PAG[f'S{k}'])}
    return render_kscene(f'S{k}',d,dur,[(w,off)],[(SND+'repaso.wav',0.1,0)],[0.1]+[l['t0'] for l in lines],wd)
# ---------- quiz
def quiz(k,wd='out'):
    d={'dark':1,'kick':f'QUIZ · ARGOMENTO {k}','title':'Quiz','ttop':300,'tsize':150,'sub':f'Cinque domande su «{ARG[k-1]}». {QSUB}.','stop':560,'foot':foot(PAG[f'Q{k}'])}
    return render_kscene(f'Q{k}',d,6.0,[],[(SND+'quiz.wav',0.5,0)],[0.1,0.3,1.0],wd)
# ---------- mappe
COL=[(30,610),(655,610),(1280,610)]
MAPS={
1:dict(q='Qual è la struttura e la composizione della lana?',c='Struttura e composizione della lana',
  low=[('Lana',['• Fibra proteica animale','• Costituisce circa il 90% delle fibre animali naturali']),
       ('Tipologie di pelo nel vello',['• Giarra → peli rigidi e impermeabilizzanti','• Borra → fibre sottili e isolanti']),
       ('Struttura della fibra',['Cuticola','• Strato esterno a scaglie','Cortice','• Circa 90% della fibra','• Ortocortice','• Paracortice','Canale midollare','• Parte porosa','• Favorisce isolamento termico'])],
  upL=('Legami chimici',['Intracatena','• Determinano forma e flessibilità','Intercatena','• Ponti salini','• Ponti cistinici (S-S)','• Legami a idrogeno']),
  upR=('Composizione chimica',['• Cheratina (85%)','• Proteine non solforate','• Lanolina','• Sali minerali']),
  order=['c+0','1','2','upR','upL']),
2:dict(q='Che cosa sono la lana sucida e le sue proprietà?',c='Lana sucida e proprietà',
  low=[('Lana sucida',['Lana appena tosata con:','• impurità vegetali','• terriccio','• sabbia','• secrezioni naturali']),
       ('Secrezioni biologiche',['Suint','• Idrosolubile','• Sali potassici','• Urea','Lanolina','• Insolubile','• Grasso naturale della lana']),
       ('Utilizzi della lanolina',['• Cosmesi','• Farmaceutica','• Lubrificanti','• Inchiostri'])],
  upL=('Proprietà chimiche',['• Anfoterismo','• Punto isoelettrico: pH 4,8-5']),
  upR=('Proprietà fisiche',['• Elevata elasticità','• Igroscopicità (fino al 30%)','• Ottima coibenza','• Feltrabilità','• Plasticità con il vapore']),
  order=['0','1','2','upR','upL']),
3:dict(q='Come reagisce la lana agli agenti chimici e come si mantiene?',c='Reattività chimica e manutenzione',
  low=[('Reazione agli acidi',['Acidi diluiti','• Generalmente non dannosi','Acido nitrico','• Ingiallimento della lana','Acido solforico','• Degradazione della fibra','• Carbonizzazione delle impurità vegetali']),
       ('Reazione alle basi',['• Molto aggressive','• La soda caustica può sciogliere la lana']),
       ('Ossidanti',['Utilizzati per:','• candeggio','• trattamenti irrestringibili','Esempio:','• acqua ossigenata'])],
  upL=('Stoccaggio',['Attenzione a:','• tarme','• batteri','• umidità','• rischio di autocombustione in condizioni estreme']),
  upR=('Manutenzione',['• Detergenti delicati','• Basse temperature','• Risciacquo leggermente acido (aceto)']),
  order=['0','1','2','upR','upL']),
}
def stile_nodo(k,txt): pass
def html_corpo(rows):
    out=[]
    for r in rows:
        if r.startswith('• '): out.append('<div>&nbsp;&nbsp;•&nbsp;'+esc(r[2:])+'</div>')
        else: out.append('<div class="t">'+esc(r)+'</div>')
    return ''.join(out)
def mappa(k,wd='out',tail=4.0):
    if k==4: return mappa4(wd,tail)
    M=MAPS[k]; w,D,st,real=V(f'M{k}'); n=len(st)
    # fine di ogni frase
    en=[(st[i+1] if i+1<n else D) for i in range(n)]
    nodes=[];links=[]
    def nodo(kind,x,y,wd_,html,h=None): nodes.append(dict(k=kind,x=x,y=y,w=wd_,h=h,html=html)); return len(nodes)-1
    # centro
    cx=nodo('c',460,455,1000,esc(M['c']),110)
    # inferiori
    low=[]
    for j,(h,rows) in enumerate(M['low']):
        x,wc=COL[j]; hh=nodo('h',x,600,wc,esc(h),56); bb=nodo('d',x,690,wc,html_corpo(rows)); low.append((hh,bb,x+wc//2))
    uL=nodo('h',130,90,760,esc(M['upL'][0]),56); uLb=nodo('d',130,160,760,html_corpo(M['upL'][1]))
    uR=nodo('h',1030,90,760,esc(M['upR'][0]),56); uRb=nodo('d',1030,160,760,html_corpo(M['upR'][1]))
    # collegamenti
    L=[]
    def link(d,who): L.append(dict(d=d,who=who))
    link('M960,565 L960,580 L%d,580 L%d,598'%(low[0][2],low[0][2]),'low0h')
    link('M960,565 L960,598','low1h'); link('M960,580 L%d,580 L%d,598'%(low[2][2],low[2][2]),'low2h')
    for j in range(3): link('M%d,656 L%d,688'%(low[j][2],low[j][2]),f'low{j}b')
    link('M510,146 L510,158','upLb'); link('M1410,146 L1410,158','upRb')
    # tempi
    ev={}
    def span(i): return st[i],en[i]
    nodes[cx]['t0']=st[0]+1.0; nodes[cx]['t1']=en[0]
    seq={}
    for si,key in enumerate(M['order']):
        seq[key]=si
    sent={'low0':1,'low1':2,'low2':3,'upR':4,'upL':5}
    if k==1: sent={'low0':1,'low1':2,'low2':3,'upR':4,'upL':5}; 
    # M1: frase1=centro + LANA(low0); frase2 tipologie(low1); 3 struttura(low2); 4 composizione(upR); 5 legami(upL)
    def blocco(hh,bb,s):
        a,b=span(s); m=a+0.4*(b-a)
        nodes[hh]['t0']=a; nodes[hh]['t1']=m; nodes[bb]['t0']=m; nodes[bb]['t1']=b
    for j in range(3): blocco(low[j][0],low[j][1],sent[f'low{j}'])
    blocco(uR,uRb,sent['upR']); blocco(uL,uLb,sent['upL'])
    if k==1: nodes[cx]['t0']=st[0]+0.8
    # i link compaiono con il loro nodo
    tl={'low0h':nodes[low[0][0]]['t0'],'low1h':nodes[low[1][0]]['t0'],'low2h':nodes[low[2][0]]['t0'],'low0b':nodes[low[0][1]]['t0'],'low1b':nodes[low[1][1]]['t0'],'low2b':nodes[low[2][1]]['t0'],'upLb':nodes[uLb]['t0'],'upRb':nodes[uRb]['t0']}
    # collegamenti dall'alto: dai blocchi superiori al centro
    link('M510,{b%d} L510,436 L960,436 L960,453'%uLb,'upLc'); link('M1410,{b%d} L1410,436 L960,436'%uRb,'upRc')
    tl['upLc']=nodes[uL]['t0']; tl['upRc']=nodes[uR]['t0']
    links=[dict(d=l['d'],t0=tl[l['who']]) for l in L if l['who'] in tl]
    off=0.6; dur=off+D+tail
    for n_ in nodes:
        n_['t0']+=off; n_['t1']+=off
    for l in links: l['t0']+=off
    d={'mq':M['q'],'legend':legenda(),'nodes':nodes,'links':links,'foot':foot(PAG[f'M{k}']),'noteT':99}
    NOTE={1:('S-S = ponte a disolfuro (legame tra due atomi di zolfo)',nodes[uLb]['t0']),2:('pH = misura dell’acidità',nodes[uLb]['t0'])}
    if k in NOTE: d['note']=NOTE[k][0]; d['noteT']=NOTE[k][1]
    evs=[l['t0'] for l in links]+[n_['t0'] for n_ in nodes]+[n_['t1'] for n_ in nodes]
    return render_kscene(f'M{k}',d,dur,[(w,off)],[],evs+[0.0],wd)
def mappa4(wd='out',tail=4.0):
    k=4; w,D,st,real=V('M4'); n=len(st); en=[(st[i+1] if i+1<n else D) for i in range(n)]
    nodes=[];off=0.6
    def nodo(kind,x,y,wd_,html,h=None): nodes.append(dict(k=kind,x=x,y=y,w=wd_,h=h,html=html)); return len(nodes)-1
    cx=nodo('c',460,110,1000,esc('Classificazioni e analisi di laboratorio'),130)
    cols=[(30,610),(655,610),(1280,610)]
    H=['Classificazioni commerciali','Analisi qualitative','Analisi quantitative']
    B=[['Per razza','• Merino','• Shetland','• Sarda','• Gentile di Puglia','Fibre pregiate','• Cashmere','• Mohair','• Alpaca','• Vigogna','• Angora','• Cammello','Per stato','• Lana vergine','• Lana rigenerata'],
       ['• Microscopia','• Lampada di Wood','• Prova alla fiamma','• Solubilità'],
       ['• Solubilità selettiva','• Uso di ipoclorito o basi','• Acido solforico al 75% per isolare la lana nelle mischie']]
    hs=[];bs=[]
    for j in range(3):
        hs.append(nodo('h',cols[j][0],310,cols[j][1],esc(H[j]),70)); bs.append(nodo('d',cols[j][0],410,cols[j][1],html_corpo(B[j])))
    links=[]
    nodes[cx]['t0']=st[0]+1.0+off; nodes[cx]['t1']=en[0]+off
    for j in range(3):
        a,b=st[j+1]+off,en[j+1]+off; m=a+0.4*(b-a)
        nodes[hs[j]]['t0']=a;nodes[hs[j]]['t1']=m;nodes[bs[j]]['t0']=m;nodes[bs[j]]['t1']=b
        x=cols[j][0]+cols[j][1]//2
        links.append(dict(d=f'M960,240 L960,275 L{x},275 L{x},308',t0=a)); links.append(dict(d=f'M{x},382 L{x},408',t0=m))
    dur=off+D+tail
    d={'mq':'Quali sono le classificazioni e le analisi di laboratorio?','legend':legenda(),'nodes':nodes,'links':links,'foot':foot(PAG['M4'])}
    return render_kscene('M4',d,dur,[(w,off)],[],[l['t0'] for l in links]+[n_['t0'] for n_ in nodes]+[n_['t1'] for n_ in nodes]+[0.0],wd)
# ---------- approfondimenti
IMGA={'A2_ARRICCIATURA':['IMG_pecora_merino'],'A3_SCALDA':['IMG_maglione_gomitoli'],'A5_AUTOACCENSIONE':['IMG_ciocca_sucida'],'A6_FIBRE_NOBILI':['IMG_capra_angora','IMG_alpaca']}
def approfondimento(code,pagina,wd='out'):
    nome={'A2':'A2_ARRICCIATURA','A3':'A3_SCALDA','A5':'A5_AUTOACCENSIONE','A6':'A6_FIBRE_NOBILI'}[code]
    w,D,st,real=V(nome); n=len(st); T=json.load(open('contenuti_cache.json'))[nome]
    off=1.0; end=off+D
    ims=[f'img_ai/{i}.png' for i in IMGA[nome] if os.path.exists(f'img_ai/{i}.png')]
    lines=[]
    for i in range(1,n):
        lines.append({'html':esc(cifre(T[i])),'t0':st[i]+off-0.1,'t1':(st[i+1]+off-0.1 if i+1<n else end),'always':True})
    d={'dark':1,'kick':'APPROFONDIMENTO','title':cifre(T[0]),'tsize':84,'ttop':135,'ltop':300,'lsize':38,'lwidth':1750 if not ims else 1100,'lines':lines,'foot':foot(pagina)}
    if ims:
        d['img']={'src':'file://'+os.path.abspath(ims[0]),'x':1250,'y':220,'w':600,'h':740,'t':0.8}
    return render_kscene(code,d,end+1.0,[(w,off)],[],[0.1]+[l['t0'] for l in lines],wd)
# ---------- glossario, ripasso, mappa finale
def elenco(nome,kick,title,pag,per=3,lsize=36,wd='out',tag=None):
    w,D,st,real=V(nome); n=len(st); T=json.load(open('contenuti_cache.json'))[nome]; off=1.0
    lines=[]
    for i in range(1,n):
        h=esc(cifre(T[i])); 
        if ':' in h and kick=='GLOSSARIO': a,b=h.split(':',1); h=f'<b>{a}</b>:{b}'
        lines.append({'html':h,'t0':st[i]+off-0.1,'t1':(st[i+1]+off-0.1 if i+1<n else off+D),'always':True})
    d={'dark':1,'kick':kick,'title':title,'tsize':80,'ttop':135,'ltop':290,'lsize':lsize,'lwidth':1720,'lines':lines,'page':per,'foot':foot(pag),'footp':[foot(pag+i) for i in range((len(lines)+per-1)//per)]}
    return render_kscene(tag or nome,d,off+D+1.0,[(w,off)],[],[0.1]+[l['t0'] for l in lines],wd)
def glossario(wd='out'): return elenco('GL1','GLOSSARIO','Le parole chiave',PAG['GL'],per=3,wd=wd,tag='GL')
def ripasso(wd='out'): return elenco('RF1','RIPASSO FINALE','La lana, argomento per argomento',PAG['RF'],per=3,lsize=34,wd=wd,tag='RF')
def mappaf(wd='out',tail=4.0):
    w,D,st,real=V('MF'); n=len(st); en=[(st[i+1] if i+1<n else D) for i in range(n)]; off=0.6
    nodes=[];links=[]
    def nodo(kind,x,y,w_,html,h=None): nodes.append(dict(k=kind,x=x,y=y,w=w_,h=h,html=html)); return len(nodes)-1
    c=nodo('c',610,110,700,'La lana',120); nodes[c]['t0']=st[0]+0.8+off; nodes[c]['t1']=en[0]+off
    B=[['• Lana','• Tipologie di pelo nel vello','• Struttura della fibra','• Composizione chimica','• Legami chimici'],
       ['• Lana sucida','• Secrezioni biologiche','• Utilizzi della lanolina','• Proprietà fisiche','• Proprietà chimiche'],
       ['• Reazione agli acidi','• Reazione alle basi','• Ossidanti','• Manutenzione','• Stoccaggio'],
       ['• Classificazioni commerciali','• Analisi qualitative','• Analisi quantitative']]
    xs=[(30,450),(500,450),(970,450),(1440,450)]
    for j in range(4):
        x,ww=xs[j]; hh=nodo('h',x,330,ww,esc(ARG[j]),130); bb=nodo('d',x,500,ww,html_corpo(B[j]))
        a,b=st[j+1]+off,en[j+1]+off; m=a+0.4*(b-a)
        nodes[hh]['t0']=a;nodes[hh]['t1']=m;nodes[bb]['t0']=m;nodes[bb]['t1']=b
        links.append(dict(d=f'M960,230 L960,280 L{x+ww//2},280 L{x+ww//2},328',t0=a)); links.append(dict(d=f'M{x+ww//2},460 L{x+ww//2},498',t0=m))
    dur=off+D+tail
    d={'mq':'La lana: mappa finale','legend':legenda(),'nodes':nodes,'links':links,'foot':foot(PAG['MF'])}
    return render_kscene('MF',d,dur,[(w,off)],[],[l['t0'] for l in links]+[n_['t0'] for n_ in nodes]+[n_['t1'] for n_ in nodes]+[0.0],wd)
def verifica(wd='out'):
    w,D,st,real=V('V_VERIFICA'); off=1.0
    d={'dark':1,'kick':'VERIFICA FINALE','title':'Verifica di sbarramento','ttop':300,'tsize':110,'sub':'Nove domande · serve almeno l’80% per continuare','stop':620,'foot':foot(PAG['VF'])}
    return render_kscene('VF',d,off+D+2.0,[(w,off)],[(SND+'quiz.wav',0.5,0)],[0.1,0.3,1.0],wd)
def compiti_intro(wd='out'):
    d={'dark':1,'kick':'','title':'Compiti','ttop':400,'tsize':160,'foot':foot(PAG['COMPITI'])}
    return render_kscene('CI',d,3.5,[],[(SND+'titolo.wav',0.1,0)],[0.1,0.3],wd)
def compiti(wd='out'):
    w,D,st,real=V('COMPITI'); n=len(st); T=json.load(open('contenuti_cache.json'))['COMPITI']; off=0.6
    # gruppi di frasi: compito k = frasi (1,2) (3,4,5) (6,7) (8,9,10); chiusura = 11
    G=[(1,2),(3,5),(6,7),(8,10)]; ord_=['Primo','Secondo','Terzo','Quarto']
    lines=[]
    for k,(a,b) in enumerate(G):
        txt=' '.join(T[a+1:b+1]); t0=st[a]+off; t1=(st[b+1]+off if b+1<n else off+D)
        lines.append({'html':f'<b>{ord_[k]} compito</b><br>{esc(txt)}','t0':t0,'t1':t1})
    lines.append({'html':esc(T[11]),'t0':st[11]+off,'t1':off+D+0.5})
    d={'dark':1,'kick':'COMPITI','title':'Compiti','tsize':70,'ttop':135,'ltop':300,'lsize':40,'win':1,'lines':lines,'foot':foot(PAG['COMPITI']),'footp':[foot(PAG['COMPITI']+i) for i in range(len(lines))]}
    return render_kscene('CO',d,off+D+2.5,[(w,off)],[],[0.1]+[l['t0'] for l in lines],wd)
# ---------- copertina
def copertina(wd='out'):
    w,D,st,real=V('INTRO1_R2'); off=0.8
    ln=[{'html':esc(a),'t0':off+st[1]+0.8+i*(max(1.5,(D-st[1])*0.8)/4),'t1':off+D+9,'always':True} for i,a in enumerate(ARG)]
    d={'dark':1,'kick':'VIDEOLEZIONE','title':'Lana','tsize':170,'ttop':140,'sub':MATERIA,'stop':400,'ltop':520,'lsize':40,'lwidth':1700,'lines':ln,'foot':foot(PAG['COPERTINA'])}
    return render_kscene('COP',d,off+D+0.8,[(w,off)],[(SND+'titolo.wav',0.1,0)],[0.1,0.3,1.0]+[l['t0'] for l in ln],wd)
def d0(wd='out'):
    import pezzi as PZ
    from monta_prof import CIRC
    P=PZ.costruisci(); iv=P['D0']['iv']; f,dur=PZ.mappa_tempo(iv); dur=fa(dur); n=len(iv)
    ln=[{'html':esc(a),'t0':0.2,'t1':dur+9,'always':True} for a in ARG]
    d={'dark':1,'kick':'','title':'Lana','tsize':150,'ttop':120,'twidth':1300,'sub':MATERIA,'stop':330,'swidth':1300,'ltop':560,'lsize':38,'lwidth':1300,'lines':ln,'foot':foot(PAG['COPERTINA']),'prof':1}
    os.makedirs(f'{wd}/D0',exist_ok=True)
    out,_=render_kscene('D0b',d,dur,[],[],[0.0],wd)
    vf=[];af=[]
    for k,(a,b) in enumerate(iv):
        af.append(f"[2:a]atrim=start={a:.5f}:end={b:.5f},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={b-a-0.012:.5f}:d=0.012[a{k}]")
        vf.append(f"[1:v]trim=start={a:.5f}:end={b:.5f},setpts=PTS-STARTPTS[v{k}]")
    cv=''.join(f'[v{k}]' for k in range(n)); ca=''.join(f'[a{k}]' for k in range(n))
    fc=';'.join(vf+af)+f";{cv}concat=n={n}:v=1:a=0[vc];{ca}concat=n={n}:v=0:a=1[ac]"
    fc+=";[vc]crop=62:62:779:406,scale=280:280:flags=lanczos,unsharp=5:5:0.7:5:5:0,eq=contrast=1.05:saturation=1.08:gamma=1.03,format=rgba[cc];[3:v]format=gray[mk];[cc][mk]alphamerge[circ]"
    fc+=f";[0:v]format=yuv420p[sl];[sl][circ]overlay=x={CIRC['x']+5}:y={CIRC['y']+5}:eof_action=pass,trim=duration={dur:.4f}[vo];[ac]pan=stereo|c0=c0|c1=c0,atrim=duration={dur:.4f}[ao]"
    o=f'{wd}/D0/pezzo.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-i',out,'-i','src.mp4','-i','pulita.wav','-loop','1','-i','img_proc/maschera_tondo.png','-filter_complex',fc,'-map','[vo]','-map','[ao]','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-t',f'{dur:.4f}',o],check=True)
    return o,dur
if __name__=='__main__':
    import sys
    for a in sys.argv[1:]:
        f,_,arg=a.partition(':')
        if f=='approfondimenti':
            for c in ('A2','A3','A5','A6'): print(c,approfondimento(c,PAG[c]))
        elif f=='approfondimento': pass
        else: print(a, globals()[f](*([int(arg)] if arg else [])))
