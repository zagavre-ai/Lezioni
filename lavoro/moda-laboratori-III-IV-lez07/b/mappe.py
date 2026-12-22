import json,os,sys,math
sys.path.insert(0,'/home/user/w/b')
import scenes
from scenes import *
def L(t,items=None):
    s='<b>'+t+'</b>'
    if items: s+='<ul>'+''.join('<li>'+i+'</li>' for i in items)+'</ul>'
    return s
Q1="Che cos'è il confezionamento industriale e quali sono le principali fasi che portano dalla ricezione delle sagome alla realizzazione del capo finito?"
Q2="Come vengono classificati i punti di cucitura e le cuciture?"
Q3="Quali macchine servono per cucire e come funziona l'automazione?"
Q4="Come si standardizzano i componenti e che cosa garantisce una confezione di qualità?"
# nodi: id, classe, testo/gruppi, s = numero di frasi della voce usate, x y w
M={}
M['A1']=dict(q=Q1,voce='A1_MAPPA',nodes=[
 dict(id='C',cls='c',t='CONFEZIONAMENTO INDUSTRIALE',x=560,y=250,w=800,s=1),
 dict(id='H1',cls='h',t='INPUT DEL REPARTO',x=40,y=400,w=560,s=1),
 dict(id='D1',cls='d',col='men',x=40,y=520,w=560,groups=[L('Sagome componenti divise per:',['taglia','colore']),L('Accessori necessari alla produzione')],gs=[1,1],s=2),
 dict(id='H2',cls='h',t='DOCUMENTAZIONE TECNICA FONDAMENTALE',x=680,y=400,w=560,s=1),
 dict(id='D2',cls='d',col='men',x=680,y=520,w=560,groups=[L('Scheda tecnica:',['caratteristiche del prodotto','materiali utilizzati']),L('Capo campione (prototipo):',['modello di riferimento']),L('Scheda ciclo di confezione:',['sequenza delle operazioni','macchine utilizzate','tempi di lavorazione'])],gs=[1,1,1],s=3),
 dict(id='H3',cls='h',t='FASI OPERATIVE',x=1320,y=400,w=560,s=1),
 dict(id='D3',cls='d',col='cel',x=1320,y=520,w=560,groups=[L('1. Confezione dei particolari',['tasche','cinture','passanti']),L('2. Preparazione delle parti principali',['davanti','dietro','eventuale stiro']),L('3. Assemblaggio finale del capo')],gs=[1,1,1],s=3)],
 edges=[('C','H1'),('C','H2'),('C','H3'),('H1','D1'),('H2','D2'),('H3','D3')])
M['A2']=dict(q=Q2,voce='A2_MAPPA',nodes=[
 dict(id='C',cls='c',t='PUNTI DI CUCITURA E CUCITURE',x=520,y=190,w=880,s=1),
 dict(id='H1',cls='h',t='CLASSIFICAZIONE INTERNAZIONALE DEI PUNTI',x=40,y=330,w=900,s=1),
 dict(id='D1',cls='d',col='cel',x=40,y=450,w=900,cols=2,split=[[0,1,2],[3,4,5]],groups=[L('Classe 100',['Punto a catenella semplice','Un solo filo','Imbastiture e orli']),L('Classe 200',['Effetto mano','Funzione ornamentale']),L('Classe 300',['Punto annodato','Più utilizzato nella confezione']),L('Classe 400',['Punto a catenella doppia','Resistente ed elastico']),L('Classe 500',['Sopraggitto','Anti-sfilacciamento']),L('Classe 600',['Punto piatto di copertura','Maglieria e intimo'])],gs=[1,1,1,1,1,1],s=6),
 dict(id='H2',cls='h',t='PARAMETRI DI QUALITÀ',x=980,y=330,w=900,s=1),
 dict(id='D2',cls='d',col='men',x=980,y=440,w=900,groups=[L('',['Densità dei punti (punti/cm)','Lunghezza adeguata al tessuto'])],gs=[1],s=2),
 dict(id='H3',cls='h',t='TIPOLOGIE DI CUCITURE',x=980,y=620,w=900,s=1),
 dict(id='D3',cls='d',col='men',x=980,y=730,w=900,cols=2,split=[[1],[0,2]],groups=[L('Per durata',['Temporanee','Permanenti','Decorative']),L('Per funzione',['Pulitura margini','Unione degli strati','Cuciture aperte','Cuciture chiuse','Cuciture a incastro','Impunture ornamentali']),L('Impunture',['A riva (2-3 mm)','A piedino (fino a 5 mm)'])],gs=[1,1,1],s=3)],
 edges=[('C','H1'),('C','H2'),('C','H3',{'via':'side'}),('H1','D1'),('H2','D2'),('H3','D3')])
M['A3']=dict(q=Q3,voce='A3_MAPPA',nodes=[
 dict(id='C',cls='c',t='MACCHINE DA CUCIRE E AUTOMAZIONE',x=480,y=190,w=960,s=2),
 dict(id='H1',cls='h',t='TIPOLOGIE DI MACCHINE',x=40,y=330,w=900,s=1),
 dict(id='D1',cls='d',col='men',x=40,y=440,w=900,cols=2,split=[[0,1,2],[3,4]],groups=[L('A base piana',['Le più diffuse','Punti classe 300 e 400']),L('A braccio cilindrico',['Maniche','Gambe','Calzature']),L('A braccio rovesciato',['Cuciture a incastro','Forme tubolari grandi']),L('A colonna',['Lavorazioni tridimensionali','Calzature']),L('Monoblocco',['Bordi','Punti classe 400 e 500'])],gs=[1,1,1,1,1],s=5),
 dict(id='H2',cls='h',t='TAGLIACUCI INDUSTRIALI',x=980,y=330,w=900,s=1),
 dict(id='D2',cls='d',col='men',x=980,y=440,w=900,groups=[L('',['Taglio e rifinitura contemporanea','Elevata resistenza','Necessaria manutenzione costante'])],gs=[1],s=1),
 dict(id='H3',cls='h',t='UNITÀ AUTOMATICHE',x=980,y=640,w=440,s=1),
 dict(id='D3',cls='d',col='cel',x=980,y=750,w=440,groups=[L('Per lavorazioni standardizzate:',['Tasche a filetto','Asole','Applicazione bottoni'])],gs=[1],s=1),
 dict(id='H4',cls='h',t='ACCESSORI',x=1460,y=640,w=420,s=1),
 dict(id='D4',cls='d',col='lil',x=1460,y=750,w=420,groups=[L('',['Bordatori','Orlatori'])],gs=[1],s=1)],
 edges=[('C','H1'),('C','H2'),('C','H3',{'via':'side'}),('C','H4',{'via':'right','x':1902}),('H1','D1'),('H2','D2'),('H3','D3'),('H4','D4')])
M['A5']=dict(q=Q4,voce='A5_MAPPA',nodes=[
 dict(id='C',cls='c',t='COMPONENTI STANDARDIZZATI E QUALITÀ',x=410,y=180,w=1100,s=1),
 dict(id='H1',cls='h',t='STANDARDIZZAZIONE DEI COMPONENTI',x=40,y=290,w=1280,s=1),
 dict(id='D1',cls='d',col='cel',x=40,y=395,w=1280,cols=3,split=[[0,1],[2,3],[4,5]],groups=[L('Orli (O)',['O1 → piegatura semplice','O2 → doppia piegatura','O3 → sottopunto invisibile','O4 → bordato']),L('Asole e Bottoni',['Asole diritte o con occhiello','Bottoni a:','– 2 fori','– 4 fori','– pressione']),L('Fascioni e Cinture',['F1 → due tempi','F2 → automatico','F3 → gonna foderata','F4 → cucitura seminascosta']),L('Tasche',['A toppa','A filetto','Maschili/Americane']),L('Cerniere',['C1 → un labbro','C2 → due labbra']),L('Passanti',['P1-P5','Diversi sistemi di applicazione'])],gs=[4,2,4,1,2,1],s=14),
 dict(id='H2',cls='h',t='FATTORI DI QUALITÀ',x=1360,y=290,w=520,s=1),
 dict(id='D2',cls='d',col='men',x=1360,y=395,w=520,groups=[L('Scelte tecniche',['Cucirino adeguato al tessuto','Ago proporzionato al materiale']),L('Esecuzione',['Corretta tensione del filo','Affrancatura','Assenza di fili volanti']),L('Controllo e stiro',['Stiro intermedio','Stiro finale','Collaudo finale','Verifica misure con tabella tecnica'])],gs=[1,1,1],s=3)],
 edges=[('C','H1'),('C','H2'),('H1','D1'),('H2','D2')])
M['FIN']=dict(q="Che cos'è il confezionamento e come si arriva al capo finito?",voce='MAPPA_FINALE',nodes=[
 dict(id='C',cls='c',t='CONFEZIONAMENTO',x=560,y=250,w=800,s=1),
 dict(id='H1',cls='h',t='CONFEZIONAMENTO INDUSTRIALE',x=60,y=520,w=420,s=1),
 dict(id='H2',cls='h',t='PUNTI DI CUCITURA E CUCITURE',x=520,y=520,w=420,s=1),
 dict(id='H3',cls='h',t='MACCHINE DA CUCIRE E AUTOMAZIONE',x=980,y=520,w=420,s=1),
 dict(id='H4',cls='h',t='COMPONENTI STANDARDIZZATI E QUALITÀ',x=1440,y=520,w=420,s=1)],
 edges=[('C','H1'),('C','H2'),('C','H3'),('C','H4')])
# ordine delle frasi: il gruppo D1 di A5 ha 6 gruppi con sentenze 4,2,4,1,2,1: i campi gs sono le frasi per gruppo

def mappa(pid,key,jingle=None):
    m=M[key]; t=TESTO[m['voce']]; sents=split_sents(t)
    tot=sum(n['s'] for n in m['nodes']); assert tot==len(sents),(key,tot,len(sents))
    st=sent_times(m['voce'],sents,0.9); d=vdur(m['voce']); end=0.9+d
    T={};G={};k=0
    for n in m['nodes']:
        a=st[k]; k+=n['s']; b=st[k] if k<len(st) else end
        T[n['id']]=[a,b+0.1]
        if n['cls']=='d':
            gt=[];kk=k-n['s']
            for gsn in n['gs']: gt.append(st[kk]); kk+=gsn
            G[n['id']]=gt
    nodes=[{kk:v for kk,v in n.items() if kk in('id','cls','t','x','y','w','col','groups','cols','split')} for n in m['nodes']]
    edges=[[e[0],e[1],(e[2] if len(e)>2 else None)] for e in m['edges']]
    D={'q':m['q'],'nodes':nodes,'edges':edges,'T':T,'G':G,'foot':FOOT}
    dur=end+4.0+0.5   # la mappa intera resta ferma 4 s
    h=open(W+'b/mappa.html').read().replace('/*DATA*/','const D='+json.dumps(D,ensure_ascii=False)+';')
    html=OUT+pid+'.html'; open(html,'w').write(h)
    dur=math.ceil(dur*30)/30
    ev=[0]+[v[0] for v in T.values()]+[g for gl in G.values() for g in gl]
    render_track(html,ev,dur,OUT+pid+'_t.mp4',W+'tmp_'+pid)
    au=vox_ev(m['voce'],0.9)+[(J('repaso'),end+0.2,-10)]
    mix(au,dur,OUT+pid+'.wav')
    track=OUT+pid+'_t.mp4';vid=OUT+pid+'.mp4'
    sh(f"ffmpeg -v error -y -i {track} -vf \"fade=t=in:st=0:d=0.4:color=white,fade=t=out:st={dur-0.4:.3f}:d=0.4:color=white\" -c:v libx264 -preset veryfast -crf 18 -r 30 -pix_fmt yuv420p {vid}"); os.remove(track)
    sh(f"ffmpeg -v error -y -ss {end+2.0:.2f} -i {vid} -frames:v 1 {OUT}{pid}.png")
    json.dump({'id':pid,'dur':dur,'fine_voce':end,'ferma_4s':[end,end+4.0]},open(OUT+pid+'.json','w'))
    return dur
if __name__=='__main__':
    for a in sys.argv[1:]: print(a,mappa('MAP_'+a,a))
