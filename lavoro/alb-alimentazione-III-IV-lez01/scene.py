# -*- coding: utf-8 -*-
# Schede animate (blu scuro), inserti, mappe BES, copertina...  render(t) in HTML -> fotogrammi 30 fps -> video muto + wav.
import os, sys, json, subprocess, re, html, math
sys.path.insert(0, '/tmp/w/eng')
import spec, slides
W = '/tmp/w'
VOX = f'{W}/vox'; PH = f'{W}/vox_ph'; os.makedirs(PH, exist_ok=True); os.makedirs(VOX, exist_ok=True)
SUON = '/home/user/Lezioni/kit/suoni'
TXT = {v['nome']: v['testo'] for v in json.load(open(f'{W}/voci/testi_voci.json'))}
SC = f'{W}/scene'; os.makedirs(SC, exist_ok=True)
CHROME = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
FADE = 0.3

def esc(s): return html.escape(s, quote=False)

def vpath(n):
    p = f'{VOX}/{n}.wav'
    if os.path.exists(p): return p, False
    d = len(TXT[n].split()) / 2.55 + 0.8
    q = f'{PH}/{n}.wav'
    if not os.path.exists(q):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-t', f'{d:.2f}', q], check=True)
    return q, True

def vdur(n):
    p, _ = vpath(n)
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)

def marker_times(n, markers, t0):
    """tempo di inizio di ogni marcatore (sottostringa del testo) in modo proporzionale ai caratteri"""
    t = TXT[n]; d = vdur(n); out = []
    for m in markers:
        i = t.find(m)
        if i < 0: raise SystemExit(f'marcatore non trovato in {n}: {m}')
        out.append(t0 + d * (i / len(t)) * 0.96)
    return out

# ---------- HTML -------------
BASE = slides.CSS + """
.dk{background:#0B1530}
.dk .k{color:#9DB9E8}.dk .rule{background:#2A3A66}.dk .foot{color:#9DB9E8}
#bgfx{position:absolute;inset:0;overflow:hidden}
.blob{position:absolute;border-radius:50%;filter:blur(60px);opacity:.55}
.lab{position:absolute;left:100px;top:150px;font:700 28px FigB;letter-spacing:.16em;color:#FFE600;text-transform:uppercase}
.ttl{position:absolute;left:100px;top:200px;width:1500px;font:800 92px/1.05 Bri;color:#fff}
.sub{position:absolute;left:100px;font:600 38px/1.3 FigS;color:#CFE0FF;width:1500px}
.ln{position:absolute;left:100px;width:1620px;padding:18px 30px;border-radius:16px;border:3px solid #3A4C80;background:#13204A;
    font:400 42px/1.35 Fig;color:#fff;opacity:0}
.ln.on{border-color:#FFE600;box-shadow:0 0 0 6px rgba(255,230,0,.35);background:#1A2B66}
.ln b{font-family:FigB;color:#FFE600}
"""

def page(css_extra, body, js, dark=False, pag=None, label=None):
    foot = f'<div class="foot">{esc(spec.MATERIA)} · Pagina {pag}</div>' if pag else ''
    lab = f'<div class="k">{esc(label)}</div><div class="rule"></div>' if label else ''
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{css_extra}</style></head><body class="{"dk" if dark else ""}">{lab}{body}{foot}<script>{js}</script></body></html>'

JSC = """
const ease=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
function show(id,t0,t,d,dy){const e=document.getElementById(id);if(!e)return;const p=ease((t-t0)/(d||0.5));e.style.opacity=p;e.style.transform=`translateY(${(dy===undefined?18:dy)*(1-p)}px)`}
function blobs(t){document.querySelectorAll('.blob').forEach((b,i)=>{const a=t*0.25+i*2.1;b.style.left=(300+i*520+Math.sin(a)*160)+'px';b.style.top=(120+((i*377)%560)+Math.cos(a*1.3)*120)+'px'})}
"""
BLOBS = '<div id="bgfx"><div class="blob" style="width:520px;height:520px;background:#2060AF"></div><div class="blob" style="width:420px;height:420px;background:#3B5BDB"></div><div class="blob" style="width:480px;height:480px;background:#1B7FA8"></div><div class="blob" style="width:380px;height:380px;background:#FFE600;opacity:.18"></div></div>'

def dark_lines(label, title, sub, lines, tlist, pag, big=False, firstt=0.3, y0=None, fs=42):
    """lines: testi; tlist: tempi di accensione (s). le righe restano, la corrente è accesa."""
    y = y0 if y0 else (330 if sub is None else 400)
    gap = 18
    body = BLOBS + f'<div class="lab" id="lab">{esc(label)}</div>' + (f'<div class="ttl" id="ttl" style="font-size:{72 if len(lines) else 110}px">{esc(title)}</div>' if title else '')
    if sub: body += f'<div class="sub" id="sub" style="top:{(420 if not lines else 300)}px">{esc(sub)}</div>'
    # posizione righe: altezza stimata 2 righe/linea
    for i, l in enumerate(lines):
        plain = re.sub(r'<[^>]+>', '', l)
        nl = 1 + len(plain) // int(1540 / (fs * 0.52))
        h = nl * round(fs * 1.35) + 44
        body += f'<div class="ln" id="l{i}" style="top:{y}px;font-size:{fs}px">{l}</div>'
        y += h + gap
    js = JSC + f"const T={json.dumps(tlist)};const N={len(lines)};" + """
function render(t){blobs(t);show('lab',0.1,t,0.6);show('ttl',0.25,t,0.7);show('sub',0.7,t,0.6);
 for(let i=0;i<N;i++){const e=document.getElementById('l'+i);const t0=T[i];const nx=i+1<N?T[i+1]:1e9;
  const p=ease((t-t0)/0.5);e.style.opacity=p;e.style.transform=`translateY(${18*(1-p)}px)`;e.classList.toggle('on',t>=t0&&t<nx)}}
"""
    return page('', body, js, dark=True, pag=pag, label=None) if False else page('', body, js, dark=True, pag=pag)

def titolo_html(arg, pag):
    tt = spec.ARG[arg][0]
    sub = None
    if arg == 6: sub = "LARN: Livelli di Assunzione di Riferimento di Nutrienti ed energia"
    body = BLOBS + '<div class="lab" id="lab">Argomento</div>' + f'<div class="ttl" id="ttl" style="top:300px;font-size:120px">{esc(tt)}</div>'
    if sub: body += f'<div class="sub" id="sub" style="top:760px">{esc(sub)}</div>'
    js = JSC + "function render(t){blobs(t);show('lab',0.1,t,0.6);show('ttl',0.3,t,0.9,30);show('sub',1.0,t,0.6)}"
    return page('', body, js, dark=True, pag=pag)

def quiz_html(arg, pag):
    tt = spec.ARG[arg][0]
    body = BLOBS + '<div class="lab" id="lab">Mettiti alla prova</div><div class="ttl" id="ttl" style="top:300px;font-size:150px">Quiz</div>' \
        + f'<div class="sub" id="sub" style="top:560px">{esc(tt)}</div><div class="sub" id="sub2" style="top:660px;color:#FFE600">5 domande · per continuare serve almeno l\'80%</div>'
    js = JSC + "function render(t){blobs(t);show('lab',0.1,t,0.6);show('ttl',0.3,t,0.7,30);show('sub',0.9,t,0.6);show('sub2',1.4,t,0.6)}"
    return page('', body, js, dark=True, pag=pag)

# ----- Inserto animato con acquerello -----
def ap_html(arg, imgfile, items, tl, pag):
    """items: testi; tl: tempi di comparsa; max 3 visibili"""
    ph = '' if imgfile else '<div style="position:absolute;inset:0;background:linear-gradient(135deg,#E8F0FB,#FDF3C8)"></div>'
    im = f'<img id="im" src="file://{imgfile}" style="width:100%;height:100%;object-fit:contain;background:#fff">' if imgfile else ph
    body = f'<div class="k" style="color:#2060AF">Approfondimento · {esc(spec.ARG[arg][0])}</div><div class="rule"></div>' \
        + f'<div id="frame" style="position:absolute;left:60px;top:120px;width:760px;height:880px;border-radius:18px;overflow:hidden;box-shadow:0 10px 28px rgba(80,96,128,.28);background:#fff">{im}</div>'
    y = 150
    for i, t in enumerate(items):
        body += f'<div class="card" id="c{i}" style="left:900px;width:960px;top:{y}px;font-size:40px;opacity:0">{esc(t)}</div>'
    body += f'<div class="foot">{esc(spec.MATERIA)} · Pagina {pag}</div>'
    js = JSC + f"const T={json.dumps(tl)};const N={len(items)};" + """
const H=[];function render(t){const im=document.getElementById('im');if(im){const z=1+0.06*Math.min(1,t/40);im.style.transform=`scale(${z})`}
 // posizioni: scorrimento a 3 card visibili
 let vis=[];for(let i=0;i<N;i++){if(t>=T[i])vis.push(i)}
 const show3=vis.slice(-3);let y=150;
 for(let i=0;i<N;i++){const e=document.getElementById('c'+i);const on=show3.includes(i);
  if(!on){e.style.opacity=0;continue}
  const p=ease((t-T[i])/0.5);const cur=i===vis[vis.length-1];
  e.style.top=y+'px';e.style.opacity=(cur?1:0.62)*p;e.classList.toggle('on',cur);e.classList.toggle('old',!cur);
  y+=e.offsetHeight+34}}
"""
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}</style></head><body>{body}<script>{js}</script></body></html>'

# ----- Mappe BES -----
COL = {'pesca': ('#FFE3CF', '#E8833A'), 'celeste': ('#D6ECFB', '#3A9AD9'), 'paglierino': ('#FFF4C2', '#D9B310'),
       'menta': ('#D8F3E3', '#35A872'), 'lilla': ('#E9DDF8', '#8B5FBF')}
LEG = [('pesca', 'concetto centrale'), ('celeste', 'date e sequenze'), ('paglierino', 'parole chiave'), ('menta', 'esempi e opere'), ('lilla', 'conseguenze')]
def box(id, x, y, w, h, txt, col, fs=38, bold=False):
    bg, bd = COL[col]
    return f'<div class="nb" id="{id}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};border-color:{bd};font-size:{fs}px;font-family:{"FigB" if bold else "Fig"}"><span>{txt}</span></div>'
MAPCSS = """
.nb{position:absolute;border:5px solid;border-radius:18px;display:flex;align-items:center;justify-content:center;text-align:center;line-height:1.25;color:#0B1530;padding:8px 14px;opacity:0}
.nb.on{box-shadow:0 0 0 9px #FFE600;background:#FFF9C4!important}
.leg2{position:absolute;right:60px;top:26px;display:flex;gap:16px;font:600 19px FigS}
.leg2 span{display:flex;align-items:center;gap:7px}.leg2 i{display:inline-block;width:24px;height:18px;border-radius:4px;border:3px solid}
svg.ar{position:absolute;left:0;top:0;width:1920px;height:1080px;pointer-events:none}
svg.ar path{fill:none;stroke:#0B1530;stroke-width:5;stroke-linecap:round;stroke-linejoin:round;opacity:0}
"""
def legend():
    return '<div class="leg2">' + ''.join(f'<span><i style="background:{COL[c][0]};border-color:{COL[c][1]}"></i>{n}</span>' for c, n in LEG) + '</div>'

def mappa_html(n, tl, pag):
    """n=1: alimentazione/nutrizione; n=2: metabolismo energetico. tl: tempi dei passi"""
    if n == 1:
        title = "Che differenza c'è tra alimentazione e nutrizione?"
        nodes = [  # id, x,y,w,h,testo,colore, bold
            ('n0', 700, 300, 520, 130, 'ALIMENTAZIONE', 'pesca', 44, True),
            ('n1', 120, 300, 440, 130, 'Aspetto qualitativo', 'paglierino', 38, False),
            ('n2', 1360, 300, 440, 130, 'Aspetto quantitativo', 'paglierino', 38, False),
            ('n3', 700, 520, 520, 130, 'NUTRIZIONE', 'pesca', 44, True),
            ('n4', 120, 790, 560, 190, 'eccessiva = malattie da eccesso di nutrienti', 'lilla', 38, False),
            ('n5', 700, 790, 520, 190, 'equilibrata = salute', 'lilla', 38, False),
            ('n6', 1240, 790, 560, 190, 'carente = malattie da carenza di nutrienti', 'lilla', 38, False)]
        arrows = [('a1', 'M700 365 L560 365 M590 340 L560 365 L590 390', 1), ('a2', 'M1220 365 L1360 365 M1330 340 L1360 365 L1330 390', 2),
                  ('a3', 'M960 430 L960 520', 3),
                  ('a4', 'M960 650 L960 720 M400 720 L1520 720 M400 720 L400 790 M370 760 L400 790 L430 760 M960 720 L960 790 M930 760 L960 790 L990 760 M1520 720 L1520 790 M1490 760 L1520 790 L1550 760', 4)]
        steps = [('n0', None), ('n1', 'a1'), ('n2', 'a2'), ('n3', 'a3'), ('n4', 'a4'), ('n5', None), ('n6', None)]
    else:
        title = "Come funziona il metabolismo energetico?"
        nodes = [
            ('n0', 80, 230, 520, 230, '<b>Nutrienti ricchi di energia</b><br>Carboidrati · Lipidi · Proteine', 'celeste', 36, False),
            ('n1', 1320, 230, 520, 230, '<b>Prodotti finali poveri di energia</b><br>CO₂, H₂O, NH₃', 'celeste', 36, False),
            ('n2', 1320, 690, 520, 260, '<b>Molecole precursori</b><br>Aminoacidi, zuccheri, acidi grassi, basi azotate', 'celeste', 36, False),
            ('n3', 80, 690, 520, 260, '<b>Macromolecole</b><br>Proteine · Polisaccaridi · Acidi nucleici', 'celeste', 36, False),
            ('n4', 700, 235, 520, 150, 'Processo ossidativo<br><b>CATABOLISMO</b>', 'pesca', 38, False),
            ('n5', 700, 790, 520, 150, '<b>ANABOLISMO</b><br>Processo riduttivo', 'pesca', 38, False),
            ('n6', 640, 500, 640, 200, 'ATP + HPO₄ · NAD⁺ · NADP⁺ · FAD ⇄ ATP · NADH · NADPH · FADH₂', 'paglierino', 36, False)]
        arrows = [('a0', 'M600 310 L700 310 M670 285 L700 310 L670 335', 4), ('a1', 'M1220 310 L1320 310 M1290 285 L1320 310 L1290 335', 4),
                  ('a2', 'M1580 460 L1580 690 M1555 660 L1580 690 L1605 660', 2), ('a3', 'M1320 820 L1220 820 M1250 795 L1220 820 L1250 845', 5),
                  ('a4', 'M700 820 L600 820 M630 795 L600 820 L630 845', 5), ('a5', 'M340 690 L340 460 M315 490 L340 460 L365 490', 3)]
        steps = [('n0', None), ('n4', 'a0'), ('n1', 'a1'), ('n2', 'a2'), ('n5', 'a3'), ('n3', 'a4'), (None, 'a5'), ('n6', None)]
    body = f'<div class="k">{esc(spec.ARG[n][0])}</div><div class="rule"></div>' + legend() + f'<h1 style="font-size:54px">{esc(title)}</h1>'
    for nd in nodes: body += box(nd[0], nd[1], nd[2], nd[3], nd[4], nd[5], nd[6], nd[7])
    body += '<svg class="ar">' + ''.join(f'<path id="{i}" d="{d}"/>' for i, d, _ in arrows) + '</svg>'
    body += f'<div class="foot">{esc(spec.MATERIA)} · Pagina {pag}</div>'
    js = JSC + f"const T={json.dumps(tl)};const ST={json.dumps(steps)};const END={tl[-1]+3.0};" + """
function render(t){let cur=-1;for(let i=0;i<ST.length;i++){if(t>=T[i])cur=i}
 for(let i=0;i<ST.length;i++){const [nid,aid]=ST[i];const p=ease((t-T[i])/0.5);
  if(nid){const e=document.getElementById(nid);e.style.opacity=p;e.style.transform=`translateY(${16*(1-p)}px)`;e.classList.toggle('on',i===cur&&t<END)}
  if(aid){document.getElementById(aid).style.opacity=p}}
 if(cur>=0&&t>=END){document.querySelectorAll('.nb').forEach(e=>e.classList.remove('on'))}}
"""
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{MAPCSS}</style></head><body>{body}<script>{js}</script></body></html>'

# ----- renderer -----
def render_video(htmlstr, name, dur, fade_color='white'):
    from playwright.sync_api import sync_playwright
    f = f'{SC}/{name}.html'; open(f, 'w').write(htmlstr)
    out = f'{SC}/{name}.mp4'
    n = int(round(dur * 30))
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        pg = br.new_page(viewport={'width': 1920, 'height': 1080}); pg.goto('file://' + f); pg.wait_for_timeout(300)
        vf = f'format=yuv420p,fade=t=in:st=0:d={FADE}:color={fade_color},fade=t=out:st={dur-FADE:.3f}:d={FADE}:color={fade_color}'
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-vf', vf, '-c:v', 'libx264',
                               '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '30', out], stdin=subprocess.PIPE)
        for i in range(n):
            pg.evaluate(f'render({i/30})'); ff.stdin.write(pg.screenshot(type='jpeg', quality=96))
        ff.stdin.close(); ff.wait(); br.close()
    return out

def mix_audio(name, parts, dur):
    """parts: [(file, start_s, gain_db)] -> wav 48k stereo lungo dur, con dissolvenze di 30 ms sulle voci"""
    ins = []; fl = []
    for i, (f, st, g) in enumerate(parts):
        ins += ['-i', f]
        dd = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
        fl.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,afade=t=in:d=0.03,afade=t=out:st={max(0,dd-0.04):.3f}:d=0.04,adelay={int(st*1000)}|{int(st*1000)}[a{i}]')
    fc = ';'.join(fl) + ';' + ''.join(f'[a{i}]' for i in range(len(parts))) + f'amix=inputs={len(parts)}:normalize=0:duration=longest,apad,atrim=0:{dur:.3f}[o]'
    out = f'{SC}/{name}.wav'
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', fc, '-map', '[o]', '-c:a', 'pcm_s16le', '-ar', '48000', out], capture_output=True, text=True)
    if r.returncode: print(r.stderr[-800:]); raise SystemExit(1)
    return out

def sentences(t):
    return [s.strip() for s in re.split(r'(?<=[.?!])\s+', t) if s.strip()]

ARG_TXT = ["Alimentazione e nutrizione", "Nutrienti e metabolismo", "La storia dell'alimentazione", "Gli alimenti e le loro classificazioni",
           "Il fabbisogno energetico e la distribuzione dei pasti",
           "I LARN (Livelli di Assunzione di Riferimento di Nutrienti ed energia) e le Linee guida per una sana alimentazione",
           "La Dieta Mediterranea e le altre diete", "Gli enti dell'alimentazione"]

def cover_html(pag, imgfile, prof=False):
    """copertina bianca (modello Gonna). prof=True: stato fisso per l'introduzione della prof (colonna destra libera per tondo e fascia)."""
    items = ''.join(f'<div class="it" id="i{i}"><span class="nn">{i+1}</span>{esc(t)}</div>' for i, t in enumerate(ARG_TXT))
    imgs = f'<img id="fig" src="file://{imgfile}">' if imgfile else '<div id="fig" class="phd"></div>'
    css = """
#k1{position:absolute;left:100px;top:110px;font:700 26px FigB;letter-spacing:.14em;color:#2060AF;text-transform:uppercase}
#t1{position:absolute;left:96px;top:160px;width:1250px;font:800 112px/1.02 Bri;color:#0B1530;opacity:0}
#s1{position:absolute;left:100px;top:400px;font:600 32px FigS;color:#2060AF;opacity:0}
#li{position:absolute;left:100px;top:470px;width:1150px}
.it{font:400 31px/1.22 Fig;margin:0 0 9px 0;opacity:0;display:flex;align-items:flex-start}
.nn{flex:none;width:44px;height:44px;border-radius:50%;border:3px solid #0B1530;margin-right:16px;text-align:center;font:700 25px/38px FigB}
#fig{position:absolute;opacity:0}
.phd{background:linear-gradient(135deg,#E8F0FB,#FDF3C8);border-radius:20px}
"""
    figcss = '#fig{right:90px;top:560px;width:380px;height:440px;object-fit:contain}' if prof else '#fig{right:110px;top:110px;width:520px;height:860px;object-fit:contain}'
    extra = ''
    if prof:
        extra = f'<div id="band"><b>{esc(spec.DOC)}</b><span>{esc(spec.MATERIA)}</span></div>'
    body = f'<div id="k1">{esc(spec.MATERIA)}</div><div id="t1">{esc(spec.TITOLO)}</div><div id="s1">Alberghiero · III e IV anno</div><div id="li">{items}</div>{imgs}{extra}'
    body += f'<div class="foot">{esc(spec.MATERIA)} · Pagina {pag}</div>'
    js = JSC + "function render(t){" + ("t=99;" if prof else "") + """show('t1',0.2,t,0.8);show('s1',0.8,t,0.6);
 for(let i=0;i<8;i++)show('i'+i,2.0+i*0.55,t);document.getElementById('fig').style.opacity=ease((t-0.4)/1.2)}"""
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{css}{figcss}</style></head><body>{body}<script>{js}</script></body></html>'

def spiegone_html(lines, imgs, tl, pag):
    body = BLOBS + '<div class="lab" id="lab">Ripasso della Parte precedente</div>'
    y = 230
    for i, (txt, im) in enumerate(zip(lines, imgs)):
        body += f'<div class="ln" id="l{i}" style="left:100px;width:1020px;top:{y}px;font-size:34px">{esc(txt)}</div>'
        y += 150 if len(txt) < 70 else 190
    for i, im in enumerate(imgs):
        body += f'<div id="im{i}" style="position:absolute;left:1200px;top:230px;width:640px;height:700px;border-radius:16px;background:#fff;opacity:0;display:flex;align-items:center;justify-content:center;overflow:hidden"><img src="file://{im}" style="max-width:100%;max-height:100%"></div>'
    n = len(lines)
    js = JSC + f"const T={json.dumps(tl)};const N={n};" + """
function render(t){blobs(t);show('lab',0.1,t,0.6);
 let cur=-1;for(let i=0;i<N;i++)if(t>=T[i])cur=i;
 for(let i=0;i<N;i++){const e=document.getElementById('l'+i);const p=ease((t-T[i])/0.5);e.style.opacity=p;e.style.transform=`translateY(${18*(1-p)}px)`;e.classList.toggle('on',i===cur);
  const m=document.getElementById('im'+i);m.style.opacity=(i===cur)?ease((t-T[i])/0.6):0}}
"""
    return page('', body, js, dark=True, pag=pag)

def gloss_html(terms, tl, pag):
    body = BLOBS + '<div class="lab" id="lab">Glossario</div><div id="term" style="position:absolute;left:100px;top:300px;width:1700px;font:800 120px/1.05 Bri;color:#FFE600"></div><div id="def" style="position:absolute;left:100px;top:520px;width:1500px;font:500 52px/1.35 FigM;color:#fff"></div>'
    body += '<div id="cnt" style="position:absolute;right:100px;top:150px;font:700 28px FigB;color:#9DB9E8"></div>'
    js = JSC + f"const TM={json.dumps(terms, ensure_ascii=False)};const T={json.dumps(tl)};" + """
function render(t){blobs(t);show('lab',0.1,t,0.6);let cur=-1;for(let i=0;i<T.length;i++)if(t>=T[i])cur=i;
 if(cur<0)return;const a=document.getElementById('term'),d=document.getElementById('def');
 a.textContent=TM[cur][0];d.textContent=TM[cur][1];document.getElementById('cnt').textContent=(cur+1)+' / '+T.length;
 const p=ease((t-T[cur])/0.45);a.style.opacity=p;d.style.opacity=ease((t-T[cur]-0.3)/0.5);a.style.transform=`translateY(${22*(1-p)}px)`}
"""
    return page('', body, js, dark=True, pag=pag)
