import json,math,sys,os,hashlib
sys.path.insert(0,'/home/user/work/build')
from lib import *
from PIL import Image
M=W+'/mat'
S=json.load(open(M+'/card_frasi.json'));IM=json.load(open(M+'/imgmap.json'));PC=json.load(open(M+'/pieces.json'))
KEYS={1:["Tecnologia di produzione","Fili rettilinei, curvilinei, mistilinei","Codici numerici","Peso effettivo","Aspetto visivo e tattile"],
2:["Effetti minuti","Brillantina","Fil à fil","Grisaglia","Pied de poule"],
3:["Rigati","Gessato","Seersucker","Scozzesi","Principe di Galles"],
4:["Traforati","Dévoré","Filet","Sangallo","Tulle"],
5:["Tessuti a pelo","Velluto","Fustagno","Flanella","Loden"],
6:["Coste","Denim","Operati e jacquard","Damasco","Broccato"],
7:["Leggeri","Increspati","Rustici","Elasticizzati","Organza"]}
def s_of_f(fidx):
    for x in S:
        if x['src']>=fidx:return x['i']
    return len(S)
def hgt(t,cpl): return math.ceil(len(t)/cpl)*54+50
def gruppi(sents,imgs):
    """sents: lista indici S; ritorna slide [(lista_sent, lista_img)]"""
    out=[];i=0;carry=[]
    while i<len(sents):
        # decidi se questa slide ha immagini: immagini con frase in [sents[i], ...]
        g=[];tot=0
        for j in range(i,len(sents)):
            si=sents[j]
            has=any(im['si']==si or (g and im['si'] in [s for s in g]) for im in imgs)
            # altezza stimata (con immagini: cpl più basso)
            newimg=[im for im in imgs if im['si'] in g+[si]]
            cpl=44 if (newimg or carry) else 69
            h=hgt(S[si]['testo'],cpl)+(26 if g else 0)
            if g and (len(g)>=3 or tot+h>860): break
            # non mettere in un gruppo frasi con immagini diverse oltre 2 immagini
            g.append(si);tot+=h
        im=[x for x in imgs if x['si'] in g]
        if not im and carry: im=carry[:]; 
        carry=[x for x in im][:2]
        out.append((g,im[:2]));i+=len(g)
    return out
def scala(im,maxw,maxh):
    r=min(maxw/im['w'],maxh/im['h'],1.6);return int(im['w']*r),int(im['h']*r)
if __name__=='__main__':
    for x in IM: x['si']=s_of_f(x['frase']) if x['frase'] is not None else None
    usate=set();pag=0;slides={}
    with R() as r:
        os.makedirs(OUT+'/sl',exist_ok=True)
        for pi,p in enumerate(PC):
            sents=list(range(p['s0'],p['s1']))
            imgs=[x for x in IM if x['si'] is not None and x['si'] in sents and x['img'] not in usate]
            for x in imgs:usate.add(x['img'])
            G=gruppi(sents,imgs);sl=[]
            for g,im in G:
                pag+=1;cards=[S[i]['testo'] for i in g]
                ims=[]
                n=len(im)
                for x in im:
                    w,h=scala(x,430,(540 if n==1 else 330));ims.append((x['img'],w,h))
                states=[]
                for a in range(len(g)):
                    h=hashlib.md5((str(cards)+str(a)+str(ims)+str(pag)).encode()).hexdigest()[:10]
                    pth=f'{OUT}/sl/p{pi:02d}_{pag:03d}_{a}.png'
                    r.shot(prof_html(cards,a,p['titolo'],KEYS[p['arg']],ims,pag),pth)
                    states.append(pth)
                sl.append(dict(sents=g,t0=[S[i]['t0'] for i in g],states=states,imgs=[x['img'] for x in im],pag=pag))
            p['slides']=sl
    json.dump(PC,open(M+'/pieces_slides.json','w'),ensure_ascii=False)
    print('slide',pag,'immagini usate',len(usate),'di',len(IM))
