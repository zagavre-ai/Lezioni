# -*- coding: utf-8 -*-
# Mappe della prof ridisegnate (stesse parole, stessa struttura). Colori BES: pes/cel/pag/men/lil
import math
CW=16.4  # larghezza media carattere a 34 px
def lines(txt,w): 
    import re; t=re.sub('<[^>]+>','',txt); return max(1,math.ceil(len(t)*CW/(w-70)))
def ul(items): return '<ul>'+''.join(f'<li>{i}</li>' for i in items)+'</ul>'
def box_h(items,w,extra=0):
    n=sum(lines(i,w-30) for i in items)+extra; return n*42+26
MAPPE={
1:dict(titolo="Il '600 e l'arte barocca",rows=[[
  dict(head="Contesto",hc='cel',dc='cel',items=["Scoperte scientifiche (1610)","Controriforma cattolica","Crisi economica","Economia agricola predominante in Italia e Spagna"]),
  dict(head="Arte barocca",hc='pag',dc='men',items=["Forme dinamiche e spettacolari","Schemi basati su ellissi","Pareti ondulate","Effetti teatrali di luce e chiaroscuro","Grande senso del movimento"]),
  dict(head="Nuova estetica",hc='pag',dc='lil',items=["Abbandono della rigidità del Cinquecento","Ricerca di volume e magnificenza","Effetto scenografico e spettacolare"])]]),
3:dict(titolo="Il costume nobiliare nelle opere d'arte",rows=[[
  dict(head="Modello maschile di corte",hc='cel',dc='men',pre="(Esempio: Francesco I d'Este)",items=["Casacca senza maniche","Giuppone stratagliato","Brache decorate","Fiocchi (poste)","Calze nere a guglia","Scarpe con grandi rose di pizzo"]),
  dict(head="Modello femminile rigoroso",hc='pag',dc='men',pre="(Esempio: Maria Farnese)",items=["Busto rigido abbottonato","Alette sulle spalle","Sopramaniche a strascico","Gonna a cono","Guardinfante","Capelli bassi con volumi laterali"])]]),
4:dict(titolo="Influenze europee sul costume italiano",rows=[[
  dict(head="Stile spagnolo",hc='cel',dc='men',items=["Linea molto rigida","Grande gorgiera a lattughe","Busto aderente","Vita a punta","Gonna gonfiata dal guardinfante"]),
  dict(head="Stile francese",hc='pag',dc='men',pre="Donna",items=["Scollatura ovale","Pellegrina","Veste raccolta dietro"],pre2="Uomo",items2=["Rhingrave","Cannons","Spada","Cappello portato in mano"]),
  dict(head="Stile olandese",hc='pag',dc='lil',pre="Donna",items=["Mantò con panneggio rialzato"],pre2="Uomo",items2=["Marsina lunga","Camicia a sbuffo","Rhingrave a gonnellino","Faciòle di pizzo","Scarpe con fiocchi"])]]),
5:dict(titolo="Abbigliamento infantile",rows=[[
  dict(head="Linee generali",hc='cel',dc='cel',items=["Copia in miniatura degli abiti adulti","Colori più vivaci"]),
  dict(head="Prima infanzia",hc='pag',dc='men',items=["Veste unica","Lunga e sciolta","Abbottonata sul davanti","Polsini inamidati"]),
  dict(head="Bambine",hc='pag',dc='men',items=["Corpetti con falde","Maniche gonfie","Gonne arricciate"]),
  dict(head="Bambini",hc='pag',dc='men',items=["Casacche con tagli","Calzoni al ginocchio","Calze rosse risvoltate","Ciuffo «à la cadenette» con fiocco"])]]),
2:dict(titolo="Il costume barocco",rows=[
 [dict(head="Linea ovale",hc='cel',dc='cel',items=["Volumi arrotondati","Forme morbide e ricche","Parrucche voluminose"]),
  dict(head="Produzione tessile",hc='pag',dc='men',items=["Tessuti meno costosi","Diffusione a un pubblico più ampio","Motivi: mazzolino fiorito, tronchetti, decorazioni a S"]),
  dict(head="Velluti pregiati",hc='pag',dc='men',items=["Cesellato","Peluche"])],
 [dict(head="Abbigliamento femminile",hc='pag',dc='men',items=["Busto steccato in balena","Ampia scollatura ovale","Guardinfante","Zimarra","Manto con strascico","Ventaglio e guanti","Belletti e nei finti"],cols=2),
  dict(head="Abbigliamento maschile",hc='pag',dc='lil',items=["Casacca","Giustacuore (marsina)","Farsetto","Girelli e sottanini","Goletta o cravatta di seta","Fusciacca in vita","Mantello","Cappello piumato","Parrucca incipriata","Pizzetto"],cols=2)]]),
}
def costruisci(n):
    M=MAPPE[n]; nodi=[dict(html=M['titolo'],x=0,y=110,w=0,c='pes',g=0,big=True)]; linee=[]
    rows=M['rows']; g=1
    if n!=2:
        row=rows[0]; N=len(row); gap=30; W=int((1920-120-gap*(N-1))/N); y_head=330
        rw=int(min(1100,max(620,len(M['titolo'])*27+80))); rx=(1920-rw)//2
        nodi[0].update(x=rx,w=rw,h=110); ybus=270
        for i,b in enumerate(row):
            x=60+i*(W+gap); cx=x+W//2
            hh=100 if lines(b['head'],W)>1 else 80
            h=nodi.append(dict(html=b['head'],x=x,y=y_head,w=W,h=hh,c=b['hc'],g=g,hlw=True))
            inner=''
            if b.get('pre'): inner+=f'<div style="margin:0 0 4px;font-weight:400">{b["pre"]}</div>'
            inner+=ul(b['items'])
            ex=(1 if b.get('pre') else 0)
            its=list(b['items'])
            if b.get('items2'):
                inner+=f'<div style="margin:8px 0 4px">{b["pre2"]}</div>'+ul(b['items2']); its+=b['items2']; ex+=1
            dh=box_h(its,W,ex)
            nodi.append(dict(html=inner,x=x,y=y_head+hh+40,w=W,h=dh,c=b['dc'],g=g,l=True))
            linee.append(dict(d=f'M960,{110+110} V{ybus} H{cx} V{y_head}',g=g))
            linee.append(dict(d=f'M{cx},{y_head+hh} V{y_head+hh+40}',g=g)); g+=1
    else:
        rA,rB=rows; gap=20; WAs=[480,800,480]; WB=int((1920-120-30)/2)
        dhA=max(box_h(b['items'],WAs[i]) for i,b in enumerate(rA)); hh=72
        yroot=96+hh+26+dhA+34  # radice sotto il blocco alto
        nodi[0].update(x=710,y=yroot,w=500,h=90)
        for i,b in enumerate(rA):
            WA=WAs[i]; x=60+sum(WAs[:i])+i*gap; cx=x+WA//2; dh=dhA
            yd=96; yh=yd+dh+26
            nodi.append(dict(html=b['head'],x=x,y=yh,w=WA,h=hh,c=b['hc'],g=g)); nodi.append(dict(html=ul(b['items']),x=x,y=yd,w=WA,h=dh,c=b['dc'],g=g,l=True))
            linee.append(dict(d=f'M960,{yroot} V{yroot-22} H{cx} V{yh+hh}',g=g)); linee.append(dict(d=f'M{cx},{yh} V{yd+dh}',g=g)); g+=1
        for i,b in enumerate(rB):
            x=60+i*(WB+30); cx=x+WB//2; items=b['items']; half=(len(items)+1)//2
            dh=max(box_h(items[:half],WB//2),box_h(items[half:],WB//2))
            yh=yroot+90+34; yd=yh+hh+26
            nodi.append(dict(html=b['head'],x=x,y=yh,w=WB,h=hh,c=b['hc'],g=g))
            inner='<div style="display:flex;gap:24px;width:100%"><div style="flex:1">'+ul(items[:half])+'</div><div style="flex:1">'+ul(items[half:])+'</div></div>'
            nodi.append(dict(html=inner,x=x,y=yd,w=WB,h=dh,c=b['dc'],g=g,l=True))
            mx=30 if i==0 else 1890; ex=710 if i==0 else 1210
            linee.append(dict(d=f'M{ex},{yroot+45} H{mx} V{yh+hh//2} H{x if i==0 else x+WB}',g=g)); linee.append(dict(d=f'M{cx},{yh+hh} V{yd}',g=g)); g+=1
        print('map2 fondo',yd+dh)
    return M['titolo'],nodi,linee,g
