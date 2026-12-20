import sys; sys.path.insert(0,'/tmp/w/b')
from lib import *
MAPS={
1:dict(q="Quali sono gli atteggiamenti nei confronti della fede?",center="GLI ATTEGGIAMENTI NEI CONFRONTI DELLA FEDE",c1="comprendono",c2="cioè",c3=None,
  br=[("la posizione dei credenti","coloro che possiedono e professano una fede",None),("la posizione degli atei","coloro che negano l'esistenza di Dio",None),("la posizione degli agnostici","coloro che si astengono dal prendere una posizione sull'esistenza di Dio",None)],
  anchors=["Gli atteggiamenti nei confronti della fede comprendono","la posizione dei credenti","la posizione degli atei","la posizione degli agnostici"]),
2:dict(q="Quali sono le religioni monoteistiche?",center="LE RELIGIONI MONOTEISTICHE",c1="sono",c2="cioè",c3=["il cui testo fondamentale è","i cui testi fondamentali sono","il cui testo fondamentale è"],
  br=[("l'ebraismo","la religione del popolo ebraico, fondata dal patriarca Abramo","la Bibbia (Antico Testamento)"),
      ("il cristianesimo","la religione dei seguaci di Gesù Cristo, basata sulla fede nell'unicità di Dio, nell'incarnazione, morte e resurrezione di Cristo, e nel mistero della Trinità","la Bibbia, i Vangeli, gli Atti degli apostoli, le Lettere di Paolo, Giacomo, Pietro, Giuda e Giovanni, il Libro dell'apocalisse"),
      ("l'islam","la religione fondata da Maometto, basata sulla fede nell'unicità di Dio e nella legittimità del suo profeta","il Corano")],
  anchors=["Le religioni monoteistiche sono","L'ebraismo è","il suo testo fondamentale è la Bibbia","Il cristianesimo è","i suoi testi fondamentali sono","L'islam è","il suo testo fondamentale è il Corano"]),
3:dict(q="Quali sono le principali religioni dell'India?",center="LE PRINCIPALI RELIGIONI DELL'INDIA",c1="sono",c2="cioè",c3=None,
  br=[("l'induismo","l'insieme delle credenze religiose tradizionali dell'India, il cui nucleo più antico risale al II millennio a.C. (religione vedica)",None),("il buddismo","l'insieme delle dottrine che si richiamano al messaggio del Buddha, un principe indiano vissuto nel VI secolo a.C.",None)],
  anchors=["Sono l'induismo","L'induismo è","Il buddismo è"]),
4:dict(q="Quali sono le principali religioni della Cina e del Giappone?",center="LE PRINCIPALI RELIGIONI DELLA CINA E DEL GIAPPONE",c1="sono",c2="cioè",c3=None,
  br=[("il taoismo","la religione fondata in Cina da Lao-Tzu nel VI secolo a.C., le cui dottrine sono scritte nel Tao-tê-Ching",None),("il confucianesimo","la religione fondata in Cina da Confucio nel VI-V secolo a.C., che professa un'etica umanistica orientata verso la conservazione sociale",None),("lo shintoismo","la religione nazionale giapponese, chiamata anche Kami-no-michi o «Via dei Kami», e tramandata nei «testi sacri» o shinten",None)],
  anchors=["Sono il taoismo","Il taoismo è","Il confucianesimo è","Lo shintoismo è"]),
5:dict(q="Quali sono le principali religioni dei popoli nativi?",center="LE PRINCIPALI RELIGIONI DEI POPOLI NATIVI",c1="sono accomunate da",c2=None,c3=None,
  br=[("credenza in esseri o potenze spirituali più forti dell'essere umano",None,None),("pratica di sacrifici, invocazioni e preghiere agli spiriti",None,None),("figure di «mediatori» che intrattengono rapporti con il mondo degli spiriti (come gli sciamani)",None,None)],
  anchors=["sono accumunate da tre elementi","la credenza in esseri","la pratica di sacrifici","le figure di mediatori"]),
}
CSSM='''
body{background:#fff}
.mt{position:absolute;left:60px;top:34px;font-family:'Bricolage Grotesque';font-weight:800;font-size:46px;color:#2060AF;width:1250px;line-height:1.1}
.leg{position:absolute;right:50px;top:30px;font-size:24px;font-weight:600;line-height:1.5}
.leg i{display:inline-block;width:22px;height:22px;border-radius:5px;margin-right:10px;vertical-align:-3px;border:2px solid}
.grid{position:absolute;left:50px;right:50px;top:128px;display:grid;column-gap:30px}
.bx{border:3px solid;border-radius:14px;padding:12px 16px;font-size:34px;line-height:1.25;text-align:center;color:#0B1530;display:flex;align-items:center;justify-content:center;font-weight:600}
.bx.c{font-family:'Figtree';font-weight:800;letter-spacing:1px}
.lb{text-align:center;font-size:30px;color:#0B1530;position:relative;display:flex;align-items:center;justify-content:center}
.lb span{background:#fff;padding:0 14px;position:relative;z-index:2;font-weight:500}
.lb:before{content:"";position:absolute;left:50%;top:0;bottom:0;border-left:3px solid #0B1530;z-index:1}
.hid{visibility:hidden}
.hl{background:#FFE600!important}
.br{position:relative}
'''
FILL={'c':('#FFD6BD','#E8895A'),'1':('#FFF2A8','#D4B800'),'2a':('#CDE7FF','#4C93D6'),'2b':('#FFF2A8','#D4B800'),'3':('#CDF0DC','#4DAE78')}
LEGN={'c':'concetto centrale','1':'parole chiave','2a':'date e sequenze','3':'esempi e opere'}
def map_html(n,reveal,hl):
    """reveal: set di id visibili; hl: id evidenziato"""
    m=MAPS[n]; nb=len(m['br']); has2=any(b[1] for b in m['br']); has3=any(b[2] for b in m['br'])
    e=html.escape
    rows=['auto','88px','auto']  # center, bracket, L1
    g=f'<div class=grid style="grid-template-columns:repeat({nb},1fr);grid-template-rows:auto 92px auto'+(' 76px auto' if has2 else '')+(' 76px auto' if has3 else '')+'">'
    def cls(i,extra=''): return f'{extra}'+('' if i in reveal else ' hid')+(' hl' if i==hl else '')
    def cl2(i): return '' if i in reveal else ' hid'
    # centro
    cw=min(100,35+12*nb)
    g+=f'<div style="grid-column:1/{nb+1};display:flex;justify-content:center"><div class="bx c {cls("c")}" style="width:{cw}%;background:{FILL["c"][0]};border-color:{FILL["c"][1]}" id=c>{e(m["center"])}</div></div>'
    # staffa
    g+=f'<div style="grid-column:1/{nb+1};position:relative" class="{cl2("c1")}"><div style="position:absolute;left:50%;top:0;height:46px;border-left:3px solid #0B1530"></div>'
    xs=[(100/nb)*(i+0.5) for i in range(nb)]
    g+=f'<div style="position:absolute;left:{xs[0]}%;width:{xs[-1]-xs[0]}%;top:46px;border-top:3px solid #0B1530"></div>'
    g+=f'<div style="position:absolute;left:50%;top:46px;transform:translate(-50%,-50%);background:#fff;padding:0 16px;font-size:30px;z-index:9">{e(m["c1"])}</div></div>'
    for i,(l1,l2,l3) in enumerate(m['br']):
        id1=f'b{i}1'
        g+=f'<div style="grid-column:{i+1};grid-row:3;position:relative;display:flex;flex-direction:column"><div style="position:absolute;left:50%;top:-46px;height:46px;border-left:3px solid #0B1530" class="{cl2(id1)}"></div><div class="bx {cls(id1)}" style="flex:1;background:{FILL["1"][0]};border-color:{FILL["1"][1]}">{e(l1)}</div></div>'
        if has2:
            if l2:
                id2=f'b{i}2'; dated=any(k in l2 for k in ('a.C.','secolo','millennio'))
                col=FILL['2a'] if dated else FILL['2b']
                g+=f'<div class="lb {cl2(id2)}" style="grid-column:{i+1};grid-row:4"><span>{e(m["c2"])}</span></div>'
                g+=f'<div class="bx {cls(id2)}" style="grid-column:{i+1};grid-row:5;background:{col[0]};border-color:{col[1]}">{e(l2)}</div>'
        if has3 and l3:
            id3=f'b{i}3'
            g+=f'<div class="lb {cl2(id3)}" style="grid-column:{i+1};grid-row:6"><span style="font-size:28px">{e(m["c3"][i])}</span></div>'
            g+=f'<div class="bx {cls(id3)}" style="grid-column:{i+1};grid-row:7;background:{FILL["3"][0]};border-color:{FILL["3"][1]}">{e(l3)}</div>'
    g+='</div>'
    used=['c','1']+(['2a'] if any(any(k in (b[1] or '') for k in ('a.C.',)) for b in m['br']) else [])+(['3'] if has3 else [])
    leg='<div class=leg>'+''.join(f'<div><i style="background:{FILL[k][0]};border-color:{FILL[k][1]}"></i>{LEGN[k]}</div>' for k in used)+'</div>'
    return f'<div class=mt>{e(m["q"])}</div>{leg}{g}'
