import json,os,sys,subprocess
sys.path.insert(0,os.path.dirname(__file__))
from cfg import *
from eng import *
import bpiece as B
import mappe,mappe_def
from mappe import Map,esc
IDX=json.load(open(W+'mappe/voci_idx.json'))
for x in json.load(open(W+'mappe/testi_mappe.json')): B.TXT[x['nome']]=x['testo']
HOLD=4.0
def mappa(n,od,page):
    sp=mappe_def.M[n];m=Map(sp);m.build()
    for b in m.boxes: b['lines']=[(i,esc(l),bu) for i,l,bu in b['lines']]
    svg=m.svg(reveal=True)
    t=1.0;steps=[];aud=[];miss=[]
    for nome,bid in IDX[str(n)]:
        f,d,ok=B.vox(nome)
        if not ok: miss.append(nome)
        if f: aud.append((f,t,0,True))
        steps.append({'id':bid,'t':round(t,3),'d':round(d,3)});t+=d+0.35
    L=t-0.35+0.2+HOLD
    html=f'''<!doctype html><html><head><meta charset="utf-8"><style>html,body{{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff}}
.foot{{position:absolute;left:60px;bottom:14px;font:700 20px Figtree,sans-serif;letter-spacing:.05em;color:#2060AF}}</style></head><body>{svg}
<div class="foot">{SUBJ_UP} · Pagina {page}</div>
<script>
const S={json.dumps(steps)};
const ease=x=>{{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)}};
const G=id=>document.getElementById('g_'+id);
S.forEach(s=>{{s.g=G(s.id);s.h=s.g.querySelector('.hl')}});
const bus=G('bus');
function render(t){{
  S.forEach((s,i)=>{{const p=ease((t-s.t)/0.45);s.g.style.opacity=p;
    const on=t>=s.t&&t<s.t+s.d+0.2;s.h.setAttribute('opacity',on?1:0);}});
  bus.style.opacity=ease((t-S[1].t)/0.45);
}}
</script></body></html>'''
    hp=f'{od}/MAP{n}.html';open(hp,'w').write(html)
    mv=f'{od}/MAP{n}_muto.mp4';render_scene(hp,L,mv)
    wav=f'{od}/MAP{n}.wav';mix_audio(aud,L,wav)
    out=f'{od}/MAP{n}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-i',mv,'-i',wav,'-vf',f'fade=t=in:st=0:d=0.3:color=white,fade=t=out:st={L-0.3:.3f}:d=0.3:color=white','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','256k','-ar','48000','-shortest',out],check=True)
    os.remove(mv);json.dump({'L':L,'steps':steps,'miss':miss},open(f'{od}/MAP{n}.json','w'))
    return out,L,miss
