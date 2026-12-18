import json,os
B='/tmp/claude-0/s/604388703289/scratchpad/b/';D=B+'data/'
MAT='PSICOLOGIA';TITOLO="La psicologia: nascita e sviluppi"
SRC='/tmp/claude-0/s/604388703289/scratchpad/mat/lez2.mp4'
ARG=json.load(open(D+'argini.json'))
AT=[ARG['a%d'%i] for i in range(1,11)];END=ARG['end']
ARGT=["Che cos'è la mente","Le origini: il punto di vista dei filosofi","Le funzioni del cervello e i processi mentali","Dalla fisiologia alla psicologia scientifica","Wilhelm Wundt e lo strutturalismo","Le prime scuole di pensiero: funzionalismo e Gestalt","Comportamentismo e cognitivismo","Jean Piaget e lo sviluppo della mente","La psicologia oggi: aree di ricerca e ambiti di applicazione","La psicologia dell'emergenza"]
# slide (titolo) per argomento, in ordine di unità 's'
SLT={0:"Che cos'è la Mente?",1:"Le origini: il punto di vista dei filosofi",2:"Le funzioni del cervello e i processi mentali",3:"Le funzioni del cervello e i processi mentali",4:"Dalla Fisiologia alla Psicologia scientifica",5:"Dalla Fisiologia alla Psicologia scientifica",6:"Wilhelm Wundt e lo strutturalismo",7:"Wilhelm Wundt e lo strutturalismo",8:"Le prime scuole di pensiero: funzionalismo e Gestalt",9:"Le prime scuole di pensiero: funzionalismo e Gestalt",10:"Comportamentismo e cognitivismo",11:"Comportamentismo e cognitivismo",12:"Jean Piaget e lo sviluppo della Mente",13:"Jean Piaget e lo sviluppo della Mente",14:"La Psicologia oggi: aree di ricerca e ambiti applicativi",15:"La Psicologia oggi: aree di ricerca e ambiti applicativi",16:"Un focus moderno: la Psicologia dell’emergenza",17:"Un focus moderno: la Psicologia dell’emergenza"}
KW=[["scienza dell'anima","psyché e lógos","processi mentali","attività mentali"],
["Platone e Aristotele","Cartesio","dualismo","mente e corpo"],
["cervello","Phineas Gage","aree cerebrali","personalità"],
["fisiologi","hardware e software","Fechner","Donders","tempi di reazione"],
["Wundt","Lipsia, 1879","Titchener","strutturalismo"],
["funzionalismo","William James","Gestalt","Max Wertheimer"],
["comportamentismo","John Watson","cognitivismo","H.I.P."],
["Jean Piaget","epistemologia genetica","quattro stadi"],
["aree di ricerca","ambiti applicativi","psicologia clinica"],
["psicologia dell'emergenza","Covid-19","prevenzione"]]
def cap(t):
    t=t.strip();return t[0].upper()+t[1:]
def cards():
    U=json.load(open(D+'units.json'));S=json.load(open(D+'sync2.json'))['align']
    T=[x['t'] for x in S];out=[]
    # tempi distinti e crescenti
    for i in range(1,len(T)):
        if T[i]<=T[i-1]:T[i]=T[i-1]+4.0
    for i,u in enumerate(U):out.append(dict(i=i,arg=u['a'],s=u['s'],txt=cap(u['txt']),t=T[i],kind=u['t']))
    return out
if __name__=='__main__':
    for c in cards():print(c['i'],c['arg'],c['s'],round(c['t'],1),c['txt'][:50])
