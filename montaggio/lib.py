# lib.py · strumenti comuni per il montaggio della lezione alb-cucina-III-IV-lez04 (modello Gonna)
import os, json, re, subprocess, math, shutil
import numpy as np
from playwright.sync_api import sync_playwright

W = '/tmp/claude-0/s/108259401809/scratchpad/lav'
MAT = '/tmp/claude-0/s/108259401809/scratchpad/mat'
REPO = '/home/user/Lezioni'
VOX = f'{W}/scambio/alb-cucina-III-IV-lez04/vox'
SRC = f'{MAT}/Lezione.4.-.Gastronomia.internazionale.1.mp4'
FPS = 30; SR = 48000
MATERIA = 'Laboratorio dei servizi enogastronomici · Settore cucina'
for d in ('clips', 'fr', 'aud', 'dis'): os.makedirs(f'{W}/{d}', exist_ok=True)

def sh(cmd, **k):
    r = subprocess.run(cmd, capture_output=True, text=True, **k)
    if r.returncode: raise RuntimeError(' '.join(map(str, cmd))[:300] + '\n' + r.stderr[-1500:])
    return r.stdout

def dur(f): return float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def fq(t): return round(t * FPS) / FPS          # quantizza a fotogramma
def nf(t): return int(round(t * FPS))

def load(f):
    """audio -> float32 stereo 48k, shape (n,2)"""
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy()

def fade_audio(a, ms_in=30, ms_out=30):
    a = a.copy(); n = int(SR * ms_in / 1000); m = int(SR * ms_out / 1000)
    if len(a) > n + m:
        a[:n] *= np.linspace(0, 1, n)[:, None]; a[-m:] *= np.linspace(1, 0, m)[:, None]
    return a

# ---------------- browser ----------------
class Br:
    def __enter__(self):
        self.p = sync_playwright().start()
        self.b = self.p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        self.pg = self.b.new_page(viewport={'width': 1920, 'height': 1080})
        return self
    def __exit__(self, *a):
        self.b.close(); self.p.stop()
    def shot(self, html, out, js=None, jpeg=False):
        pass

CSS = """
@font-face{font-family:Fig;src:local('Figtree'),local('Figtree Regular')}
@font-face{font-family:FigS;src:local('Figtree SemiBold'),local('Figtree-SemiBold')}
@font-face{font-family:FigB;src:local('Figtree Bold'),local('Figtree-Bold')}
@font-face{font-family:Bri;src:local('Bricolage Grotesque ExtraBold'),local('BricolageGrotesque-ExtraBold')}
*{box-sizing:border-box}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530;font-family:Fig}
.k{position:absolute;left:60px;top:34px;font:700 24px FigB;letter-spacing:.12em;color:#2060AF;text-transform:uppercase}
.rule{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#CBD5E1}
.foot{position:absolute;left:60px;bottom:22px;font:700 20px FigB;color:#2060AF;letter-spacing:.05em;text-transform:uppercase}
.tt{position:absolute;left:60px;top:104px;width:1290px;font:400 60px/1.08 Bri;color:#2060AF}
.cards{position:absolute;left:60px;top:250px;width:1300px;display:flex;flex-direction:column;gap:26px}
.card{padding:20px 30px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;font:400 40px/1.42 Fig;color:#0B1530;
      opacity:0;box-shadow:0 6px 18px rgba(80,90,110,.12)}
.card b{font-family:FigB;font-weight:700}
.card.on{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600}
.card.on::before{content:"";display:inline-block;width:16px;height:16px;border-radius:50%;background:#FFE600;border:3px solid #2060AF;margin-right:14px;vertical-align:middle;position:relative;top:-4px}
.card.dim{opacity:.55}
.band{position:absolute;left:1455px;top:330px;width:370px;padding:12px 10px;text-align:center;background:#FFE600;color:#0B1530;border-radius:6px;box-shadow:0 6px 14px rgba(80,90,110,.25)}
.band .n{font:700 30px FigB}.band .m{font:600 19px/1.25 FigS;margin-top:4px}
.kw{position:absolute;left:1455px;top:470px;width:370px}
.kw h4{margin:0 0 12px;font:700 20px FigB;letter-spacing:.12em;color:#2060AF}
.kw span{display:block;margin:0 0 10px;padding:8px 14px;border-radius:999px;background:#FFF7B0;border:2px solid #E0C800;font:700 28px FigB}
.ring{position:absolute;left:1568px;top:140px;width:144px;height:144px;border-radius:50%;border:0;box-shadow:0 8px 18px rgba(80,90,110,.35);opacity:0}
"""

def esc(s): return s
def prof_html(title, kicker, cards, kws, page, ring=True):
    cs = ''.join(f'<div class="card" id="c{i}">{c}</div>' for i, c in enumerate(cards))
    kw = ''.join(f'<span>{k}</span>' for k in kws[:5])
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="k">{kicker}</div><div class="rule"></div><div class="tt" id="tt">{title}</div>
<div class="cards">{cs}</div>
<div class="band"><div class="n">Prof.ssa Piera Caputi</div><div class="m">Laboratorio dei servizi enogastronomici<br>Settore cucina</div></div>
<div class="kw"><h4>PAROLE CHIAVE</h4>{kw}</div>
<div class="foot">{MATERIA} · Pagina {page}</div>
<script>
const ease=x=>{{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)}};
function st(k,p,tp){{ document.getElementById('tt').style.opacity=tp;
 document.querySelectorAll('.band,.kw,.k,.rule,.foot').forEach(e=>e.style.opacity=tp);
 const cs=document.querySelectorAll('.card');
 cs.forEach((c,i)=>{{c.classList.remove('on','dim');
  if(i<k){{c.style.opacity='';c.classList.add('dim');c.style.transform='none'}}
  else if(i==k){{c.classList.add('on');c.style.opacity=ease(p);c.style.transform='translateY('+(16*(1-ease(p)))+'px)'}}
  else{{c.style.opacity=0}}}});}}
</script></body></html>"""

def blue_html(inner, extra_css='', extra_js=''):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
html,body{{background:#0B1530;color:#fff}}
.bg{{position:absolute;inset:0;overflow:hidden}}
.bg i{{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(32,96,175,.55),rgba(32,96,175,0) 70%)}}
.y{{color:#FFE600}}
{extra_css}</style></head><body><div class="bg" id="bg"><i style="width:900px;height:900px;left:-200px;top:-250px"></i><i style="width:1100px;height:1100px;right:-300px;bottom:-400px"></i><i style="width:500px;height:500px;left:1000px;top:100px;opacity:.6"></i></div>
{inner}
<script>
const ease=x=>{{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)}};
function bgm(t){{const b=document.querySelectorAll('#bg i');b[0].style.transform=`translate(${{Math.sin(t*.5)*60}}px,${{Math.cos(t*.4)*40}}px)`;b[1].style.transform=`translate(${{Math.cos(t*.45)*70}}px,${{Math.sin(t*.35)*50}}px)`;b[2].style.transform=`translate(${{Math.sin(t*.7)*90}}px,${{Math.cos(t*.6)*60}}px)`}}
{extra_js}</script></body></html>"""

def encode(listfile_or_cmd, out, nframes, fades=True, extra_vf=''):
    pass

def frames_to_video(items, out, total_frames, fade=0.3, crf=12, color='black'):
    """items: [(png, duration_s)] -> mp4 video-only con esattamente total_frames fotogrammi, con dissolvenza dal/al nero"""
    lst = out + '.txt'
    with open(lst, 'w') as f:
        for p, d in items:
            f.write(f"file '{p}'\nduration {d:.6f}\n")
        f.write(f"file '{items[-1][0]}'\n")
    L = total_frames / FPS
    vf = f'fps={FPS},format=yuv420p,trim=end_frame={total_frames},setpts=PTS-STARTPTS'
    if fade: vf += f',fade=t=in:st=0:d={fade}:color={color},fade=t=out:st={L - fade:.3f}:d={fade}:color={color}'
    sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-vf', vf, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', str(crf), '-pix_fmt', 'yuv420p', '-r', str(FPS), out])
    os.remove(lst)
    n = int(sh(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', out]).strip())
    assert n == total_frames, (out, n, total_frames)

# ---------------- trascrizione prof ----------------
TR = None
def trasc():
    global TR
    if TR is None: TR = json.load(open(f'{MAT}/trasc.json'))
    return TR

def norm(w): return re.sub(r"[^a-zàèéìòù0-9]", '', w.lower())

def words(seg):
    W_=[]
    for t, w in trasc()[seg]['parole']:
        if w.startswith(' ') or not W_: W_.append([t, w.strip()])
        else: W_[-1][1] += w
    return W_

def at(seg, anchor=None):
    """tempo (s sorgente) di inizio della frase: parole 'anchor' dentro il segmento"""
    s = trasc()[seg]
    if not anchor: return s['inizio']
    tok = [norm(x) for x in anchor.split()]
    P = words(seg)
    for i in range(len(P) - len(tok) + 1):
        if all(norm(P[i + j][1]).startswith(tok[j][:4]) for j in range(len(tok))):
            return P[i][0]
    raise KeyError(f'ancora non trovata: seg {seg} «{anchor}»: ' + s['testo'])

def pieces(a_seg, b_seg, prev_gap_mid=None, next_gap_mid=None, maxgap=1.2, keep=0.6):
    """Intervalli sorgente per il pezzo di prof da segmento a_seg a b_seg (compresi).
    Ritorna (lista di (s0,s1), mappa src->chunk). Pause > maxgap accorciate a keep."""
    S = trasc()
    start = prev_gap_mid if prev_gap_mid is not None else S[a_seg]['inizio'] - 0.4
    end = next_gap_mid if next_gap_mid is not None else S[b_seg]['fine'] + 0.4
    iv = []; cur = start
    for i in range(a_seg, b_seg):
        g = S[i + 1]['inizio'] - S[i]['fine']
        if g > maxgap:
            iv.append((cur, S[i]['fine'] + keep / 2)); cur = S[i + 1]['inizio'] - keep / 2
    iv.append((cur, end))
    return iv

def chunk_t(iv, t):
    acc = 0
    for s0, s1 in iv:
        if t < s0: return acc
        if t <= s1: return acc + (t - s0)
        acc += s1 - s0
    return acc

def gapmid(i, j):
    S = trasc(); return (S[i]['fine'] + S[j]['inizio']) / 2
