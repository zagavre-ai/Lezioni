# -*- coding: utf-8 -*-
import html, os, json, re
H=html.escape
QUI=os.path.dirname(os.path.abspath(__file__))
CSS='''
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1920px;height:1080px;overflow:hidden}
body{font-family:'Figtree',sans-serif;color:#0B1530;position:relative}
.white{background:#fff}
.logo{position:absolute;left:80px;top:50px;height:54px}
.logo.w{filter:brightness(0) invert(1)}
.hl{position:absolute;left:80px;right:80px;top:124px;height:1px;background:#E3E7EE}
.kick{position:absolute;left:80px;top:150px;font-weight:700;font-size:27px;letter-spacing:.14em;color:#2060AF;text-transform:uppercase}
.title{position:absolute;left:80px;top:192px;width:1300px;font-family:'Bricolage Grotesque';font-weight:800;font-size:64px;line-height:1.08;color:#0B1530}
.bar{width:90px;height:7px;background:#2060AF;border-radius:4px;margin-top:16px}
.foot{position:absolute;left:80px;right:80px;top:981px;height:1px;background:#E3E7EE}
.fl{position:absolute;left:80px;top:1000px;font-weight:700;font-size:25px;letter-spacing:.13em;color:#2060AF;text-transform:uppercase}
.fr{position:absolute;right:80px;top:1000px;font-weight:700;font-size:25px;letter-spacing:.1em;color:#2060AF}
.cards{position:absolute;left:80px;top:364px;width:1330px}
.card{position:relative;margin-bottom:14px;padding:14px 32px 14px 64px;border:3px solid #E3E8F0;border-radius:22px;background:#fff;box-shadow:0 8px 26px rgba(30,45,80,.10);font-size:40px;line-height:1.28;opacity:0;transition:none}
.card.on{opacity:.5}
.card.lit{opacity:1;border:5px solid #FFE600;padding:12px 30px 12px 62px;box-shadow:0 10px 30px rgba(30,45,80,.16)}
.card b{font-weight:800}
.dot{position:absolute;left:24px;top:28px;width:20px;height:20px;border-radius:50%;background:#C9D0DC}
.card.lit .dot{background:#FFE600;box-shadow:0 0 0 4px rgba(255,230,0,.35)}
.cam{position:absolute;left:1428px;top:148px;width:412px;height:309px;border-radius:16px;background:#fff;box-shadow:0 14px 34px rgba(50,60,80,.28)}
.band{position:absolute;left:1428px;top:476px;width:412px;padding:16px 22px 14px;background:#FFE600;transform:rotate(-1.6deg);border-radius:6px;box-shadow:0 10px 24px rgba(60,60,60,.25)}
.band .n{font-family:'Bricolage Grotesque';font-weight:800;font-size:36px;line-height:1.05}
.band .m{font-weight:800;font-size:21px;letter-spacing:.07em;margin-top:6px;text-transform:uppercase}
.kw{position:absolute;left:1428px;top:640px;width:412px}
.kw h4{font-weight:700;font-size:23px;letter-spacing:.14em;color:#2060AF;margin-bottom:12px}
.kw span{display:inline-block;margin:0 10px 12px 0;padding:8px 18px;border-radius:30px;background:#EEF3FB;border:2px solid #D3DEF0;font-weight:700;font-size:30px}
'''
def card_html(t):
    m=re.match(r'^(.{3,80}?:)\s(.*)$',t,re.S)
    inner=('<b>%s</b> %s'%(H(m.group(1)),H(m.group(2)))) if m else H(t)
    return '<div class="card"><div class="dot"></div>%s</div>'%inner
def fonts_note(): return ''
def head(extra=''):
    return '<!doctype html><meta charset="utf-8"><style>%s%s</style>'%(CSS,extra)
def page_slide(kick,title,cards,kw,pagina,cam=True):
    h=head()+'<body class="white"><img class="logo" src="logo.svg"><div class="hl"></div>'
    h+='<div class="kick">%s</div><div class="title" style="font-size:%dpx">%s<div class="bar"></div></div>'%(H(kick),52 if len(title)>56 else 64,H(title))
    h+='<div class="cards">%s</div>'%''.join(card_html(c) for c in cards)
    if cam:
        h+='<div class="cam"></div><div class="band"><div class="n">Giorgio Mazzotti</div><div class="m">Prof. di Scienze umane</div></div>'
        h+='<div class="kw"><h4>PAROLE CHIAVE</h4>%s</div>'%''.join('<span>%s</span>'%H(k) for k in kw[:5])
    h+='<div class="foot"></div><div class="fl">Scienze umane</div><div class="fr">Pagina %d</div>'%pagina
    h+='''<script>
function setLit(i,all){const c=[...document.querySelectorAll('.card')];c.forEach((e,k)=>{e.className='card'+(k<=i||all?' on':'')+(k==i&&!all?' lit':'');if(all)e.style.opacity=1;else e.style.opacity=''});
 const last=c[c.length-1];const r=last.getBoundingClientRect();return {warn:r.bottom>968?r.bottom:0}}
</script></body>'''
    return h
# ---- schede blu (overlay trasparente su sfondo animato)
BLU_CSS='''
body{background:transparent;color:#fff}
.k2{position:absolute;left:0;right:0;text-align:center;font-weight:700;letter-spacing:.2em;color:#FFE600;font-size:34px}
.t2{position:absolute;left:160px;right:160px;text-align:center;font-family:'Bricolage Grotesque';font-weight:800;color:#fff;line-height:1.1}
.t2 em{font-style:normal;background:#FFE600;color:#0B1530;padding:0 14px;border-radius:8px}
.logo{top:56px}
'''
def blu_title(kick,title,sub=''):
    return head(BLU_CSS)+'<body><img class="logo w" src="logo.svg"><div class="k2" style="top:380px">%s</div><div class="t2" style="top:440px;font-size:92px"><em>%s</em></div>%s</body>'%(H(kick),H(title),('<div class="k2" style="top:700px;color:#fff;font-size:40px;letter-spacing:.05em;font-weight:600">%s</div>'%H(sub)) if sub else '')
def blu_lines(kick,title,lines,fs=44):
    h=head(BLU_CSS+'''
.ln{position:relative;margin:0 0 16px;padding:14px 30px 14px 70px;border:4px solid rgba(255,255,255,.18);border-radius:20px;background:rgba(255,255,255,.07);font-size:%dpx;line-height:1.3;opacity:0}
.ln.on{opacity:.55}.ln.lit{opacity:1;border-color:#FFE600;background:rgba(255,230,0,.12)}
.ln .d{position:absolute;left:28px;top:%dpx;width:20px;height:20px;border-radius:50%%;background:rgba(255,255,255,.4)}
.ln.lit .d{background:#FFE600}
.ln b{color:#FFE600;font-weight:800}
'''%(fs,fs//2+4))+'<body><img class="logo w" src="logo.svg"><div class="k2" style="top:140px;text-align:left;left:160px">%s</div><div class="t2" style="top:186px;left:160px;right:160px;text-align:left;font-size:60px">%s</div>'%(H(kick),H(title))
    h+='<div style="position:absolute;left:160px;right:160px;top:290px">'
    for l in lines:
        m=re.match(r'^(.{3,60}?:)\s(.*)$',l,re.S)
        h+='<div class="ln"><span class="d"></span>%s</div>'%(('<b>%s</b> %s'%(H(m.group(1)),H(m.group(2)))) if m else H(l))
    h+='</div><script>function setLit(i,all){const c=[...document.querySelectorAll(".ln")];c.forEach((e,k)=>{e.className="ln"+(k<=i||all?" on":"")+(k==i&&!all?" lit":"");if(all)e.style.opacity=1;else e.style.opacity=""});const r=c[c.length-1].getBoundingClientRect();return {warn:r.bottom>1045?r.bottom:0}}</script></body>'
    return h
# ---- mappe
def mappa_html(m,logo=True):
    PAL={'c':('#FFDCC6','#E9843F'),'d':('#D4EAFF','#2E86DE'),'k':('#FFF4B8','#D9B700'),'e':('#CFF3E0','#26A872'),'x':('#E6DAFB','#8059D6')}
    cnt=[0]
    def node(n,top=False):
        cnt[0]+=1;i=cnt[0];n['id']=i
        bg,bd=PAL[n['kind']]
        txt=H(n['t']).replace('\n','<br>')
        box='<div class="bx %s" id="b%d" style="background:%s;border-color:%s">%s</div>'%('root' if top else '',i,bg,bd,txt)
        kids=''
        if n['ch']:
            kids='<div class="row">'+''.join(node(c) for c in n['ch'])+'</div>'
        lab=''
        if not top:
            lab='<div class="edge" id="e%d"><div class="lb">%s</div><div class="ln"></div><div class="ah"></div></div>'%(i,H(n['lab'] or ''))
        return '<div class="nd" id="n%d">%s%s%s</div>'%(i,lab,box,('<div class="stem" id="s%d"></div>'%i if n['ch'] else '')+kids)
    tree=node(m['root'],True)
    css='''
body{background:#fff}.q{position:absolute;left:80px;top:46px;width:1280px;font-family:'Bricolage Grotesque';font-weight:800;font-size:50px;line-height:1.1;color:#2060AF}
.leg{position:absolute;right:60px;top:40px;font-size:30px;font-weight:700;line-height:1.28}
.leg i{display:inline-block;width:30px;height:22px;border-radius:6px;border:3px solid;margin-right:12px;vertical-align:-3px}
.tree{position:absolute;left:0;right:0;top:215px;display:flex;justify-content:center}
.nd{display:flex;flex-direction:column;align-items:center;position:relative;padding:0 14px}
.row{display:flex;align-items:flex-start;justify-content:center;position:relative}
.row>.nd{position:relative}
.row>.nd::before,.row>.nd::after{content:"";position:absolute;top:0;height:3px;background:#0B1530;width:50%}
.row>.nd::before{left:0}.row>.nd::after{right:0}
.row>.nd:first-child::before,.row>.nd:last-child::after{display:none}
.row>.nd:only-child::before,.row>.nd:only-child::after{display:none}
.bx{border:4px solid;border-radius:20px;padding:12px 20px;font-weight:700;font-size:34px;line-height:1.24;text-align:center;max-width:430px;color:#0B1530;box-shadow:0 6px 16px rgba(60,70,100,.14)}
.bx.root{font-size:38px;letter-spacing:.02em;max-width:900px}
.bx.lit{background:#FFE600!important;border-color:#0B1530!important}
.stem{width:3px;height:22px;background:#0B1530}
.edge{display:flex;flex-direction:column;align-items:center;min-height:96px;position:relative;width:100%}
.edge .ln{width:3px;flex:1;background:#0B1530;min-height:34px}
.edge .lb{font-weight:600;font-size:34px;line-height:1.1;padding:4px 8px;background:#fff;text-align:center;max-width:420px;margin-top:2px}
.edge .ah{width:0;height:0;border-left:11px solid transparent;border-right:11px solid transparent;border-top:16px solid #0B1530;margin-top:-1px}
.hide{visibility:hidden}
.nd.off::before,.nd.off::after{display:none!important}
.nd.off>.stem{visibility:hidden}
'''
    leg=''.join('<div><i style="background:%s;border-color:%s"></i>%s</div>'%(PAL[k][0],PAL[k][1],t) for k,t in [('c','concetto centrale'),('d','date e sequenze'),('k','parole chiave'),('e','esempi e opere'),('x','conseguenze')])
    h=head(css)+'<body><div class="q">%s</div><div class="leg">%s</div><div class="tree">%s</div>'%(H(m['q']),leg,tree)
    h+='''<script>
const N=%d;
function setStep(k,lit){ // mostra i nodi 1..k ; evidenzia lit
 for(let i=1;i<=N;i++){const n=document.getElementById('n'+i);const on=i<=k;
   const b=document.getElementById('b'+i),e=document.getElementById('e'+i),s=document.getElementById('s'+i);
   n.style.setProperty('--rv',on?'1':'0');n.classList.toggle('off',!on);
   b.style.visibility=on?'visible':'hidden';if(e)e.style.visibility=on?'visible':'hidden';
   if(s)s.style.visibility=(i<k)?'visible':'hidden';
   b.classList.toggle('lit',i==lit);}
 const t=document.querySelector('.tree');const r=t.getBoundingClientRect();
 let mx=0,mn=9999,bt=0;document.querySelectorAll('.bx').forEach(b=>{const q=b.getBoundingClientRect();mx=Math.max(mx,q.right);mn=Math.min(mn,q.left);bt=Math.max(bt,q.bottom)});
 return {warn:(mx>1890||mn<30||bt>1050)?[mn,mx,bt]:0}}
</script></body>'''%cnt[0]
    return h,cnt[0]
