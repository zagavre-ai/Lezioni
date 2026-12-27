import json,sys
sys.path.insert(0,'/home/user/work/b')
INK='#0B1530'; BLU='#2060AF'; CEL='#7DB4F2'
def build(kind):
    S=13.0; ox,oy=330,40
    X=lambda x:ox+x*S; Y=lambda y:oy+y*S
    d=(kind=='dietro')
    BD=23.0 if d else 24.0; F1=19.5; A1y=1.5 if d else 1.0; dart=3.0 if d else 2.0; dl=12.0 if d else 10.0
    P=lambda x,y:(X(x),Y(y))
    def line(a,b,c=INK,w=3,dash=''):
        (x1,y1),(x2,y2)=P(*a),P(*b); return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
    def pt(n,x,y,dx=10,dy=-8):
        px,py=P(x,y); return f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" fill="{BLU}"/><text x="{px+dx:.1f}" y="{py+dy:.1f}" font-family="FigB" font-size="26" fill="{BLU}">{n}</text>'
    steps=[]
    steps.append(dict(svg=line((0,-3),(0,60),CEL,2,'8 6')+line((-3,0),(BD+3,0),CEL,2,'8 6')+pt('A',0,0,-30,-10),chip='Angolo retto con vertice in <b>A</b>'))
    steps.append(dict(svg=line((0,0),(0,58),INK)+pt('B',0,18,-30,8)+line((0,18),(BD,18),CEL,2,'8 6')+pt('D',BD,18,12,8),chip='Livello bacino <b>B</b>: UA – 3 cm = <b>18 cm</b>'))
    steps.append(dict(svg=pt('C',0,58,-30,8)+line((0,58),(BD,58),CEL,2,'8 6')+pt('E',BD,58,12,8)+line((BD,0),(BD,58),INK)+pt('F',BD,0,12,-10),chip='Lunghezza gonna <b>C</b>: <b>58 cm</b>'))
    steps.append(dict(svg=line((0,0),(BD,0),INK,3)+line((0,18),(BD,18),INK,2,'3 5'),chip=('Larghezza bacino <b>BD</b>: ½ semicirconferenza – 0,5 cm = <b>23 cm</b>' if d else 'Larghezza bacino <b>BD</b>: ½ semicirconferenza + 0,5 cm = <b>24 cm</b>')))
    steps.append(dict(svg=pt('A1',0,A1y,-44,14)+pt('F1',F1,0,10,-12)+line((0,A1y),(F1,0),INK,3),chip=('Vita: <b>F1</b> a 19,5 cm da A; <b>A1</b> 1,5 cm più in basso' if d else 'Vita: <b>F1</b> a 19,5 cm da A; <b>A1</b> 1 cm più in basso')))
    gx,gy=F1/2,(A1y)/2; hx,hy=BD/2,18.0
    import math
    vx,vy=hx-gx,hy-gy; L=math.hypot(vx,vy); ux,uy=vx/L,vy/L
    ix,iy=gx+ux*dl,gy+uy*dl
    tx,ty=F1,-A1y; tl=math.hypot(tx,ty); tx,ty=tx/tl,ty/tl
    g1=(gx-tx*dart/2,gy-ty*dart/2); g2=(gx+tx*dart/2,gy+ty*dart/2)
    steps.append(dict(svg=pt('G',gx,gy,-4,-14)+pt('H',hx,hy,8,26)+line((gx,gy),(hx,hy),CEL,2,'8 6')+f'<polygon points="{X(g1[0]):.1f},{Y(g1[1]):.1f} {X(ix):.1f},{Y(iy):.1f} {X(g2[0]):.1f},{Y(g2[1]):.1f}" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'+pt('I',ix,iy,10,6),chip=('Ripresa: punto medio <b>G</b>, larga <b>3 cm</b>, lunga UA – 9 cm = <b>12 cm</b>' if d else 'Ripresa: punto medio <b>G</b>, larga <b>2 cm</b>, lunga UA – 11 cm = <b>10 cm</b>')))
    steps.append(dict(svg=pt('E1',BD-1,58,-30,28)+line((BD-1,58),(BD,18),BLU,4),chip='Fondo: da E si rientra di <b>1 cm</b> (<b>E1</b>) per la linea a tubo'))
    n=len(steps); w=[1]*n; tot=sum(w); acc=0; fr=[]
    for x in w: fr.append(acc/tot*0.92); acc+=x
    return steps,fr
if __name__=='__main__':
    import json; s,f=build('dietro'); print(len(s),f)
