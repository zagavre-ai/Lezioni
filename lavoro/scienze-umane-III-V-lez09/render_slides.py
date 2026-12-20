import sys; sys.path.insert(0,'/home/user/work/b')
from lib import *; from slides import *
CSS='''
#logo{position:absolute;left:80px;top:48px;height:56px;width:178px} #logo svg{height:56px;width:auto}
#hr{position:absolute;left:80px;right:80px;top:124px;height:1px;background:#DDE3EC}
#k{position:absolute;left:80px;top:146px;font:700 24px Fig;letter-spacing:.14em;color:#2060AF}
#t{position:absolute;left:80px;top:188px;width:1290px;font:800 62px/1.05 Bri;color:#0B1530}
#u{position:absolute;left:80px;top:%dpx;width:84px;height:7px;border-radius:4px;background:#2060AF}
#cards{position:absolute;left:80px;top:%dpx;width:1305px;display:flex;flex-direction:column;gap:20px}
.c{position:relative;background:#F7FAFE;border:3px solid #DCE6F3;border-radius:22px;padding:22px 34px 22px 52px;font:500 40px/1.28 Fig;box-shadow:0 14px 34px rgba(60,75,100,.13);transition:none}
.c b{font-weight:800}.c ul{margin:6px 0 0;padding-left:30px}.c li{margin:2px 0}
.c.dim{opacity:.55}
.c.on{border:6px solid #FFE600;padding:19px 31px 19px 49px;background:#fff;box-shadow:0 14px 34px rgba(60,75,100,.2)}
.c .dot{position:absolute;left:20px;top:34px;width:16px;height:16px;border-radius:50%%;background:#FFE600;border:2px solid #E5C800;display:none}
.c.on .dot{display:block}
#prof{position:absolute;left:1428px;top:148px;width:412px;height:309px;border-radius:14px;box-shadow:0 18px 40px rgba(60,75,100,.32);background:#e8ecf2}
#tag{position:absolute;left:1428px;top:470px;width:412px;background:#FFE600;border-radius:6px;padding:14px 22px 14px;transform:rotate(-1.6deg);box-shadow:0 10px 22px rgba(60,75,100,.22)}
#tag .n{font:800 32px/1.1 Bri;color:#0B1530}#tag .m{font:700 17px Fig;letter-spacing:.06em;margin-top:6px;color:#0B1530}
#kw{position:absolute;left:1428px;top:620px;width:412px}
#kw .h{font:700 20px Fig;letter-spacing:.14em;color:#2060AF;margin-bottom:12px}
#kw .p{display:block;width:fit-content;max-width:412px;font:700 28px/1.15 Fig;background:#EEF3FA;border:2px solid #DCE6F3;border-radius:12px;padding:7px 16px;margin-bottom:10px}
#fl{position:absolute;left:80px;right:80px;top:981px;height:1px;background:#DDE3EC}
#fm{position:absolute;left:80px;top:1000px;font:700 24px Fig;letter-spacing:.12em;color:#2060AF}
#fp{position:absolute;right:80px;top:1000px;font:700 24px Fig;letter-spacing:.08em;color:#2060AF}
'''
def esc(s): return html.escape(s,quote=False)
def card(c,cls):
    lead,rest,bul=c
    inner='<b>%s</b>%s'%(esc(lead),esc(rest))
    if bul: inner+='<ul>'+''.join('<li>%s</li>'%esc(b) for b in bul)+'</ul>'
    return '<div class="c %s"><span class="dot"></span>%s</div>'%(cls,inner)
def slide_html(sid,on=None,page=None,prof=True):
    s=SLIDES[sid]; two=len(s['t'])>41
    top_cards=304 if not two else 366
    cards=''.join(card(c,('on' if i==on else ('dim' if on is not None else ''))) for i,c in enumerate(s['cards']))
    css=CSS%(top_cards-30,top_cards)
    tt=esc(s['t']).replace('a-valutatività','<span style="white-space:nowrap">a-valutatività</span>')
    body=f'<div id=logo>{LOGO}</div><div id=hr></div><div id=k>{esc(s["k"])}</div><div id=t>{tt}</div><div id=u></div><div id=cards>{cards}</div>'
    if prof:
        body+='<div id=prof></div><div id=tag><div class=n>Giorgio Mazzotti</div><div class=m>PROF. DI SCIENZE UMANE</div></div>'
        body+='<div id=kw><div class=h>PAROLE CHIAVE</div>'+''.join(f'<span class=p>{esc(k)}</span>' for k in s['kw'])+'</div>'
    body+=f'<div id=fl></div><div id=fm>{MAT}</div><div id=fp>Pagina {page or PAGE[sid]}</div>'
    return body,css
if __name__=='__main__':
    import sys
    with R() as r:
        for sid in (sys.argv[1:] or ORDER):
            for on in [None]+list(range(len(SLIDES[sid]['cards']))):
                b,c=slide_html(sid,on); r.shot(b,c,f'{W}/b/out/{sid}_{"n" if on is None else on}.png')
    print('ok')
