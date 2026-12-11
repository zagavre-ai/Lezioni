import json,sys,os
sys.path.insert(0,'.')
from common import *
from rend import render_scene
def page_html(k,g,gi,pageno,titolo,startoff,kw_all=True):
    cards=g
    t0=cards[0]['tp'] if gi>0 else 0
    ts=[c['tp']-t0 for c in cards]
    kws=[]
    for i,c in enumerate(cards):
        for kk in keyterms(c['txt']):
            kk=cap(kk)
            if kk not in [x[0] for x in kws] and len(kk)<=32: kws.append((kk,i))
    kws=kws[:5]
    ch=''.join(f'<div class="card" id="c{i}">{to_html(c["txt"])}</div>' for i,c in enumerate(cards))
    kh=''.join(f'<div class="kw" id="k{i}">{H.escape(x[0])}</div>' for i,x in enumerate(kws))
    return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file://{W}/b/base.css"><style>
#tt{{position:absolute;left:60px;top:98px;width:1290px;font:400 54px/60px Bri;color:#2060AF}}
#cl{{position:absolute;left:60px;top:{250 if len(titolo)<38 else 270}px;width:1290px}}
#ring{{position:absolute;left:1535px;top:130px;width:240px;height:240px;box-sizing:border-box;border-radius:50%;border:6px solid #fff;box-shadow:0 0 0 4px #2060AF,0 10px 24px rgba(80,90,110,.35)}}
#nome{{position:absolute;left:1450px;top:402px;width:410px;padding:10px 0;text-align:center;background:#FFE600;color:#0B1530;font:700 30px FigB;transform:rotate(-2deg);border-radius:4px}}
#ruolo{{position:absolute;left:1450px;top:468px;width:410px;text-align:center;font:600 21px/27px FigS;color:#2060AF}}
#kl{{position:absolute;left:1450px;top:640px;width:410px;font:700 20px FigB;letter-spacing:.14em;color:#2060AF}}
#kc{{position:absolute;left:1450px;top:676px;width:410px}}
.kw{{box-sizing:border-box;margin-bottom:10px;padding:6px 16px;border:3px solid #2060AF;border-radius:12px;background:#EAF1FB;font:700 28px/34px FigB;color:#0B1530;opacity:0}}
</style></head><body>
<div class="k">LA PROFESSORESSA SPIEGA</div><div class="rule"></div>
<div id="tt">{H.escape(titolo)}</div><div id="cl">{ch}</div>
<div id="ring"></div><div id="nome">{DOCENTE}</div><div id="ruolo">{MATERIA}</div>
<div id="kl">PAROLE CHIAVE</div><div id="kc">{kh}</div>
<div class="foot"><span>{MATERIA_UP}</span><span>Pagina {pageno}</span></div>
<script>const TS={json.dumps(ts)};const KI={json.dumps([x[1] for x in kws])};
const ease=x=>{{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)}};
function render(t){{
 for(let i=0;i<TS.length;i++){{const e=document.getElementById('c'+i);const p=ease((t-TS[i])/0.45);
  const act=t>=TS[i]&&(i==TS.length-1||t<TS[i+1]);
  e.style.opacity=p*(act?1:(t>=TS[i]?0.6:0));e.style.transform=`translateY(${{16*(1-p)}}px)`;e.classList.toggle('on',act)}}
 KI.forEach((ci,j)=>{{const e=document.getElementById('k'+j);const p=ease((t-TS[ci]-0.2)/0.4);e.style.opacity=p;e.style.transform=`translateX(${{20*(1-p)}}px)`}});
}}</script></body></html>''', ts, t0
def build_piece(k,pageno0,titolo):
    G=json.load(open(W+'/groups.json'))[k]
    plen=dur(f'{W}/piece/{k}.mov')
    segs=[];page=pageno0
    for gi,g in enumerate(G):
        start=(g[0]['tp'] if gi>0 else 0)
        end=(G[gi+1][0]['tp'] if gi+1<len(G) else plen)
        h,ts,t0=page_html(k,g,gi,page,titolo,start)
        hp=f'{W}/b/out/{k}_g{gi}.html'; os.makedirs(f'{W}/b/out',exist_ok=True); open(hp,'w').write(h)
        mp=f'{W}/b/out/{k}_g{gi}.mp4'
        if not os.path.exists(mp+'.ok'):
            render_scene(hp,ts,end-start,mp,still=ts[-1]+1.0 if ts else 0)
            open(mp+'.ok','w').write('1')
        segs.append(mp);page+=1
    return segs,page
if __name__=='__main__':
    k=sys.argv[1]; print(build_piece(k,int(sys.argv[2]),ARGS[int(k[1])-1] if k[0]=='A' else 'Il filo conduttore'))
