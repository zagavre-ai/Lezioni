from lib import *
from slides import CSS as SCSS
from kore import *
from edl import fr
COL={'pesca':('#FFDCC6','#C2410C','concetto centrale'),'cel':('#DCEEFB','#1D4ED8','date e sequenze'),'pag':('#FFF3BF','#A16207','parole chiave'),
     'men':('#DDF3E4','#15803D','esempi e opere'),'lil':('#EBE3F7','#6D28D9','conseguenze')}
MCSS='''
#k{position:absolute;left:80px;top:30px;font:700 22px Fig;letter-spacing:.14em;color:#2060AF}
#q{position:absolute;left:80px;top:90px;font:800 44px/1.1 Bri;color:#0B1530;width:1760px}
#leg{position:absolute;right:60px;top:28px;display:flex;gap:16px;font:600 19px Fig;color:#0B1530}
#leg span{display:flex;align-items:center;gap:7px}#leg i{display:inline-block;width:24px;height:17px;border-radius:4px;border:3px solid}
#line{position:absolute;left:60px;right:60px;top:76px;height:2px;background:#CBD5E1}
#note{position:absolute;left:60px;top:1024px;font:600 26px Fig;color:#0B1530}
#f{position:absolute;right:60px;top:1030px;font:700 20px Fig;color:#2060AF;letter-spacing:.12em}
.b{position:absolute;display:flex;align-items:center;justify-content:center;text-align:center;padding:10px 24px;border-radius:16px;font:600 36px/1.4 Fig;color:#0B1530;opacity:0;overflow:hidden}
.b.big{font:800 50px/1.2 Bri;border-radius:18px}
.lb{position:absolute;transform:translate(-50%,-50%);width:225px;white-space:normal;text-align:center;font:600 34px/1.2 Fig;color:#0B1530;background:#fff;opacity:0;padding:4px 0}
.hl{box-shadow:0 0 0 9px #FFE600,0 10px 24px rgba(11,21,48,.18)}
'''
def box_style(c): bg,bd,_=COL[c];return f'background:{bg};border:5px solid {bd};'
def map_html(kick,boxes,arrows,note='',q='',labels=None):
    """boxes: {id:(col,x,y,w,h,testo,big)}"""
    h=[f'<!doctype html><meta charset=utf-8><style>{BASE}{MCSS}</style><body>']
    h.append(f'<div id=k>{esc(kick)}</div><div id=q>{esc(q)}</div><div id=leg>'+''.join(f'<span><i style="background:{bg};border-color:{bd}"></i>{lab}</span>' for bg,bd,lab in COL.values())+'</div><div id=line></div>')
    h.append(f'<div id=note>{esc(note)}</div><div id=f>STORIA III</div>')
    h.append('<svg width=1920 height=1080 style="position:absolute;left:0;top:0"><defs><marker id=ah markerUnits=userSpaceOnUse markerWidth=40 markerHeight=40 refX=20 refY=20 orient=auto><path d="M0,4 L36,20 L0,36 z" fill="#0B1530"/></marker></defs>')
    def edge(b,tx,ty):
        c,x,y,w,hh=b[:5];cx=x+w/2;cy=y+hh/2;dx=tx-cx;dy=ty-cy
        s=min((w/2+10)/abs(dx) if dx else 1e9,(hh/2+10)/abs(dy) if dy else 1e9);return cx+dx*s,cy+dy*s
    for i,(a,b) in enumerate(arrows):
        A=boxes[a];Bq=boxes[b]
        ax,ay=A[1]+A[3]/2,A[2]+A[4]/2;bx,by=Bq[1]+Bq[3]/2,Bq[2]+Bq[4]/2
        x1,y1=edge(A,bx,by);x2,y2=edge(Bq,ax,ay)
        h.append(f'<line id="AR{a}_{b}" x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#0B1530" stroke-width="10" marker-end="url(#ah)" opacity="0"/>')
    h.append('</svg>')
    for (a,b),txt in (labels or {}).items():
        A=boxes[a];Bq=boxes[b];ax,ay=A[1]+A[3]/2,A[2]+A[4]/2;bx,by=Bq[1]+Bq[3]/2,Bq[2]+Bq[4]/2
        mx=ax+(bx-ax)*0.5;my=ay+(by-ay)*0.45
        h.append(f'<div class=lb id="LB{a}_{b}" style="left:{mx:.0f}px;top:{my:.0f}px">{esc(txt)}</div>')
    for k,(c,x,y,w,hh,t,big) in boxes.items():
        h.append(f'<div class="b{" big" if big else ""}" id="{k}" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;{box_style(c)}">{esc(t)}</div>')
    h.append('''<script>function ease(x){x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)}
window.STEPS=[];function setSteps(s){window.STEPS=s}
function render(t){var sig='';var cur=null;
 document.querySelectorAll('line').forEach(function(l){l.setAttribute('opacity',0)});document.querySelectorAll('.lb').forEach(function(e){e.style.opacity=0});
 STEPS.forEach(function(st){var b=document.getElementById(st[0]);
  (st[1]||[]).forEach(function(a){var l=document.getElementById('AR'+a);if(l){var p=ease((t-(st[2]-0.7))/0.5);l.setAttribute('opacity',Math.max(+l.getAttribute('opacity'),p).toFixed(2));var lbe=document.getElementById('LB'+a);if(lbe)lbe.style.opacity=l.getAttribute('opacity')}});
  var p=ease((t-st[2]+0.15)/0.45);b.style.opacity=p.toFixed(2);b.style.transform='translateY('+(18*(1-p)).toFixed(0)+'px)';
  b.classList.remove('hl');if(t>=st[2]-0.15&&t<st[2]+st[3]+0.35)cur=b;});
 if(cur)cur.classList.add('hl');
 document.querySelectorAll('.b').forEach(function(e){sig+=e.style.opacity+(e.classList.contains('hl')?'h':'')});
 document.querySelectorAll('line').forEach(function(l){sig+=l.getAttribute('opacity')});
 return sig;}</script></body>''')
    return ''.join(h)
def build_map(rend,spec,out_mp4,out_png,pg_note=None):
    """spec: dict(kick, boxes, arrows, steps=[(voce,[box ids],[arrow ids])], note)
       ritorna durata, e scrive mp4 (video+audio, mkv)"""
    steps=[];t=0.6;specs=[]
    for voc,bxs,arrs in spec['steps']:
        p,d,txt,isreal=voce(voc)
        if arrs: t+=0.6
        for k,bid in enumerate(bxs):
            steps.append([bid,[f'{a}_{b}' for a,b in arrs] if k==0 else [],round(t,3),d])
        specs.append((p,t,0));t+=d+0.7
    tot=fr(t+4.0-0.7)
    chime=f'{W}/voc/chime.wav'
    if not os.path.exists(chime): sh(['ffmpeg','-v','error','-y','-f','lavfi','-i',"aevalsrc='0.28*(sin(2*PI*880*t)+0.6*sin(2*PI*1320*t))*exp(-0.6*t)':d=4.2:s=48000",'-ar','48000','-ac','2',chime])
    specs.append((chime,t-0.7+0.15,-8))
    html_=map_html(spec['kick'],spec['boxes'],spec['arrows'],spec.get('note',''),spec.get('q',''),spec.get('labels'))
    rend.load(html_)
    rend.pg.evaluate(f'setSteps({json.dumps(steps)})')
    if out_png:
        rend.pg.evaluate(f'render({tot})');rend.shot(out_png)
    if out_mp4:
        import subprocess
        v=out_mp4+'.v.mp4'
        cmd=['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-r','30',v]
        ff=subprocess.Popen(cmd,stdin=subprocess.PIPE);n=int(round(tot*30));last=None;buf=None
        for i in range(n):
            sig=rend.pg.evaluate(f'render({i/30})')
            if sig!=last or buf is None: buf=rend.pg.screenshot(type='jpeg',quality=94);last=sig
            ff.stdin.write(buf)
        ff.stdin.close();ff.wait()
        a=out_mp4+'.a.wav';mix(specs,tot,a)
        mux(v,a,out_mp4,tot);os.remove(v);os.remove(a)
    return tot,steps
# ---------------- la mappa del docente ----------------
def B(c,x,y,w,h,t,big=False): return (c,x,y,w,h,t,big)
MAPS={
 'M1':dict(kick="MAPPA",q="Che cosa è la Reconquista?",
   boxes={'B1':B('pesca',600,190,720,150,"LA RECONQUISTA",True),
          'B2':B('men',40,720,430,250,"León, Castiglia, Navarra e Aragona"),
          'B3':B('pag',510,720,430,250,"occupare i territori abitati dagli arabi"),
          'B4':B('lil',980,720,430,250,"una lotta religiosa contro gli «infedeli»"),
          'B5':B('cel',1450,720,430,250,"la battaglia di Las Navas de Tolosa (1212)")},
   arrows=[('B1','B2'),('B1','B3'),('B1','B4'),('B1','B5')],
   labels={('B1','B2'):'viene condotta da',('B1','B3'):'ha l\'obiettivo di',('B1','B4'):'diventa',('B1','B5'):'ha una svolta con'},
   note="",
   steps=[('MA1_0',['B1'],[]),('MA1_1',['B2'],[('B1','B2')]),('MA1_2',['B3'],[('B1','B3')]),('MA1_3',['B4'],[('B1','B4')]),('MA1_4',['B5'],[('B1','B5')])]),
}
