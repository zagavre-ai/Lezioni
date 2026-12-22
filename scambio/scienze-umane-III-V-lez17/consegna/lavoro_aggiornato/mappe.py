import sys; sys.path.insert(0,'/home/user/w/b')
import anim
COL={'pesca':('#FFDCC8','#EE8A4D'),'celeste':('#D6EDFB','#3B9AD9'),'giallo':('#FFF4BF','#D6B100'),'menta':('#D3F2E2','#2EAE72'),'lilla':('#E6DCF7','#8A63D2')}
LEG=[('pesca','Concetto centrale'),('celeste','Date e sequenze'),('giallo','Parole chiave'),('menta','Esempi e opere'),('lilla','Conseguenze')]
def build(title,nodes,edges,tm,dur,out,pg,ttl_size=54):
    """nodes: id->(testo,colore,cx,cy,w,h,fs,peso) ; edges: (da,a,etichetta) ; tm: id->(t_inizio,t_fine)"""
    h=anim.frame("Mappa concettuale",title,pg).replace("<div class=tt>",f'<div class=tt style="width:1480px;font-size:{ttl_size}px;line-height:{ttl_size+6}px">')
    leg=''.join(f'<div style="display:flex;align-items:center;gap:10px;font-weight:700;font-size:22px"><i style="width:26px;height:26px;border-radius:7px;background:{COL[c][0]};border:3px solid {COL[c][1]};display:inline-block"></i>{t}</div>' for c,t in LEG)
    h+=f'<div style="position:absolute;right:80px;top:140px;display:flex;flex-direction:column;gap:6px;align-items:flex-start;background:#fff;padding:8px 14px;border-radius:12px;box-shadow:0 4px 14px rgba(60,70,90,.12)">{leg}</div>'
    svg='<svg style="position:absolute;left:0;top:0" width=1920 height=1080 viewBox="0 0 1920 1080"><defs><marker id=ar markerWidth=12 markerHeight=12 refX=9 refY=6 orient=auto><path d="M1,1 L10,6 L1,11 Z" fill="#0B1530"/></marker></defs>'
    lab=''
    for a,b,l in edges:
        A=nodes[a];B=nodes[b];x1,y1=A[2],A[3]+A[5]/2;x2,y2=B[2],B[3]-B[5]/2;ym=(y1+y2)/2
        d=f"M{x1},{y1} L{x1},{ym} L{x2},{ym} L{x2},{y2-2}"
        ln=abs(ym-y1)*2+abs(x2-x1)+abs(y2-ym)+20
        t0=tm[b][0]
        svg+=f'<path class="an" data-k="path" data-len="{ln}" data-t="{t0-.5}" data-d=".6" data-m="none" d="{d}" fill="none" stroke="#0B1530" stroke-width="3.5" marker-end="url(#ar)" style="stroke-dasharray:{ln};stroke-dashoffset:{ln}"/>'
        if l:
            if x1==x2: lab+=f'<div class="an" data-t="{t0-.3}" data-m="none" style="position:absolute;left:{x1-150}px;top:{y1+8}px;width:300px;text-align:center;font-size:30px;font-weight:600;background:#fff;white-space:nowrap">{l}</div>'
            else:
                left=x1-440 if x2<x1 else x1+20
                lab+=f'<div class="an" data-t="{t0-.3}" data-m="none" style="position:absolute;left:{left}px;top:{ym-46}px;width:420px;text-align:{"right" if x2<x1 else "left"};font-size:30px;font-weight:600;white-space:nowrap">{l}</div>'
    svg+='</svg>'
    nd=''
    for k,(txt,c,cx,cy,w,hh,fs,wt) in nodes.items():
        t0,t1=tm[k]
        nd+=f'<div class="an mapnode" data-t="{t0}" data-d=".5" data-m="pop" data-on0="{t0}" data-on1="{t1}" data-bg="{COL[c][0]}" style="position:absolute;left:{cx-w/2}px;top:{cy-hh/2}px;width:{w}px;height:{hh}px;background:{COL[c][0]};border:4px solid {COL[c][1]};border-radius:18px;display:flex;align-items:center;justify-content:center;text-align:center;padding:6px 12px;font-size:{fs}px;line-height:{fs+8}px;font-weight:{wt};color:#0B1530">{txt}</div>'
    css='<style>.mapnode.on{background:#FFE600!important;box-shadow:0 0 0 6px #FFE600}</style>'
    anim.render(css+h+svg+lab+nd,dur,out)
def m1(tm,dur,out,pg):
    N={'c':("LA GLOBALIZZAZIONE",'pesca',960,330,780,100,46,800),
       'd':("un insieme di processi che tendono ad accorciare le distanze e unificare il pianeta",'giallo',960,570,1000,130,40,700),
       'p1':("le trasformazioni economiche e sociali avviate con l'industrializzazione",'celeste',300,860,400,210,34,600),
       'p2':("la fine della contrapposizione del mondo in due blocchi",'celeste',730,860,400,210,34,600),
       'p3':("la terza Rivoluzione industriale",'celeste',1160,860,400,210,34,600),
       'p4':("l'evoluzione dei trasporti e delle comunicazioni",'celeste',1590,860,400,210,34,600)}
    E=[('c','d','è'),('d','p1','i quali hanno come presupposti'),('d','p2',''),('d','p3',''),('d','p4','')]
    build("Che cos'è la globalizzazione?",N,E,tm,dur,out,pg)
def m2(tm,dur,out,pg):
    xs=[190,540,890,1250,1620]
    N={'c':("LA GLOBALIZZAZIONE",'pesca',960,320,720,100,46,800),
       'e':("economica",'giallo',xs[0],530,340,80,38,800),'po':("politica",'giallo',xs[1],530,340,80,38,800),'cu':("culturale",'giallo',xs[2],530,340,80,38,800),
       'va':("vantaggi",'giallo',xs[3],530,340,80,38,800),'cr':("aspetti critici",'giallo',xs[4],530,340,80,38,800),
       'e2':("imprese multinazionali e delocalizzazione",'menta',xs[0],850,340,250,34,600),
       'p2':("organismi internazionali e diffusione della democrazia",'menta',xs[1],850,340,250,34,600),
       'c2':("omogeneizzazione degli stili di vita e incrocio di locale e globale",'menta',xs[2],850,340,250,34,600),
       'v2':("agevola le comunicazioni e gli investimenti",'lilla',xs[3],850,340,250,34,600),
       'k2':("genera squilibri sociali e ambientali",'lilla',xs[4],850,340,250,34,600)}
    E=[('c','e','è'),('c','po',''),('c','cu',''),('c','va','presenta'),('c','cr',''),('e','e2','caratterizzata da'),('po','p2','caratterizzata da'),('cu','c2','caratterizzata da'),('va','v2','perché'),('cr','k2','perché')]
    build("Quali sono le principali dimensioni della globalizzazione?",N,E,tm,dur,out,pg,ttl_size=44)
if __name__=='__main__':
    m1({'c':(.5,3),'d':(3.5,6),'p1':(7,9),'p2':(9.5,11),'p3':(12,14),'p4':(14.5,16.5)},20,'/home/user/w/out/test_m1.mp4',9)
