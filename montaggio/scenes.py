from lib import *
from voci import *
IMG = f'{W}/scambio/alb-cucina-III-IV-lez04/img'
import base64
def durl(p): return 'data:image/png;base64,' + base64.b64encode(open(p,'rb').read()).decode()

def anim(html, total_s, out, fade=0.3, fps_r=15, crf=12):
    """rende render(t) a fps_r e codifica a 30 fps, esattamente nf(total_s) fotogrammi, con dissolvenza dal/al nero"""
    N = nf(total_s); L = N / FPS
    with Br() as br:
        br.pg.set_content(html); br.pg.wait_for_timeout(400)
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', str(fps_r), '-vcodec', 'mjpeg', '-i', '-', '-vf',
            f'fps={FPS},format=yuv420p,trim=end_frame={N},setpts=PTS-STARTPTS,fade=t=in:st=0:d={fade},fade=t=out:st={L - fade:.3f}:d={fade}',
            '-frames:v', str(N), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', str(crf), '-pix_fmt', 'yuv420p', '-r', str(FPS), out], stdin=subprocess.PIPE)
        for i in range(int(math.ceil(total_s * fps_r)) + 2):
            br.pg.evaluate(f'render({i / fps_r})'); ff.stdin.write(br.pg.screenshot(type='jpeg', quality=93))
        ff.stdin.close(); ff.wait()
    return N

def voice(n): return fade_audio(load(f'{VOX}/{n}.wav'), 25, 40)
def snd(n): return load(f'{REPO}/kit/suoni/{n}.wav')

BLUECSS = """
.kick{position:absolute;left:120px;top:90px;font:700 30px FigB;letter-spacing:.16em;color:#FFE600;text-transform:uppercase}
.big{position:absolute;left:120px;width:1680px;font:400 110px/1.05 Bri;color:#fff}
.ttl{position:absolute;left:120px;top:140px;width:1680px;font:400 64px/1.1 Bri;color:#fff}
.it{position:absolute;box-sizing:border-box;padding:12px 24px;border-left:10px solid transparent;border-radius:8px;font:400 38px/1.32 Fig;color:#fff;opacity:0}
.it b{font-family:FigB;font-weight:700}.it .y{color:#FFE600;font-family:FigB}
.it.act{border-left-color:#FFE600;background:rgba(255,230,0,.14)}
"""
JS_COMMON = "const sh=(id,t0,t,d)=>{const e=document.getElementById(id);const p=ease((t-t0)/(d||0.6));e.style.opacity=p;e.style.transform='translateY('+(24*(1-p))+'px)'};"

def b_title(n, titolo, total):
    html = blue_html(f'<div class="kick" id="k" style="top:330px">Argomento {n}</div><div class="big" id="t" style="top:400px">{titolo}</div>', BLUECSS,
        JS_COMMON + "function render(t){bgm(t);sh('k',0.5,t);sh('t',0.8,t,0.9)}")
    return html

def b_quiz(titolo, total):
    dots = ''.join(f'<div id="d{i}" style="width:54px;height:54px;border-radius:50%;border:5px solid #FFE600;opacity:0"></div>' for i in range(5))
    return blue_html(f'<div class="kick" id="k" style="top:250px">Mettiti alla prova</div><div class="big" id="t" style="top:320px;font-size:100px">Quiz</div>'
        f'<div class="ttl" id="s" style="top:470px;font-size:56px">{titolo}</div>'
        f'<div id="dd" style="position:absolute;left:120px;top:660px;display:flex;gap:26px">{dots}</div>'
        f'<div id="r" style="position:absolute;left:120px;top:780px;font:600 44px FigS;color:#fff;opacity:0">Cinque domande · per continuare serve almeno l\'<span class="y">80%</span> di risposte giuste</div>', BLUECSS,
        JS_COMMON + "function render(t){bgm(t);sh('k',0.4,t);sh('t',0.5,t);sh('s',0.8,t);for(let i=0;i<5;i++){const e=document.getElementById('d'+i);e.style.opacity=ease((t-1.2-i*0.25)/0.3);e.style.background=t>1.2+i*0.25?'#FFE600':'transparent'};sh('r',2.4,t)}")

def b_lines(kicker, titolo, items, times, total, cols=1, fs=40, top=300, rowh=None, colw=None, gap=14):
    """items (html) compaiono a times[i]; quello in corso è acceso"""
    n = len(items); per = math.ceil(n / cols); colw = colw or (1680 // cols - 20)
    rowh = rowh or ((1080 - top - 60) // per)
    its = ''
    for i, h in enumerate(items):
        c, r = divmod(i, per) if cols > 1 else (0, i)
        its += f'<div class="it" id="i{i}" style="left:{110 + c * (colw + 40)}px;top:{top + r * rowh}px;width:{colw}px;font-size:{fs}px">{h}</div>'
    html = blue_html(f'<div class="kick" id="k">{kicker}</div><div class="ttl" id="t">{titolo}</div>{its}', BLUECSS,
        JS_COMMON + f"const TM={json.dumps(times)};function render(t){{bgm(t);sh('k',0.3,t);sh('t',0.5,t);for(let i=0;i<{n};i++){{const e=document.getElementById('i'+i);const p=ease((t-TM[i])/0.5);const act=t>=TM[i]&&(i=={n - 1}||t<TM[i+1]);e.style.opacity=p*(act?1:0.62);e.style.transform='translateY('+(20*(1-p))+'px)';e.classList.toggle('act',act)}}}}")
    return html

def w_ap(kicker, titolo, lines, times, total, page, img):
    if img and os.path.exists(img): im = f'<img id="im" src="{durl(img)}" style="position:absolute;left:60px;top:130px;width:780px;height:820px;object-fit:contain;object-position:50% 50%;transform-origin:50% 50%">'
    else: im = '<div id="im" style="position:absolute;left:60px;top:130px;width:780px;height:820px;background:#F4F6FA;border:3px dashed #CBD5E1;border-radius:16px"></div>'
    n = len(lines); its = ''
    for i, h in enumerate(lines):
        its += f'<div class="card" id="c{i}" style="position:static;opacity:0">{h}</div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
.lines{{position:absolute;left:900px;top:240px;width:960px;display:flex;flex-direction:column;gap:20px}}
.lines .card{{font-size:34px;line-height:1.4}}
.tt{{left:900px;width:960px;font-size:52px;top:110px}}</style></head><body>
<div class="k">{kicker}</div><div class="rule"></div>{im}<div class="tt" id="tt">{titolo}</div><div class="lines">{its}</div>
<div class="foot">{MATERIA} · Pagina {page}</div>
<script>const ease=x=>{{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)}};const TM={json.dumps(times)};
function render(t){{document.getElementById('im').style.transform='scale('+(1+0.05*t/{max(total,1)})+')';document.getElementById('im').style.opacity=ease(t/0.8);
 document.getElementById('tt').style.opacity=ease(t/0.6);
 for(let i=0;i<{n};i++){{const e=document.getElementById('c'+i);const p=ease((t-TM[i])/0.5);const act=t>=TM[i]&&(i=={n - 1}||t<TM[i+1]);
  e.classList.toggle('on',act);e.classList.remove('dim');e.style.opacity=p*(act?1:0.6);e.style.transform='translateY('+(16*(1-p))+'px)'}}}}
</script></body></html>"""

def b_simple(kicker, big, sub=None, total=5, chips=None):
    inner = f'<div class="kick" id="k" style="top:360px">{kicker}</div><div class="big" id="t" style="top:430px">{big}</div>'
    if sub: inner += f'<div class="ttl" id="s" style="top:660px;font-size:44px;font-family:Fig;font-weight:400">{sub}</div>'
    return blue_html(inner, BLUECSS, JS_COMMON + "function render(t){bgm(t);sh('k',0.4,t);sh('t',0.7,t,0.9);" + ("sh('s',1.2,t);" if sub else '') + "}")

def cover(img):
    im = f'<img src="{durl(img)}" style="position:absolute;right:60px;top:90px;width:800px;height:900px;object-fit:contain;opacity:0" id="im">' if img and os.path.exists(img) else '<div id="im" style="position:absolute;right:90px;top:90px;width:760px;height:900px;background:#F4F6FA;border:3px dashed #CBD5E1;border-radius:16px;opacity:0"></div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
.k2{{position:absolute;left:100px;top:150px;width:900px;line-height:1.4;font:700 26px FigB;letter-spacing:.14em;color:#2060AF;text-transform:uppercase}}
#t1{{position:absolute;left:96px;top:225px;width:1000px;font:400 118px/1.02 Bri;opacity:0;color:#0B1530}}
#s1{{position:absolute;left:100px;top:660px;width:980px;font:600 34px/1.35 FigS;color:#2060AF;opacity:0}}
#s2{{position:absolute;left:100px;top:790px;width:980px;font:400 32px/1.4 Fig;color:#0B1530;opacity:0}}</style></head><body>
<div class="k2" style="opacity:1">{MATERIA}</div><div id="t1">Gastronomia internazionale 1</div>
<div id="s1">Una panoramica delle principali tradizioni culinarie mondiali</div>
<div id="s2">I prodotti tipici e i piatti caratteristici di diverse aree geografiche.</div>{im}
<script>const ease=x=>{{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)}};
function render(t){{const sh=(id,t0,d)=>{{const e=document.getElementById(id);const p=ease((t-t0)/(d||0.7));e.style.opacity=p;e.style.transform='translateY('+(24*(1-p))+'px)'}};
 sh('t1',0.3,0.9);sh('s1',1.2);sh('s2',2.2);const i=document.getElementById('im');i.style.opacity=ease((t-0.6)/1.2);i.style.transform='scale('+(1+0.03*t/20)+')'}}
</script></body></html>"""
