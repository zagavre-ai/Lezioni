import json, os, re, sys, subprocess, math
from plan_prof import *
from render import *
from playwright.sync_api import sync_playwright
HTML='/work/prod/prof.html'
TITLES={1:"Identità e tutela del Made in Italy",2:"Nord-Ovest",3:"Nord-Est",4:"Centro Italia",5:"Abruzzo, Molise, Campania e Puglia",6:"Basilicata, Calabria, Sicilia e Sardegna"}
SIGLE={'DOP':'Denominazione di Origine Protetta','IGP':'Indicazione Geografica Protetta','STG':'Specialità Tradizionale Garantita'}
KWR={"Identità":["Made in Italy","Identità regionali e locali","Fattori storici, geografici e climatici","Italian sounding"],
"Valle d'Aosta":["Montagna","Burro e strutto","Zuppe energetiche"],"Piemonte":["Tartufo bianco","Bagna caòda","Baci di dama"],"Liguria":["Pesto","Trofie e trenette","Terrazzamenti"],"Lombardia":["Risotto alla milanese","Pizzoccheri","Panettone"],
"Trentino-Alto Adige":["Canederli","Speck","Strudel di mele"],"Veneto":["Polenta di mais","Baccalà","Tiramisù"],"Friuli-Venezia Giulia":["Frico","Cjarsons","Gubana"],"Emilia-Romagna":["Pasta all'uovo","Mortadella","Aceto Balsamico Tradizionale"],
"Toscana":["Pane sciapo (senza sale)","Ribollita","Bistecca alla fiorentina"],"Umbria":["Norcineria","Umbrichelli","Porchetta"],"Marche":["Olive ascolane","Vincisgrassi","Ciauscolo"],"Lazio":["Carbonara","Amatriciana","Coda alla vaccinara"],
"Abruzzo":["Maccheroni alla chitarra","Arrosticini","Confetti di Sulmona"],"Molise":["Transumanza","Cavatelli","Ostie di Agnone"],"Campania":["Pizza napoletana","Pastiera","Dieta mediterranea"],"Puglia":["Orecchiette","Taralli","Pasticciotti leccesi"],
"Basilicata":["Cucina lucana","Ferretti","Zeppole di San Giuseppe"],"Calabria":["Peperoncino","'Nduja","Cuzzupe"],"Sicilia":["Arancini","Cannoli","Cassata"],"Sardegna":["Pane carasau","Porceddu","Sebadas"]}
PRODS=["Fontina DOP","Fromadzo DOP","Jambon de Bosses DOP","Lardo d'Arnad DOP","Crudo di Cuneo DOP","Nocciole di Piemonte DOP","Basilico di Prà Genovese DOP","focaccia di Recco IGP","Montasio DOP","Prosciutto di San Daniele DOP","pitina IGP","Prosciutto di Parma DOP","Culatello di Zibello DOP","Mortadella di Bologna IGP","piadina romagnola IGP","pampapato di Ferrara IGP","prosciutto toscano DOP","lardo di Colonnata IGP","cantucci toscani IGP","Prosciutto di Norcia IGP","lenticchia di Castelluccio di Norcia IGP","vincisgrassi alla maceratese STG","ciauscolo IGP","Casciotta d'Urbino DOP","maccheroncini di Campofilone IGP","Pecorino Romano DOP","carciofo romanesco IGP","abbacchio romano IGP","zafferano dell'Aquila DOP","vitellone bianco dell'Appennino centrale IGP","caciocavallo silano DOP","pasta di Gragnano IGP","pomodoro San Marzano DOP","limoni di Amalfi e Sorrento IGP","pane di Altamura DOP","peperoni cruschi di Senise IGP","fagioli di Sarconi IGP","cipolla rossa di Tropea IGP","Pecorino del Monte Poro DOP","torrone di Bagnara IGP","pistacchio di Bronte DOP","pomodoro di Pachino IGP","cioccolato di Modica IGP","culurgionis d'Ogliastra IGP"]
def keywords(cards,reg):
    txt=' '.join(c['testo'] for c in cards)
    sg=[s for s in ('DOP','IGP','STG') if re.search(r'\b'+s+r'\b',txt)]
    prods=[p for p in PRODS if p.lower() in txt.lower()]
    out=['<b>%s</b> = %s'%(s,SIGLE[s].lower().capitalize()) for s in sg]
    n=5-len(out)
    if prods: out+=prods[:min(n,3)]
    else: out+=KWR.get(reg,[])[:n]
    return out[:5]
def esc(t):return t.replace('&','&amp;').replace('<','&lt;')
def card_html(t):
    t=esc(t)
    if '§REP' in t: return None
    if '§DOP' in t:
        h,l=t.split('§DOP ');l='DOP '+l
        items=[x.strip() for x in l.rstrip('.').split(';')]
        return h+'<br>'+'<br>'.join('– <b>'+i.split(' (')[0]+'</b> ('+i.split(' (',1)[1] if ' (' in i else i for i in items)
    return t
def group(cards,pg):
    """suddividi in slide: stessa regione, <=3 card, altezza"""
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args=['--no-sandbox']);pg_=br.new_page(viewport={'width':1920,'height':1080});pg_.goto('file://'+HTML);pg_.wait_for_timeout(300)
        slides=[];cur=[]
        def fits(lst,reg):
            sc={'label':'','title':reg,'materia':MAT,'pagina':1,'kw':[],'circle':True,'y0':200,'cards':[{'t':0,'html':card_html(c['testo']) } for c in lst]}
            pg_.evaluate('s=>setScene(s)',sc);pg_.wait_for_timeout(120);return pg_.evaluate('S.fine')
        for c in cards:
            if cur and (cur[0]['reg']!=c['reg'] or len(cur)>=3 or fits(cur+[c],c['reg'])>1035):
                slides.append(cur);cur=[]
            cur.append(c)
        if cur:slides.append(cur)
        br.close()
    return slides
if __name__=='__main__':
    for k in range(1,7):
        cs=[c for c in C if c['arg']==k]
        sl=group(cs,0)
        print(k,len(cs),'card',len(sl),'slide',[len(s) for s in sl])
