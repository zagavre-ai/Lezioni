import sys,json,os
sys.path.insert(0,'/home/user/work/build')
from sc import *
from mk_insert import img
from mk_blue import blue
OUT=B+'/schede'
def cover(still=None):
    name='INTRO'; vd=vdur(name); lead=0.8
    fr=['storia, arte e mosaici;','tessuti e abbigliamento civile;','acconciature e costume nell\'arte bizantina;','costume religioso e liturgia.']
    ts=starts(name,fr)
    items=[dict(t=lead+ts[0],html='<b>Storia, arte e mosaici</b>'),dict(t=lead+ts[1],html='<b>Tessuti</b> e abbigliamento civile'),dict(t=lead+ts[2],html='<b>Acconciature</b> e costume nell\'arte bizantina'),dict(t=lead+ts[3],html='<b>Costume religioso</b> e liturgia')]
    D=lead+vd+1.2
    P=dict(materia=MATERIA,title='Il costume bizantino',sub='Tecnico Sistema Moda · III e IV anno',items=items,img=img('IMG_COPERTINA'),footer=f'{MATERIA} · Pagina 1')
    if still: rendi.rendi(B+'/cover.html',P,D,f'{OUT}/COP_still.png',still=still); return D
    plate=f'{OUT}/COP_plate.mp4'; rendi.rendi(B+'/cover.html',P,D,plate,events=[0.2,0.4,1.0,0.5]+[i['t'] for i in items],win=(0.3,1.6))
    wav=f'{OUT}/COP.wav'; mix(voice_events([(name,lead)]),D,wav); finale(plate,wav,D,f'{OUT}/COP.mp4',color='white'); os.remove(plate); os.remove(wav); return D
if __name__=='__main__': print(cover(float(sys.argv[1]) if len(sys.argv)>1 else None))
