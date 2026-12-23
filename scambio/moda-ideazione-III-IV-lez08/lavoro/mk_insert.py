import sys,json,os
sys.path.insert(0,'/home/user/work/build')
from sc import *
OUT=B+'/schede'
def img(n):
    r=f'{B}/img/{n}.png'
    return r if os.path.exists(r) else f'{B}/img_ph/{n}.png'
INS={
 'A1':dict(voce='A1_APPROF',title='Come nasce un mosaico',mosaic=True,chips=[
   ('Le tessere','<b>Tessere</b> di pietra o vetro colorato'),('Prima, però','<b>Cartone</b>: disegno preliminare sul muro'),
   ('Opus sectile:','<b>Opus sectile</b>: lastre di pietre colorate'),('Opus tessellatum:','<b>Opus tessellatum</b>: tessere di pietra o marmo'),
   ('Opus vermiculatum:','<b>Opus vermiculatum</b>: tessere minutissime'),('A Ravenna','<b>Ravenna</b>: lapislazzuli, madreperle, oro')]),
 'A2':dict(voce='A2_APPROF',title='La seta di Costantinopoli',img='IMG_SETA',img2='IMG_PORPORA',swap='E il colore del potere',chips=[
   ('Nel sesto secolo','<b>VI secolo</b>: due monaci portano i bachi da seta'),('Così inizia','<b>Monopolio</b> imperiale della seta'),
   ('Tra i tessuti','<b>Sciamito</b>: seta pesante, quattro trame'),('I motivi decorativi','<b>Orbicoli e tabule</b>: cornici dei motivi'),
   ('E il colore del potere','<b>Porpora</b>: dai molluschi marini')]),
 'A3':dict(voce='A3_APPROF',title='L\'abito di Giustiniano',img='IMG_GIUSTINIANO',chips=[
   ('Guardiamo','<b>Aureola</b> e patena d\'oro'),('Sulle spalle porta la clamide','<b>Clamide</b>: seta pesante porpora, fibula d\'oro'),
   ('e arricchito dal tablion','<b>Tablion</b>: rettangolo di stoffa preziosa'),('Sotto, una tunica','<b>Tunica</b> bianca corta, con cintura'),
   ('Ai piedi, i campagi','<b>Campagi</b>: pelle rossa ricamata in oro'),('Sul capo, il diadema','<b>Diadema</b>: perle e pietre preziose')]),
 'A4':dict(voce='A4_APPROF',title='I colori e le insegne',img='IMG_VESCOVO',chips=[
   ('Il viola','<b>Viola</b> · avvento e quaresima','#7E22CE'),('Il verde','<b>Verde</b> · tempo ordinario','#15803D'),
   ('Il bianco','<b>Bianco</b> · pasqua, natale, santi','#FFFFFF'),('Il rosso','<b>Rosso</b> · pentecoste e martirio','#B3261E'),
   ('La mitria','<b>Mitria</b> e <b>pastorale</b>'),('I guanti di seta','<b>Guanti</b> con croce ricamata'),
   ('E il pallio','<b>Pallio</b> · lana bianca, croci nere')]),
}
def build(k,page,still=None):
    d=INS[k]; name=d['voce']; vd=vdur(name); lead=0.9
    fr=[c[0] for c in d['chips']]; ts=starts(name,fr)
    chips=[]
    for i,c in enumerate(d['chips']):
        nx=ts[i+1] if i+1<len(ts) else vd
        chips.append(dict(t=lead+ts[i],d=max(1.0,nx-ts[i]),html=c[1],dot=(c[2] if len(c)>2 else None)))
    D=lead+vd+1.4
    n=len(chips); step=min(112,(950-300)//n)
    P=dict(footer=f'{MATERIA} · Pagina {page}',tag='APPROFONDIMENTO',title=d['title'],chips=chips,ctop=300,cstep=step,dur=D)
    if d.get('img'): P['img']=img(d['img'])
    if d.get('img2'): P['img2']=img(d['img2']); P['swap']=lead+starts(name,[d['swap']])[0]-0.3
    if d.get('mosaic'):
        sec=lead+starts(name,['Opus sectile:'])[0]; tes=lead+starts(name,['Opus tessellatum:'])[0]; ver=lead+starts(name,['Opus vermiculatum:'])[0]
        P['mosaic']=dict(lime0=lead+0.5,sec=sec-0.3,tes=tes-0.3,ver=ver-0.3)
    nm=f'INS_{k}'
    if still:
        rendi.rendi(B+'/insert.html',P,D,f'{OUT}/{nm}_still.png',still=still); return D
    plate=f'{OUT}/{nm}_plate.mp4'; rendi.rendi(B+'/insert.html',P,D,plate)
    wav=f'{OUT}/{nm}.wav'; mix(voice_events([(name,lead)]),D,wav)
    finale(plate,wav,D,f'{OUT}/{nm}.mp4',color='white'); os.remove(plate); os.remove(wav)
    return D
if __name__=='__main__':
    k=sys.argv[1]; pg=int(sys.argv[2]); st=float(sys.argv[3]) if len(sys.argv)>3 else None
    print(build(k,pg,st))
