import json,os,sys
from PIL import ImageFont
W='/tmp/claude-0/s/954032300264/scratchpad/lez5/'
FB='/root/.fonts/Figtree-Regular.ttf';FH='/root/.fonts/BricolageGrotesque-ExtraBold.ttf'
COL={'pesca':('#FFD9B8','#E8863A'),'celeste':('#CDE7FA','#3A8FD3'),'paglierino':('#FFF1A8','#D9B000'),'menta':('#CBEFD8','#3DA46C'),'lilla':('#E4D6F6','#8A5CC6')}
NOTTE='#0B1530'
LEG=[('pesca','Concetto centrale'),('celeste','Date e sequenze'),('paglierino','Parole chiave'),('menta','Esempi e opere'),('lilla','Conseguenze')]
def F(p,s): return ImageFont.truetype(p,s)
def wrap(txt,font,maxw):
    out=[];cur=''
    for w in txt.split(' '):
        t=(cur+' '+w).strip()
        if font.getlength(t)<=maxw or not cur: cur=t
        else: out.append(cur);cur=w
    if cur: out.append(cur)
    return out
class Map:
    def __init__(s,spec):
        s.spec=spec;s.fs=spec.get('fs',34);s.lh=round(s.fs*1.22);s.hs=spec.get('hs',36);s.boxes=[];s.arrows=[]
        s.fb=F(FB,s.fs);s.fh=F(FH,s.hs)
    def box(s,id,color,x,y,w,lines,head=False,cx=False):
        """lines: list of (kind,text) kind in p|b ; head: titolo in maiuscolo centrato"""
        fs=s.hs if head else s.fs;font=s.fh if head else s.fb;pad=18;L=[]
        for k,t in lines:
            ind=34 if k=='b' else 0
            for i,l in enumerate(wrap(t,font,w-2*pad-ind-6)):
                L.append((ind,l,'•' if (k=='b' and i==0) else ''))
        lh=round(fs*(1.18 if head else 1.22));h=len(L)*lh+2*(pad-2)+(8 if head else 0)
        b=dict(id=id,color=color,x=x,y=y,w=w,h=h,lines=L,head=head,lh=lh,fs=fs);s.boxes.append(b);return b
    def build(s):
        sp=s.spec;cw=sp['cw'];ctop=sp.get('ctop',112);b0=s.box('c','pesca',(1920-cw)//2,ctop,cw,[('p',sp['center'])],head=True)
        s.center=b0;bus=b0['y']+b0['h']+44;xs=[];cols=sp['cols'];first=[]
        for col in cols:
            x,w=col['x'],col['w'];y=sp.get('ytop',b0['y']+b0['h']+92)
            for bi,br in enumerate(col['br']):
                h=s.box(br['id']+'h',br['color'],x,y,w,[('p',br['head'])],head=True)
                y2=h['y']+h['h']+30
                bd=s.box(br['id']+'b',br['color'],x,y2,w,br['body']);br['hb']=h;br['bb']=bd
                if bi==0: s.arrows.append((br['id']+'h',[(x+w//2,bus),(x+w//2,h['y'])]));xs.append(x+w//2)
                else: s.arrows.append((br['id']+'h',[(14,bus),(14,h['y']+h['h']//2),(x,h['y']+h['h']//2)]));xs.append(14)
                s.arrows.append((br['id']+'b',[(x+w//2,h['y']+h['h']),(x+w//2,y2)]))
                y=bd['y']+bd['h']+sp.get('gapb',44)
        cxm=b0['x']+b0['w']//2
        s.arrows.insert(0,('c',[(cxm,b0['y']+b0['h']),(cxm,bus)]))
        s.bus=(min(xs+[cxm]),max(xs+[cxm]),bus)
        s.order=['c']+[i for br in sp['order'] for i in (br+'h',br+'b')]
        s.maxy=max(b['y']+b['h'] for b in s.boxes)
    def svg(s,reveal=False):
        sp=s.spec;o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">',
        '<style>@font-face{font-family:Fig;src:url(file:///root/.fonts/Figtree-Regular.ttf)}@font-face{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}@font-face{font-family:FigB;src:url(file:///root/.fonts/Figtree-Bold.ttf)}.t{font-family:Fig,Figtree,sans-serif;fill:%s}.h{font-family:Bri,"Bricolage Grotesque",sans-serif;fill:%s;font-weight:800}</style>'%(NOTTE,NOTTE),
        '<rect width="1920" height="1080" fill="#fff"/>']
        o.append(f'<text class="h" x="40" y="68" font-size="46" style="fill:#2060AF">{sp["q"]}</text>')
        # legenda
        lx,ly=1530,24;o.append(f'<rect x="{lx-14}" y="{ly}" width="394" height="192" rx="14" fill="#fff" stroke="#9DB8E8" stroke-width="2"/>')
        for i,(c,t) in enumerate(LEG):
            yy=ly+10+i*35;o.append(f'<rect x="{lx}" y="{yy}" width="46" height="26" rx="7" fill="{COL[c][0]}" stroke="{COL[c][1]}" stroke-width="3"/><text class="t" x="{lx+62}" y="{yy+21}" font-size="26" style="font-family:FigB">{t}</text>')
        a,b,y=s.bus
        arrows={i:p for i,p in s.arrows}
        def pl(id):
            p=arrows[id];d='M'+' L'.join(f'{x} {y}' for x,y in p);return f'<path d="{d}" fill="none" stroke="{NOTTE}" stroke-width="4" stroke-linejoin="round"/>'
        def hd(id):
            p=arrows[id];x,y=p[-1];ang=(0,1) if len(p)==2 else (1,0)
            if len(p)==2: pts=f'{x-9},{y-16} {x+9},{y-16} {x},{y}'
            else: pts=f'{x-16},{y-9} {x-16},{y+9} {x},{y}'
            return f'<polygon points="{pts}" fill="{NOTTE}"/>'
        bus=f'<path d="M{a} {y} L{b} {y}" stroke="{NOTTE}" stroke-width="4" fill="none"/>'
        o.append('<g id="g_bus">'+bus+'</g>' if reveal else bus)
        for b_ in s.boxes:
            g=[];i=b_['id']
            if i in arrows and not(i!='c' and False):
                g.append(pl(i)+hd(i)) if i!='c' else g.append(pl(i))
            fill,st=COL[b_['color']]
            if reveal: g.append(f'<rect class="hl" x="{b_["x"]-8}" y="{b_["y"]-8}" width="{b_["w"]+16}" height="{b_["h"]+16}" rx="24" fill="none" stroke="#FFE600" stroke-width="10" opacity="0"/>')
            g.append(f'<rect x="{b_["x"]}" y="{b_["y"]}" width="{b_["w"]}" height="{b_["h"]}" rx="18" fill="{fill}" stroke="{st}" stroke-width="4"/>')
            ty=b_['y']+16+(4 if b_['head'] else 0)+b_['fs']*0.86
            for ind,l,bul in b_['lines']:
                if b_['head']: g.append(f'<text class="h" x="{b_["x"]+b_["w"]/2}" y="{ty:.1f}" font-size="{b_["fs"]}" text-anchor="middle">{l}</text>')
                else:
                    if bul: g.append(f'<text class="t" x="{b_["x"]+20}" y="{ty:.1f}" font-size="{b_["fs"]}">•</text>')
                    g.append(f'<text class="t" x="{b_["x"]+18+ind}" y="{ty:.1f}" font-size="{b_["fs"]}">{l}</text>')
                ty+=b_['lh']
            o.append(f'<g id="g_{i}">'+''.join(g)+'</g>')
        o.append('</svg>');return '\n'.join(o).replace('&','&amp;') if False else '\n'.join(o)
def esc(t): return t.replace('&','&amp;').replace('<','&lt;')
