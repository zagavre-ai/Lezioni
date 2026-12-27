#!/usr/bin/env python3
"""Disegna una mappa della docente in vettoriale (HTML/SVG), colori BES, legenda in alto a destra.
Uso:  render_mappa.py spec.json OUT_DIR [--passi]    -> mappa_finale.png, misure.json, (--passi) stati.json + stato_NN.png
Come modulo: pagina(spec), stati(spec), apri(playwright), scatta(...)

spec.json: {"n":1,"titolo":"domanda","nota":"TNT, cioè …","nota_da":"id nodo che la fa comparire",
 "nodi":[{"id","tipo":"centrale|date|chiave|esempi|conseguenze","x","y","w","h"(facolt.),"titolo",
          "gruppi":[{"t":"intestazione","r":["voce","voce"]}], "col":[[0,1],[2]] (gruppi in ogni colonna)}],
 "archi":[{"da","a","da_lato","a_lato"[,"da_o","a_o","mid"]}],
 "voce":[{"id":"nodo" oppure "nodo:indice_gruppo","testo":"…"}]}   ordine di lettura = ordine di costruzione
Ogni segmento di voce è uno stato: il nodo compare con la sua freccia e resta giallo; nei riquadri con più gruppi
i gruppi compaiono uno alla volta e il giallo segue il gruppo letto."""
import json, os, sys, html
QUI = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(QUI, '..', 'kit', 'tools', 'mappa_font')
COL = {'centrale': ('#FFDCC8', '#E8793A', 'Concetto centrale'), 'date': ('#D2ECFB', '#2F8FD0', 'Date e sequenze'),
       'chiave': ('#FFF3B8', '#D9B000', 'Parole chiave'), 'esempi': ('#D3F2DC', '#2FA862', 'Esempi e opere'),
       'conseguenze': ('#E6D9F7', '#7F52C4', 'Conseguenze')}
NOTTE = '#0B1530'
def css(fs):
    f = lambda fam, fn, w: f"@font-face{{font-family:'{fam}';src:url('file://{os.path.abspath(os.path.join(FONT, fn))}');font-weight:{w}}}"
    return (f('Bricolage Grotesque', 'BricolageGrotesque-ExtraBold.ttf', 800) + f('Figtree', 'Figtree-Regular.ttf', 400) +
            f('Figtree', 'Figtree-SemiBold.ttf', 600) + f('Figtree', 'Figtree-Bold.ttf', 700) + f"""
*{{box-sizing:border-box;margin:0;padding:0}} html,body{{background:#fff}}
.mp{{width:1920px;height:1080px;background:#fff;position:relative;overflow:hidden;font-family:Figtree;color:{NOTTE}}}
.n{{position:absolute;border:4px solid;border-radius:20px;padding:9px 16px;box-shadow:0 6px 14px rgba(40,50,80,.18)}}
.n h3{{font-family:'Bricolage Grotesque';font-weight:800;line-height:1.1;text-align:center}}
.cc{{display:flex;gap:18px}} .cc>div{{flex:1 1 auto}}
.g{{border-radius:10px;padding:1px 8px;font-size:{fs}px;line-height:1.19;font-weight:600}} .g b{{font-weight:700;display:block}}
.g ul{{padding-left:32px}} .g p{{text-align:left}}
.n.a,.n .g.a{{background:#FFE600!important}} .n.a{{box-shadow:0 0 0 6px rgba(255,230,0,.55),0 6px 14px rgba(40,50,80,.18)}}
.n.ab{{box-shadow:0 0 0 7px #FFE600,0 6px 14px rgba(40,50,80,.18)}}
.tit{{position:absolute;left:40px;top:24px;font-family:'Bricolage Grotesque';font-weight:800;font-size:46px;line-height:1.08;color:#2060AF}}
.leg{{position:absolute;right:30px;top:18px;background:#fff;border:3px solid #C9D0DC;border-radius:14px;padding:8px 14px}}
.lg{{font-size:26px;font-weight:700;display:flex;align-items:center;gap:10px;line-height:1.3}} .lg i{{width:26px;height:26px;border:3px solid;border-radius:6px}}
.nota{{position:absolute;left:40px;bottom:10px;font-size:{fs}px;font-weight:700;color:{NOTTE}}}
svg{{position:absolute;left:0;top:0}} .off{{visibility:hidden}}""")
def corpo(spec):
    e = html.escape; H = ''
    for n in spec['nodi']:
        f, b, _ = COL[n['tipo']]; ft = n.get('ft', 48 if n['tipo'] == 'centrale' else 38)
        t = f'<h3 style="font-size:{ft}px">{e(n["titolo"])}</h3>' if n.get('titolo') else ''
        g = n.get('gruppi', []); c = ''
        if g:
            def gg(i):
                x = g[i]; r = ''.join(f'<li>{e(v)}</li>' for v in x.get('r', []))
                return (f'<div class="g" data-g="{n["id"]}:{i}">' + (f'<b>{e(x["t"])}</b>' if x.get('t') else '') +
                        (f'<p>{e(x["p"])}</p>' if x.get('p') else '') + (f'<ul>{r}</ul>' if r else '') + '</div>')
            c = '<div class="cc">' + ''.join('<div>' + ''.join(gg(i) for i in k) + '</div>' for k in n.get('col', [list(range(len(g)))])) + '</div>'
        h = f'height:{n["h"]}px;' if n.get('h') else ''
        H += f'<div class="n" data-n="{n["id"]}" style="left:{n["x"]}px;top:{n["y"]}px;width:{n["w"]}px;{h}background:{f};border-color:{b}">{t}{c}</div>'
    usati = {n['tipo'] for n in spec['nodi']}
    leg = ''.join(f'<div class="lg"><i style="background:{v[0]};border-color:{v[1]}"></i>{v[2]}</div>' for k, v in COL.items() if k in usati)
    nota = f'<div class="nota" style="left:{spec.get("nota_x", 40)}px">{e(spec["nota"])}</div>' if spec.get('nota') else ''
    return (f'<div class="mp" id="mp{spec["n"]}"><div class="tit" style="width:{spec.get("titolo_w", 1440)}px">{e(spec["titolo"])}</div><div class="leg">{leg}</div>'
            f'<svg width="1920" height="1080"></svg>{H}{nota}</div>')
JS = """
function frecce(id,A){const M=document.getElementById(id),s=M.querySelector('svg'),o=M.getBoundingClientRect(),z=o.width/1920;
 const R=n=>{const r=M.querySelector('[data-n="'+n+'"]').getBoundingClientRect();return{l:(r.left-o.left)/z,t:(r.top-o.top)/z,w:r.width/z,h:r.height/z}};
 const pt=(r,l,k)=>{k=k==null?.5:k;return l=='t'?[r.l+r.w*k,r.t]:l=='b'?[r.l+r.w*k,r.t+r.h]:l=='l'?[r.l,r.t+r.h*k]:[r.l+r.w,r.t+r.h*k]};let H='';
 for(const a of A){const p=pt(R(a.da),a.da_lato,a.da_o),q=pt(R(a.a),a.a_lato,a.a_o),v='tb'.includes(a.da_lato);let d;
  if(v){const m=a.mid!=null?a.mid:(p[1]+q[1])/2;d=`M${p} L${p[0]},${m} L${q[0]},${m} L${q}`}else{if('tb'.includes(a.a_lato))d=`M${p} L${q[0]},${p[1]} L${q}`;else{const m=a.mid!=null?a.mid:(p[0]+q[0])/2;d=`M${p} L${m},${p[1]} L${m},${q[1]} L${q}`}}
  let dx=0,dy=0;const l=a.a_lato;if(l=='t')dy=1;else if(l=='b')dy=-1;else if(l=='l')dx=1;else dx=-1;const T=18,W=11,bx=q[0]-dx*T,by=q[1]-dy*T;
  H+=`<g data-f="${a.a}"><path d="${d}" fill="none" stroke="#0B1530" stroke-width="4" stroke-linejoin="round"/><polygon points="${q} ${bx-dy*W},${by+dx*W} ${bx+dy*W},${by-dx*W}" fill="#0B1530"/></g>`}
 s.innerHTML=H}
function stato(id,vis,att,nota){const M=document.getElementById(id);const V=vis&&new Set(vis);
 M.querySelectorAll('.n').forEach(n=>{const i=n.dataset.n;n.classList.toggle('off',V?!V.has(i):false);n.classList.toggle('a',att==i);n.classList.toggle('ab',!!att&&att.startsWith(i+':'))});
 M.querySelectorAll('.g').forEach(g=>{const i=g.dataset.g,n=i.split(':')[0];g.classList.toggle('off',V?!(V.has(i)||V.has(n+':*')):false);g.classList.toggle('a',att==i)});
 M.querySelectorAll('svg g').forEach(g=>g.classList.toggle('off',V?!V.has(g.dataset.f):false));
 const q=M.querySelector('.nota');if(q)q.classList.toggle('off',!nota)}
"""
def pagina(specs, extra_css='', involucro=lambda i, h: h):
    fs = specs[0].get('fs', 34)
    A = ''.join(f'frecce("mp{s["n"]}",{json.dumps(s["archi"])});' for s in specs)
    return (f'<!doctype html><html lang="it"><meta charset="utf-8"><title>Mappe</title><style>{css(fs)}{extra_css}</style>' +
            ''.join(involucro(i, corpo(s)) for i, s in enumerate(specs)) + f'<script>{JS}document.fonts.ready.then(()=>{{{A}window.__ok=1}})</script>')
def stati(spec):
    """[(visibili, attivo, nota)] : stato 0 = solo titolo e legenda, poi uno per segmento, infine mappa intera."""
    out = [([], None, False)]; vis = []; nota = False; gr = {n['id']: len(n.get('gruppi', [])) for n in spec['nodi']}
    for v in spec['voce']:
        i = v['id']; n = i.split(':')[0]
        if n not in vis: vis.append(n)
        if ':' in i: vis.append(i)
        elif gr[n]: vis.append(n + ':*')
        nota = nota or spec.get('nota_da') == n
        out.append((list(vis), i, nota))
    out.append((None, None, True)); return out
def apri(p, scala=1):
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium') if os.path.exists('/opt/pw-browsers/chromium') else p.chromium.launch()
    return b, b.new_page(viewport={'width': 1920, 'height': 1080}, device_scale_factor=scala)
def carica(pg, h, tmp):
    open(tmp, 'w').write(h); pg.goto('file://' + os.path.abspath(tmp)); pg.wait_for_function('window.__ok===1'); pg.wait_for_timeout(120); os.remove(tmp)
def scatta(pg, spec, st, path):
    pg.evaluate('([i,v,a,n])=>stato(i,v,a,n)', [f'mp{spec["n"]}', *st]); pg.screenshot(path=path)
MIS = """()=>{const L=[...document.querySelectorAll('.n')].map(n=>{const r=n.getBoundingClientRect();return{id:n.dataset.n,x:r.left,y:r.top,w:r.width,h:r.height,o:n.scrollHeight>n.clientHeight+1||n.scrollWidth>n.clientWidth+1}});
 const bad=[],ov=(a,b,m)=>a.x<b.x+b.w+m&&b.x<a.x+a.w+m&&a.y<b.y+b.h+m&&b.y<a.y+a.h+m;const rg=document.createRange();
 const E=['.tit','.leg','.nota'].map(q=>[q,document.querySelector(q)]).filter(x=>x[1]).map(([q,e])=>{rg.selectNodeContents(e);const r=(q=='.leg'?e:rg).getBoundingClientRect();return{id:q,x:r.left,y:r.top,w:r.width,h:r.height}});
 for(let i=0;i<L.length;i++){const a=L[i];if(a.x<20||a.y<0||a.x+a.w>1900||a.y+a.h>1068)bad.push('fuori:'+a.id);if(a.o)bad.push('testo esce:'+a.id);
  for(const b of L.slice(i+1))if(ov(a,b,8))bad.push('sovrap:'+a.id+'/'+b.id);for(const b of E)if(ov(a,b,4))bad.push('sovrap:'+a.id+'/'+b.id)}
 document.querySelectorAll('svg path').forEach(p=>{const f=p.parentNode.dataset.f,T=p.getTotalLength();for(let k=6;k<T-6;k+=6){const q=p.getPointAtLength(k);for(const a of [...L,...E])if(q.x>a.x+1&&q.x<a.x+a.w-1&&q.y>a.y+1&&q.y<a.y+a.h-1){bad.push('freccia '+f+' sopra '+a.id);return}}});
 const m=Math.min(...[...document.querySelectorAll('.g,.nota,h3,.tit')].map(e=>parseFloat(getComputedStyle(e).fontSize)));return{nodi:L,font_minimo_px:m,problemi:bad}}"""
def main():
    from playwright.sync_api import sync_playwright
    spec = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        b, pg = apri(p); carica(pg, pagina([spec]), os.path.join(out, '_t.html'))
        S = stati(spec); scatta(pg, spec, S[-1], os.path.join(out, 'mappa_finale.png'))
        m = pg.evaluate(MIS); json.dump(m, open(os.path.join(out, 'misure.json'), 'w'), indent=1)
        if '--passi' in sys.argv:
            for k, s in enumerate(S): scatta(pg, spec, s, os.path.join(out, f'stato_{k:02d}.png'))
        b.close()
    # ogni nodo e ogni gruppo deve comparire e arrivare con la sua freccia
    vis = set(S[-2][0]); tutti = {n['id'] for n in spec['nodi']} | {f'{n["id"]}:{i}' for n in spec['nodi'] for i in range(len(n.get('gruppi', []))) if n['id'] + ':*' not in vis}
    if tutti - vis: m['problemi'].append(f'mai letti: {sorted(tutti - vis)}')
    print('problemi:', m['problemi'] or 'nessuno', '· font minimo', m['font_minimo_px'], '· stati', len(S))
if __name__ == '__main__': main()
