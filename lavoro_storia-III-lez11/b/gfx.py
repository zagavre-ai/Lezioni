# Grafica Telesio (modello Spagnolo / Letteratura V 19): pagine HTML 1920x1080 -> PNG con Playwright
import html as H, json, os, subprocess
W='/home/user/w'
LOGO_BLU=open(f'{W}/logo_blu.svg').read(); LOGO_BIANCO=open(f'{W}/logo_bianco.svg').read()
NOTTE='#0B1530'; BLU='#2060AF'; GIALLO='#FFE600'
MATERIA='STORIA'; DOC='Giorgio Mazzotti'; RUOLO='PROF. DI STORIA'
CSS=f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1920px;height:1080px;overflow:hidden;background:#fff;font-family:'Figtree',sans-serif;color:{NOTTE}}}
.logo{{position:absolute;left:80px;top:46px;width:170px}} .logo svg{{width:170px;height:auto;display:block}}
.hl{{position:absolute;left:80px;right:80px;top:124px;height:1px;background:#E3E7EE}}
.lab{{position:absolute;left:80px;top:146px;font-weight:700;font-size:25px;letter-spacing:.14em;color:{BLU};text-transform:uppercase}}
.tit{{position:absolute;left:80px;top:186px;width:1290px;font-family:'Bricolage Grotesque';font-weight:800;font-size:60px;line-height:1.05;color:{NOTTE}}}
.bar{{position:absolute;left:80px;height:7px;width:84px;background:{BLU};border-radius:4px}}
.foot{{position:absolute;left:80px;right:80px;top:981px;height:1px;background:#E3E7EE}}
.fl{{position:absolute;left:80px;top:1000px;font-weight:700;font-size:24px;letter-spacing:.12em;color:{BLU}}}
.fr{{position:absolute;right:80px;top:1000px;font-weight:700;font-size:24px;letter-spacing:.12em;color:{BLU}}}
.cam{{position:absolute;left:1428px;top:148px;width:412px;height:309px;border-radius:18px;background:#E9ECF1;box-shadow:0 18px 40px rgba(60,70,90,.22),0 3px 8px rgba(60,70,90,.12)}}
.band{{position:absolute;left:1428px;top:466px;width:416px;height:104px;background:{GIALLO};transform:rotate(-2deg);border-radius:6px;box-shadow:0 10px 24px rgba(60,70,90,.20);padding:16px 22px}}
.band .n{{font-family:'Bricolage Grotesque';font-weight:800;font-size:38px;line-height:1.1}} .band .r{{font-weight:700;font-size:22px;letter-spacing:.06em;margin-top:6px}}
.kw{{position:absolute;left:1428px;top:620px;width:412px}} .kw h4{{font-weight:700;font-size:22px;letter-spacing:.16em;color:{BLU};margin-bottom:14px}}
.kw span{{display:inline-block;background:#EEF3FB;border:2px solid #CFDCF0;border-radius:12px;padding:6px 16px;margin:0 8px 10px 0;font-weight:700;font-size:28px;color:{NOTTE}}}
.cards{{position:absolute;left:80px;width:1290px;display:flex;flex-direction:column;gap:16px}}
.card{{position:relative;background:#fff;border:3px solid #DCE3EE;border-radius:20px;padding:17px 34px 17px 62px;font-weight:500;font-size:40px;line-height:1.28;box-shadow:0 10px 26px rgba(60,70,90,.10);opacity:.5}}
.card b{{font-weight:800;color:{BLU}}}
.card.on{{opacity:1;border:7px solid {GIALLO};padding:15px 32px 15px 60px;box-shadow:0 14px 34px rgba(60,70,90,.18)}}
.card .dot{{position:absolute;left:24px;top:36px;width:20px;height:20px;border-radius:50%;background:#C9D2E1}} .card.on .dot{{background:{GIALLO};border:3px solid {NOTTE}; left:22px}}
"""
def page(body,css='',bg='#fff'):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{css}</style></head><body style='background:{bg}'>{body}</body></html>"
def slide(n,label,title,cards,on=None,kw=(),docente=True,fit=True):
    """slide con 1-3 card (testo HTML con <b>etichetta:</b>), card 'on' accesa"""
    cs=''.join(f"<div class='card{' on' if i==on else ''}'><span class='dot'></span>{c}</div>" for i,c in enumerate(cards))
    kws=(f"<div class='kw'><h4>PAROLE CHIAVE</h4>{''.join(f'<span>{H.escape(k)}</span>' for k in kw[:5])}</div>") if kw and docente else ''
    cam=(f"<div class='cam'></div><div class='band'><div class='n'>{DOC}</div><div class='r'>{RUOLO}</div></div>") if docente else ''
    body=f"""<div class='logo'>{LOGO_BLU}</div><div class='hl'></div><div class='lab'>{H.escape(label)}</div>
<div class='tit' id='tit'>{title}</div><div class='bar' id='bar'></div>{cam}{kws}<div class='cards' id='cards'>{cs}</div>
<div class='foot'></div><div class='fl'>{MATERIA}</div><div class='fr'>Pagina {n}</div>
<script>(function(){{
const t=document.getElementById('tit');const h=t.getBoundingClientRect().height;
document.getElementById('bar').style.top=(186+h+10)+'px';
const c=document.getElementById('cards');const y0=186+h+44;c.style.top=y0+'px';
const avail=962-y0;let fs=40;const cards=[...c.children];
while(c.getBoundingClientRect().height>avail&&fs>30){{fs-=1;cards.forEach(e=>e.style.fontSize=fs+'px')}}
document.title='fs='+fs+';h='+Math.round(c.getBoundingClientRect().height)+';avail='+avail;
}})();</script>"""
    return page(body)

# ---- pagine scure (animate dal fondo video; qui PNG con sfondo opaco di riserva)
DCSS=f"""
body{{background:{NOTTE}!important;color:#fff}}
.dl{{position:absolute;left:80px;top:46px;width:170px}} .dl svg{{width:170px;height:auto}}
.k{{position:absolute;font-weight:700;letter-spacing:.2em;color:{GIALLO};font-size:34px}}
.big{{position:absolute;left:120px;right:120px;font-family:'Bricolage Grotesque';font-weight:800;color:#fff;line-height:1.05}}
.sub{{position:absolute;left:120px;right:120px;font-weight:500;color:#C9D5EE;font-size:40px}}
.fl2{{position:absolute;left:80px;bottom:60px;font-weight:700;font-size:24px;letter-spacing:.12em;color:#9FB2D8}}
.line{{position:relative;font-weight:600;font-size:46px;line-height:1.25;padding:16px 26px 16px 64px;margin-bottom:18px;border-radius:16px;border:4px solid rgba(255,255,255,.18);background:rgba(255,255,255,.06);opacity:.35}}
.line.on{{opacity:1;border-color:{GIALLO};background:rgba(255,230,0,.14)}} .line.done{{opacity:.85}}
.line .d{{position:absolute;left:26px;top:30px;width:20px;height:20px;border-radius:50%;background:#6C7FA8}} .line.on .d{{background:{GIALLO}}}
"""
def dark(body,css=''):
    return page(f"<div class='dl'>{LOGO_BIANCO}</div>{body}",DCSS+css,bg=NOTTE)
