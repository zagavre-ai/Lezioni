# Schema delle lunghezze del pantalone: ridisegnato a mano in vettoriale (coordinate = ritaglio a 260 dpi della pagina 4 del PDF)
import json
G='#3a3a3a';R='#E0303C';TX='#444';FS=44
SH=230 # spostamento a destra della figura dei pantaloni
def mir(x): return 814-x   # specchio della figura del corpo attorno a x=407
def T(x,y,s,w=''): return f'<text x="{x}" y="{y}" font-family="Figtree" font-weight="500" font-size="{FS}" fill="{TX}" {w}>{s}</text>'
def body():
    L=("M294,117 C262,190 238,280 233,360 C230,420 240,470 252,520 C270,570 300,600 306,650 C312,720 306,780 312,830 "
       "C322,900 362,940 362,1020 C362,1070 350,1100 296,1112 L293,1118")
    # specchio: riscrivo i punti con x' = 814-x
    import re
    def mirpath(p):
        out=[];tok=re.findall(r'[A-Za-z]|-?\d+\.?\d*',p);i=0
        while i<len(tok):
            t=tok[i]
            if t.isalpha(): out.append(t);i+=1
            else: out.append(f'{mir(float(t)):g}');out.append(tok[i+1]);i+=2
        s=''.join(o if o.isalpha() else o+',' for o in out);return s.replace(',',' ').replace('  ',' ')
    def fix(p):
        t=re.findall(r'[A-Za-z]|-?\d+\.?\d*',p);o='';k=0
        while k<len(t):
            if t[k].isalpha(): o+=t[k];k+=1
            else: o+=f'{t[k]},{t[k+1]} ';k+=2
        return o
    def mirror(p):
        t=re.findall(r'[A-Za-z]|-?\d+\.?\d*',p);o='';k=0
        while k<len(t):
            if t[k].isalpha(): o+=t[k];k+=1
            else: o+=f'{mir(float(t[k])):g},{t[k+1]} ';k+=2
        return o
    legs=[fix(L),mirror(L)]
    arm="M200,117 C187,180 185,260 192,320 C198,360 215,375 232,385"
    inner="M250,117 C246,200 238,300 232,385"
    hand="M214,462 C213,425 234,438 247,464 C252,492 240,516 224,522 C214,520 214,490 214,462"
    s=f'<rect x="181" y="116" width="453" height="1004" fill="none" stroke="{G}" stroke-width="3"/>'
    s+=f'<line x1="407" y1="116" x2="407" y2="1120" stroke="{G}" stroke-width="3"/>'
    for y in (318,519,720,921): s+=f'<line x1="181" y1="{y}" x2="634" y2="{y}" stroke="{G}" stroke-width="3"/>'
    for p in legs: s+=f'<path d="{p}" fill="none" stroke="#111" stroke-width="3"/>'
    for p in (arm,inner,hand): s+=f'<path d="{fix(p)}" fill="none" stroke="#111" stroke-width="3"/><path d="{mirror(p)}" fill="none" stroke="#111" stroke-width="3"/>'
    s+='<path d="M400,318 C410,330 410,342 407,354" fill="none" stroke="#111" stroke-width="3"/><path d="M414,318 C404,330 404,342 407,354" fill="none" stroke="#111" stroke-width="3"/>'
    s+='<path d="M407,354 L407,1120" stroke="#111" stroke-width="5"/>'
    s+='<path d="M402,470 C392,520 396,580 402,620 M412,470 C422,520 418,580 412,620 M401,900 C396,950 398,1000 404,1050 M413,900 C418,950 416,1000 410,1050" fill="none" stroke="#111" stroke-width="2.5"/>'
    return s
def pants():
    Lp=[(1052,355),(1048,628),(1033,763),(1028,888),(1020,1068),(1018,1120)]
    Rp=[(2509-x,y) for x,y in reversed(Lp)]
    shape="M1093,113 C1060,160 1053,240 1052,355 "+" ".join(f"L{x},{y}" for x,y in Lp[1:])+" L1220,1120 L1250,380 L1254,355 L1258,380 L1292,1120 "+" ".join(f"L{x},{y}" for x,y in Rp)+" C1457,240 1450,160 1416,113 Z"
    cols=[(113,355,'#E4EEEE'),(355,628,'#C4D9D7'),(628,763,'#A9C9C5'),(763,888,'#8CB8B2'),(888,1068,'#6BA69F'),(1068,1120,'#3E9288')]
    s=f'<defs><clipPath id="cp"><path d="{shape}"/></clipPath></defs><g clip-path="url(#cp)">'
    for a,b,c in cols: s+=f'<rect x="1000" y="{a}" width="520" height="{b-a}" fill="{c}"/>'
    s+='</g>'
    s+=f'<path d="{shape}" fill="none" stroke="{G}" stroke-width="2.5"/>'
    s+=f'<path d="M1095,84 Q1255,100 1412,84 L1417,113 Q1255,124 1093,113 Z" fill="#E4EEEE" stroke="{G}" stroke-width="2.5"/>'
    s+=f'<rect x="1052" y="113" width="405" height="1007" fill="none" stroke="{G}" stroke-width="3"/><line x1="1254.5" y1="113" x2="1254.5" y2="1120" stroke="{G}" stroke-width="3"/>'
    s+=f'<path d="M1177,124 L1158,192 M1333,124 L1352,192" stroke="{G}" stroke-width="2.5" fill="none"/>'
    return s
LV=[ # chiave, y rosso, y grigio, etichetta sinistra (righe), etichetta destra
 ('shorts',353,355,['Shorts (corto) =','UA × 1,2 + 4 cm'],'Shorts (corto) = 29,2 cm'),
 ('bermuda',626,628,['Bermuda = UA × 3 – 8 cm'],'Bermuda = 55 cm'),
 ('capri',762,763,['Capri = UA × 3 + 5 cm'],'Capri = 68 cm'),
 ('pinocchietto',886,888,['Pinocchietto = UA × 3,5'],'Pinocchietto = 73,5 cm'),
 ('caviglia',1066,1068,['Alla caviglia =','UA × 5 – 5 cm'],'Alla caviglia = 100 cm'),
 ('terra',1120,1120,['A terra = UA × 5'],'A terra = 105 cm')]
def lev_left(k):
    for key,yr,yg,lab,rt in LV:
        if key==k:
            s=f'<line x1="407" y1="{yr}" x2="1190" y2="{yr}" stroke="{R}" stroke-width="3"/>'
            for i,l in enumerate(lab): s+=T(640,yr-12-(len(lab)-1-i)*54,l)
            return s
def lev_right(k):
    for key,yr,yg,lab,rt in LV:
        if key==k:
            return f'<line x1="{1457+SH}" y1="{yg}" x2="{1815+SH+300}" y2="{yg}" stroke="#777" stroke-width="3"/>'+T(1471+SH,yg-12,rt)
def svg(inner,vb='150 60 2300 1100'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="100%" height="100%">{inner}</svg>'
def groups():
    g={'corpo':body(),'pantaloni':f'<g transform="translate({SH},0)">{pants()}</g>'}
    for k,*_ in LV: g[k]=lev_left(k)+lev_right(k)
    return g
if __name__=='__main__':
    g=groups();open('/home/user/lez04/build/svg/schema_lunghezze.svg','w').write(svg(''.join(g.values())))
    print('ok')
