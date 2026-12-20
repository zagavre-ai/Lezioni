import json, os, subprocess, html
B='/tmp/w/b'
LOGO=open(f'{B}/logo.svg').read()
CSS='''
*{box-sizing:border-box;margin:0;padding:0}
body{width:1920px;height:1080px;position:relative;overflow:hidden;font-family:'Figtree';color:#0B1530;background:#fff}
.logo{position:absolute;left:80px;top:50px;height:56px}.logo svg{height:56px;width:auto}
.hr{position:absolute;left:80px;right:80px;height:1px;background:#e3e8ef}
.lab{position:absolute;left:80px;top:150px;font-weight:700;font-size:24px;letter-spacing:3.5px;color:#2060AF;text-transform:uppercase}
.title{position:absolute;left:80px;font-family:'Bricolage Grotesque';font-weight:800;color:#0B1530;line-height:1.08}
.bar{position:absolute;left:80px;width:84px;height:7px;border-radius:4px;background:#2060AF}
.card{position:absolute;left:80px;width:1305px;background:#fff;border:2px solid #dfe6f0;border-radius:22px;box-shadow:0 10px 30px rgba(60,72,95,.10);padding:12px 40px 12px 52px;font-size:40px;line-height:1.5;opacity:.5}
.card.on{opacity:1;border:6px solid #FFE600;padding:8px 36px 8px 48px;box-shadow:0 14px 34px rgba(60,72,95,.18)}
.card b{font-weight:800}
.dot{display:none;position:absolute;left:-12px;top:50%;margin-top:-11px;width:22px;height:22px;border-radius:50%;background:#FFE600;border:3px solid #0B1530}
.card.on .dot{display:block}
.cam{position:absolute;left:1428px;top:148px;width:412px;height:309px;border-radius:14px;background:#e9edf3;box-shadow:0 14px 38px rgba(60,72,95,.30)}
.band{position:absolute;left:1428px;top:470px;width:416px;height:108px;background:#FFE600;transform:rotate(-2deg);padding:20px 22px;box-shadow:0 10px 24px rgba(60,72,95,.25)}
.band .n{font-family:'Bricolage Grotesque';font-weight:800;font-size:36px;line-height:1.1}
.band .r{font-weight:700;font-size:20px;letter-spacing:1.2px;margin-top:6px}
.kw{position:absolute;left:1428px;top:620px;width:416px}
.kw h4{font-weight:700;font-size:22px;letter-spacing:3px;color:#2060AF;margin-bottom:10px}
.kw div.i{font-weight:600;font-size:30px;line-height:1.25;padding:6px 0 6px 18px;border-left:6px solid #2060AF;margin-bottom:8px;background:#f3f6fb}
.foot{position:absolute;left:80px;right:80px;top:981px;height:1px;background:#e3e8ef}
.fl{position:absolute;left:80px;top:1000px;font-weight:700;font-size:22px;letter-spacing:3px;color:#2060AF}
.fr{position:absolute;right:80px;top:1000px;font-weight:700;font-size:22px;letter-spacing:3px;color:#2060AF}
'''
def write(name, body, extra_css=''):
    p=f'{B}/html/{name}.html'
    open(p,'w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}{extra_css}</style><body>{body}</body>')
    return p
def render(jobs):
    json.dump(jobs,open(f'{B}/jobs.json','w'))
    subprocess.run(['node',f'{B}/render.js',f'{B}/jobs.json'],check=True,cwd=B)
def chrome(page, label='', materia='SCIENZE UMANE'):
    return (f'<div class=logo>{LOGO}</div><div class=hr style="top:124px"></div>'
      f'<div class=foot></div><div class=fl>{materia}</div><div class=fr>Pagina {page}</div>')
def slide_body(sid, S, active, page):
    d=S[sid]; e=html.escape
    title=e(d['title']); 
    size=68 if len(d['title'])<=34 else 58
    top_title=196
    lines=2 if len(d['title'])*size*0.52>1260 else 1
    th=int(size*1.08*lines)
    tb=top_title+th+14
    y=tb+7+36
    h=chrome(page)+f'<div class=lab>{"%02d"%d["topic"]} · {e(TOPICS[d["topic"]])}</div>'
    h+=f'<div class=title style="top:{top_title}px;font-size:{size}px;width:1290px">{title}</div><div class=bar style="top:{tb}px"></div>'
    for i,(lb,tx) in enumerate(d['cards']):
        on=' on' if i==active else ''
        h+=f'<div class="card{on}" data-m="c{i}" style="top:{y}px"><span class=dot></span><b>{e(lb)}</b> {e(tx)}</div>'
        # posizione successiva stimata: usiamo flex semplice -> aggiustata da js
    h+='<script>(function(){let y=%d;document.currentScript.parentElement.querySelectorAll(".card").forEach(c=>{c.style.top=y+"px";y+=c.getBoundingClientRect().height+16})})();</script>'%y
    h+='<div class=cam></div><div class=band><div class=n>Giorgio Mazzotti</div><div class=r>PROF. DI SCIENZE UMANE</div></div>'
    h+='<div class=kw><h4>PAROLE CHIAVE</h4>'+''.join(f'<div class=i>{e(k)}</div>' for k in d['kw'][:5])+'</div>'
    return h
TOPICS={1:"L'esperienza religiosa",2:"L'ebraismo",3:"Il cristianesimo",4:"L'islam",5:"Induismo e buddismo",6:"Taoismo, confucianesimo e shintoismo",7:"Religioni tradizionali e culti del cargo"}
