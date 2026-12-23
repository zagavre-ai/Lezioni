# -*- coding: utf-8 -*-
import json,os,re,subprocess,sys
sys.path.insert(0,'/work/build')
from contenuti import *
from voci import *
from scene import *
from mappe import costruisci
from quiz import Q
PL=json.load(open('/work/out/pagine.json'))
W='/work/out'
ANNI={'milleseicentodieci':'1610','milleseicentotrentatré':'1633','milleseicentotrenta':'1630','milleseicentoventitré':'1623','milleseicentoventicinque':'1625','milleseicentosessanta':'1660','milleseicentottantotto':'1688'}
def schermo(t):
    for k,v in ANNI.items(): t=t.replace(k,v)
    return t
IMGA={1:["W:IMG_T1_colonnato","W:IMG_T1_chiaroscuro","W:IMG_T1_satelliti"],2:["s04_0","s04_1","s03_0"],3:["W:IMG_T3_gentiluomo","s05_0","s05_1"],4:["W:IMG_T4_guardinfante","s07_0","s07_1"],
5:["s08_2","s09_2","s10_2"],6:["s12_2","s12_3","s13_0"],7:["s13_1","s14_2","s15_2"],8:["s16_3","s17_2"],9:["s18_2","s19_2","W:IMG_T9_gorgiera"],10:["s20_2","s20_3"]}
def ip(n):
    if n.startswith('W:'):
        p=f'/work/vox_img/{n[2:]}.png'
        if not os.path.exists(p):
            sys.path.insert(0,'/work/build'); import prof; prof.mk_segnaposto(p,n[2:])
        return p
    return f'/work/imgp/{n}.png'
def pezzi():
    P=[]; add=lambda **k:P.append(k)
    sig='/home/user/sc/scambio/caputi/sigle/Sigla_Ideazione_progettazione_moda_15s.mp4'
    add(nome='sigla',file=sig,dur=15.0,tipo='sigla')
    # copertina
    d=dur('A0_BENVENUTO'); tot=1.0+d+2.5
    fig=ip('W:IMG_COVER_barocco')
    cfg=dict(tipo='cover',materia=MATERIA,titolo=TITOLO,sub=SIGLA,fig=fig,argomenti=[a['titolo'] for a in ARG],t_lista=3.0)
    cfg['argomenti']=[a['titolo'] for a in ARG]
    vp,_=vox('A0_BENVENUTO')
    add(nome='cover',file=fai('cover',cfg,tot,[(1.0,vp,1.0,'voce')],workers=3),dur=tot,tipo='cover',voci=['A0_BENVENUTO'])
    for a in ARG:
        n=a['n']; dopo=PL[f'dopo{n}']; q=dopo-1; pi=dopo-2; mp=dopo-3 if a['mappa'] else None; ap=(mp if mp else pi)-1
        # titolo
        cfg=dict(tipo='titolo',dark=True,titolo=a['titolo'],materia=MATERIA)
        add(nome=f'T{n}',file=fai(f'T{n}',cfg,4.7,[(0,SUONI+'titolo.wav',1.0,'suono')]),dur=4.7,tipo='titolo',n=n)
        # prof
        add(nome=f'D{n}',file=f'{W}/pz/prof{n}.mp4',dur=P_dur(n),tipo='prof',n=n)
        # approfondimento
        nv=f'A{n}_APPROF'; fr=frasi(VOCI[nv]); tm,dv=tempi_frasi(nv); lead=0.8; tot=lead+dv+1.2
        cfg=dict(tipo='approf',titolo=a['titolo'],kicker='APPROFONDIMENTO',pagina=ap,materia=MATERIA,frasi=[schermo(x) for x in fr],tempi=[round(x+lead,3) for x in tm],total=tot,imgs=[ip(i) for i in IMGA[n]])
        vp,_=vox(nv)
        add(nome=f'A{n}',file=fai(f'A{n}',cfg,tot,[(lead,vp,1.0,'voce')]),dur=tot,tipo='approf',n=n,voci=[nv])
        # mappa
        if a['mappa']:
            mn=f'MT{n}_MAPPA'; titolo,nodi,linee,g=costruisci(a['mappa'])
            for nd in nodi:
                if nd['w']==0: pass
            tm,dv=tempi_frasi(mn); lead=0.8; tot=lead+dv+4.0
            cfg=dict(tipo='mappa',titolo=titolo,kicker='MAPPA · '+titolo.upper(),pagina=mp,materia=MATERIA,nodi=nodi,linee=linee,tempi=[round(x+lead,3) for x in tm],fine_voce=lead+dv)
            vp,_=vox(mn)
            add(nome=f'M{n}',file=fai(f'M{n}',cfg,tot,[(lead,vp,1.0,'voce')]),dur=tot,tipo='mappa',n=n,voci=[mn])
        # pillola
        rn=f'R{n}_PILLOLA'; fr=frasi(VOCI[rn]); tm,dv=tempi_frasi(rn); lead=1.4; tot=lead+dv+1.8
        cfg=dict(tipo='pillola',dark=True,titolo='Ripasso · '+a['titolo'],kicker='RIPASSO RAPIDO',pagina=pi,materia=MATERIA,linee=[schermo(x) for x in fr],tempi=[round(x+lead,3) for x in tm],passo=int(min(130,720/len(fr))))
        vp,_=vox(rn)
        add(nome=f'R{n}',file=fai(f'R{n}',cfg,tot,[(0,SUONI+'repaso.wav',1.0,'suono'),(lead,vp,1.0,'voce')]),dur=tot,tipo='pillola',n=n,voci=[rn])
        # quiz
        cfg=dict(tipo='quiz',dark=True,titolo='Quiz',sub='5 domande · per continuare serve almeno l\'80%',argomento=a['titolo'])
        add(nome=f'Q{n}',file=fai(f'Q{n}',cfg,3.6,[(0.5,SUONI+'quiz.wav',1.0,'suono')]),dur=3.6,tipo='quiz',n=n)
    # glossario (due schermate)
    for k,(nome,vs) in enumerate([('GLOSS_1',GLOSS[:6]),('GLOSS_2',GLOSS[6:])]):
        fr=frasi(VOCI[nome]); tm,dv=tempi_frasi(nome); lead=0.8; off=1 if k==0 else 0; tot=lead+dv+1.2
        cfg=dict(tipo='glossario',titolo='Glossario',pag=f'{k+1} di 2',pagina=PL['glossario']+k*0,materia=MATERIA,voci=vs,tempi=[round(x+lead,3) for x in tm[off:]])
        vp,_=vox(nome)
        add(nome=f'G{k+1}',file=fai(f'G{k+1}',cfg,tot,[(lead,vp,1.0,'voce')]),dur=tot,tipo='glossario',voci=[nome])
    # ripasso finale
    R=[]
    for k,nome in enumerate(['RIPASSO_1','RIPASSO_2']):
        fr=frasi(VOCI[nome]); tm,dv=tempi_frasi(nome); lead=1.4; off=1 if k==0 else 0; tot=lead+dv+1.8
        linee=[schermo(re.sub(r'^(Uno|Due|Tre|Quattro|Cinque|Sei|Sette|Otto|Nove|Dieci): ','',x)) for x in fr[off:]]
        linee=[x[0].upper()+x[1:] for x in linee]
        cfg=dict(tipo='pillola',dark=True,titolo='Ripasso finale',kicker='RIPASSO FINALE',pagina=PL['ripasso'],materia=MATERIA,linee=linee,tempi=[round(x+lead,3) for x in tm[off:]],passo=135)
        vp,_=vox(nome)
        aud=[(lead,vp,1.0,'voce')]+([(0,SUONI+'repaso.wav',1.0,'suono')] if k==0 else [])
        add(nome=f'RF{k+1}',file=fai(f'RF{k+1}',cfg,tot,aud),dur=tot,tipo='ripasso',voci=[nome])
    # mappa finale
    titolo,nodi,linee,g=costruisci(2); mn='MFIN_MAPPA'; tm,dv=tempi_frasi(mn); lead=0.8; tot=lead+dv+4.0
    cfg=dict(tipo='mappa',titolo=titolo,kicker='MAPPA DELLA LEZIONE · '+titolo.upper(),pagina=PL['mappafinale'],materia=MATERIA,nodi=nodi,linee=linee,tempi=[round(x+lead,3) for x in tm],fine_voce=lead+dv)
    vp,_=vox(mn); add(nome='MF',file=fai('MF',cfg,tot,[(lead,vp,1.0,'voce')]),dur=tot,tipo='mappa',voci=[mn])
    # verifica di sbarramento
    cfg=dict(tipo='quiz',dark=True,titolo='Verifica di sbarramento',sub='6 domande · per continuare serve almeno l\'80%',argomento=TITOLO)
    add(nome='V',file=fai('V',cfg,4.5,[(0.5,SUONI+'quiz.wav',1.0,'suono')]),dur=4.5,tipo='verifica')
    # sigla finale
    add(nome='sigla_fin',file='/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4',dur=5.0,tipo='sigla_finale')
    # compiti: intro + compiti
    cfg=dict(tipo='titolo',dark=True,titolo='Compiti',materia=MATERIA)
    add(nome='CI',file=fai('CI',cfg,3.5,[(0,SUONI+'titolo.wav',1.0,'suono')]),dur=3.5,tipo='compiti_intro')
    fr=frasi(VOCI['COMPITI']); tm,dv=tempi_frasi('COMPITI'); lead=0.6; tot=lead+dv+3.0
    dom=[re.sub(r'^(Prima|Seconda|Terza|Quarta|Quinta) domanda: ','',x) for x in fr[2:7]]
    cfg=dict(tipo='compiti',materia=MATERIA,pagina=PL['compiti'],voci=dom,tempi=[round(x+lead,3) for x in tm[2:7]],fin='Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.',tempi_fin=round(tm[7]+lead,3))
    vp,_=vox('COMPITI'); add(nome='C',file=fai('C',cfg,tot,[(lead,vp,1.0,'voce')]),dur=tot,tipo='compiti',voci=['COMPITI'])
    return P
def P_dur(n):
    j=json.load(open('/work/build/piani.json')); return j[str(n)]['dur']
if __name__=='__main__':
    P=pezzi(); json.dump(P,open(W+'/pezzi.json','w'),indent=1)
    print(len(P),'pezzi; durata totale %.1f min'%(sum(p['dur'] for p in P)/60))
