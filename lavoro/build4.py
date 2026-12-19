# -*- coding: utf-8 -*-
from build3 import *
COL={'c':((255,220,198),(194,65,12)),'d':((220,238,251),(29,78,216)),'p':((255,243,191),(161,98,7)),'m':((221,243,228),(21,128,61)),'l':((235,227,247),(109,40,217))}
# nodi mappa: id: (x,y,w,h,testo,colore,dimensione)
MAPS={
1:dict(titolo="Come può essere definito il concetto di “lavoro”?",
 nodes={'N1':(810,300,300,92,'IL LAVORO','c',46),'N2':(300,500,1320,100,'l’attività umana che produce beni o servizi per soddisfare bisogni','p',38),
        'N3':(80,760,400,110,'manuale','m',42),'N4':(533,760,400,110,'intellettuale','m',42),'N5':(987,760,400,110,'dipendente','m',42),'N6':(1440,760,400,110,'autonomo','m',42)},
 edges=[('N1','N2','è','s'),('N2','N3','e può essere','s'),('N2','N4',None,None),('N2','N5',None,None),('N2','N6',None,None)],
 units=[("T","Come può essere definito il concetto di lavoro?"),("N1","Il lavoro è"),("N2","l'attività umana che produce beni o servizi per soddisfare bisogni."),("N3","E può essere: manuale,"),("N4","intellettuale,"),("N5","dipendente,"),("N6","autonomo.")]),
2:dict(titolo="Com’è cambiato il lavoro con la rivoluzione industriale?",
 nodes={'N0':(560,300,800,92,'CON LA RIVOLUZIONE INDUSTRIALE','c',44),'N1':(160,530,640,100,'il lavoro salariato','p',42),'N2':(1120,530,640,100,'la divisione del lavoro','p',42),
        'N3':(160,790,640,130,'retribuito con uno stipendio in denaro','m',40),'N4':(900,790,460,150,'velocità e maggiore produzione','m',38),'N5':(1400,790,440,150,'lavoro più faticoso e ripetitivo','l',38)},
 edges=[('N0','N1','si diffondono','s'),('N0','N2',None,None),('N1','N3','cioè','s'),('N2','N4','che garantisce','d'),('N2','N5','che comporta','d')],
 units=[("T","Com'è cambiato il lavoro con la rivoluzione industriale?"),("N0","Con la rivoluzione industriale si diffondono"),("N1","il lavoro salariato"),("N2","e la divisione del lavoro."),("N3","Il lavoro salariato è retribuito con uno stipendio in denaro."),("N4","La divisione del lavoro garantisce velocità e maggiore produzione,"),("N5","e comporta un lavoro più faticoso e ripetitivo.")]),
3:dict(titolo="Quali modelli di organizzazione del lavoro si diffondono tra l’Ottocento e il Novecento?",
 nodes={'N0':(280,320,1360,92,'I MODELLI DI PRODUZIONE TRA OTTOCENTO E NOVECENTO','c',42),'N1':(100,550,500,100,'il taylorismo','d',44),'N2':(710,550,500,100,'il fordismo','d',44),'N3':(1320,550,500,100,'il toyotismo','d',44),
        'C1':(100,790,500,150,'organizzazione scientifica del lavoro','m',38),'C2':(710,790,500,150,'catena di montaggio','m',38),'C3':(1320,790,500,170,'regolazione della produzione e coinvolgimento dei lavoratori','m',36)},
 edges=[('N0','N1','sono','s'),('N0','N2',None,None),('N0','N3',None,None),('N1','C1',None,None),('N2','C2',None,None),('N3','C3',None,None)],
 units=[("T","Quali modelli di organizzazione del lavoro si diffondono tra l'Ottocento e il Novecento?"),("N0","I modelli di produzione tra Ottocento e Novecento sono:"),("N1","il taylorismo,"),("C1","cioè l'organizzazione scientifica del lavoro;"),("N2","il fordismo,"),("C2","cioè la catena di montaggio;"),("N3","il toyotismo,"),("C3","cioè la regolazione della produzione e il coinvolgimento dei lavoratori.")]),
4:dict(titolo="Come si sviluppa il mondo del lavoro dalla seconda metà del XX secolo?",
 nodes={'N0':(600,300,720,92,'LA SOCIETÀ POSTINDUSTRIALE','c',44),'N1':(80,520,520,140,'prevalenza di impiegati nel settore terziario','p',38),'N2':(680,520,520,140,'innovazione e digitalizzazione del lavoro','p',38),'N3':(1300,520,540,140,'nuove trasformazioni in corso','l',40),
        'C1':(80,780,520,140,'quello della fornitura di servizi','m',38),'C2a':(640,780,280,190,'lo sviluppo dell’industria 4.0','m',36),'C2b':(950,780,280,190,'la diffusione dello smart working','m',36),
        'C3a':(1240,780,290,190,'il passaggio all’industria 5.0','m',34),'C3b':(1550,780,290,190,'la ricerca di una produzione sostenibile','m',34)},
 edges=[('N0','N1','è caratterizzata da','d'),('N0','N2',None,None),('N0','N3','comporta','d'),('N1','C1','cioè','s'),('N2','C2a','che ha favorito','s'),('N2','C2b',None,None),('N3','C3a','come','s'),('N3','C3b',None,None)],
 units=[("T","Come si sviluppa il mondo del lavoro dalla seconda metà del ventesimo secolo?"),("N0","La società postindustriale è caratterizzata da"),("N1","prevalenza di impiegati nel settore terziario,"),("C1","cioè quello della fornitura di servizi,"),("N2","e da innovazione e digitalizzazione del lavoro,"),("C2a","che ha favorito lo sviluppo dell'Industria quattro punto zero"),("C2b","e la diffusione dello smart working."),("N3","Comporta nuove trasformazioni in corso:"),("C3a","il passaggio all'Industria cinque punto zero"),("C3b","e la ricerca di una produzione sostenibile.")])}
def map_base(page,title):
    im,_=base_white('Mappa concettuale',None,page); d=ImageDraw.Draw(im)
    f=F('bri',46); y=190
    for l in wrap(d,title,f,1700)[:2]: d.text((80,y),l,font=f,fill=BLUE); y+=54
    # legenda in alto a destra
    x=1840; items=[('c','concetto centrale'),('d','date e sequenze'),('p','parole chiave'),('m','esempi e opere'),('l','conseguenze')]
    ff=F('semi',22); 
    for k,t in reversed(items):
        w=d.textlength(t,font=ff); x-=w; d.text((x,50),t,font=ff,fill=NAVY); x-=34
        d.rounded_rectangle((x,52,x+26,72),5,fill=COL[k][0],outline=COL[k][1],width=3); x-=26
    return im
def node_layer(n,hl=False):
    x,y,w,h,t,c,fs=n
    im=new('t'); d=ImageDraw.Draw(im); fill,line=COL[c]
    if hl: d.rounded_rectangle((x-10,y-10,x+w+10,y+h+10),22,fill=YEL)
    d.rounded_rectangle((x,y,x+w,y+h),16,fill=fill,outline=line,width=5)
    f=F('bri' if c=='c' else 'semi',fs); lines=wrap(d,t,f,w-40); th=len(lines)*int(fs*1.3); yy=y+(h-th)//2
    for l in lines:
        tw=d.textlength(l,font=f); d.text((x+(w-tw)/2,yy),l,font=f,fill=NAVY); yy+=int(fs*1.3)
    return im
def edge_layer(a,b,label,mode,N=None,edges=None):
    ax,ay,aw,ah=a[:4]; bx,by,bw,bh=b[:4]
    x0,y0=ax+aw/2,ay+ah; x1,y1=bx+bw/2,by
    # ym comune a tutti i figli dello stesso padre
    tops=[N[bb][1] for aa,bb,_,_ in edges if N[aa] is a]
    ym=y0+(min(tops)-y0)*0.5
    im=new('t'); d=ImageDraw.Draw(im); col=NAVY+(255,)
    if abs(x1-x0)<2: d.line((x0,y0,x0,y1-26),fill=col,width=6)
    else:
        d.line((x0,y0,x0,ym),fill=col,width=6); d.line((x0-3,ym,x1+3,ym),fill=col,width=6); d.line((x1,ym,x1,y1-26),fill=col,width=6)
    L=26; d.polygon([(x1,y1-2),(x1-14,y1-2-L),(x1+14,y1-2-L)],fill=col)
    if label:
        f=F('med',34); w=d.textlength(label,font=f)
        if mode=='s' and ym-y0>=80: cx,cy=x0,(y0+ym)/2
        elif mode=='s': cx,cy=x0+16+w/2+12,(y0+ym)/2
        else: cx,cy=x1,ym
        d.rounded_rectangle((cx-w/2-12,cy-25,cx+w/2+12,cy+25),8,fill=(255,255,255,255)); d.text((cx-w/2,cy-22),label,font=f,fill=NAVY)
    return im
def build_map(k,page):
    M=MAPS[k]; name='A%d_MAPPA'%k; assert ''.join(u for _,u in M['units']).replace(' ','')==VT[name].replace(' ',''), (k,''.join(u for _,u in M['units']))
    ts,d=unit_times(name,[u for _,u in M['units']]); v=prep_voice(name)
    base=map_base(page,M['titolo']); bp=WD+'png/map%d_base.png'%k; base.save(bp)
    N=M['nodes']; ov=[]; HOLD=4.0
    tmap={uid:HEAD_OFF+ts[i] for i,(uid,_) in enumerate(M['units'])}
    tend={uid:(HEAD_OFF+(ts[i+1] if i+1<len(ts) else d)) for i,(uid,_) in enumerate(M['units'])}
    for uid,(x,y,w,h,t,c,fs) in N.items():
        t0=tmap[uid]-0.15; 
        # archi che portano a questo nodo
        for (a,b,lab,lp) in M['edges']:
            if b==uid: ov.append((edge_layer(N[a],N[b],lab,lp,N,M['edges']),t0-0.1 if False else max(0.3,t0-0.1),None,0.3))
        ov.append((node_layer(N[uid],False),t0,None,0.35))
        ov.append((node_layer(N[uid],True),max(t0,tmap[uid]),tend[uid]+0.1,0.15))
    D=HEAD_OFF+d+0.6+HOLD; out=WD+'clips/c_map%d.mkv'%k
    ttl=dlayer(lambda im,dd: None)
    a,_=head_audio('trans')
    scene(out,D,'white',[(bp,0,None,0)]+ov,audio=a+[(v,HEAD_OFF,1.0,30)],fade_in=0.35,fade_out=0.35)
    # per PDF mappe: immagine finale
    fin=Image.open(bp).convert('RGBA')
    for uid in N:
        pass
    for (a_,b_,lab,lp) in M['edges']: fin.alpha_composite(edge_layer(N[a_],N[b_],lab,lp,N,M['edges']))
    for uid in N: fin.alpha_composite(node_layer(N[uid],False))
    fin.convert('RGB').save(WD+'png/map%d_final.png'%k)
    return out,D
# ---------------- pillola / ripasso / glossario / compiti
def card_dark(im,x,y,w,text,hl,fs=42,fill=None):
    d=ImageDraw.Draw(im); f=F('med',fs); lines=wrap(d,text,f,w-90); h=len(lines)*int(fs*1.3)+40
    shadow(im,(x,y,x+w,y+h),20,16,(0,8),90); d=ImageDraw.Draw(im)
    d.rounded_rectangle((x,y,x+w,y+h),20,fill=fill or ((255,255,255,245) if hl else (255,255,255,70)),outline=YEL if hl else (255,255,255,90),width=7 if hl else 2)
    if hl: d.ellipse((x+24,y+h//2-11,x+46,y+h//2+11),fill=YEL)
    for i,l in enumerate(lines): d.text((x+64,y+20+i*int(fs*1.3)),l,font=f,fill=NAVY if hl else (235,240,250))
    return h
def build_pillola(k):
    name='A%d_PILLOLA'%k; S=sents(name); lines=spec.PILLOLE[k]
    mp={1:[0,1,2,3,4,4],2:[0,1,2,3,4],3:[0,1,2,3,4],4:[0,1,2,3,4]}[k]; assert len(mp)==len(S),(k,len(S))
    ts,d=unit_times(name,S); v=prep_voice(name); a,off=head_audio('repaso'); off=max(off,2.9)
    D=off+d+1.2; out=WD+'clips/c_pill%d.mkv'%k
    ys=[];yy=300
    # posizioni (altezza calcolata)
    probe=new('t'); 
    for l in lines: ys.append(yy); yy+=card_dark(probe,160,yy,1600,l,False)+26
    def hdr(im,dd):
        dd.rounded_rectangle((160,100,500,152),26,fill=YEL); dd.text((184,108),'PILLOLA DI RIPASSO',font=F('bold',28),fill=NAVY)
        dd.text((160,170),'Argomento %d · %s'%(k,spec.ARGS_TITOLO[k-1]),font=F('bri',56),fill=WHITE)
    ov=[(dlayer(hdr),0.6,None,0.4)]
    for i,l in enumerate(lines):
        t_first=min(off+ts[j] for j in range(len(S)) if mp[j]==i); t_next=min([off+ts[j] for j in range(len(S)) if mp[j]==i+1] or [D])
        ov.append((dlayer(lambda im,dd,i=i,l=l: card_dark(im,160,ys[i],1600,l,False)),t_first-0.1,None,0.3))
        ov.append((dlayer(lambda im,dd,i=i,l=l: card_dark(im,160,ys[i],1600,l,True)),t_first,t_next,0.15))
    scene(out,D,'dark',ov,audio=a+[(v,off,1.0,30)],fade_in=0.35,fade_out=0.35)
    return out,D
def build_listscene(name,head,items,out,hl_style='card',extra_title=None):
    """schede con elenco che si accende con la voce (ripasso finale)"""
    S=sents(name); ts,d=unit_times(name,S); v=prep_voice(name); a,_=head_audio('trans'); D=HEAD_OFF+d+1.2
    ys=[];yy=320;probe=new('t')
    for l in items: ys.append(yy); yy+=card_dark(probe,160,yy,1600,l,False)+30
    def hdr(im,dd):
        dd.rounded_rectangle((160,100,430,152),26,fill=YEL); dd.text((184,108),head,font=F('bold',28),fill=NAVY)
        dd.text((160,170),extra_title,font=F('bri',66),fill=WHITE)
    ov=[(dlayer(hdr),0.4,None,0.4)]
    for i,l in enumerate(items):
        t0=HEAD_OFF+ts[i+1]; t1=HEAD_OFF+(ts[i+2] if i+2<len(ts) else d+1)
        ov.append((dlayer(lambda im,dd,i=i,l=l: card_dark(im,160,ys[i],1600,l,False)),t0-0.1,None,0.3))
        ov.append((dlayer(lambda im,dd,i=i,l=l: card_dark(im,160,ys[i],1600,l,True)),t0,t1,0.15))
    scene(out,D,'dark',ov,audio=a+[(v,HEAD_OFF,1.0,30)],fade_in=0.35,fade_out=0.35); return out,D
def build_ripasso():
    return build_listscene('RIPASSO','RIPASSO FINALE',spec.RIPASSO,WD+'clips/c_ripasso.mkv',extra_title='Ripasso argomento per argomento')
def build_gloss():
    S=sents('GLOSSARIO'); ts,d=unit_times('GLOSSARIO',S); v=prep_voice('GLOSSARIO'); a,_=head_audio('trans'); D=HEAD_OFF+d+1.2
    ov=[];ui=1
    terms=[t for p in spec.GLOSS for t in p]; assert len(terms)==len(S)-1,(len(terms),len(S))
    def hdr(im,dd):
        dd.rounded_rectangle((160,100,380,152),26,fill=YEL); dd.text((184,108),'GLOSSARIO',font=F('bold',28),fill=NAVY)
    ov.append((dlayer(hdr),0.4,None,0.4)); idx=0
    for pi,page in enumerate(spec.GLOSS):
        ys=[];yy=230;probe=new('t')
        txt=[('%s: %s'%(t,df)) for t,df in page]
        for l in txt: ys.append(yy); yy+=card_dark(probe,160,yy,1600,l,False,fs=40)+22
        p0=HEAD_OFF+ts[idx+1]-0.2; p1=HEAD_OFF+(ts[idx+len(page)+1] if idx+len(page)+1<len(ts) else d+1)-0.2
        for j,l in enumerate(txt):
            t0=HEAD_OFF+ts[idx+1+j]; t1=HEAD_OFF+(ts[idx+2+j] if idx+2+j<len(ts) else d+1)
            ov.append((dlayer(lambda im,dd,j=j,l=l: card_dark(im,160,ys[j],1600,l,False,fs=40)),t0-0.1,p1,0.3))
            ov.append((dlayer(lambda im,dd,j=j,l=l: card_dark(im,160,ys[j],1600,l,True,fs=40)),t0,t1,0.15))
        idx+=len(page)
    out=WD+'clips/c_gloss.mkv'
    scene(out,D,'dark',ov,audio=a+[(v,HEAD_OFF,1.0,30)],fade_in=0.35,fade_out=0.35); return out,D
def build_compiti_intro():
    D=0.5+dur(snd('titolo'))+0.5; out=WD+'clips/c_compiti_intro.mkv'
    def t(im,dd):
        f=F('bri',150); w=dd.textlength('Compiti',font=f); dd.text((960-w/2,380),'Compiti',font=f,fill=WHITE); dd.rounded_rectangle((960-90,560,960+90,570),5,fill=YEL)
    a,_=head_audio('titolo'); scene(out,D,'dark',[(dlayer(t),0.6,None,0.5)],audio=a,fade_in=0.35,fade_out=0.3); return out,D
def build_compiti():
    S=[x for x in re.split(r'(?<=\?)\s+',VT['COMPITI'].strip()) if x]; assert len(S)==4,len(S)
    ts,d=unit_times('COMPITI',S); v=prep_voice('COMPITI'); a,_=head_audio('trans'); D=HEAD_OFF+d+1.0
    ys=[];yy=140;probe=new('t')
    for l in spec.COMPITI: ys.append(yy); yy+=card_dark(probe,120,yy,1680,l,False,fs=36)+24
    assert yy<1050,yy
    ov=[]
    for i,l in enumerate(spec.COMPITI):
        t0=HEAD_OFF+ts[i]; t1=HEAD_OFF+(ts[i+1] if i+1<4 else d+1)
        ov.append((dlayer(lambda im,dd,i=i,l=l: card_dark(im,120,ys[i],1680,'%d. %s'%(i+1,l),False,fs=36)),max(0.3,t0-0.2),None,0.3))
        ov.append((dlayer(lambda im,dd,i=i,l=l: card_dark(im,120,ys[i],1680,'%d. %s'%(i+1,l),True,fs=36)),t0,t1,0.15))
    out=WD+'clips/c_compiti.mkv'
    scene(out,D,'dark',ov,audio=a+[(v,HEAD_OFF,1.0,30)],fade_in=0.35,fade_out=0.3); return out,D
def build_compiti_fine():
    v=prep_voice('COMPITI_FINE'); w,d,real=voice('COMPITI_FINE'); a,_=head_audio('trans'); D=HEAD_OFF+d+1.5
    def t(im,dd):
        f=F('bri',70); y=380
        for l in wrap(dd,'Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.',f,1500): 
            w_=dd.textlength(l,font=f); dd.text((960-w_/2,y),l,font=f,fill=WHITE); y+=88
    out=WD+'clips/c_compiti_fine.mkv'
    scene(out,D,'dark',[(dlayer(t),HEAD_OFF,None,0.4)],audio=a+[(v,HEAD_OFF,1.0,30)],fade_in=0.35,fade_out=0.4); return out,D
