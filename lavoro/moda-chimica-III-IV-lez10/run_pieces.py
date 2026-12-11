import json,sys
sys.path.insert(0,'/work/lez10')
from prof import *
from PIL import Image,ImageDraw
m=Image.new('L',(128,128),0);ImageDraw.Draw(m).ellipse((1,1,126,126),fill=255);m.convert('RGB').save(W+'/mask.png')
P=json.load(open(B+'/plan.json'));I=P['ins'];Tp={t['n']:t for t in P['topics']}
# (nome, i0, i1, argomento)
L=[('T1a',Tp[1]['a'],I['A1'],1),('T1b',I['A1']+1,Tp[1]['b'],1),('T2a',Tp[2]['a'],I['A2'],2),('T2b',I['A2']+1,Tp[2]['b'],2),
   ('T3a',Tp[3]['a'],I['A3'],3),('T3b',I['A3']+1,Tp[3]['b'],3),('T4',Tp[4]['a'],Tp[4]['b'],4),('T5a',Tp[5]['a'],I['A5'],5),('T5b',I['A5']+1,Tp[5]['b'],5)]
TIT={t['n']:t['titolo'] for t in P['topics']}
if __name__!="__main__": pass
elif sys.argv[1]=="count":
    res={}
    for nm,a,b,n in L: r=piece(nm,a,b,TIT[n],'',0,dry=True); res[nm]=r['n']; print(nm,r['n'],round(r['dur']))
    json.dump(res,open(B+'/nslides.json','w'))
else:
    base=json.load(open(B+'/pages_base.json'))
    for nm,a,b,n in L:
        r=piece(nm,a,b,TIT[n],f'ARGOMENTO {n} · LA PROFESSORESSA SPIEGA',base[nm]); print(nm,'ok',round(r['dur'],1),flush=True)
    print('TUTTI')
