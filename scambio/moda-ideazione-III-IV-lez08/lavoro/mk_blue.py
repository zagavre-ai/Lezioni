import sys,json,os
sys.path.insert(0,'/home/user/work/build')
from sc import *
OUT=B+'/schede'
def blue(nome,P,D,voices,jingles,events=None,fin=0.35,fout=0.35):
    plate=f'{OUT}/{nome}_plate.mp4'; rendi.rendi(B+'/blue.html',P,D,plate,events=events)
    mix_ev=voice_events(voices)+jingles
    wav=f'{OUT}/{nome}.wav'; mix(mix_ev,D,wav)
    finale(plate,wav,D,f'{OUT}/{nome}.mp4',color='#0B1530',fin=fin,fout=fout)
    os.remove(plate); os.remove(wav)
ARG=['Storia, arte e mosaici','Tessuti e abbigliamento civile','Acconciature e costume nell\'arte bizantina','Costume religioso e liturgia']
def titolo(n):
    D=4.4
    P=dict(tag='ARGOMENTO %d'%n,title=ARG[n-1],tsize=104,ttop=250,bartop=205)
    blue(f'T{n}',P,D,[],[jingle('titolo.wav',0.4,3)])
    return D
def quiz(n):
    D=4.6
    P=dict(tag='QUIZ',title='Mettiti alla prova',tsize=112,ttop=240,bartop=205,sub=f'{ARG[n-1]}<br><span style="color:#FFE600">5 domande · per continuare serve almeno l\'80%</span>',subtop=520)
    blue(f'Q{n}',P,D,[],[jingle('quiz.wav',0.5,3)])
    return D
if __name__=='__main__':
    for n in (1,): titolo(n); quiz(n)
