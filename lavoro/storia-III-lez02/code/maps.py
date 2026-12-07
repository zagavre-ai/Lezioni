from lib import *
from slides import CSS as SCSS
from kore import *
from edl import fr
COL={'pesca':('#FFDCC6','#C2410C','concetto centrale'),'cel':('#DCEEFB','#1D4ED8','date e sequenze'),'pag':('#FFF3BF','#A16207','parole chiave'),
     'men':('#DDF3E4','#15803D','esempi e opere'),'lil':('#EBE3F7','#6D28D9','conseguenze')}
MCSS='''
#k{position:absolute;left:80px;top:30px;font:700 28px Fig;letter-spacing:.14em;color:#2060AF}
#q{position:absolute;left:80px;top:90px;font:800 44px/1.1 Bri;color:#0B1530;width:1760px}
#leg{position:absolute;right:60px;top:24px;display:flex;gap:16px;font:600 28px Fig;color:#0B1530}
#leg span{display:flex;align-items:center;gap:7px}#leg i{display:inline-block;width:30px;height:22px;border-radius:4px;border:3px solid}
#line{position:absolute;left:60px;right:60px;top:76px;height:2px;background:#CBD5E1}
#note{position:absolute;left:60px;top:1028px;font:600 30px Fig;color:#0B1530}
#f{position:absolute;right:60px;top:1030px;font:700 28px Fig;color:#2060AF;letter-spacing:.12em}
.lb{position:absolute;opacity:0;background:#fff;padding:2px 14px;font:600 34px/1.2 Fig;color:#0B1530;white-space:nowrap;transform:translate(-50%,-50%)}
.b{white-space:pre-line;position:absolute;display:flex;align-items:center;justify-content:center;text-align:center;padding:10px 24px;border-radius:16px;font:600 36px/1.4 Fig;color:#0B1530;opacity:0;overflow:hidden}
.b.big{font:800 50px/1.2 Bri;border-radius:18px}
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
        x1,y1=edge(A,bx,by);x2,y2=edge(Bq,ax,ay)
        h.append(f'<div class=lb id="LB{a}_{b}" style="left:{(x1+x2)/2:.0f}px;top:{(y1+y2)/2:.0f}px">{esc(txt)}</div>')
    for k,(c,x,y,w,hh,t,big) in boxes.items():
        h.append(f'<div class="b{" big" if big else ""}" id="{k}" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;{box_style(c)}">{esc(t)}</div>')
    h.append('''<script>function ease(x){x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)}
window.STEPS=[];function setSteps(s){window.STEPS=s}
function render(t){var sig='';var cur=null;
 document.querySelectorAll('line').forEach(function(l){l.setAttribute('opacity',0)});
 STEPS.forEach(function(st){var b=document.getElementById(st[0]);
  (st[1]||[]).forEach(function(a){var l=document.getElementById('AR'+a);if(l){var p=ease((t-(st[2]-0.7))/0.5);l.setAttribute('opacity',Math.max(+l.getAttribute('opacity'),p).toFixed(2))}});
  var p=ease((t-st[2]+0.15)/0.45);b.style.opacity=p.toFixed(2);b.style.transform='translateY('+(18*(1-p)).toFixed(0)+'px)';
  b.classList.remove('hl');if(t>=st[2]-0.15&&t<st[2]+st[3]+0.35)cur=b;});
 if(cur)cur.classList.add('hl');
 document.querySelectorAll('.lb').forEach(function(e){var l=document.getElementById('AR'+e.id.slice(2));var o=l?l.getAttribute('opacity'):'0';e.style.opacity=o;sig+=o});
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
# ---------------- la mappa del docente (una sola) ----------------
def B(c,x,y,w,h,t,big=False): return (c,x,y,w,h,t,big)
MAPS={
 'MP':dict(kick="MAPPA",q="Come avviene la riforma della Chiesa?",
   boxes={'T':B('pesca',480,175,960,150,"LA RIFORMA DELLA CHIESA",True),
          'C1':B('pag',60,470,520,140,"il monastero di Cluny"),'C2':B('pag',700,470,520,140,"papa Gregorio VII"),'C3':B('pag',1340,470,520,140,"lotta per le investiture"),
          'D1':B('lil',60,770,520,230,"un'esperienza di profonda spiritualità"),
          'D2':B('lil',640,740,700,290,"• il primato del papa sugli altri vescovi\n• la «libertà della Chiesa» dal potere politico"),
          'D3':B('cel',1340,770,520,230,"il concordato di Worms (1122)")},
   arrows=[('T','C1'),('T','C2'),('T','C3'),('C1','D1'),('C2','D2'),('C3','D3')],
   labels={('T','C1'):'nasce con',('T','C2'):'è fatta propria da',('T','C3'):'conduce alla',('C1','D1'):'che propone',('C2','D2'):'che afferma',('C3','D3'):'che si conclude con'},
   note="",
   steps=[('MP_0',['T'],[]),('MP_1',['C1'],[('T','C1')]),('MP_2',['D1'],[('C1','D1')]),('MP_3',['C2'],[('T','C2')]),('MP_4',['D2'],[('C2','D2')]),('MP_5',['C3'],[('T','C3')]),('MP_6',['D3'],[('C3','D3')])]),
}
