import json, os, re, sys, subprocess, difflib, shutil
sys.path.insert(0, '/work/L')
from playwright.sync_api import sync_playwright
import cards as CD, content as CT
CHROME = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
W = '/work/L/'
TR = json.load(open('/work/c/trasc.json'))
RG = json.load(open(W + 'prof/ranges.json'))
TOPIC = {a: t for (a, t) in CT.ARG}
ARGMAP = {"T%d" % (i + 1): CT.ARG[i][1] for i in range(8)}

def words():
    out = []
    for s in TR:
        cur = None
        for t, tok in s['parole']:
            if tok.startswith(' ') or cur is None:
                if cur: out.append(cur)
                cur = [t, tok.strip()]
            else:
                cur[1] += tok
        if cur: out.append(cur)
    return out
WORDS = words()
def norm(w): return re.sub(r"[^a-zàèéìòù0-9]", "", w.lower())
def align(t, text):
    first = [norm(x) for x in text.split()[:3]]
    best = None
    for i, (wt, w) in enumerate(WORDS):
        if wt < t - 1.5 or wt > t + 12: continue
        seq = [norm(x[1]) for x in WORDS[i:i + 3]]
        sc = sum(difflib.SequenceMatcher(None, a, b).ratio() for a, b in zip(first, seq))
        sc -= abs(wt - t) * 0.02
        if best is None or sc > best[0]: best = (sc, wt)
    return best[1] if best and best[0] > 1.8 else t

def to_piece(R, t):
    acc = 0.0
    for a, b in R:
        if t < a: return acc
        if t <= b: return acc + (t - a)
        acc += b - a
    return acc

def piece_dur(R): return sum(b - a for a, b in R)

def card_times(pid):
    R = RG[pid]; out = []
    for t, text in CD.CARDS[pid]:
        ta = align(t, text)
        out.append((max(0.0, to_piece(R, ta) - 0.1), text, ta))
    return out

CSS = """
@font-face{font-family:Fig;src:url(file:///root/.fonts/Figtree-Regular.ttf)}
@font-face{font-family:FigS;src:url(file:///root/.fonts/Figtree-SemiBold.ttf)}
@font-face{font-family:FigB;src:url(file:///root/.fonts/Figtree-Bold.ttf)}
@font-face{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530}
.k{position:absolute;left:60px;top:36px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF}
.rule{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#CBD5E1}
.foot{position:absolute;left:60px;bottom:24px;font:700 20px FigB;color:#2060AF;letter-spacing:.05em}
.pg{position:absolute;right:60px;bottom:24px;font:700 20px FigB;color:#2060AF;letter-spacing:.05em}
#tt{position:absolute;left:60px;top:100px;width:1340px;font:400 56px/1.1 Bri;color:#0B1530}
.card{position:absolute;left:60px;width:1340px;box-sizing:border-box;padding:22px 30px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;
      font:400 40px/1.5 Fig;color:#0B1530;opacity:0;box-shadow:0 6px 18px rgba(80,90,110,.12)}
.card.on{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600}
.dot{display:none;position:absolute;left:-30px;top:50%;width:18px;height:18px;margin-top:-9px;border-radius:50%;background:#FFE600;border:3px solid #2060AF}
.card.on .dot{display:block}
#tond{position:absolute;left:1610px;top:130px;width:120px;height:120px;border-radius:50%;box-shadow:0 8px 22px rgba(80,90,110,.35);background:#e8ecf2}
#nome{position:absolute;left:1500px;top:272px;width:340px;padding:10px 0;text-align:center;background:#FFE600;color:#0B1530;font:700 30px FigB;transform:rotate(-3deg);border-radius:4px}
#ruolo{position:absolute;left:1500px;top:336px;width:340px;text-align:center;font:600 22px/1.2 FigS;color:#2060AF}
#ch{position:absolute;left:1500px;top:430px;width:340px}
#ch h4{margin:0 0 12px;font:700 20px FigB;letter-spacing:.12em;color:#2060AF}
.chip{display:block;margin:0 0 10px;padding:8px 14px;border-radius:10px;background:#E8F0FB;border:2px solid #2060AF;font:600 26px/1.2 FigS}
"""

def card_html(i, text):
    t = text.replace('&', '&amp;')
    return '<div class="card" id="c%d"><span class="dot"></span>%s</div>' % (i, t)

def build_html(pid, cards, slides, page0):
    # slides: list of dict(t0,t1,cards=[idx], tops=[...])
    ch = ''.join('<span class="chip">%s</span>' % c for c in CD.CHIAVI[pid])
    body = '<div class="k">LA PROFESSORESSA SPIEGA</div><div class="rule"></div>'
    body += '<div id="tt">%s</div>' % ARGMAP[pid]
    body += ''.join(card_html(i, c[1]) for i, c in enumerate(cards))
    body += '<div id="tond"></div><div id="nome">Prof.ssa Piera Caputi</div><div id="ruolo">%s</div>' % CT.MATERIA
    body += '<div id="ch"><h4>PAROLE CHIAVE</h4>%s</div>' % ch
    body += '<div class="foot">%s</div><div class="pg" id="pg"></div>' % CT.MATERIA.upper()
    js = """
const PLAN=%s, CT=%s, P0=%d;
const ease=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
function render(t){
  let si=0; for(let i=0;i<PLAN.length;i++) if(t>=PLAN[i].t0-0.0001) si=i;
  document.getElementById('pg').textContent='Pagina '+(P0+si);
  const S=PLAN[si]; const outp=ease((t-S.t0)/0.35);
  PLAN.forEach((s,k)=>{ s.cards.forEach((ci,j)=>{ const e=document.getElementById('c'+ci);
     if(k!==si){ e.style.opacity=0; e.classList.remove('on'); return; }
     e.style.top=s.tops[j]+'px';
     const a=ease((t-CT[ci]-0.0)/0.5);
     const dim=(j<s.cards.length-1 && t>=CT[s.cards[j+1]])||(j===s.cards.length-1 && false);
     e.style.opacity=(dim?0.55:1)*a*outp; e.style.transform='translateY('+(16*(1-a))+'px)';
     e.classList.toggle('on', t>=CT[ci] && !dim);
  });});
}
""" % (json.dumps(slides), json.dumps([c[0] for c in cards]), page0)
    return '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s<script>%s</script></body></html>' % (CSS, body, js)

def measure(pg, cards):
    pg.set_content('<style>%s</style><body>%s</body>' % (CSS.replace('opacity:0;', 'opacity:1;'), ''.join(card_html(i, c[1]) for i, c in enumerate(cards))))
    pg.wait_for_timeout(300)
    return pg.evaluate("Array.from(document.querySelectorAll('.card')).map(e=>e.getBoundingClientRect().height)")

def pack(cards, heights, top0=215, avail=1030):
    slides = []; cur = []; y = top0
    for i, h in enumerate(heights):
        if cur and (len(cur) >= 3 or y + h > avail):
            slides.append(cur); cur = []; y = top0
        cur.append((i, y)); y += h + 22
    if cur: slides.append(cur)
    return slides

def make(pid, page0):
    R = RG[pid]; dur = piece_dur(R)
    cards = card_times(pid)
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        pg = br.new_page(viewport={'width': 1920, 'height': 1080})
        hs = measure(pg, cards)
        groups = pack(cards, hs)
        slides = []
        for g in groups:
            t0 = cards[g[0][0]][0]
            slides.append({'t0': 0.0 if not slides else t0, 'cards': [i for i, _ in g], 'tops': [y for _, y in g]})
        html = build_html(pid, cards, slides, page0)
        hp = W + 'tmp/%s.html' % pid; os.makedirs(W + 'tmp', exist_ok=True); open(hp, 'w').write(html)
        pg.goto('file://' + hp); pg.wait_for_timeout(500)
        ev = sorted(set([0.0] + [c[0] for c in cards] + [s['t0'] for s in slides]))
        fd = W + 'tmp/%s_fr' % pid; shutil.rmtree(fd, ignore_errors=True); os.makedirs(fd)
        lst = []; n = 0
        for k, e in enumerate(ev):
            nxt = ev[k + 1] if k + 1 < len(ev) else dur
            t = e
            while t < min(e + 0.55, nxt) - 1e-6:
                pg.evaluate('render(%f)' % t); f = '%s/%06d.png' % (fd, n); pg.screenshot(path=f); n += 1
                lst.append((f, 1 / 30)); t += 1 / 30
            if nxt - t > 1e-3:
                pg.evaluate('render(%f)' % (e + 0.6)); f = '%s/%06d.png' % (fd, n); pg.screenshot(path=f); n += 1
                lst.append((f, nxt - t))
        br.close()
    with open(W + 'tmp/%s_list.txt' % pid, 'w') as fh:
        for f, d in lst: fh.write("file '%s'\nduration %.5f\n" % (f, d))
        fh.write("file '%s'\n" % lst[-1][0])
    bg = W + 'tmp/%s_bg.mp4' % pid
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', W + 'tmp/%s_list.txt' % pid, '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', bg], check=True)
    json.dump({'dur': dur, 'cards': [(c[0], c[1], c[2]) for c in cards], 'slides': slides, 'pages': len(slides)}, open(W + 'tmp/%s_meta.json' % pid, 'w'), ensure_ascii=False)
    return len(slides)

if __name__ == '__main__':
    page = int(sys.argv[1]);
    for pid in sys.argv[2:]:
        n = make(pid, page); print(pid, 'slide', n, 'da pagina', page, flush=True); page += n
