from lib import *
CSS=FONTCSS+'''
.k{position:absolute;left:60px;top:36px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF}
.rule{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#CBD5E1}
.foot{position:absolute;left:60px;right:60px;bottom:22px;font:600 20px FigS;color:#2060AF;letter-spacing:.05em;display:flex;justify-content:space-between}
#tt{position:absolute;left:60px;top:104px;width:1330px;font:800 60px/1.08 Bri;color:#0B1530}
.card{position:absolute;left:60px;width:1330px;box-sizing:border-box;padding:20px 34px 20px 58px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;
 font:400 40px/1.42 Fig;color:#0B1530;box-shadow:0 6px 16px rgba(60,72,100,.12);opacity:0}
.card b{font:700 40px FigB}
.card .d{position:absolute;left:22px;top:30px;width:20px;height:20px;border-radius:50%;background:#CBD5E1}
.card.on{border-color:#2060AF;background:#fff;box-shadow:0 0 0 7px #FFE600,0 8px 18px rgba(60,72,100,.18)}
.card.on .d{background:#FFE600;border:3px solid #2060AF;box-sizing:border-box}
#col{position:absolute;left:1450px;width:410px;top:100px;text-align:center}
#ring{position:absolute;left:1591px;top:122px;width:128px;height:128px;border-radius:50%;box-shadow:0 8px 20px rgba(60,72,100,.30);border:4px solid #fff;box-sizing:content-box;margin:-4px}
#nome{position:absolute;left:1465px;top:286px;width:380px;padding:8px 0;background:#FFE600;color:#0B1530;font:700 30px FigB;transform:rotate(-2deg);border-radius:4px;text-align:center}
#ruolo{position:absolute;left:1465px;top:352px;width:380px;text-align:center;font:600 21px/1.25 FigS;color:#2060AF}
#pk{position:absolute;left:1465px;top:450px;width:380px}
#pk h4{margin:0 0 12px;font:700 20px FigB;letter-spacing:.12em;color:#2060AF}
#pk span{display:block;margin:0 0 10px;padding:8px 16px;border-radius:10px;background:#FFF6B0;border:2px solid #E0C400;font:700 28px/1.15 FigB;text-align:left}
'''
def page_html(kick,title,cards,kw,page,prof=True):
    cs=''.join(f'<div class="card" id="c{i}"><i class="d"></i>{c}</div>' for i,c in enumerate(cards))
    k=''.join(f'<span>{esc(x)}</span>' for x in kw[:5])
    right=(f'<div id="ring"></div><div id="nome">Prof.ssa Piera Caputi</div><div id="ruolo">{esc(MATERIA)}</div>' if prof else '')
    pk=f'<div id="pk"><h4>PAROLE CHIAVE</h4>{k}</div>' if (kw and prof) else ''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="k">{esc(kick)}</div><div class="rule"></div><div id="tt">{esc(title)}</div>{cs}{right}{pk}
<div class="foot"><span>{esc(MATERIA.upper())}</span><span>Pagina {page}</span></div>
<script>
const ease=x=>{{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)}};
let TOP=[];
function layout(){{let y=232;const n=document.querySelectorAll('.card').length;TOP=[];
 for(let i=0;i<n;i++){{const e=document.getElementById('c'+i);e.style.top=y+'px';TOP.push(y);y+=e.offsetHeight+26}}return y}}
function draw(k,p){{const n=document.querySelectorAll('.card').length;
 for(let i=0;i<n;i++){{const e=document.getElementById('c'+i);
  if(i<k){{e.style.opacity=.55;e.style.transform='none';e.classList.remove('on')}}
  else if(i==k){{e.style.opacity=ease(p);e.style.transform='translateY('+(16*(1-ease(p)))+'px)';e.classList.add('on')}}
  else{{e.style.opacity=0}} }}}}
function drawAll(){{const n=document.querySelectorAll('.card').length;for(let i=0;i<n;i++){{const e=document.getElementById('c'+i);e.style.opacity=1;e.classList.remove('on')}}}}
window.onload=()=>{{window.H=layout()}}
</script></body></html>'''
def measure(pg,cards):
    pg.set_content(page_html('','',cards,[],0,False));pg.wait_for_timeout(120)
    return pg.evaluate('layout()')
