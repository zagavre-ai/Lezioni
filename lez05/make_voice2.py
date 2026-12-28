import sys,os,json,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
import pieces,plan,vox
from pieces import *
from make_voice import TXT,vf,have,TOP,pg,im,cap
import openpyxl
from lib import R
XL=SC+'wt_voci/scambio/alb-alimentazione-III-IV-lez05/materiale_prof/Lezione 05 - Origine animale - Test di verifica.xlsx'
def verifica_items():
    ws=openpyxl.load_workbook(XL).active; it=[]
    for r in ws.iter_rows(min_row=2,values_only=True):
        if not r[0]: continue
        c=lambda x:' '.join(str(x).split())
        it.append({'p':c(r[0]),'a':c(r[1]),'w':[c(x) for x in r[2:5]],'ref':'','tutte':[c(x) for x in r[1:]]})
    return it
def cover():
    nm='COP'
    if os.path.exists(OUT+'pezzi/%s.ok'%nm): return
    vw,vd=vox.prep_voice('A0_BENVENUTO',VOX); words=vox.words_of(vw)
    match=['come è fatta la carne e come arriva sulla tavola','come si classifica','come si conserva i salumi e la carne processata','il suo valore nutrizionale e la sostenibilità','poi passeremo ai prodotti ittici i pesci','i molluschi e i crostacei']
    tt=vox.rows_times(match,words,vd)
    v0=1.0; D=v0+vd+1.2; T=nfr(D); seq=[]
    st={'kind':'cover','dark':True,'title':'Origine animale','sub':'Scienza e cultura dell’alimentazione','rows':TOP,'img':im('IMG_COPERTINA'),'page':pg('COP')}
    with R() as r:
        r.load()
        ev=[(i,(v0+tt[i]-0.25) if i else 0.0) for i in range(len(TOP))]
        for j,(i,t) in enumerate(ev):
            f0=nfr(t) if j else 0; nx=nfr(ev[j+1][1]) if j+1<len(ev) else T
            if nx>f0: seq+=anim_seq(r,'%s_c'%nm,st,i,nx-f0)
    a=mix([(vw,v0)],D,OUT+'pezzi/%s_mix.wav'%nm)
    finish_piece(nm,'rows',seq,a,bg='dark',bgvideo=BG); open(OUT+'pezzi/%s.ok'%nm,'w').write('1')
def arg():
    st={'kind':'rows','dark':True,'label':'IN QUESTA LEZIONE','title':'Gli argomenti','rows':TOP,'page':pg('ARG'),'showall':True,'sm':True}
    pieces.static_card('ARG',st,[(i,i*1.6) for i in range(6)],11.0)
def mf(nm,mk):
    if os.path.exists(OUT+'pezzi/%s.ok'%nm): return
    from maps import MAPS
    m=MAPS[mk]; N=m['nodes']; D=4.0; T=nfr(D)
    st={'kind':'map','question':m['question'],'nodes':N,'page':pg(nm)}
    with R() as r:
        r.load(); r.setup(st)
        if m.get('qfs'): r.pg.evaluate("q=>{document.querySelector('.mapq').style.fontSize=q+'px'}",m['qfs'])
        f=OUT+'png/%s_all.png'%nm; r.shot(f,len(N),1.0,alpha=False)
    a=mix([(vox.bed(D,OUT+'pezzi/bed_%d.wav'%T),0)],D,OUT+'pezzi/%s_mix.wav'%nm)
    finish_piece(nm,'mappa',[(f,T)],a,bg='white'); open(OUT+'pezzi/%s.ok'%nm,'w').write('1')
def spiegone():
    t=TXT['Z4_SPIEGONE_PARTE2']; S=sentences(t)
    G=[(S[0:3],'IMG_MUSCOLO'),(S[3:4],'IMG_MACELLAZIONE_TAVOLA'),(S[4:5],'M2'),(S[5:7],'IMG_CONSERVAZIONE_CARNE'),(S[7:],'IMG_SALUMI')]
    sl=[]
    for rows,imn in G:
        if not rows: continue
        img='file://'+OUT+'png/M2_all.png' if imn=='M2' else im(imn)
        sl.append({'label':'RIPASSO DELLA PARTE PRECEDENTE','title':'Quello che abbiamo visto','rows':rows,'img':img})
    pieces.slides_voice('SPIEGONE','Z4_SPIEGONE_PARTE2',sl,pg('SPIEGONE'),jingle='repaso.wav')
def gloss():
    t=TXT['Z1_GLOSSARIO']; S=sentences(t)[1:]
    sl=[{'label':'GLOSSARIO','title':'Le parole della lezione','rows':S[i:i+4]} for i in range(0,len(S),4)]
    pieces.slides_voice('GLOSS','Z1_GLOSSARIO',sl,pg('GLOSS'),jingle='repaso.wav')
def rip():
    t=TXT['Z2_RIPASSO_FINALE']; S=sentences(t)[1:]
    sl=[]
    for s in S:
        h,b=s.split(':',1); rows=[cap(x.strip().rstrip('.')+'.') for x in b.split(';') if x.strip()]
        sl.append({'label':'RIPASSO FINALE','title':h.strip(),'rows':rows})
    pieces.slides_voice('RIP','Z2_RIPASSO_FINALE',sl,pg('RIP'),jingle='repaso.wav')
def verif():
    it=verifica_items(); json.dump(it,open(HERE+'/verifica.json','w'),ensure_ascii=False,indent=1)
    pieces.quiz(0,'Verifica finale',[{'p':x['p'],'a':x['a'],'w':x['w']} for x in it],pg('VERIF'),nm='VERIF',label='VERIFICA FINALE · PER CONTINUARE SERVE ALMENO L’80%',per=13.5)
def compiti():
    pieces.static_card('COMPINTRO',{'kind':'titolo','dark':True,'k':'DA FARE A CASA','title':'Compiti','sub':None,'page':pg('COMPINTRO') or 0},[(0,0)],3.5,[(KIT+'suoni/titolo.wav',0)])
    t=TXT['Z3_COMPITI']; S=sentences(t)
    # S: Compiti. / Rispondi alle seguenti domande. / Prima domanda: ... ? ...
    pdf=json.load(open(HERE+'/compiti.json'))['esercizi']
    sl=[{'label':'COMPITI','title':'Rispondi alle seguenti domande','rows':[x['testo']]} for x in pdf]
    sl.append({'label':'COMPITI','title':'Consegna','rows':['Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.']})
    pieces.slides_voice('COMPITI','Z3_COMPITI',sl,pg('COMPITI'),jingle=None,sm=False)
if __name__=='__main__':
    for f in (sys.argv[1:] or ['cover','arg','spiegone','gloss','rip','verif','compiti']):
        if f=='mf':
            for m in ('M1','M2','M3','M4','M5'): mf('MF_'+m,m)
        else: globals()[f]()
        print('ok',f,flush=True)
