import sys; sys.path.insert(0,'/home/user/w/vec')
from tab import *; from run11 import cmp
n='s03'; im=cv2.imread(f'/home/user/w/figs/{n}.png'); H,W=im.shape[:2]
TEAL='#1b7a74'; MAG='#e6007e'; HTX='#3c9d98'; LC='#9fc8c5'; FILL='#d1e2e0'
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#fff"/>']
def table(vx,hy,rows,fillrows=(),fillcols=(),hdr=0,colors=None,lw=2):
    for r in fillrows: s.append(f'<rect x="{vx[0]}" y="{hy[r]}" width="{vx[-1]-vx[0]}" height="{hy[r+1]-hy[r]}" fill="{FILL}"/>')
    for c in fillcols:
        s.append(f'<rect x="{vx[c]}" y="{hy[0]}" width="{vx[c+1]-vx[c]}" height="{hy[-1]-hy[0]}" fill="#d1e2e0"/>')
    for y in hy: s.append(f'<line x1="{vx[0]}" x2="{vx[-1]}" y1="{y}" y2="{y}" stroke="{LC}" stroke-width="{lw}"/>')
    for x in vx: s.append(f'<line x1="{x}" x2="{x}" y1="{hy[0]}" y2="{hy[-1]}" stroke="{LC}" stroke-width="{lw}"/>')
    for r,row in enumerate(rows):
        for c,txt in enumerate(row):
            lines=txt if isinstance(txt,list) else [txt]
            x0,x1=int(vx[c])+lw+3,int(vx[c+1])-lw-3; y0,y1=int(hy[r])+lw+3,int(hy[r+1])-lw-3
            bl=cell_lines(im,x0,y0,x1,y1,thr=185 if (r>hdr or fillrows==()) else 200,gap=4)
            if len(bl)!=len(lines): print('MISMATCH',r,c,len(bl),lines)
            for t,b in zip(lines,bl):
                col=colors(r,c) if colors else '#111'
                s.append(fit_text([(t,col)],b,weight=500))
vx=[17.5,464,561,657,754.5,851.5,948,1044.5,1176]; hy=[18,65,109.5,154.5,200,245,290.5,335.5,406.5,451.5]
rows=[['Taglie','38','40','42','44','46','48','Differenze'],
['Altezza','164','166','168','170','172','174','+2'],
['Semicirconferenza torace','38','40','42','44','46','48','+2'],
['Semicirconferenza seno','41','43','45','47','49','51','+2'],
['Semicirconferenza vita','30','32','34','36','38','40','+2'],
['Semicirconferenza bacino','43','45','47','49','51','53','+2'],
['Lunghezza vita dietro (2 UA)','41','41,5','42','42,5','43','43,5','+0,5'],
[['Lunghezza manica da ossicino omero ad','ossicino polso (3 UA – 3 cm)'],'58,5','59,25','60','60,75','61,5','62,25','+0,75'],
['Lunghezza gamba esterna a terra (5 UA)','102,5','103,75','105','106,25','107,5','108,75','+1,25']]
table(vx,hy,rows,fillrows=(0,),colors=lambda r,c: HTX if r==0 else (MAG if c==3 else '#111'))
# circle diagram (crop offset y0=330)
oy=330; cx,cy,R=575.5,629.5+oy,378
s.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{TEAL}" stroke-width="3"/>')
s.append(f'<line x1="{cx-R}" x2="{cx+R}" y1="{cy}" y2="{cy}" stroke="{TEAL}" stroke-width="3"/>')
s.append(f'<line x1="{cx+1.5}" x2="{cx+1.5}" y1="{cy-R}" y2="{cy+R}" stroke="{TEAL}" stroke-width="3"/>')
s.append(f'<path d="M{cx+1.5},{cy-R} A{R},{R} 0 0 0 {cx+1.5},{cy+R} Z" fill="none" stroke="{MAG}" stroke-width="3.5"/>')
s.append(f'<line x1="144" y1="{1015+oy}" x2="312" y2="{903+oy}" stroke="{MAG}" stroke-width="2"/>')
def T(t,reg,col=TEAL,w=400):
    b=inkext(im,reg[0],reg[1]+oy,reg[2],reg[3]+oy,thr=190); s.append(fit_text([(t,col)],b,weight=w))
for t,reg in [('A',(560,205,595,242)),('B',(962,610,998,648)),('C',(558,1018,595,1054)),('D',(152,610,188,648)),
 ('Circonferenza',(920,212,1175,258)),('+4 cm',(985,262,1110,302)),
 ('Sx Dietro',(350,472,486,508)),('+1 cm',(396,510,486,542)),('Dx Dietro',(664,472,800,508)),('+1 cm',(664,510,756,542)),
 ('Sx Davanti',(330,717,486,753)),('+1 cm',(396,755,486,787)),('Dx Davanti',(664,717,822,753)),('+1 cm',(664,755,756,787)),
 ('Semicirconferenza',(2,1008,336,1050)),('+2 cm',(110,1056,226,1094))]: T(t,reg)
# second table
vx2=[8.5,248,377.5,508.5,776.5,908,1039,1169.5]; hy2=[1540,1604.5,1643]
rows2=[[['Variazione taglie','(inferiori e superiori)'],'–2','–1',['Taglia prototipo','(radice del piano taglie)'],'+1','+2','+3'],['Piano taglia','38','40','42','44','46','48']]
table(vx2,hy2,rows2,fillcols=(0,),colors=lambda r,c: HTX if c==0 else (MAG if c==3 else TEAL))
s.append('</svg>'); open('/home/user/w/vec/s03.svg','w').write(''.join(s))
cmp('s03',None,0.7)
