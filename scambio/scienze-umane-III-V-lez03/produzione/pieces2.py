import sys; sys.path.insert(0,'/home/user/lav/build')
from core import *
import anim, lez, voci
from prof import PAGE
T0=0.7; TAIL=1.5
APP={
1:("Gli ultimi cacciatori-raccoglitori",[
 ("Poche migliaia","Oggi i cacciatori-raccoglitori superstiti sono poche migliaia in tutto il mondo.",1),
 ("Inuit","Vivono tra i ghiacci, vicino al polo nord.",2),
 ("Pigmei","Abitano la foresta equatoriale.",3),
 ("Boscimani e aborigeni","I boscimani vivono nei deserti africani; gli aborigeni australiani, come gli aranda, in Australia.",4),
 ("Un rischio","Perfetto adattamento a condizioni estreme, ma rischio di estinzione e di assimilazione culturale.",5),
 ("Radcliffe-Brown","Osservazione partecipante e ricerca sul campo a lungo termine: isole Andamane e Australia.",7)]),
2:("Gli allevatori di oggi",[
 ("Popoli allevatori","Tuareg, masai, sami e allevatori di cammelli al-Murrah.",1),
 ("Il bestiame","Principale fonte di sostentamento e simbolo supremo di prestigio sociale.",2),
 ("Società patriarcali","Basate sulla parentela e prive di un'autorità centrale.",3),
 ("Instabili e conflittuali","Per la gestione dei confini e i furti di bestiame.",4),
 ("Le sfide di oggi","Perdita delle terre da allevamento e confini geopolitici moderni, spesso instabili.",5)]),
3:("Dalla Mezzaluna fertile al mondo",[
 ("Il clima","La temperatura si alza dopo l'ultima glaciazione e si diffondono i cereali selvatici.",1),
 ("La popolazione","Aumenta e servono nuove fonti di cibo.",2),
 ("Gli strumenti","Pietra levigata: falcetti e mortai per raccogliere e lavorare i chicchi.",3),
 ("La Mezzaluna fertile","Primi insediamenti stabili: Gerico e Çatal Hüyük.",4),
 ("Altre aree","Cina, America centrale e meridionale, America settentrionale.",5),
 ("Una svolta epocale","Vere Gordon Childe: un processo lungo, complesso e graduale.",6)]),
4:("Dall'industria 4.0 alla 5.0",[
 ("Industria 4.0","Digitalizzazione, interconnessione tra uomo e macchina (internet delle cose), analisi dei big data e stampa tridimensionale.",1),
 ("Industria 5.0","Paradigma promosso dalla Commissione Europea: rimette al centro il benessere del lavoratore, la resilienza e la sostenibilità ambientale.",2),
 ("Un'alleanza","Creatività umana, sostenibilità e nuove tecnologie non devono essere nemici, ma collanti tra loro.",3)]),
}
def approf(n,last=False):
    title,tl=APP[n]; nm=f'A{n}_APPROF'; text=voci.V[nm]
    st,d=sent_times(nm,text); total=T0+d+TAIL
    tiles=[dict(h=h,t=t,at=round(T0+st[min(si,len(st)-1)],2)) for h,t,si in tl]
    tiles[0]['at']=round(T0+st[min(tl[0][2]-1,len(st)-1)],2) if tl[0][2]>0 else tiles[0]['at']
    cols=3 if len(tiles)>3 else len(tiles)
    sp=dict(type='tiles',kick=f"APPROFONDIMENTO · {lez.KICK[n-1].split(' · ')[1]}",title=title,page=PAGE[f'APPROF{n}'],tiles=tiles,cols=cols,dur=total,endhl=total-1.0,
            hs=40 if cols<3 else 38,ts=36 if cols<3 else 33)
    v=anim.render(sp,f'{TMP}/approf{n}.mp4')
    wav=f'{TMP}/approf{n}.wav'; p,_=voice(nm); audio_mix([(0,f'{K}/suoni/trans.wav',-6),(T0,p,0)],total,wav)
    return enc(f'AP{n}',['-i',v],f'[0:v]null[v]','v',total,wav)
LBL={(2,1):'Domesticazione',(2,3):'Controllo',(2,4):'Due modelli'}
LBL={(2,2):'Controllo',(3,2):'Passaggio'}
def schema(n):
    nm=[f'A{n}_S{k}' for k in range(1,6)]; vs=[voice(x) for x in nm]
    t=T0; ev=[(0,K+'/suoni/trans.wav',-6)]; rows=[]
    for k,(p,d) in enumerate(vs):
        txt=voci.V[nm[k]]; l,r=(txt.split(': ',1) if ': ' in txt else (LBL[(n,k+1)],txt))
        ev.append((t,p,0)); last=(k==len(vs)-1); rows.append(dict(l=l,r=r[0].upper()+r[1:],at=round(t,2),end=round(t+d+(2.0 if last else 1.5),2))); t+=d+(2.0 if last else 1.5)
    total=t-0.5
    sp=dict(type='schema',kick='PILLOLA DI SCIENZE UMANE',title=lez.ARG[n-1],page=PAGE[f'SCHEMA{n}'],rows=rows,dur=total)
    v=f'{TMP}/schema{n}.mp4'; wav=f'{TMP}/schema{n}.wav'; audio_mix(ev,total,wav)
    return enc(f'SC{n}',['-i',v],'[0:v]null[v]','v',total,wav)
GLOSS=[("Economia di acquisizione","Prelievo diretto di ciò che offre la natura, senza tecniche produttive."),
("Domesticazione","Processo con cui l'uomo controlla nutrizione, mobilità e riproduzione degli animali."),
("Transumanza","Spostamento stagionale del bestiame alla ricerca di pascoli."),
("Rivoluzione neolitica","Passaggio da economia di acquisizione a economia produttiva, circa 10.000 anni fa."),
("Sedentarietà","Vita stabile in villaggi, resa possibile da una disponibilità stabile di cibo."),
("Stratificazione sociale","Società complessa e gerarchica, che abbandona l'egualitarismo dei cacciatori-raccoglitori."),
("Economia circolare","Riduzione degli sprechi, riciclo, riutilizzo e rigenerazione dei materiali."),
("Sviluppo sostenibile","Sviluppo che soddisfa i bisogni delle generazioni presenti senza compromettere quelle future.")]
def glossario():
    vs=[voice(f'G{i}') for i in range(9)]; t=T0; ev=[(0,K+'/suoni/trans.wav',-6)]; tiles=[]
    for i,(p,d) in enumerate(vs):
        ev.append((t,p,0))
        if i>0: tiles.append(dict(h=GLOSS[i-1][0],t=GLOSS[i-1][1],at=round(t,2)))
        t+=d+0.6
    total=t+1.5
    sp=dict(type='tiles',kick='GLOSSARIO · PAROLE CHIAVE',title='Le parole chiave della lezione',page=PAGE['GLOSS'],tiles=tiles,cols=2,dur=total,endhl=total-1.0,hs=36,ts=30,fs=56)
    v=anim.render(sp,f'{TMP}/gloss.mp4'); wav=f'{TMP}/gloss.wav'; audio_mix(ev,total,wav)
    return enc('GL',['-i',v],'[0:v]null[v]','v',total,wav)
if __name__=='__main__':
    for a in sys.argv[1:]:
        print(eval(a))
