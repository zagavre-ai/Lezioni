import sys,os,json,re
sys.path.insert(0,os.path.dirname(__file__))
import mappe,mappe_def
from mappe import *
SUB=[('0,7 cm','zero virgola sette centimetri'),('1,5-2 cm','da uno virgola cinque a due centimetri'),('1 cm','un centimetro'),('3 cm','tre centimetri'),('4 cm','quattro centimetri'),('5 cm','cinque centimetri'),
 ('DAV = davanti','D A V, cioè davanti'),('DT = dietro','D T, cioè dietro'),('DF = diritto filo','D F, cioè diritto filo'),('DX/SX = destra/sinistra','D X e S X, cioè destra e sinistra'),('CNTR = contro','C N T R, cioè contro'),
 ('(DF)','D F'),(' → ',': '),('CAD','C A D'),('(rimesse)','rimesse'),('(preferibili)','preferibili'),('(MASCHERINE)','mascherine'),(' / ',' e '),('E-commerce','E-commerce')]
def say(t):
    for a,b in SUB: t=t.replace(a,b)
    return t
def cap(t): 
    t=t.lower();return t[0].upper()+t[1:]
out=[];idx={}
for n,sp in mappe_def.M.items():
    m=Map(sp);m.build();k=1;idx[n]=[]
    boxes={b['id']:b for b in m.boxes}
    spec={}
    for col in sp['cols']:
        for br in col['br']: spec[br['id']+'h']=br['head'];spec[br['id']+'b']=br['body']
    for i in m.order:
        if i=='c': txt=cap(sp['center'])+'.'
        elif i.endswith('h'): txt=cap(spec[i]).replace('d\'indosso',"d'indosso")+'.'
        else:
            parts=[]
            for kind,t in spec[i]:
                t=say(t).rstrip(':').rstrip('.')
                parts.append(t[0].upper()+t[1:]+('.' ))
            txt=' '.join(parts)
        nome=f'MAPPA_{n}_{k:02d}';out.append({'nome':nome,'testo':say(txt) if i=='c' or i.endswith('h') else txt});idx[n].append((nome,i));k+=1
for o in out:
    for a,b in [('Digitalizzazione e cad.','Digitalizzazione e C A D.'),('Dime (mascherine).','Dime, mascherine.'),('Diritto filo D F.','Diritto filo, D F.')]: o['testo']=o['testo'].replace(a,b)
json.dump(out,open(W+'mappe/testi_mappe.json','w'),ensure_ascii=False,indent=1)
json.dump(idx,open(W+'mappe/voci_idx.json','w'))
for o in out: print(o['nome'],'|',o['testo'])
