import sys,os,json
sys.path.insert(0,'/home/user/w/b')
from slides_def import S,PG
from playwright.sync_api import sync_playwright
LOGO=open('/home/user/Lezioni/kit/docenti/Telesio_logo_blu.svg').read()
OUT='/home/user/w/slides'
CSS="""
*{box-sizing:border-box;margin:0}
body{width:1920px;height:1080px;background:#fff;font-family:Figtree;color:#0B1530;position:relative;overflow:hidden}
.logo{position:absolute;left:80px;top:44px;height:64px}.logo svg{height:64px;width:auto}
.hr{position:absolute;left:80px;right:80px;top:124px;border-top:1.5px solid #e3e8f1}
.k{position:absolute;left:80px;top:146px;font-weight:700;font-size:26px;letter-spacing:.16em;color:#2060AF;text-transform:uppercase}
h1{width:1280px;font-family:'Bricolage Grotesque';font-weight:800;font-size:58px;line-height:64px;color:#2060AF}
.bar{width:84px;height:7px;background:#2060AF;border-radius:4px;margin:14px 0 30px}.main{position:absolute;left:80px;top:190px;width:1300px}
.cards{display:flex;flex-direction:column;gap:22px}
.card{border:3px solid #dfe5f0;border-radius:22px;padding:20px 30px;font-size:40px;line-height:52px;background:#fff;box-shadow:0 10px 30px rgba(60,70,90,.10);position:relative;opacity:1}
.card.dim{opacity:.55}
.card.on{border-color:#FFE600;box-shadow:0 0 0 6px #FFE600,0 14px 34px rgba(60,70,90,.18);opacity:1}
.card.on::before{content:'';position:absolute;left:-38px;top:50%;margin-top:-13px;width:26px;height:26px;border-radius:50%;background:#FFE600;border:3px solid #0B1530}
.card b{font-weight:800}
.foot{position:absolute;left:80px;right:80px;bottom:34px;border-top:1.5px solid #e3e8f1;padding-top:16px;display:flex;justify-content:space-between;font-weight:700;font-size:24px;letter-spacing:.14em;color:#2060AF}
.cam{position:absolute;left:1428px;top:148px;width:412px;height:309px;border-radius:14px;box-shadow:0 18px 40px rgba(70,80,100,.28)}
.strip{position:absolute;left:1428px;top:470px;width:412px;transform:rotate(-1.6deg);background:#FFE600;padding:14px 22px;border-radius:8px;box-shadow:0 10px 24px rgba(70,80,100,.25)}
.strip .n{font-family:'Bricolage Grotesque';font-weight:800;font-size:34px;line-height:38px}.strip .m{font-weight:700;font-size:21px;letter-spacing:.04em;text-transform:uppercase;margin-top:2px}
.kw{position:absolute;left:1428px;top:590px;width:412px}
.kw .t{font-weight:700;font-size:24px;letter-spacing:.14em;color:#2060AF;margin-bottom:12px}
.kw span{display:block;font-weight:700;font-size:28px;line-height:34px;background:#eef3fb;border-radius:12px;padding:8px 16px;margin-bottom:10px;color:#0B1530}
"""
def html(s,pg,on):
    sid,kick,tit,cards,kws=s
    cs=''.join(f'<div class="card {"on" if on==i else ("dim" if on is not None else "")}">{t}</div>' for i,(t,_) in enumerate(cards))
    kw=''.join(f'<span>{k}</span>' for k in kws[:5])
    return f"""<style>{CSS}</style><div class=logo>{LOGO}</div><div class=hr></div><div class=k>{kick}</div>
<div class=main><h1 id=h>{tit}</h1><div class=bar></div><div class=cards id=cs>{cs}</div></div>
<div class=cam></div>
<div class=strip><div class=n>Giorgio Mazzotti</div><div class=m>Prof. di Scienze umane</div></div>
<div class=kw><div class=t>PAROLE CHIAVE</div>{kw}</div>
<div class=foot><span>SCIENZE UMANE</span><span>Pagina {pg}</span></div>
"""
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');pg=b.new_page(viewport={'width':1920,'height':1080})
        for n,s in enumerate(S):
            for st in [None]+list(range(len(s[3]))):
                pg.set_content(html(s,PG[s[0]],st));pg.evaluate("document.fonts.ready");pg.wait_for_timeout(100)
                pg.screenshot(path=f"{OUT}/{s[0]}_{'n' if st is None else st}.png")
                if st is None:
                    bot=pg.evaluate("(()=>{const c=[...document.querySelectorAll('.card')];return c[c.length-1].getBoundingClientRect().bottom})()")
                    hh=pg.evaluate("document.getElementById('h').offsetHeight")
                    print(s[0],'ultima card finisce a',round(bot),'(max 980) titolo h',hh)
        b.close()
