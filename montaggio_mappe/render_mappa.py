#!/usr/bin/env python3
"""Disegna una mappa del docente in vettoriale (HTML/SVG -> PNG 1920x1080), colori BES, legenda in alto a destra.
Uso:  render_mappa.py spec.json OUT_DIR [--passi]   (--passi: un PNG per ogni passo della costruzione)
spec.json:
 {"titolo":"domanda", "nodi":[{"id":"c","tipo":"centrale|date|chiave|esempi|conseguenze","x":760,"y":420,"w":560,
    "titolo":"TESTO","righe":["riga","- voce elenco"]}],
  "archi":[{"da":"c","a":"n1","da_lato":"b","a_lato":"t"}],     (lati t,b,l,r; arco con la punta della freccia sul nodo "a")
  "passi":[["c"],["n1","n2"]]}                                   (ordine di comparsa; ogni arco compare col suo nodo "a")
Uscite: mappa_finale.png, passo_NN_<id>.png (con --passi: nodo attivo giallo), misure.json (font, sovrapposizioni, fuori quadro).
"""
import json, os, sys, html
from playwright.sync_api import sync_playwright
QUI = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(QUI, '..', 'kit', 'tools', 'mappa_font')
COL = {  # riempimento, bordo
 'centrale': ('#FFDCC8', '#E8793A', 'Concetto centrale'),
 'date': ('#D2ECFB', '#2F8FD0', 'Date e sequenze'),
 'chiave': ('#FFF3B8', '#D9B000', 'Parole chiave'),
 'esempi': ('#D3F2DC', '#2FA862', 'Esempi e opere'),
 'conseguenze': ('#E6D9F7', '#7F52C4', 'Conseguenze')}
NOTTE = '#0B1530'
def css():
    f = lambda fam, fn, w: f"@font-face{{font-family:'{fam}';src:url('file://{os.path.abspath(os.path.join(FONT, fn))}');font-weight:{w}}}"
    return (f('Bricolage Grotesque','BricolageGrotesque-ExtraBold.ttf',800)+f('Figtree','Figtree-Regular.ttf',400)+
            f('Figtree','Figtree-SemiBold.ttf',600)+f('Figtree','Figtree-Bold.ttf',700))
def pagina(spec, quali, attivi, fs):
    e = html.escape; ids = set(quali)
    nodi = ''
    for n in spec['nodi']:
        if n['id'] not in ids: continue
        fill, brd, _ = COL[n['tipo']]
        act = n['id'] in attivi
        righe = ''
        for r in n.get('righe', []):
            if r.startswith('- '): righe += f'<li>{e(r[2:])}</li>'
            else: righe += f'<p>{e(r)}</p>'
        import re
        righe = re.sub(r'(?:<li>.*?</li>)+', lambda m: '<ul>' + m.group(0) + '</ul>', righe)   # ogni gruppo di voci ha il suo elenco
        nodi += (f'<div class="n{" a" if act else ""}{" solo" if not n.get("righe") else ""}" id="{n["id"]}" data-t="{n["tipo"]}" style="left:{n["x"]}px;top:{n["y"]}px;width:{n["w"]}px;'
                 f'background:{"#FFE600" if act else fill};border-color:{brd}"><h3 style="font-size:{n.get("ft",40) if n["tipo"]!="centrale" else n.get("ft",46)}px">{e(n.get("titolo",""))}</h3>{righe}</div>')
    arc = [a for a in spec['archi'] if a['a'] in ids and a['da'] in ids]
    leg = ''.join(f'<div class="lg"><i style="background:{v[0]};border-color:{v[1]}"></i>{v[2]}</div>' for v in COL.values())
    return f"""<!doctype html><meta charset=utf-8><style>{css()}
*{{box-sizing:border-box;margin:0}} body{{width:1920px;height:1080px;background:#fff;position:relative;overflow:hidden;font-family:Figtree;color:{NOTTE}}}
.n{{position:absolute;border:4px solid;border-radius:22px;padding:12px 18px;box-shadow:0 6px 14px rgba(40,50,80,.18)}}
.n h3:empty{{display:none}} .n.solo{{padding:9px 14px;text-align:center}} .n.solo h3{{margin:0}} .n h3{{font-family:'Bricolage Grotesque';font-weight:800;line-height:1.1;color:{NOTTE};margin-bottom:4px}}
.n p,.n li{{font-size:{fs}px;line-height:1.2;font-weight:600;color:{NOTTE}}} .n ul{{padding-left:34px}}
.n.a{{box-shadow:0 0 0 6px rgba(255,230,0,.55),0 6px 14px rgba(40,50,80,.18)}}
#tit{{position:absolute;left:40px;top:24px;width:{spec.get('titolo_w',1240)}px;font-family:'Bricolage Grotesque';font-weight:800;font-size:44px;line-height:1.08;color:#2060AF}}
#leg{{position:absolute;right:30px;top:20px;width:340px;background:#fff;border:3px solid #C9D0DC;border-radius:14px;padding:10px 14px}}
.lg{{font-size:26px;font-weight:700;display:flex;align-items:center;gap:10px;line-height:1.35}} .lg i{{width:26px;height:26px;border:3px solid;border-radius:6px;display:inline-block}}
svg{{position:absolute;left:0;top:0}}</style>
<div id=tit>{e(spec['titolo'])}</div><div id=leg>{leg}</div><svg width=1920 height=1080 id=_archi></svg>{nodi}
<script>
const A={json.dumps(arc)};const s=document.getElementById('_archi');
document.fonts.ready.then(()=>{{let H='<defs><marker id="ah" markerWidth="12" markerHeight="12" refX="10" refY="6" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L12,6 L0,12 z" fill="{NOTTE}"/></marker></defs>';
function pt(r,l,o){{o=o||.5;return l=='t'?[r.left+r.width*o,r.top]:l=='b'?[r.left+r.width*o,r.bottom]:l=='l'?[r.left,r.top+r.height*o]:[r.right,r.top+r.height*o];}}
for(const a of A){{const ra=document.getElementById(a.da).getBoundingClientRect(),rb=document.getElementById(a.a).getBoundingClientRect();
const p=pt(ra,a.da_lato,a.da_o),q=pt(rb,a.a_lato,a.a_o);let d;
const vert=a.da_lato=='b'||a.da_lato=='t';
if(vert&&Math.abs(p[0]-q[0])<9)q[0]=p[0];if(!vert&&Math.abs(p[1]-q[1])<9)q[1]=p[1];
if(Math.abs(p[0]-q[0])<2&&vert||Math.abs(p[1]-q[1])<2&&!vert)d=`M${{p[0]}},${{p[1]}} L${{q[0]}},${{q[1]}}`;
else if(vert){{const m=a.mid!=null?a.mid:(p[1]+q[1])/2;d=`M${{p[0]}},${{p[1]}} L${{p[0]}},${{m}} L${{q[0]}},${{m}} L${{q[0]}},${{q[1]}}`;}}
else{{const m=a.mid!=null?a.mid:(p[0]+q[0])/2;d=`M${{p[0]}},${{p[1]}} L${{m}},${{p[1]}} L${{m}},${{q[1]}} L${{q[0]}},${{q[1]}}`;}}
H+=`<path d="${{d}}" fill="none" stroke="{NOTTE}" stroke-width="4" stroke-linejoin="round" />`;
const lt=a.a_lato;const T=20,W2=11;let dx=0,dy=0;if(lt=='t')dy=1;else if(lt=='b')dy=-1;else if(lt=='l')dx=1;else dx=-1;
const bx=q[0]-dx*T,by=q[1]-dy*T;H+=`<polygon points="${{q[0]}},${{q[1]}} ${{bx-dy*W2}},${{by+dx*W2}} ${{bx+dy*W2}},${{by-dx*W2}}" fill="{NOTTE}"/>`;}}
s.innerHTML=H;window.__ok=1;}});
</script>"""
def main():
    spec = json.load(open(sys.argv[1])); out = sys.argv[2]; passi = '--passi' in sys.argv; SC = 2 if '--2x' in sys.argv else 1   # --2x: PNG 3840x2160 per il PDF
    os.makedirs(out, exist_ok=True); fs = spec.get('fs', 34)
    tutti = [n['id'] for n in spec['nodi']]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium"); pg = b.new_page(viewport={'width': 1920, 'height': 1080}, device_scale_factor=SC)
        def shot(quali, att, path):
            tmp = os.path.join(out, '_tmp.html'); open(tmp, 'w').write(pagina(spec, quali, att, fs))
            pg.goto('file://' + os.path.abspath(tmp)); pg.wait_for_function('window.__ok===1'); pg.wait_for_timeout(100)
            pg.screenshot(path=path)
        shot(tutti, [], os.path.join(out, 'mappa_finale.png'))
        mis = pg.evaluate("""()=>{const L=[...document.querySelectorAll('.n')].map(n=>{const r=n.getBoundingClientRect();return {id:n.id,x:r.left,y:r.top,w:r.width,h:r.height}});
          const bad=[];for(let i=0;i<L.length;i++){const a=L[i];if(a.x<0||a.y<0||a.x+a.w>1920||a.y+a.h>1080)bad.push('fuori:'+a.id);
          for(let j=i+1;j<L.length;j++){const b=L[j];if(a.x<b.x+b.w&&b.x<a.x+a.w&&a.y<b.y+b.h&&b.y<a.y+a.h)bad.push('sovrap:'+a.id+'/'+b.id)}}
          const t=document.getElementById('tit').getBoundingClientRect(),g=document.getElementById('leg').getBoundingClientRect();
          for(const a of L){for(const [nm,r] of [['titolo',t],['legenda',g]])if(a.x<r.right&&r.left<a.x+a.w&&a.y<r.bottom&&r.top<a.y+a.h)bad.push('sovrap '+nm+':'+a.id)}
          for(const h of document.querySelectorAll('.n h3,.n p,.n li'))if(h.scrollWidth>h.clientWidth+1)bad.push('testo largo:'+h.closest('.n').id);
          return {nodi:L,problemi:bad}}""")
        mis['font_testo_px'] = fs; json.dump(mis, open(os.path.join(out, 'misure.json'), 'w'), indent=1)
        if passi:
            vis = []; k = 0
            for passo in spec['passi']:
                for nid in passo:
                    vis.append(nid); k += 1
                    shot(vis, [nid], os.path.join(out, f'passo_{k:02d}_{nid}.png'))
            shot(vis, [], os.path.join(out, 'passo_99_intera.png'))
        b.close()
    os.path.exists(os.path.join(out,'_tmp.html')) and os.remove(os.path.join(out,'_tmp.html'))
    print('problemi:', mis['problemi'] or 'nessuno')
def stati(spec, lista, SC=1):
    """lista = [(nodi visibili, nodi accesi, file.png)]: usata da inserisci.py per le scene."""
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium"); pg = b.new_page(viewport={'width': 1920, 'height': 1080}, device_scale_factor=SC)
        for vis, att, path in lista:
            tmp = path + '.html'; open(tmp, 'w').write(pagina(spec, vis, att, spec.get('fs', 34)))
            pg.goto('file://' + os.path.abspath(tmp)); pg.wait_for_function('window.__ok===1'); pg.wait_for_timeout(100)
            pg.screenshot(path=path); os.remove(tmp)
        b.close()
if __name__ == '__main__': main()
