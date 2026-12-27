"""Le tre fasi di trasformazione del dietro (gonna 1a con ripresa chiusa a meta', gonna 1b con ripresa chiusa del tutto)."""
import math
from figlib import *
from gonnageo import *
CY='#27AEE6'    # azzurro delle scritte «centro dietro DF» sulle mappe della prof

def pezzi(full):
    P=geo('dietro',dart=2.5)
    I=P['I']; G1=P['G1']; G2=P['G2']; E=(0.0,58.0); R=(I[0],58.0); C=P['C']
    p2=P['waistF']+P['side'][1:]+[E,R,I]       # parte 2 (verso il fianco), chiusa su G1
    p1=P['waistA']+[I,R,C]                      # parte 1 (verso il centro)
    a1=math.atan2(G1[1]-I[1],G1[0]-I[0]); a2=math.atan2(G2[1]-I[1],G2[0]-I[0])
    alpha=a2-a1; th=alpha if full else alpha/2
    rr=lambda p:rot(p,I,th)
    p2r=[rr(p) for p in p2]
    wFr=[rr(p) for p in P['waistF']]; sider=[rr(p) for p in P['side']]; Er=rr(E); Rr=rr(R)
    Mh=((Rr[0]+R[0])/2,(Rr[1]+R[1])/2)
    hem=cr_sample([Er,Mh,C])[1:-1]
    if full:
        a1p=P['waistA'][0]; f1p=wFr[-1]; vx,vy=f1p[0]-a1p[0],f1p[1]-a1p[1]; l=math.hypot(vx,vy); nx,ny=-vy/l,vx/l
        if ny<0: nx,ny=-nx,-ny
        pm=((a1p[0]+f1p[0])/2+0.5*nx,(a1p[1]+f1p[1])/2+0.5*ny)    # vita armonica: leggero incavo di 0,5 cm, VALORE DEDOTTO dal disegno della prof
        cont=cr_sample([a1p,pm,f1p],14)+sider[1:]+[Er]+hem+[C]
    else:    cont=P['waistA']+[I]+wFr+sider[1:]+[Er]+hem+[C]
    return dict(P=P,I=I,G1=G1,G2=G2,E=E,R=R,C=C,p1=p1,p2=p2,p2r=p2r,th=th,alpha=alpha,cont=cont,Er=Er,Rr=Rr)

def fase1(full,tag):
    Z=pezzi(full); P=Z['P']; f=Fig('Mappa di trasformazione'); R_=Rot()
    f.step('Il tracciato del dietro: <b>fondo allargato</b> fino alla larghezza del livello bacino',
           'Si parte dal tracciato del dietro della gonna base. Si allarga il fondo, così da avere la stessa ampiezza del livello bacino: il fianco scende dritto da D fino al fondo.')
    f.poly(P['side']+[P['E1']],RED,3,False,'none','10 7')
    cont=P['waistA']+[Z['I']]+P['waistF']+P['side'][1:]+[Z['E'],Z['C']]
    f.poly(cont,GR,3,True)
    f.step('Le riprese diventano di <b>2,5 cm</b>',
           'Le riprese si portano a due virgola cinque centimetri.')
    f.poly([Z['G1'],Z['I'],Z['G2']],INK,3)
    f.step('Dalla fine della ripresa una linea parallela al centro: parte <b>1</b> (centro) e parte <b>2</b> (fianco)',
           'Dalla fine della ripresa si traccia una linea parallela al centro dietro, fino al fondo. Il modello si divide in due parti. La parte verso il centro è la numero uno. La parte verso il fianco è la numero due.')
    f.line(Z['I'],Z['R'],INK,3)
    f.text(Z['I'][0]-5.0,9,'2',30,BLU,'middle'); f.text(Z['I'][0]+5.0,9,'1',30,BLU,'middle')
    f.step('Scritta tecnica: <b>centro dietro DF</b>','Sul lato del centro si scrive: centro dietro, D F.')
    R_.add(f,21.4,42,'centro dietro DF',30,CY,-90)
    return R_.build(f)

def fase2(full,tag):
    Z=pezzi(full); P=Z['P']; I=Z['I']; f=Fig('Trasformazione'); R_=Rot()
    f.step('Si ricopia la <b>parte 1</b>','Si ricopia la parte numero uno, quella verso il centro.')
    f.poly(Z['p1'],INK,3,True); f.text(I[0]+5.0,9,'1',30,BLU,'middle')
    f.step('<b>Perno</b> sulla fine della ripresa; la parte 2 nella posizione di partenza (tratteggio)',
           'Si fa perno sulla fine della ripresa. La parte numero due, tratteggiata, è nella posizione di partenza.')
    f.poly(Z['p2'],CEL,3,True,'none','10 7'); f.circle(I[0],I[1],0.45,RED,3,'',RED)
    f.step(('Chiusura <b>totale</b> della ripresa: la parte 2 ruota' if full else 'Chiusura della ripresa per <b>metà</b>: la parte 2 ruota'),
           ('Si chiude tutta la ripresa. La parte numero due ruota attorno al perno, verso il centro. Il fianco, la vita e il fondo si spostano.' if full else
            'Si chiude la ripresa per metà della sua entità. La parte numero due ruota attorno al perno, verso il centro. Il fianco, la vita e il fondo si spostano.'))
    f.poly(Z['p2r'],INK,3,True)
    q=rot((I[0]-5.0,9),I,Z['th']); f.text(q[0],q[1],'2',30,BLU,'middle')
    f.step('Scritta tecnica: <b>centro dietro DF</b>','Sul lato del centro: centro dietro, D F.')
    R_.add(f,21.4,42,'centro dietro DF',30,CY,-90)
    return R_.build(f)

def fase3(full,tag,nome):
    Z=pezzi(full); f=Fig('Sagoma ottenuta'); R_=Rot()
    f.step('Si raccordano la vita e il fondo con <b>linee armoniche</b>',
           'Si uniscono le due parti. La vita e il fondo si raccordano con linee morbide, armoniche.')
    f.poly(Z['cont'],INK,3,True)
    f.step('La sagoma definitiva, in azzurro','La sagoma definitiva, in azzurro, è pronta per l\'estrazione.' )
    f.poly(Z['cont'],GR,2,True,AZ)
    cx=sum(p[0] for p in Z['cont'])/len(Z['cont'])
    f.step('Diciture: <b>'+nome+'</b>, <b>Dietro DT</b>',
           'Si scrive il nome del modello, '+('Gonna uno a' if nome.endswith('a') else 'Gonna uno b')+', e la dicitura Dietro, D T.')
    f.text(cx,27.5,nome,30,'#fff','middle'); f.text(cx,34.0,'Dietro DT',30,'#fff','middle')
    f.step('Scritta tecnica: <b>centro dietro DF</b>','Sul lato del centro, la scritta tecnica: centro dietro, D F.')
    R_.add(f,21.2,42,'centro dietro DF',30,'#fff',-90)
    return R_.build(f)
