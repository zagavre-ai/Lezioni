import json,re
T=json.load(open('/work/lez10/trasc.json'));segs=T if isinstance(T,list) else T['segmenti']
AL={o['k']:o for o in json.load(open('/work/lez10/b/align2.json'))}
S=json.load(open('/work/lez10/b/pdf_frasi.json'))
def endsent(j): return segs[j]['testo'].strip()[-1:] in '.?!'
def before(k):
    """indice dell'ultima seg prima dell'inizio della frase k, spostato indietro finché la frase è finita"""
    j=AL[k]['seg']-1
    while j>0 and not endsent(j): j-=1
    return j
# argomenti: (titolo, frase iniziale PDF, frase finale esclusa)
TOP=[('Gli ausiliari tessili',0),('Oleanti, imbozzimatura e apprettatura',66),('Detergenti e tensioattivi',77),('Candeggio e azzurranti ottici',115),('Analisi chimica degli ausiliari',141)]
start=[0]+[before(k)+1 for _,k in TOP[1:]]
INS={'A1':before(53),'A2':before(76),'A3':before(81),'A4':before(141),'A5':before(148)}
INTRO_END=5
plan={'topics':[],'intro':[0,INTRO_END],'ins':INS}
for n,(t,k) in enumerate(TOP):
    a=start[n]; b=(start[n+1]-1) if n<4 else len(segs)-1
    if n==0: a=INTRO_END+1
    plan['topics'].append({'n':n+1,'titolo':t,'a':a,'b':b})
json.dump(plan,open('/work/lez10/b/plan.json','w'),indent=1)
for x in plan['topics']: print(x,round(segs[x['a']]['inizio']),round(segs[x['b']]['fine']))
print(INS,{k:round(segs[v]['fine']) for k,v in INS.items()})
# controllo gap lunghi e segmenti
g=[(round(segs[i+1]['inizio']-segs[i]['fine'],2),i) for i in range(len(segs)-1)]
print('gap>1.2:',sum(1 for x,_ in g if x>1.2),'max',max(g),'gap<0.2:',sum(1 for x,_ in g if x<0.2))
