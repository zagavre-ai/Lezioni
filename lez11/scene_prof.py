# -*- coding: utf-8 -*-
import json, os, sys, subprocess, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motore
from cards import PEZZO
from dati import MATERIA
BASE = motore.BASE; W = '/tmp/claude-0/s/509569554591/scratchpad/w'; OUT = f'{W}/prof'
PAD = 0.35
MATERIA_MAIUSC = MATERIA.upper()
def mappa_tempo(nome):
    m = json.load(open(f'{OUT}/{nome}.map.json'))
    def f(t):
        for x, y, o in m['iv']:
            if x - 1e-6 <= t <= y + 1e-6: return o + (t - x)
        # tempo in un taglio: aggancia al successivo
        for x, y, o in m['iv']:
            if t < x: return o
        return m['dur']
    return f, m['dur']
def impagina(nome, pag0):
    P = PEZZO[nome]; f, dur = mappa_tempo(nome)
    cards = P['cards']; hs = motore.misura_card([c['txt'] for c in cards])
    slides = []; cur = []; tot = 0
    for c, h in zip(cards, hs):
        if cur and (len(cur) >= 3 or tot + h + 26 > 740):
            slides.append(cur); cur = []; tot = 0
        cur.append(dict(txt=c['txt'], h=h, t=PAD + f(c['t']), kw=c['kw'])); tot += h + 26
    if cur: slides.append(cur)
    out = []
    for si, sl in enumerate(slides):
        y = 250; kws = []
        for c in sl:
            c['top'] = y; y += c['h'] + 26
            for k in c['kw']:
                if k not in [q[1] for q in kws]: kws.append((c['t'], k))
        out.append(dict(pag=pag0 + si, cards=sl, kw=[dict(t=t, k=k) for t, k in kws[:5]]))
    # tempi di inizio/fine slide
    for si, sl in enumerate(out):
        sl['t0'] = 0.0 if si == 0 else sl['cards'][0]['t'] - 0.05
        sl['t1'] = out[si+1]['cards'][0]['t'] - 0.05 if si + 1 < len(out) else 1e9
    allc = [c for sl in out for c in sl['cards']]
    for i, c in enumerate(allc): c['tend'] = allc[i+1]['t'] if i + 1 < len(allc) else 1e9
    return dict(titolo=P['titolo'], slides=out, dur=dur + 2 * PAD)
def html_prof(nome, D, argo):
    s = f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../base.css"><style>
#tt{{position:absolute;left:60px;top:100px;width:1330px;font:800 54px/1.12 Bri;color:#2060AF}}
.card{{left:60px;width:1290px}}
#ring{{position:absolute;left:1492px;top:127px;width:296px;height:296px;border-radius:50%;box-sizing:border-box;border:8px solid #fff;box-shadow:0 0 0 3px #CBD5E1,0 10px 28px rgba(100,116,139,.35);background:#E8EDF4}}
#nome{{position:absolute;left:1455px;top:450px;width:370px;padding:10px 0;text-align:center;background:#FFE600;color:#0B1530;font:700 30px FigB;transform:rotate(-3deg);border-radius:4px;box-shadow:0 6px 14px rgba(100,116,139,.3)}}
#ruolo{{position:absolute;left:1455px;top:515px;width:370px;text-align:center;font:600 21px/1.25 FigS;color:#2060AF}}
#pk{{position:absolute;left:1455px;top:610px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF;opacity:0}}
.kw{{width:370px;box-sizing:border-box;padding:7px 16px;border-radius:12px;background:#FFF3BF;border:3px solid #A16207;font:600 27px/1.2 FigS;color:#0B1530;opacity:0}}
</style></head><body>
<div class="k">{H.escape(argo)}</div><div class="rule"></div>
<div id="tt"></div><div id="ring"></div><div id="nome">Prof.ssa Piera Caputi</div><div id="ruolo">{H.escape(MATERIA)}</div><div id="pk">PAROLE CHIAVE</div><div id="kws" style="position:absolute;left:1455px;top:650px;width:370px;display:flex;flex-direction:column;gap:12px"></div>
<div class="foot" id="foot"></div><div id="cont"></div>
<script>const D={json.dumps(D, ensure_ascii=False)};const MAT={json.dumps(MATERIA_MAIUSC, ensure_ascii=False)};
const ease=x=>{{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)}};
document.getElementById('tt').textContent=D.titolo;
const cont=document.getElementById('cont');const EV=[];
D.slides.forEach((s,si)=>{{s.cards.forEach((c,ci)=>{{const e=document.createElement('div');e.className='card';e.style.top=c.top+'px';e.style.height=c.h+'px';e.innerHTML=c.txt+'<div class="dot"></div>';cont.appendChild(e);c.el=e;EV.push(c.t)}});
 s.kw.forEach((k,i)=>{{const e=document.createElement('div');e.className='kw';e.textContent=k.k;document.getElementById('kws').appendChild(e);k.el=e}});EV.push(s.t0);}});
window.EVT=EV;
function render(t){{let pag=D.slides[0].pag,anyk=false;
 D.slides.forEach(s=>{{const vis=(t>=s.t0-0.01)&&(t<s.t1+0.45);let fo=1;if(t>=s.t1)fo=1-ease((t-s.t1)/0.4);if(t>=s.t0&&t<s.t1)pag=s.pag;
  s.cards.forEach(c=>{{const p=ease((t-c.t)/0.5);const e=c.el;const on=(t>=c.t&&t<c.tend)&&(t<s.t1);
   e.style.opacity=vis?(on?1:(t>=c.t?0.55:0))*fo*(t>=c.t?1:0):0;if(on)e.style.opacity=fo*p;
   e.style.transform='translateY('+(16*(1-ease((t-c.t)/0.5)))+'px)';e.classList.toggle('on',on&&vis)}});
  s.kw.forEach(k=>{{const p=ease((t-k.t-0.3)/0.4);k.el.style.display=vis?'':'none';k.el.style.opacity=vis&&t>=s.t0?p*fo:0;if(vis&&t>=k.t&&p>0)anyk=true}});}});
 document.getElementById('pk').style.opacity=anyk?1:0;
 document.getElementById('foot').textContent=MAT+' · Pagina '+pag;}}
</script></body></html>'''
    p = f'{BASE}/html/{nome}.html'; open(p, 'w', encoding='utf-8').write(s); return p
ARGO = {0: "INTRODUZIONE", 1: "I MICRONUTRIENTI", 2: "LE VITAMINE", 3: "I SALI MINERALI", 4: "L’ACQUA", 5: "BIOMOLECOLE E FATTORI ANTINUTRIZIONALI"}
def scena_prof(nome, arg, pag0, gain_db=0.0):
    final = f'{OUT}/{nome}_clip.mp4'
    D = impagina(nome, pag0); p = html_prof(nome, D, ARGO[arg])
    muto = f'{OUT}/{nome}_slide.mp4'
    evs = [c['t'] for sl in D['slides'] for c in sl['cards']] + [sl['t0'] for sl in D['slides']] + [sl['t1'] for sl in D['slides'][:-1]]
    ultimi = {f'{OUT}/{nome}_p{sl["pag"]}.png': (min(sl['t1'] - 0.5, D['dur']) if sl['t1'] < 1e8 else D['dur'] - 0.2) for sl in D['slides']}
    motore.rendi(p, D['dur'], muto, eventi=evs, png_finale=ultimi)
    dur = D['dur']
    # tondo con maschera + audio con margini; dissolvenze
    mask = f'{OUT}/mask280.png'
    if not os.path.exists(mask):
        from PIL import Image, ImageDraw
        im = Image.new('L', (1120, 1120), 0); ImageDraw.Draw(im).ellipse((0, 0, 1119, 1119), fill=255); im.resize((280, 280), Image.LANCZOS).save(mask)
    fc = (f'[1:v]tpad=start_duration={PAD}:start_mode=clone:stop_duration={PAD}:stop_mode=clone,format=yuv420p[t];'
          f'[3:v]format=gray[m];[t]format=yuva420p[ta];[ta][m]alphamerge[tm];'
          f'[0:v][tm]overlay=1500:135:format=auto,fade=t=in:st=0:d={PAD}:color=0x0B1530,fade=t=out:st={dur-PAD:.3f}:d={PAD}:color=0x0B1530[V];'
          f'[2:a]volume={gain_db}dB,alimiter=limit=0.89:level=disabled,adelay={int(PAD*1000)}|{int(PAD*1000)},apad=whole_dur={dur:.3f}[A]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', muto, '-i', f'{OUT}/{nome}_tondo.mp4', '-i', f'{OUT}/{nome}.wav', '-loop', '1', '-i', mask,
                    '-filter_complex', fc, '-map', '[V]', '-map', '[A]', '-t', f'{dur:.3f}', '-r', '30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', final], check=True)
    return D
if __name__ == '__main__':
    nome = sys.argv[1]; D = scena_prof(nome, int(sys.argv[2]), int(sys.argv[3]))
    print(nome, round(D['dur'], 1), [len(s['cards']) for s in D['slides']])
