import json,re
MATERIA='Chimica applicata e nobilitazione dei materiali per i prodotti della moda'
U=json.load(open('/home/user/w/b/units.json'))
_F=json.load(open('/home/user/w/b/Tfinal.json'));T=_F['T'];DROP=set(_F['drop'])
# refusi corretti SOLO nelle nostre grafiche (elencati nel rapporto)
REF=[('Bombix','Bombyx'),('4 o 5 cinque mute','4 o 5 mute'),('ed è influenzate','ed è influenzata'),('dai 800 ai 1500','da 800 a 1500'),
 ('si esegue un estrazione','si esegue un\'estrazione'),('prodotta piccole quantità','prodotta in piccole quantità'),('Antherea','Antheraea'),
 ('Nosema bombicis','Nosema bombycis'),('Botrytis banyans','Botrytis bassiana'),('già trattata precedentemente.','già trattata precedentemente).'),
 ('(del quale abbiamo','(del quale abbiamo')]
def fix(u):
    for a,b in REF: u=u.replace(a,b)
    u=u.replace('gelso bianco ,','gelso bianco,')
    return u
def sub(h):
    for a,b in [('Na2CO3','Na<sub>2</sub>CO<sub>3</sub>'),('Na2​CO3​','Na<sub>2</sub>CO<sub>3</sub>'),('K3PO4','K<sub>3</sub>PO<sub>4</sub>'),('SnCl4','SnCl<sub>4</sub>'),('−NH2','−NH<sub>2</sub>')]:
        h=h.replace(a,b)
    return h
def card_html(u):
    u=fix(u)
    u=u[0].upper()+u[1:]
    if u.endswith(';'): u=u[:-1]+'.'
    m=re.match(r'^([^:]{2,45}):\s(.*)$',u)
    if m and len(m.group(1).split())<=6 and m.group(1)[0].isalpha():
        u='<b>'+m.group(1)+'</b>: '+m.group(2)
    return sub(u)
BLOCKS=[ # (arg, titolo slide, u_da, u_a)
 (1,"L'origine della seta e il ciclo vitale del baco",2,13),
 (1,"La struttura chimica della seta",14,19),
 (2,"Le proprietà esteriori della seta",20,41),
 (2,"L'allevamento del baco e la stufatura",42,52),
 (2,"Le proprietà fisiche della seta",53,66),
 (2,"Il comportamento chimico e le proprietà tintorie",67,73),
 (3,"La produzione: stufatura e cernita",74,84),
 (3,"Macerazione, scopinatura e trattura",85,91),
 (3,"La sgommatura",92,97),
 (3,"La carica e il craquant",98,106),
 (4,"L'analisi per il riconoscimento",107,117),
 (4,"Gli usi della seta",118,122),
 (4,"Lavaggio, stiratura e conservazione",123,132),
 (4,"Prodotti e residui degli impieghi",133,137),
 (4,"La classificazione commerciale e geografica",138,150),
 (4,"Il titolo e il denaro",151,154),
 (4,"Sete selvatiche, seta di ragno e bisso",155,160),
 (4,"Finissaggio, bozzoli e analisi al microscopio",161,170),
 (4,"Le sete selvatiche",171,171),
 (4,"Il rendimento industriale",175,176),
 (4,"La carica e la devetrificazione",179,180),
]
KW=['seritteri','fibroina','sericina','filiera','cristalliti','scleroproteina','anfoterico','anfotera','ponti disolfuro','diapausa','bozzolo','crisalide','bachicoltura','stufatura','cernita','macerazione','scopinatura','trattura','sgommatura','carica','devetrificazione','craquant','fruscio','bavella','igroscopicità','coibente','souple','seta cotta','seta cruda','cascami','strusa','banco','strazza','titolo','denaro','tussah','bisso','seta di ragno','rosso di rutenio','reattivo di Schweitzer','bozzime','spelaia','mano','lucentezza','finezza','tenacità','semicotta','caricata','greggia','Bombyx mori','Morus alba','gelso','filugello','crivellatura','ossidanti','candeggina','formaldeide','xantoproteica']
def kws(texts):
    t=' '.join(texts).lower(); out=[]
    for k in KW:
        if k.lower() in t and k not in out: out.append(k)
    return out[:5]
