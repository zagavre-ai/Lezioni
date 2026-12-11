import sys,json,re,os
sys.path.insert(0,'/work/lez10')
from scenes import *
import maps
from prof import piece
IMG='/work/voci/scambio/moda-chimica-III-IV-lez10/img'
def img(n):
    f=f'{IMG}/{n}.png'; return f if os.path.exists(f) else None
BASE=json.load(open(B+'/pages_base.json'))
TITOLO='Ausiliari'
TOPICS=['Gli ausiliari tessili','Oleanti, imbozzimatura e apprettatura','Detergenti e tensioattivi','Candeggio e azzurranti ottici','Analisi chimica degli ausiliari']
NUM=[('quattro-cinque per cento','4–5%'),('venti-trenta per cento','20–30%'),('tre per cento','3%'),('cinque per cento','5%')]
def scr(s):
    for a,b in NUM: s=s.replace(a,b)
    return s
def old(n):
    d=json.load(open('/work/voci/scambio/moda-chimica-III-IV-lez10/testi_voci.json')); return d.get(n)
def sents_of(n):
    o=old(n)
    if o: return o
    t=new_text(n); return sent_split(t) if t else None
def cover():
    ss=sent_split(new_text('INTRO2')); f,real=voice('INTRO2',new_text('INTRO2')); st,D=sent_times(f,ss)
    lead=1.8; a=lead+st[1]; b=lead+(st[3] if len(st)>3 else D)-0.5
    times=[a+(b-a)*i/5 for i in range(5)]
    d={'mat':'CHIMICA APPLICATA E NOBILITAZIONE DEI MATERIALI PER I PRODOTTI DELLA MODA','title':TITOLO,'sub':'Tecnico Sistema Moda · III e IV anno','items':TOPICS,'times':times,'img':img('IMG_COPERTINA'),'prof':False}
    r=make_scene('cover',W+'/cover.html',d,lead+D+1.6,[(TR,0,0),(f,lead,0),(TR,lead+D+1.6-2.0,0)])
    r['real']=real; return r
def intro_piece():
    d={'mat':'CHIMICA APPLICATA E NOBILITAZIONE DEI MATERIALI PER I PRODOTTI DELLA MODA','title':TITOLO,'sub':'Tecnico Sistema Moda · III e IV anno','items':TOPICS,'times':[0]*5,'prof':True,'base':1}
    return piece('INTRO',0,5,'','',1,html='cover.html',data=d)
def pill(n):
    nm={1:'S1_R2',2:'S2',3:'S3',4:'S4',5:'S5'}[n]; ss=sents_of(nm)
    if not ss: ss=['Schema di ripasso: '+TOPICS[n-1]+'.']+['…']*5
    return lines_scene(f'pill{n}','RIPASSO',scr(ss[0].replace('Schema di ripasso: ','Schema di ripasso · ').rstrip('.').capitalize()),nm,ss,[None]+[scr(x) for x in ss[1:]])
def glossario():
    ss=sents_of('GL1'); 
    terms=ss[2:]
    f,real=voice('GL1',' '.join(ss)); st,D=sent_times(f,ss)
    lead=1.8; cards=[{'t':lead+st[i+2],'html':re.sub(r'^([^:]+):',r'<b>\1</b>:',t)} for i,t in enumerate(terms)]
    d={'titolo':'Le parole chiave della lezione','label':'GLOSSARIO','cards':cards,'base':BASE['GLOSS'],'noprof':True}
    r=make_scene('gloss',W+'/prof_scene.html',d,lead+D+2.0,[(TR,0,0),(f,lead,0),(TR,lead+D+2.0-2.0,0)]); r['real']=real; return r
def riepilogo():
    ss=sents_of('RF1'); lines=[scr(x) for x in ss[1:]]
    return lines_scene('riep','RIPASSO FINALE','Ripasso finale · argomento per argomento','RF1',ss,[None]+lines)
def spiegone():
    t=new_text('SPIEGONE'); ss=sent_split(t); f,real=voice('SPIEGONE',t); st,D=sent_times(f,ss)
    lead=1.8
    imgs=[]  # mappe e acquerelli della Parte 1
    idx=[(1,f'{W}/s/map1.png'),(5,f'{W}/s/map2.png'),(8,f'{W}/s/map3.png')]
    for si,p in idx:
        if si<len(ss) and os.path.exists(p): imgs.append({'src':p,'t':lead+st[si]})
    cards=[{'html':s,'t':lead+st[i]} for i,s in enumerate(ss)]
    d={'label':'RIPASSO DELLA PARTE PRECEDENTE','q':'Che cosa abbiamo visto finora?','cards':cards,'page':0,'imgs':imgs}
    r=make_scene('spiegone',W+'/appro.html',d,lead+D+2.4,[(TR,0,0),(f,lead,0),(TR,lead+D+0.4,0)]); r['real']=real; return r
def verifica():
    return make_scene('verifica',W+'/blue.html',{'label':'VERIFICA FINALE','title':'Verifica di sbarramento','foot':MAT+' · serve almeno l’80% per continuare'},5.3,[(QUIZ,0.5,0)],fade='blue')
def compiti_intro():
    return make_scene('compint',W+'/blue.html',{'label':'ESERCIZI PER CASA','title':'Compiti','foot':MAT},3.5,[(TIT,0.2,0)],fade='blue')
def compiti():
    c=json.load(open('/work/old/consegna-moda-chimica-III-IV-lez10/compiti.json'))['compiti']
    t=new_text('COMPITI'); ss=re.split(r'(?<=[.?])\s+(?=Compito|Svolgi)',t); f,real=voice('COMPITI',t)
    # tempi: ripartizione sui silenzi (3 blocchi: compito 1, compito 2, chiusura)
    st,D=sent_times(f,ss); lead=1.8
    cards=[{'t':lead+st[0],'html':'<b>Compito 1</b> · '+c[0]['testo']},{'t':lead+st[1],'html':'<b>Compito 2</b> · '+c[1]['testo']},{'t':lead+st[2],'html':'Svolgi i compiti qui sotto e premi <b>Consegna</b>: arrivano al docente nel tuo quaderno dei compiti.'}]
    d={'titolo':'Compiti','label':'ESERCIZI PER CASA','cards':cards,'base':BASE['MF']+1,'noprof':True}
    r=make_scene('compiti',W+'/prof_scene.html',d,lead+D+2.5,[(TR,0,0),(f,lead,0),(TR,lead+D+0.5,0)]); r['real']=real; return r

def stills():
    for m in (1,2,3,4,5):
        o=f'{W}/s/map{m}.png'; v=f'{W}/s/map{m}.mp4'
        if os.path.exists(v) and not os.path.exists(o):
            sh(['ffmpeg','-v','error','-y','-ss',f'{dur(v)-1.4:.2f}','-i',v,'-frames:v','1',o])
