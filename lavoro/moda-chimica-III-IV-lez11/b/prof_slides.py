import json,re,sys
sys.path.insert(0,'.')
from common import *
cuts=json.load(open(W+'/cuts.json'))
def tmap(k,t):
    acc=0
    for a,b in cuts[k]:
        if t<a: return acc
        if t<=b: return acc+t-a
        acc+=b-a
    return acc
S=json.load(open(W+'/sents_raw.json')); AL={r['i']:r['t'] for r in json.load(open(W+'/align.json'))}
# correzioni di allineamento verificate sulla trascrizione
AL.update({5:134.05,6:167.75,15:508.3,16:559.46,21:640.5,22:673.0,18:601.5})
SKIP={4}   # frase della relazione non letta dalla prof
# proprieta' spezzata in voci d'elenco (testo identico al PDF)
s32=S[32].replace('⟦','').replace('⟧','')
props=[("Le proprietà salienti dei coloranti includono:",849.1),
 ("Affinità: misura la spontaneità con cui un colorante si fissa alla fibra.",None),
 ("Potere coprente: rappresenta la quantità di materiale tessile che si riesce a tingere con una dose unitaria di colorante.",None),
 ("Solidità: la resistenza della tinta ad agenti chimici e fisici come acqua, detersivi, luce e calore.",None),
 ("Potere egualizzante: indica la capacità di ottenere una tintura uniforme senza aloni.",None),
 ("Sostantività: specifica per i coloranti diretti, definisce la quantità di colore che rimane fissata alla fibra dopo il risciacquo.",None)]
PIECE_OF=lambda t:'A1' if t<508.13 else 'A2' if t<915.8 else 'A3' if t<1472 else 'A4' if t<1985.86 else 'A5'
def build():
    cards={k:[] for k in ['intro','A1','A2','A3','A4','A5','concl']}
    cards['intro'].append(dict(t=1.4,txt='Per terminare la produzione di un prodotto tessile si ricorre a diverse rifiniture di estetica come l’utilizzo di coloranti, tinture o stampe.'))
    for i,s in enumerate(S):
        if i in SKIP: continue
        if i==32:
            # tempi interni: affinita' 849 ; potere coprente 862 ; solidita' 872 ; egualizzante 894 ; sostantivita' 903
            T=[849.1,851.5,862.0,872.5,894.5,903.0]
            for (txt,_),t in zip(props,T): cards['A2'].append(dict(t=t,txt=cap(txt)))
            continue
        t=AL[i]; k=PIECE_OF(t)
        txt=cap(fix(s))
        cards[k].append(dict(t=t,txt=txt))
    C=[(2349.9,"Ripeto, sono altre situazioni chimiche che sono molto importanti per riuscire ad ottenere la resa definitiva del nostro capo, in modo tale che, come abbiamo già detto, possa riscontrare un determinato valore in commercio o meno."),
       (2371.6,"Durante il processo di nobilitazione dedicato al prodotto finito ovviamente determinerà anche un certo livello di resistenza o non resistenza a quelli che possono essere gli agenti atmosferici e i procedimenti di lavaggio di un capo."),
       (2389.5,"Infatti in questo caso è importante anche capire quanto elevata sia la resistenza di un colore."),
       (2443.9,"Quindi, in definitiva, quali sono le cose per noi importanti?"),
       (2448.1,"Tutti questi processi chimici che possono avvenire dalla struttura insita della fibra che noi andiamo a ricavare, fino a tutti i suoi processi di pulizia, quindi di trasformazione iniziale, fino ad arrivare ad essere filato, tessuto e infine prodotto finito."),
       (2490.1,"Quindi non sono delle nozioni a sé stanti, non sono delle sezioni da prendere e mettere da parte, ma sono delle nozioni che devono portarci a un filo conduttore finale.")]
    for t,x in C: cards['concl'].append(dict(t=t,txt=x))
    out={}
    for k,cs in cards.items():
        cs.sort(key=lambda c:c['t'])
        for c in cs: c['tp']=round(tmap(k,c['t']),3)
        # gruppi
        groups=[];cur=[];h=0
        for c in cs:
            ch=card_h(c['txt'])+22
            if k=='intro': pass
            if cur and (len(cur)>=3 or h+ch>760 or (cur[-1]['txt'].endswith(':') and False)):
                groups.append(cur);cur=[];h=0
            cur.append(c);h+=ch
        if cur: groups.append(cur)
        out[k]=groups
    return out
if __name__=='__main__':
    o=build()
    json.dump(o,open(W+'/groups.json','w'),ensure_ascii=False,indent=1)
    n=0
    for k,g in o.items():
        print(k,len(g),'gruppi',sum(len(x) for x in g),'card')
        n+=len(g)
        for gi,x in enumerate(g):
            end=(g[gi+1][0]['tp'] if gi+1<len(g) else None)
            print('  ',gi,[round(c['tp']) for c in x],'durata',None if end is None else round(end-x[0]['tp']))
    print('pagine prof',n)
