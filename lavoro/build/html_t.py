from common import *
LG='<img class="logo" src="file://%s">'%LOGO
def esc(s): return html.escape(s,quote=False)
def frame_white(sec, title, page, body, cam=False, kw=None, title_lines=1):
    h=LG+'<div class="rule"></div><div class="rule b"></div>'
    if sec: h+='<div class="sec">%s</div>'%esc(sec)
    ty=196
    h+='<div class="title" style="top:%dpx">%s</div>'%(ty,esc(title))
    bar_y=ty+(70 if title_lines==1 else 140)+14
    h+='<div class="bar" style="top:%dpx"></div>'%bar_y
    h+=body
    if cam:
        h+='<div class="cam"></div><div class="band"><div class="n">%s</div><div class="r">%s</div></div>'%(FASCIA_NOME,FASCIA_RUOLO)
        if kw: h+='<div class="kw"><h4>PAROLE CHIAVE</h4>%s</div>'%''.join('<span>%s</span>'%esc(k) for k in kw)
    h+='<div class="foot" style="left:80px">%s</div><div class="foot" style="right:80px">Pagina %d</div>'%(MATERIA,page)
    return h
def cards_html(cards, active, top):
    """cards: lista di (testo_html); active: indice o None"""
    h='<div id="stack" style="position:absolute;left:80px;top:%dpx;width:1300px;display:flex;flex-direction:column;gap:26px">'%top
    for i,c in enumerate(cards):
        cl='card '+('on' if active==i else 'dim')
        h+='<div class="%s" style="position:relative;left:0;width:1300px"><div class="dot"></div>%s</div>'%(cl,c)
    return h+'</div>'
CHK="(()=>{const s=document.getElementById('stack');const r=s.getBoundingClientRect();return [r.top,r.bottom]})()"
