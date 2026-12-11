import json,sys
sys.path.insert(0,'/work/lez10')
from scenes import *
def li(items): return ''.join(f'<div>• {x}</div>' for x in items)
def hd(t): return f'<b style="font-family:FigB;font-size:34px;letter-spacing:.02em">{t}</b>'
C=lambda i,t,x,y,w,h:{'id':i,'c':'pes','html':t,'x':x,'y':y,'w':w,'h':h,'s':0}
# ogni nodo: (id, classe, html, x,y,w,h, indice frase)
MAPS={
1:dict(q='Che cosa sono gli ausiliari tessili?',voice='M1',nodes=[
 ('c','pes','AUSILIARI TESSILI',620,240,560,110,0),
 ('d','cel',hd('DEFINIZIONE'),60,470,440,80,1),('d2','cel','Composti chimici utilizzati per facilitare l’ottenimento del prodotto desiderato nei processi tessili.',60,570,440,290,1),
 ('a','men',hd('ADDENSANTI'),560,470,760,80,2),
 ('a2','men','<div style="display:flex;gap:26px;font-size:34px;line-height:1.28"><div style="flex:1"><b>Artificiali</b>'+li(['Derivati da cellulosa','Amido','Gomme naturali'])+'<b>Tipologie</b>'+li(['Semplici → bozzime','Complessi → appretti'])+'</div><div style="flex:1.15"><b>Sintetici</b>'+li(['Resine sintetiche','Termoindurenti → antipiega','Termoplastiche → appretti e bozzime','Polivinilici','Poliacrilici','Siliconici'])+'</div></div>',560,570,760,400,2),
 ('m','pag',hd('AUSILIARI PER MANO E PESO'),1380,470,480,100,3),('m2','pag',li(['Emollienti','Caricanti','Igroscopici (glicerina)']),1380,590,480,170,3),
 ('t','lil',hd('TRATTAMENTI OTTENIBILI'),1240,150,620,80,4),('t2','lil','<div style="display:flex;gap:20px"><div style="flex:1">'+li(['Antipiega','Antisporco','Ignifughi'])+'</div><div style="flex:1.5">'+li(['Impermeabilizzanti','Antisettici','Antitarme'])+'</div></div>',1240,240,620,170,4)],
 edges=[('c','d'),('c','a'),('c','m'),('d','d2','v'),('a','a2'),('m','m2'),('c','t','h'),('t','t2')]),
2:dict(q='Come si imbozzima e come si apprettano i tessuti?',voice='M2_R2',nodes=[
 ('c','pes','PROCESSI DI NOBILITAZIONE E MECCANIZZAZIONE',520,200,880,130,0),
 ('i','cel',hd('IMBOZZIMATURA (SIZING)'),100,470,700,80,1),('i1','pag','<b>Scopo</b>'+li(['Proteggere i fili di ordito','Ridurre gli attriti']),100,580,700,190,1),('i2','men','<b>Macchine</b>'+li(['Vasca','Cilindri spremitori','Tamburi essiccatori']),100,800,700,210,2),
 ('p','cel',hd('APPRETTATURA (FINISHING)'),1120,470,700,80,3),('p1','pag','<b>Scopo</b>'+li(['Rifinitura finale del tessuto']),1120,580,700,150,3),('p2','men','<b>Macchine</b>'+li(['Foulard','Essiccatoi Hot-Flue']),1120,760,700,170,4)],
 edges=[('c','i'),('c','p'),('i','i1','v'),('i1','i2','v'),('p','p1','v'),('p1','p2','v')]),
3:dict(q='Come agiscono i detergenti e i tensioattivi?',voice='M3',nodes=[
 ('c','pes','DETERGENTI E TENSIOATTIVI',620,250,680,110,0),
 ('s','cel',hd('STRUTTURA DELLA MOLECOLA'),40,470,420,100,1),('s2','cel',li(['Testa idrofila (polare)','Coda lipofila (apolare)']),40,590,420,230,1),
 ('k','pag',hd('CLASSIFICAZIONE'),500,470,420,80,2),('k2','pag','<b>Naturali</b>'+li(['Saponi','Sali alcalini di acidi grassi'])+'<b>Sintetici</b>'+li(['Derivati del petrolio']),500,570,420,330,2),
 ('t','men',hd('TENSIOATTIVI SINTETICI'),960,470,450,80,3),('t2','men','<b>Anionici</b>'+li(['Alchil-solfati','Azione energica'])+'<b>Cationici</b>'+li(['Sali di ammonio','Azione battericida'])+'<b>Non ionici</b>'+li(['Esteri degli acidi grassi','Non si dissociano in acqua']),960,570,450,430,3),
 ('e','lil',hd('PROBLEMATICHE AMBIENTALI'),1450,230,420,100,4),('e2','lil',li(['Difficile biodegradabilità','Eutrofizzazione dovuta ai fosfati']),1450,350,420,250,4)],
 edges=[('c','s'),('c','k'),('c','t'),('c','e','h'),('s','s2'),('k','k2'),('t','t2'),('e','e2')]),
4:dict(q='Come agiscono il candeggio e gli azzurranti ottici?',voice='M4',nodes=[
 ('c','pes','CANDEGGIO E AZZURRANTI OTTICI',560,300,800,110,0),
 ('d','cel',hd('CANDEGGIO'),60,510,500,80,1),('d2','cel','Distruzione delle sostanze colorate mediante:'+li(['Ossidazione','Riduzione']),60,610,500,250,1),
 ('o','men',hd('CANDEGGIANTI OSSIDANTI'),640,510,560,80,2),('o2','men',li(['Ipoclorito di sodio','Acqua ossigenata (H₂O₂)','Perborato di sodio']),640,610,560,230,2),
 ('r','pag',hd('CANDEGGI RIDUCENTI'),1280,510,580,80,3),('r2','pag',li(['Anidride solforosa (SO₂)','Idrosolfito di sodio']),1280,610,580,170,3),
 ('z','lil',hd('AZZURRANTI OTTICI'),1100,130,760,80,4),('z2','lil',li(['Assorbono raggi UV (ultravioletti)','Emettono luce azzurra','Compensano l’ingiallimento del tessuto']),1100,225,760,200,4)],
 edges=[('c','d'),('c','o'),('c','r'),('c','z','h'),('d','d2'),('o','o2'),('r','r2'),('z','z2')]),
5:dict(q='Come si analizzano bozzime e appretti?',voice='M5',nodes=[
 ('c','pes','ANALISI CHIMICA DEGLI AUSILIARI',560,170,800,110,0),
 ('b','cel',hd('IDENTIFICAZIONE DELLE BOZZIME'),60,360,520,100,1),('b2','cel','Metodo microscopico/macroscopico. Utilizzo di:'+li(['Iodio','Fucsina','Rosso Sudan'])+'per evidenziare le colorazioni sulle fibre',60,480,520,420,1),
 ('a','pag',hd('ANALISI DEGLI APPRETTI'),640,360,1220,80,2),('a2','pag','<b>Estrazione con solventi</b>'+li(['Tetracloruro di carbonio','Alcol etilico','Acqua','Diossano','Acido cloridrico']),640,460,520,330,2),
 ('a3','men','<b>Riconoscimento delle sostanze</b><div style="display:flex;gap:24px;font-size:34px;line-height:1.2"><div style="flex:1"><b>In alcol</b>'+li(['Saponi','Detergenti','Glicerina'])+'<b>In acqua</b>'+li(['Amidi','Destrine','Gelatine','Glucosio'])+'</div><div style="flex:1.2"><b>In diossano</b>'+li(['Resine acriliche','Resine fenoliche','Resine gliceroftaliche'])+'<b>In HCl (acido cloridrico)</b>'+li(['Sali inorganici','Resine melamminiche'])+'</div></div>',1200,460,660,560,3)],
 edges=[('c','b'),('c','a'),('b','b2'),('a','a2'),('a','a3')]),
6:dict(q='Quali sono gli argomenti della lezione?',voice='MF',nodes=[
 ('c','pes','AUSILIARI TESSILI',680,230,560,110,0),
 ('a','pag','Addensanti, emollienti, caricanti, igroscopici e trattamenti speciali',60,520,420,330,1),
 ('b','cel','Oleanti e imbozzimatura',520,520,420,330,2),
 ('d','men','Detergenti e candeggio',980,520,420,330,3),
 ('e','lil','Analisi chimiche degli ausiliari',1440,520,420,330,4)],
 edges=[('c','a'),('c','b'),('c','d'),('c','e')]),
}
def spec(m,base):
    s=MAPS[m]
    f,real=voice(s['voice'],sentences(s['voice'])[0] if sentences(s['voice']) else 'x '*60)
    sents=['x']*(max(n[7] for n in s['nodes'])+1)
    # tempi frase: se la voce è reale uso i silenzi; altrimenti ripartizione uguale
    D=dur(f)
    if real:
        txt=sentences(s['voice']) or sents
        # il file è un elenco di frasi (vecchi) o stringa (nuovi)
        if isinstance(txt,str): txt=re.split(r'(?<=[.:])\s+',txt)
        st,D=sent_times(f,txt)
    else: st=[D*i/len(sents) for i in range(len(sents))]
    lead=1.8; cnt={}
    nodes=[];
    for (i,c,h,x,y,w,hh,si) in s['nodes']:
        k=cnt.get(si,0); cnt[si]=k+1
        nodes.append({'id':i,'c':c,'html':h,'x':x,'y':y,'w':w,'h':hh,'t':lead+st[min(si,len(st)-1)]+0.55*k})
    return nodes,s,f,lead+D
def make_map(m,base):
    nodes,s,f,tend=spec(m,base)
    # ultimo nodo acceso finché parla la voce; poi mappa intera ferma 4 s
    tot=tend+4.0
    d={'label':f'MAPPA · {MAPS[m]["nodes"][0][2]}','q':s['q'],'nodes':nodes,'edges':[list(e) for e in s['edges']],'page':base}
    ev=[(TR,0,0),(f,1.8,0),(TR,tot-3.0,0)]
    r=make_scene(f'map{m}',W+'/mappa.html',d,tot,ev)
    r['fine_voce']=tend; return r
if __name__=='__main__':
    import sys
    b=json.load(open(B+'/pages_base.json'))
    for m in map(int,sys.argv[1:]): print(m,make_map(m,b[f'M{m}']))
