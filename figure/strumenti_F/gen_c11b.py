from common import *
im=load('../w/fig/c11_b.png')
T=[]
def t(box,s,**k): T.append(text_el(im,box,s,**k))
C=dict(mode='cyan',weight=600,color='#3fb8ee',fs=10.5,notl=True)
for s,b in [('A',(24,16,38,28)),('R',(60,0,72,10)),('R1',(77,0,92,10)),('T2',(55,11,70,19)),('T4',(81,11,93,20)),('T1',(95,10,108,19)),('B',(121,8,133,18)),('T',(141,71,152,83)),('T5',(144,99,158,111)),('C',(1,130,13,141)),('T3',(57,136,72,146)),('D',(145,130,158,141)),('E1',(2,268,18,281)),('F1',(78,263,93,275)),('G1',(143,268,159,280))]:
    t(b,s,**C)
t((16,293,26,303),'E',fixed=(18,295,24,301),color='#7a7a7a',weight=500)
t((78,297,89,307),'F',fixed=(80,299,87,305),color='#7a7a7a',weight=500)
t((137,292,148,302),'G',fixed=(139,294,146,300),color='#7a7a7a',weight=500)
G=dict(weight=500,thr=212,fs=10.0)
for s,b in [('Mappa di trasformazione',(10,520,150,538)),('Sagoma del davanti',(205,281,315,296)),('Sagoma della controtasca',(370,187,506,202)),('Sagoma della paramontura',(368,305,506,321)),
 ('Sagoma della',(186,436,265,449)),('fodera sacco',(188,449,260,460)),('tasca piccola',(188,461,264,475)),('Sagoma della',(296,436,373,449)),('fodera sacco',(297,449,372,460)),('tasca grande',(297,461,370,473)),
 ('Sagoma della',(170,592,248,604)),('bottoniera',(178,604,241,617)),('Sagoma della',(289,592,366,604)),('bottoniera',(296,604,359,617)),('Sagoma dei',(404,592,473,604)),('passanti',(411,604,466,618))]:
    t(b,s,**G)
INS=inside_mask('../w/fig/c11_b.png')
W_=dict(mode='light',thr=198,color='#ffffff',weight=500,inside=INS)
t((258,89,316,106),'Pantalone 1j',**W_)
t((266,108,308,124),'davanti',**W_)
for cx,cy in [(249,203),(436,116),(435,240),(215,381),(333,381),(207,544),(322,544)]:
    t((cx-7,cy-12,cx+7,cy+12),'DF',rot=-90,**W_)
t((432,566,448,582),'DF',**W_)
open('texts_c11b.txt','w').write('\n'.join(f"{x['s']}\t{x['x0']}\t{x['y0']}\t{x['x1']}\t{x['y1']}\t{x['fs']:.1f}" for x in T))
ex=[(0,0,1,1)]
exc=[(x['x0']-1,x['y0']-1,x['x1']+1,x['y1']+1) for x in T if x['color']!='#ffffff']  # TIGHT
res=(build('c11b','../w/fig/c11_b.png',T,exc,'capo11_fig2.svg',dlum=222,dsat=45))
s=open('capo11_fig2.svg').read()
s=s.replace('</svg>','<path d="M66.8 7.8L75.8 19.8" fill="none" stroke="#3fb8ee" stroke-width="1"/><path d="M81.5 7.5L80.8 20.8" fill="none" stroke="#3fb8ee" stroke-width="1"/>\n</svg>')
open('capo11_fig2.svg','w').write(s); print(res)
