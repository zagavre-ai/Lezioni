import sys,glob; sys.path.insert(0,'/tmp/w/build')
from an import *
VOX='/tmp/w/voci/scambio/moda-chimica-III-IV-lez01/vox'; KS='/home/user/Lezioni/kit/suoni'; SIG='/home/user/Lezioni/kit/sigle'
IMGD='/tmp/w/voci/scambio/moda-chimica-III-IV-lez01/img'
TITOLO='Le fibre'
ARGOMENTI=['Classificazione delle fibre','Struttura chimica delle fibre','Proprietà delle fibre','Saggi chimici','Etichettatura dei prodotti tessili']
CHIPS={1:['Fibre naturali','Tecnofibre','Artificiali','Sintetiche'],2:['Polimeri','Zone cristalline','Zone amorfe','Orientamento'],3:['Quattro categorie','Igroscopicità','Lucentezza'],4:['Soda caustica','Acido nitrico','Lignina'],5:['Legge 883','Composizione','Marchi di garanzia']}
G=2.0  # gain voci Kore (da -18 a -16 LUFS)
MANC=set()
def vox(n):
    p=f'{VOX}/{n}.wav'
    if os.path.exists(p): return p
    MANC.add(n); ph=f'{W}/ph/{n}.wav'
    if not os.path.exists(ph):
        os.makedirs(W+'/ph',exist_ok=True)
        txts=V.get(n,['x'*60]); d=sum(max(len(s)/14,1.5)+0.5 for s in txts)
        sh(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'anullsrc=r=48000:cl=mono','-t',f'{d:.2f}',ph])
    return ph
def img(n):
    p=f'{IMGD}/{n}.png'; return p if os.path.exists(p) else None
def done(out): return os.path.exists(out) and os.path.getsize(out)>1000
PZ=[]  # (nome, file, tipo)
def titolo_card(i):
    out=f'{W}/v/T{i}.mp4'
    if not done(out): render(W+'/sc/blue.html',dict(label=f'ARGOMENTO {i}',title=ARGOMENTI[i-1],chips=CHIPS[i],foot=MATERIA),4.0,out,audio=[(KS+'/titolo.wav',0.3,0)])
    return out
def pillola(i):
    out=f'{W}/v/P{i}.mp4'
    if done(out): return out
    r=vox(f'R{i}'); s=vox(f'S{i}'); n=len(V[f'S{i}'])
    Ts=frasi_wav(s,n) or stima(V[f'S{i}'],0.5)
    t_s=durata(r)+1.4
    T=[t_s+x[0] for x in Ts]; dur=t_s+Ts[-1][1]+2.0
    render(W+'/sc/blue.html',dict(label='RIPASSO',title=ARGOMENTI[i-1],lines=V[f'S{i}'],T=T,foot=MATERIA),dur,out,audio=[(KS+'/repaso.wav',0.0,0),(r,1.0,G),(s,t_s,G)])
    return out
def quiz_card(i):
    out=f'{W}/v/Q{i}.mp4'
    if not done(out): render(W+'/sc/blue.html',dict(label='QUIZ',title='Mettiti alla prova',sub=f'{ARGOMENTI[i-1]} · 5 domande · per continuare serve almeno l’80%',foot=MATERIA),5.0,out,audio=[(KS+'/quiz.wav',0.5,0)])
    return out
def mappa(mid,vname,out):
    if done(out): return out
    fai_mappa(mid,V[vname],vox(vname),out)  # audio gain: vedi nota
    return out
def copertina():
    out=f'{W}/v/COP.mp4'
    if done(out): return out
    w=vox('INTRO2'); T=frasi_wav(w,3) or stima(V['INTRO2'],0.6)
    items=[f'<b>{i+1}</b> · {a}' for i,a in enumerate(ARGOMENTI)]
    TI=[T[1][0]+0.3+k*1.1 for k in range(5)]
    render(W+'/sc/cop.html',dict(k=MATERIA.upper()+'<br>'.replace('<br>',' · ')+CORSO.upper(),title=TITOLO,sub=CORSO,items=items,TI=TI,img=img('IMG_INTRO'),foot=MATERIA),T[-1][1]+1.5,out,audio=[(w,0.6,G)])
    return out
def glossario():
    out=f'{W}/v/GL.mp4'
    if done(out): return out
    caps=V['GL1']; w=vox('GL1'); T=frasi_wav(w,len(caps)) or stima(caps,0.5)
    h=''
    for i,c in enumerate(caps[1:]):
        term,_,df=c.partition(': ')
        x=60+(i%3)*620; y=130+(i//3)*270
        h+=box(x,y,600,250,f'<div style="font:800 34px Bri;color:#2060AF;margin-bottom:8px">{term}</div><div style="font-size:28px">{df}</div>',i+1,'#F4F6FA','#CBD5E1',fs=28)
    P=dict(k='GLOSSARIO',title='',cap=['']*len(caps),html=h,T=T,foot=MATERIA,nocap=True)
    # titolo in alto nella fascia: riduco spazio -> uso 'ti' vuoto
    P['title']=''
    render(W+'/sc/an.html',P,T[-1][1]+2.0,out,audio=[(w,0.6,G)]) if False else None
    T=[[a+0.6,b+0.6] for a,b in T]; P['T']=T
    render(W+'/sc/an.html',P,T[-1][1]+2.0,out,audio=[(w,0.6,G)])
    return out
def riepilogo():
    out=f'{W}/v/RF.mp4'
    if done(out): return out
    caps=V['RF1']; w=vox('RF1'); T=frasi_wav(w,len(caps)) or stima(caps,0.5); o=1.2
    render(W+'/sc/blue.html',dict(label='RIEPILOGO FINALE',title='Ricapitoliamo la lezione',lines=caps[1:],T=[t[0]+o for t in T[1:]],foot=MATERIA,small=70),T[-1][1]+o+2.0,out,audio=[(KS+'/repaso.wav',0.0,0),(w,o,G)])
    return out
def mappa_fin():
    out=f'{W}/v/MF.mp4'
    if done(out): return out
    fai_mappa('MF',V['MF'],vox('MF'),out); return out
def verifica():
    out=f'{W}/v/VER.mp4'
    if not done(out): render(W+'/sc/blue.html',dict(label='VERIFICA DI SBARRAMENTO',title='Verifica finale',sub='7 domande · per continuare serve almeno l’80%',foot=MATERIA),5.0,out,audio=[(KS+'/quiz.wav',0.5,0)])
    return out
def fine():
    out=f'{W}/v/FIN.mp4'
    if not done(out):
        w=vox('FIN1'); render(W+'/sc/blue.html',dict(label='FINE DELLA LEZIONE',title='Buono studio!',foot=MATERIA),durata(w)+2.2,out,audio=[(w,0.8,G),(KS+'/finale.wav',0.0,0)])
    return out
def compiti_intro():
    out=f'{W}/v/CI.mp4'
    if not done(out): render(W+'/sc/blue.html',dict(label='ESERCIZI PER CASA',title='Compiti',foot=MATERIA),3.5,out,audio=[(KS+'/titolo.wav',0.3,0)])
    return out
def compiti():
    out=f'{W}/v/CO.mp4'
    if done(out): return out
    caps=V['COMPITI']; w=vox('COMPITI'); T=frasi_wav(w,len(caps)) or stima(caps,0.6); o=1.0
    items=[c.split('. ',1)[1] if c.split('. ',1)[0] in('Primo','Secondo','Terzo','Quarto') else c for c in caps[1:5]]
    T=[[a+o,b+o] for a,b in T]
    render(W+'/sc/comp.html',dict(items=items,fin=caps[5],T=T[1:],foot=MATERIA),T[-1][1]+2.0,out,audio=[(w,o,G)])
    return out
