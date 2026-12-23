import sys,json,os
sys.path.insert(0,'/home/user/work/build')
from sc import *
OUT=B+'/schede'
def ul(items): return '<ul>'+''.join(f'<li>{i}</li>' for i in items)+'</ul>'
def grp(t,items): return f'<div class="t">{t}</div>'+ul(items)
LABEL={n:'MAPPA · ARGOMENTO %d'%n for n in (1,2,3,4)}
# nodi: id,kind,col,x,y,w,(h),text|html, frase della voce da cui parte
def maps():
    M={}
    M[1]=dict(voce='M1_MAPPA',q='Quali sono la storia, l\'arte e i mosaici della civiltà bizantina?',nodes=[
      dict(id='c',kind='c',col='pesca',x=500,y=170,w=840,h=120,text='Civiltà bizantina: storia, arte e mosaici',f='Civiltà bizantina'),
      dict(id='h1',kind='h',col='celeste',x=60,y=380,w=540,h=84,text='Contesto storico',f='Primo ramo'),
      dict(id='b1',kind='b',col='celeste',x=60,y=500,w=540,html=ul(['Impero Romano d\'Oriente','Capitale: Costantinopoli','Consolidamento dal 330 d.C.','Massima fioritura sotto Giustiniano e Teodora (527 d.C.)']),f='Impero romano d\'Oriente'),
      dict(id='h2',kind='h',col='pag',x=660,y=380,w=520,h=84,text='Estetica bizantina',f='Secondo ramo'),
      dict(id='b2',kind='b',col='pag',x=660,y=500,w=520,html=ul(['Figure frontali e rigide','Aspetto simbolico e spirituale','Sfondi dorati','Rappresentazione non realistica ma religiosa']),f='Figure frontali'),
      dict(id='h3',kind='h',col='menta',x=1240,y=380,w=620,h=84,text='Tecniche musive',f='Terzo ramo'),
      dict(id='b3',kind='b',col='menta',x=1240,y=500,w=620,html=grp('Opus vermiculatum',['Tessere molto piccole','Grande ricchezza di dettagli'])+grp('Opus tessellatum',['Tessere regolari','Decorazioni geometriche'])+grp('Opus sectile',['Lastre sagomate di pietra colorata','Rivestimento di pareti e superfici']),f='Opus vermiculatum: tessere'),
      ],edges=[['c','h1'],['c','h2'],['c','h3'],['h1','b1'],['h2','b2'],['h3','b3']])
    M[2]=dict(voce='M2_MAPPA',q='Quali sono i tessuti e l\'abbigliamento civile bizantino?',nodes=[
      dict(id='c',kind='c',col='pesca',x=330,y=500,w=800,h=120,text='Tessuti e abbigliamento civile',f='Tessuti e abbigliamento civile'),
      dict(id='h1',kind='h',col='pag',x=40,y=690,w=680,h=80,text='Produzione serica',f='Produzione serica'),
      dict(id='b1',kind='b',col='pag',x=40,y=805,w=680,html=ul(['Monopolio della seta a Costantinopoli','Introduzione dei bachi dalla Cina','Grande sviluppo dell\'arte tessile']),f='monopolio della seta'),
      dict(id='h2',kind='h',col='celeste',x=770,y=690,w=480,h=80,text='Tessuti pregiati',f='Tessuti pregiati'),
      dict(id='b2',kind='b',col='celeste',x=770,y=805,w=480,html=grp('Sciamito',['Tessuto pesante','Quattro trame','Adatto a ricami preziosi']),f='sciamito, tessuto'),
      dict(id='h3',kind='h',col='lilla',x=1300,y=690,w=580,h=80,text='Colore del potere',f='Colore del potere'),
      dict(id='b3',kind='b',col='lilla',x=1300,y=805,w=580,html=grp('Porpora',['Estratta da molluschi','Riservata alla famiglia imperiale']),f='porpora, estratta'),
      dict(id='h4',kind='h',col='menta',x=60,y=170,w=560,h=80,text='Distintivi di corte',f='Distintivi di corte'),
      dict(id='b4',kind='b',col='menta',x=60,y=275,w=560,html=ul(['Tablion','Maniakion','Loron']),f='tablion, maniakion'),
      dict(id='h5',kind='h',col='menta',x=1160,y=100,w=700,h=70,text='Abbigliamento nobile',f='Abbigliamento nobile'),
      dict(id='b5',kind='b',col='menta',x=1160,y=190,w=700,html=grp('Uomo',['Tunica corta','Brache','Campagi rossi','Clamide fissata da fibula'])+grp('Donna',['Tunica lunga ricamata','Paenula','Clamide']),f='Uomo: tunica corta'),
      ],edges=[['h4','b4'],['b4','c','v'],['h5','b5'],['b5','c','hl'],['c','h1'],['c','h2'],['c','h3'],['h1','b1'],['h2','b2'],['h3','b3']])
    M[3]=dict(voce='M3_MAPPA',q='Qual è il costume religioso e la liturgia bizantina?',nodes=[
      dict(id='c',kind='c',col='pesca',x=330,y=450,w=800,h=120,text='Costume religioso e liturgia',f='Costume religioso e liturgia'),
      dict(id='h1',kind='h',col='celeste',x=60,y=640,w=560,h=84,text='Origine',f='Origine'),
      dict(id='b1',kind='b',col='celeste',x=60,y=760,w=560,html=ul(['Deriva dal costume civile romano','Grande valore simbolico e rituale']),f='deriva dal costume civile'),
      dict(id='h2',kind='h',col='menta',x=680,y=640,w=520,h=84,text='Colori liturgici',f='Colori liturgici'),
      dict(id='b2',kind='b',col='menta',x=680,y=760,w=520,html=ul(['Viola → Quaresima','Verde → tempo ordinario','Bianco → Pasqua e santi','Rosso → martirio']),f='Viola, quaresima'),
      dict(id='h3',kind='h',col='pag',x=1260,y=640,w=600,h=84,text='Vesti principali',f='Vesti principali'),
      dict(id='b3',kind='b',col='pag',x=1260,y=760,w=600,html=ul(['Dalmatica con clavi','Casula (pianeta)','Colobio monastico','Piviale con cappuccio']),f='dalmatica con clavi'),
      dict(id='h4',kind='h',col='lilla',x=1160,y=130,w=700,h=84,text='Insegne episcopali',f='Insegne episcopali'),
      dict(id='b4',kind='b',col='lilla',x=1160,y=235,w=700,html=ul(['Stola con frange','Mitria','Bastone pastorale','Guanti liturgici','Campagi neri','Pallio con croci nere']),f='stola con frange'),
      ],edges=[['h4','b4'],['b4','c','hl'],['c','h1'],['c','h2'],['c','h3'],['h1','b1'],['h2','b2'],['h3','b3']])
    M[4]=dict(voce='M4_MAPPA',q='Quali sono le acconciature e il costume nell\'arte bizantina?',nodes=[
      dict(id='c',kind='c',col='pesca',x=300,y=300,w=800,h=130,text='Acconciature e costume nell\'arte bizantina',f='Acconciature e costume nell\'arte bizantina'),
      dict(id='h1',kind='h',col='celeste',x=60,y=490,w=520,h=80,text='Acconciature',f='Acconciature. Uomini'),
      dict(id='b1',kind='b',col='celeste',x=60,y=585,w=520,html=grp('Uomini',['Capelli alle orecchie','Barbe lunghe (stile Eraclio)'])+grp('Donne',['Capelli raccolti in rotoli','Nastri','Cuffie calantiche']),f='Uomini: capelli'),
      dict(id='h2',kind='h',col='menta',x=640,y=490,w=560,h=80,text='Giustiniano e Teodora',f='Giustiniano e Teodora. Giustiniano'),
      dict(id='b2',kind='b',col='menta',x=640,y=585,w=560,html=grp('Giustiniano',['Diadema','Campagi rossi','Clamide porpora','Tablion'])+grp('Teodora',['Diadema di perle','Tunica bianca','Clamide purpurea decorata']),f='Giustiniano: diadema'),
      dict(id='h3',kind='h',col='pag',x=1260,y=490,w=600,h=80,text='Eudossia e Re Magi',f='Eudossia e Re Magi. Eudossia'),
      dict(id='b3',kind='b',col='pag',x=1260,y=585,w=600,html=grp('Eudossia',['Corona a pendenti','Scettro','Clamide con tablion'])+grp('Re Magi',['Mandyas','Scramangion','Anaxyrides decorati']),f='Eudossia: corona'),
      dict(id='h4',kind='h',col='lilla',x=1160,y=100,w=700,h=70,text='Vergini (Pelagia)',f='Vergini, Pelagia'),
      dict(id='b4',kind='b',col='lilla',x=1160,y=185,w=700,html=ul(['Tunica bianca con clavi','Sopravveste in broccato','Cintura gemmata','Velo ricamato in oro','Diadema con rubino centrale']),f='tunica bianca con clavi'),
      ],edges=[['h4','b4'],['b4','c','hl'],['c','h1'],['c','h2'],['c','h3'],['h1','b1'],['h2','b2'],['h3','b3']])
    return M
def build(n,page,still=None):
    M=maps()[n]; nodes=M['nodes']; name=M['voce']
    fr=[x['f'] for x in nodes]
    # ordine di lettura = ordine della voce
    order=sorted(range(len(nodes)),key=lambda i:i)
    ts=None
    try: ts=starts(name,fr)
    except SystemExit as e:
        print('ATTENZIONE',e); ts=None
    vd=vdur(name)
    # il testo della voce segue l'ordine dei rami; se i frammenti non sono in ordine temporale (segnaposto) li ordino
    tl=[]
    if ts is None: ts=[0.5+i*vd/len(nodes) for i in range(len(nodes))]
    order=sorted(range(len(nodes)),key=lambda i:ts[i])
    for k,i in enumerate(order):
        nxt=ts[order[k+1]] if k+1<len(order) else vd+0.3
        nodes[i]['t']=ts[i]; nodes[i]['d']=max(0.8,nxt-ts[i])
    lead=0.4
    for nd in nodes: nd['t']+=lead
    D=lead+vd+0.5+4.0+0.5   # voce, poi mappa intera ferma 4 s
    P=dict(label=LABEL[n],q=M['q'],qs=(36 if n==2 else None),footer=f'{MATERIA} · Pagina {page}',nodes=nodes,edges=M['edges'])
    if still: 
        info=rendi.rendi(B+'/mappa.html',P,D,f'{OUT}/MAPPA{n}_still.png',still=still); return info
    plate=f'{OUT}/MAPPA{n}_plate.mp4'
    ev=[nd['t'] for nd in nodes]+[nd['t']+nd['d'] for nd in nodes]
    info=rendi.rendi(B+'/mappa.html',P,D,plate,events=ev,win=(0.3,1.0))
    wav=f'{OUT}/MAPPA{n}.wav'; mix(voice_events([(name,lead)]),D,wav)
    finale(plate,wav,D,f'{OUT}/MAPPA{n}.mp4',color='white'); os.remove(plate); os.remove(wav)
    json.dump(dict(D=D,nodes=[(x['id'],x['t'],x['d']) for x in nodes]),open(f'{OUT}/MAPPA{n}.json','w'))
    return D
if __name__=='__main__':
    n=int(sys.argv[1]); pg=int(sys.argv[2]); still=float(sys.argv[3]) if len(sys.argv)>3 else None
    r=build(n,pg,still); print(r)
