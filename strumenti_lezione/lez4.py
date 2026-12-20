from lez3 import *
GLOSS=[('Psicologia ambientale','disciplina che studia le relazioni tra le persone e i contesti in cui vivono.'),
('Mappe cognitive','modelli mentali che permettono di orientarsi e muoversi nello spazio quotidiano.'),
('Place identity (identità di luogo)','l’attaccamento affettivo a un territorio contribuisce a definire l’identità personale.'),
('Società dei consumi','modello socio-economico basato sull’acquisto generalizzato di beni superflui.'),
('Spot','breve messaggio pubblicitario di pochi secondi.'),
('Carosello','lo spazio della televisione italiana che univa lo spettacolo alla comunicazione commerciale.'),
('Profilazione dei dati','analisi dei comportamenti degli utenti, regolata dalle normative per evitare abusi di marketing.'),
('Sviluppo sostenibile','modello che soddisfa i bisogni attuali senza compromettere le generazioni future.'),
('Economia circolare','sistema che riduce gli sprechi reinserendo gli scarti nei cicli produttivi.'),
('Le quattro R','riduzione, riutilizzo, riciclo, recupero.')]
def glossario():
    fr,d=frasi_tempi('GLOSS');dur=1.0+d+0.7;layers=[];p,_=voce('GLOSS')
    for pg,(a,b) in enumerate([(0,4),(4,7),(7,10)]):
        items=[f'**{t}:** {x}' for t,x in GLOSS[a:b]]
        base,lits,_=lista('GLOSSARIO','Parole da ricordare'+('' if pg==0 else f' ({pg+1})'),items,sz=36,y0=300,gap=14)
        t0=0.2 if pg==0 else 1.0+fr[min(1+a,len(fr)-1)]-0.5
        t1=(1.0+fr[min(1+b,len(fr)-1)]-0.5) if pg<2 else None
        layers.append(L(save(base,f'gl_b{pg}'),t0,t1,fi=0.5))
        for i,li in enumerate(lits):
            j=min(1+a+i,len(fr)-1);ta=1.0+fr[j];tb=(1.0+fr[j+1]) if j+1<len(fr) else None
            layers.append(L(save(li,f'gl_{pg}_{i}'),ta,tb,fi=0.3))
    aud=[dict(path=SUONI+'repaso.wav',t0=0.1,db=-5),dict(path=p,t0=1.0,db=gain(p))]
    pref=nome_pref('GLOSS');render_scene(pref,dur,bgvideo=BG,layers=layers,audios=aud,dip='0x0B1530');aggiungi('GLOSS',pref,dur)
RFI={1:['Humboldt e l’intima connessione tra natura e vita interiore','Gestalt e cognitivismo; primi studi sugli ospedali (1958)','Salute, urbanistica, lavoro e scuola'],
2:['Seconda metà del Novecento, paesi occidentali','Crescita economica, urbanizzazione, produttività industriale','Dalle necessità al superfluo'],
3:['Spot americani degli anni Trenta e modello europeo','Carosello: spettacolo e comunicazione commerciale','Persuasione e scelte dei consumatori'],
4:['Modello classico: sfruttamento delle risorse e rifiuti','Sviluppo sostenibile ed economia circolare','Le quattro R: riduzione, riutilizzo, riciclo, recupero']}
def ripasso_fin(n):
    voce_n=f'RF{n}';fr,d=frasi_tempi(voce_n);dur=1.0+d+0.6
    base,lits,_=lista('RIPASSO FINALE',ARG[n-1],RFI[n],sz=44,y0=360)
    layers=[L(save(base,f'rf{n}_b'),0.2,fi=0.5)];p,_=voce(voce_n)
    for i,li in enumerate(lits):
        ta=1.0+d*i/3;tb=1.0+d*(i+1)/3 if i<2 else None
        layers.append(L(save(li,f'rf{n}_{i}'),ta,tb,fi=0.3))
    snd=dict(path=SUONI+'repaso.wav',t0=0.1,db=-5) if n==1 else dict(path=SUONI+'trans.wav',t0=0.0,db=-9,af=',afade=t=out:st=0.25:d=0.6')
    aud=[snd,dict(path=p,t0=1.0,db=gain(p))]
    pref=nome_pref(f'RF{n}');render_scene(pref,dur,bgvideo=BG,layers=layers,audios=aud,dip='0x0B1530');aggiungi(f'RF{n}',pref,dur)
def verifica():
    p,_=voce('VERIFICA');d=dur_of(p);dur=2.6+d+1.0
    im=blue_head('VERIFICA FINALE','Verifica di sbarramento');dr=ImageDraw.Draw(im)
    dr.text((160,520),'10 domande',font=F('titolo',150),fill=BIANCO);dr.text((160,720),'Per continuare serve almeno l’80% di risposte corrette.',font=F('semi',48),fill=(220,230,250))
    pref=nome_pref('VER');render_scene(pref,dur,bgvideo=BG,layers=[L(save(im,'ver'),0,fi=0.4)],audios=[dict(path=SUONI+'quiz.wav',t0=0.5,db=-3),dict(path=p,t0=2.6,db=gain(p))],dip='0x0B1530',fin=0.4)
    aggiungi('VER',pref,dur)
def sigla_finale():
    pref=nome_pref('SIGFIN');d=da_video(pref,'/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4')
    run(['ffmpeg','-v','error','-y','-i',SUONI+'finale.wav','-af',f'aresample=48000,aformat=channel_layouts=mono,volume=-6dB,apad=whole_dur={d:.3f},atrim=0:{d:.3f}','-c:a','pcm_s16le',pref+'.wav'])
    aggiungi('SIGFIN',pref,d)
COMPITI=['Che cos’è la psicologia ambientale, quali sono le sue origini storiche e teoriche, e in quali ambiti concreti (come l’urbanistica, i luoghi di lavoro e gli spazi scolastici) viene applicata per migliorare il benessere delle persone?',
'In quale contesto storico si afferma la società dei consumi nei paesi occidentali e quali fattori economici e sociali hanno favorito questo fenomeno?',
'Come si è sviluppato il ruolo persuasivo della pubblicità dagli anni Trenta negli Stati Uniti fino al modello televisivo europeo e al fenomeno italiano di Carosello, e attraverso quali strategie la pubblicità influenza i bisogni e le scelte d’acquisto dei consumatori?',
'Quali sono i limiti ambientali del modello economico classico di consumo e in che modo i concetti di sviluppo sostenibile ed economia circolare (basata sulle quattro “R”) propongono una soluzione alternativa?']
def compiti():
    im=blue_head('COMPITI');dr=ImageDraw.Draw(im);dr.text((160,420),'Compiti',font=F('titolo',170),fill=BIANCO);dr.rectangle((160,640,420,652),fill=GIALLO)
    pref=nome_pref('COMPINTRO');render_scene(pref,3.3,bgvideo=BG,layers=[L(save(im,'compintro'),0,fi=0.4)],audios=[dict(path=SUONI+'repaso.wav',t0=0.5,db=-4)],dip='0x0B1530',fin=0.4,fout=0.4);aggiungi('COMPINTRO',pref,3.3)
    fr,d=frasi_tempi('COMPITI');p,_=voce('COMPITI');dur=1.0+d+1.5;layers=[]
    for pg,(a,b) in enumerate([(0,2),(2,4)]):
        items=[f'**Compito {a+i+1}.** {COMPITI[a+i]}' for i in range(b-a)]
        if pg==1:items.append('**Svolgi i compiti qui sotto e premi Consegna:** arrivano al docente nel tuo quaderno dei compiti.')
        base,lits,_=lista('COMPITI','Svolgi i compiti',items,sz=34,y0=300,gap=20)
        sw=fr[min(4,len(fr)-1)]
        t0=0.2 if pg==0 else 1.0+sw-0.6;t1=(1.0+sw-0.6) if pg==0 else None
        layers.append(L(save(base,f'cp_b{pg}'),t0,t1,fi=0.5))
        for i,li in enumerate(lits):
            k=min((a+i)*2 if i<2 else 8,len(fr)-1);ta=1.0+fr[k]
            tb=(1.0+fr[k+2]) if i<2 and k+2<len(fr) else (1.0+fr[8] if i<2 and 8<len(fr) else None)
            layers.append(L(save(li,f'cp_{pg}_{i}'),ta,tb,fi=0.3))
    aud=[dict(path=p,t0=1.0,db=gain(p))]
    pref=nome_pref('COMPITI');render_scene(pref,dur,bgvideo=BG,layers=layers,audios=aud,dip='0x0B1530',fin=0.3);aggiungi('COMPITI',pref,dur)
