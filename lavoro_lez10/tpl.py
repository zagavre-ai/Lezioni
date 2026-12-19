from lib import *
CAM = (1428, 148, 412, 309)
def cam_box():
    x, y, w, h = CAM
    return f"""<div class="abs" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:18px;background:#EEF1F6;box-shadow:0 18px 44px rgba(60,70,90,.28),0 4px 12px rgba(60,70,90,.18)"></div>
<div class="abs" style="left:{x}px;top:{y+h+14}px;width:{w+6}px;padding:20px 24px 18px;background:{GIALLO};transform:rotate(-2deg);transform-origin:left top;box-shadow:0 10px 24px rgba(60,70,90,.25)">
<div style="font-family:Bricolage Grotesque;font-weight:800;font-size:36px;line-height:1.05">Giorgio Mazzotti</div><div style="font-weight:700;font-size:21px;letter-spacing:.5px;margin-top:6px">PROF. DI PSICOLOGIA</div></div>"""
def chrome(pg, cam=True):
    return f"""<img class="abs" src="{LOGO_URI}" style="left:80px;top:46px;height:62px">
<div class="abs" style="left:80px;right:80px;top:124px;height:1px;background:#E3E7EE"></div>
<div class="abs" style="left:80px;right:80px;top:981px;height:1px;background:#E3E7EE"></div>
<div class="abs" style="left:80px;top:1003px;font-weight:700;font-size:21px;letter-spacing:3px;color:{BLU}">PSICOLOGIA</div>
<div class="abs" style="right:80px;top:1003px;font-weight:700;font-size:21px;letter-spacing:2px;color:{BLU}">Pagina {pg}</div>""" + (cam_box() if cam else '')
FIT = """(()=>{const box=document.getElementById('cards');if(!box)return 0;let fs=40;
const ti=document.getElementById('tit'),ba=document.getElementById('bar'),ar=document.getElementById('area');
ba.style.top=(ti.offsetTop+ti.offsetHeight+14)+'px';ar.style.top=(ti.offsetTop+ti.offsetHeight+48)+'px';ar.style.height=(965-(ti.offsetTop+ti.offsetHeight+48))+'px';
const lim=ar.clientHeight-44;
const set=f=>{box.querySelectorAll('.c').forEach(c=>c.style.fontSize=f+'px')};set(fs);
while(box.scrollHeight>lim&&fs>30){fs-=1;set(fs)}return fs})()"""
def slide(kicker, title, cards, act, pg, out, cam=True):
    cs = ''
    for i, c in enumerate(cards):
        on = (i == act); dim = (act is not None and act >= 0 and not on)
        st = (f'border:6px solid {GIALLO};box-shadow:0 12px 34px rgba(255,200,0,.35),0 2px 8px rgba(60,70,90,.15);opacity:1' if on else
              f'border:6px solid transparent;box-shadow:0 8px 26px rgba(60,70,90,.14);opacity:{.55 if dim else 1}')
        dot = f'<div style="position:absolute;left:-18px;top:-18px;width:34px;height:34px;border-radius:50%;background:{GIALLO};border:4px solid {NOTTE}"></div>' if on else ''
        if ':' in c and c.index(':') < 60:
            a, b = c.split(':', 1); txt = f'<b style="font-weight:800">{esc(a)}:</b>{esc(b)}'
        else: txt = esc(c)
        cs += f'<div class="c" style="position:relative;background:#fff;border-radius:20px;padding:22px 32px;line-height:1.28;font-weight:500;{st}">{dot}{txt}</div>'
    body = chrome(pg, cam) + f"""<div class="abs" style="left:80px;top:150px;font-weight:700;font-size:26px;letter-spacing:4px;color:{BLU}">{esc(kicker)}</div>
<div id="tit" class="abs" style="left:80px;top:196px;width:1290px;font-family:Bricolage Grotesque;font-weight:800;font-size:58px;line-height:1.05;color:{NOTTE}">{esc(title)}</div>
<div id="bar" class="abs" style="left:80px;top:318px;width:90px;height:7px;border-radius:4px;background:{BLU}"></div>
<div id="area" class="abs" style="left:80px;top:350px;width:1300px;height:610px;overflow:hidden;padding:20px 12px 12px 22px;margin:-20px 0 0 -22px"><div id="cards" style="display:flex;flex-direction:column;gap:22px;max-height:610px">{cs}</div></div>"""
    return shot(body, out, js=FIT)
def cover(out, titolo, args, cam):
    li = ''.join(f'<li style="margin:7px 0">{esc(a)}</li>' for a in args)
    body = chrome(1, cam) + f"""<div class="abs" style="left:80px;top:170px;font-weight:700;font-size:26px;letter-spacing:5px;color:{BLU}">PSICOLOGIA · VIDEOLEZIONE</div>
<div class="abs" style="left:80px;top:230px;width:1250px;font-family:Bricolage Grotesque;font-weight:800;font-size:92px;line-height:1.02">{esc(titolo)}</div>
<div class="abs" style="left:80px;top:420px;width:100px;height:8px;border-radius:4px;background:{NOTTE}"></div>
<div class="abs" style="left:80px;top:490px;width:1240px;background:#fff;border-radius:22px;padding:30px 44px;box-shadow:0 12px 34px rgba(60,70,90,.16)">
<div style="font-weight:800;font-size:22px;letter-spacing:4px;color:{BLU};margin-bottom:10px">ARGOMENTI</div><ul style="font-size:34px;font-weight:500;line-height:1.3;padding-left:30px">{li}</ul></div>"""
    return shot(body, out)
def elenco_argomenti(out, args, act):
    its = ''
    for i, a in enumerate(args):
        on = i == act; vis = act is None or i <= act
        its += f"""<div style="display:flex;align-items:center;gap:28px;padding:20px 32px;border-radius:20px;background:#fff;margin:0 0 20px;border:6px solid {GIALLO if on else 'transparent'};opacity:{1 if (on or act is None) else .6 if vis else .15};box-shadow:0 8px 26px rgba(60,70,90,.14)">
<div style="font-family:Bricolage Grotesque;font-weight:800;font-size:54px;color:{BLU};width:70px">{i+1}</div><div style="font-size:44px;font-weight:600">{esc(a)}</div></div>"""
    body = chrome(2, False) + f"""<div class="abs" style="left:80px;top:150px;font-weight:700;font-size:26px;letter-spacing:4px;color:{BLU}">PERCORSO</div>
<div class="abs" style="left:80px;top:196px;font-family:Bricolage Grotesque;font-weight:800;font-size:68px">Gli argomenti di oggi</div>
<div class="abs" style="left:80px;top:310px;width:1760px;padding:6px">{its}</div>"""
    return shot(body, out)

# ---------- schede blu (strato trasparente sopra lo sfondo animato) ----------
BLU_CSS = "body{color:#fff}"
def blu(body, out):
    b = f"""<img class="abs" src="{LOGO_URI}" style="left:80px;top:46px;height:62px;filter:brightness(0) invert(1);opacity:.9">""" + body
    return shot(b, out, css=BLU_CSS, transp=True)
def kick(t, y=200, color='#F5B72B'): return f'<div class="abs" style="left:110px;top:{y}px;font-weight:800;font-size:26px;letter-spacing:6px;color:{color}">{esc(t)}</div>'
def scheda_titolo(out, n, N, titolo):
    return blu(kick(f'ARGOMENTO {n:02d} / {N:02d}', 330) + f'<div class="abs" style="left:110px;top:390px;width:1500px;font-family:Bricolage Grotesque;font-weight:800;font-size:104px;line-height:1.05">{esc(titolo)}</div>'
        + f'<div class="abs" style="left:110px;top:760px;width:220px;height:6px;background:#F5B72B;border-radius:3px"></div>', out)
def scheda_approf(out, titolo, steps, k, argn, pref='APPROFONDIMENTO · '):
    rail = ''.join(f'<div style="display:flex;gap:14px;align-items:flex-start;margin:0 0 16px;opacity:{1 if i==k else .6}"><div style="min-width:30px;height:30px;margin-top:4px;border-radius:50%;background:{"#F5B72B" if i==k else "#4F83C7"}"></div><div style="font-size:31px;font-weight:700;line-height:1.2">{esc(h)}</div></div>' for i, (h, s) in list(enumerate(steps[:k + 1]))[-8:])
    h, s = steps[k]
    return blu(kick(f'{pref}{titolo.upper()}', 170)
        + f'<div class="abs" style="left:110px;top:340px;width:1080px"><div style="font-family:Bricolage Grotesque;font-weight:800;font-size:96px;line-height:1.04">{esc(h)}</div><div style="margin-top:34px;font-size:46px;line-height:1.28;color:#BFD6F5;font-weight:500">{esc(s)}</div></div>'
        + f'<div class="abs" style="left:1300px;top:250px;width:520px;padding:30px 32px;border-radius:24px;background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.18);max-height:700px;overflow:hidden">{rail}</div>'
        + f'<div class="abs" style="left:110px;top:960px;font-weight:700;font-size:24px;letter-spacing:3px;color:#8FB4E8">{k+1} / {len(steps)}</div>', out)
def scheda_pillola(out, titolo, righe, k):
    rr = ''.join(f'<div style="display:flex;gap:22px;align-items:center;padding:16px 28px;margin:0 0 14px;border-radius:18px;background:{"rgba(255,230,0,.16)" if i==k else "rgba(255,255,255,.07)"};border:3px solid {GIALLO if i==k else "transparent"};opacity:{1 if i<=k else .0}"><div style="min-width:44px;height:44px;border-radius:50%;background:{"#F5B72B" if i==k else "#4F83C7"};color:{NOTTE};font-weight:800;font-size:26px;text-align:center;line-height:44px">{i+1}</div><div style="font-size:38px;font-weight:600;line-height:1.22">{esc(r)}</div></div>' for i, r in enumerate(righe))
    return blu(kick('PILLOLA DI RIPASSO', 170) + f'<div class="abs" style="left:110px;top:225px;font-family:Bricolage Grotesque;font-weight:800;font-size:110px">RIPASSO</div><div class="abs" style="left:110px;top:360px;font-weight:800;font-size:46px;color:#6FC3FF">{esc(titolo)}</div>'
        + f'<div class="abs" style="left:110px;top:460px;width:1700px">{rr}</div>', out)
def scheda_quiz(out, n, titolo, nd=5):
    return blu(kick('PAUSA DEL VIDEO · QUIZ', 330) + f'<div class="abs" style="left:110px;top:395px;font-family:Bricolage Grotesque;font-weight:800;font-size:112px">Quiz {n}</div><div class="abs" style="left:110px;top:545px;width:1250px;font-weight:800;font-size:52px;color:#F5B72B;line-height:1.15">{esc(titolo)}</div>'
        + f'<div class="abs" style="left:110px;top:760px;padding:16px 30px;border-radius:14px;background:rgba(255,255,255,.1);font-size:34px;font-weight:600">{nd} domande · serve almeno l\'80% per continuare</div>'
        + '<div class="abs" style="left:1450px;top:380px;width:300px;height:300px;border-radius:50%;border:5px solid #6FC3FF;background:rgba(111,195,255,.12)"></div><div class="abs" style="left:1555px;top:440px;width:0;height:0;border-top:90px solid transparent;border-bottom:90px solid transparent;border-left:140px solid #6FC3FF"></div>', out)
def scheda_semplice(out, k1, t1, t2='', sub=''):
    return blu(kick(k1, 340) + f'<div class="abs" style="left:110px;top:400px;width:1600px;font-family:Bricolage Grotesque;font-weight:800;font-size:116px;line-height:1.04">{esc(t1)}</div>'
        + (f'<div class="abs" style="left:110px;top:{400+130*(1+t1.count(chr(10)))}px;font-family:Bricolage Grotesque;font-weight:800;font-size:116px;color:#F5B72B">{esc(t2)}</div>' if t2 else '')
        + (f'<div class="abs" style="left:110px;top:760px;width:1500px;font-size:38px;color:#BFD6F5;font-weight:500">{esc(sub)}</div>' if sub else ''), out)
def scheda_elenco(out, kick_t, titolo, voci, k, per_riga=1):
    rr = ''.join(f'<div style="padding:18px 30px;margin:0 0 14px;border-radius:16px;background:{"rgba(255,230,0,.16)" if i==k else "rgba(255,255,255,.07)"};border:3px solid {GIALLO if i==k else "transparent"};opacity:{1 if i<=k else 0}"><div style="font-size:36px;font-weight:800;color:{"#F5B72B"}">{esc(a)}</div><div style="font-size:33px;font-weight:500;line-height:1.25;margin-top:4px">{esc(b)}</div></div>' for i, (a, b) in enumerate(voci))
    return blu(kick(kick_t, 150) + f'<div class="abs" style="left:110px;top:190px;font-family:Bricolage Grotesque;font-weight:800;font-size:84px">{esc(titolo)}</div><div class="abs" style="left:110px;top:310px;width:1700px;column-count:{per_riga};column-gap:30px">{rr}</div>', out)
def scheda_compiti(out, testi, k):
    cs = ''.join(f'<div style="display:flex;gap:22px;padding:18px 28px;margin:0 0 14px;border-radius:18px;background:rgba(255,255,255,.07);border:5px solid {GIALLO if i==k else "transparent"};opacity:{1 if i<=k else 0}"><div style="font-weight:800;font-size:40px;color:#F5B72B;min-width:48px">{i+1})</div><div style="font-size:33px;font-weight:500;line-height:1.27">{esc(t)}</div></div>' for i, t in enumerate(testi))
    return blu(kick('COMPITI', 130) + f'<div class="abs" style="left:110px;top:170px;width:1700px">{cs}</div>'
        + (f'<div class="abs" style="left:110px;top:930px;width:1700px;font-size:36px;font-weight:700;color:#F5B72B">Svolgi i compiti qui sotto e premi Consegna: arrivano al docente nel tuo quaderno dei compiti.</div>' if k >= len(testi) else ''), out)

# ---------- mappe ----------
COL = {'root': ('#FFD9C7', '#E8693A'), 'key': ('#FBF0B4', '#C9A400'), 'seq': ('#CFE8FA', '#2E86C8'), 'leaf': ('#CDEFD9', '#2E9E63'), 'cons': ('#E3D7F5', '#7E57C2')}
LEG = [('root', 'concetto centrale'), ('seq', 'date e sequenze'), ('key', 'parole chiave'), ('leaf', 'esempi e opere'), ('cons', 'conseguenze')]
def G(lab, *nodes): return dict(lab=lab, nodes=list(nodes))
def N(t, k, m, *groups, lab=None): return dict(t=t, k=k, m=m, ch=list(groups), lab=lab)
def map_html(titolo, root, k, leg=True):
    cnt = [0]
    def nd(n):
        i = cnt[0]; cnt[0] += 1; n['id'] = i
        bg, bd = COL[n['k']]; txt = n['t'].replace('|', '<br>')
        h = f'<div class="nw"><div class="n" id="n{i}" data-m="{n["m"]}" data-lab="{esc(n["lab"] or "")}" data-k="{n["k"]}" style="background:{bg};border:4px solid {bd}">{txt}</div>'
        if n['ch']:
            h += '<div class="gs">'
            for g in n['ch']:
                h += f'<div class="g" data-lab="{esc(g["lab"] or "")}"><div class="gn">' + ''.join(nd(c) for c in g['nodes']) + '</div></div>'
            h += '</div>'
        return h + '</div>'
    tree = nd(root)
    lg = ''.join(f'<div style="display:flex;align-items:center;gap:12px;margin:5px 0"><div style="width:34px;height:22px;border-radius:6px;background:{COL[a][0]};border:3px solid {COL[a][1]}"></div><div style="font-size:26px;font-weight:600">{b}</div></div>' for a, b in LEG) if leg else ''
    css = f""".nw{{display:flex;flex-direction:column;align-items:center}}.gs{{display:flex;gap:26px;margin-top:84px;align-items:flex-start}}.g{{display:flex;flex-direction:column;align-items:center;position:relative}}.gn{{display:flex;gap:22px;align-items:flex-start}}
.n{{font-size:35px;font-weight:700;line-height:1.18;text-align:center;padding:12px 20px;border-radius:14px;max-width:430px;color:{NOTTE};position:relative;z-index:2}}
.n.ul{{font-weight:500;text-align:left}}.hid{{visibility:hidden}}"""
    body = f"""<div class="abs" style="left:70px;top:44px;font-family:Bricolage Grotesque;font-weight:800;font-size:56px;color:{BLU};width:1250px;line-height:1.05">{esc(titolo)}</div>
<div class="abs" style="right:70px;top:40px;padding:14px 22px;border-radius:16px;background:#fff;box-shadow:0 6px 22px rgba(60,70,90,.18)">{lg}</div>
<div id="tree" class="abs" style="left:0;right:0;top:250px;display:flex;justify-content:center">{tree}</div>
<svg id="sv" class="abs" style="left:0;top:0" width="1920" height="1080"></svg>"""
    js = f"""(()=>{{const K={k};const sv=document.getElementById('sv');const NS='http://www.w3.org/2000/svg';
const ns=[...document.querySelectorAll('.n')];ns.forEach(n=>{{const m=+n.dataset.m;if(m>K)n.classList.add('hid');if(m==K&&K>=0){{const c=n.dataset.k;n.style.background='{GIALLO}';n.style.borderColor='{NOTTE}'}}}});
const R=e=>e.getBoundingClientRect();const mk=(t,a)=>{{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);sv.appendChild(e);return e}};
const lab=(x,y,t)=>{{if(!t)return;const tx=mk('text',{{x:x,y:y+10,'text-anchor':'middle','font-size':30,'font-family':'Figtree','font-weight':500,fill:'{NOTTE}'}});tx.textContent=t;const b=tx.getBBox();const r=mk('rect',{{x:b.x-8,y:b.y-2,width:b.width+16,height:b.height+4,fill:'#fff'}});sv.insertBefore(r,tx)}};
document.querySelectorAll('.nw').forEach(w=>{{const p=w.querySelector(':scope>.n');if(!p||+p.dataset.m>K)return;const pr=R(p);const gs=w.querySelector(':scope>.gs');if(!gs)return;
[...gs.children].forEach(g=>{{const kids=[...g.querySelectorAll(':scope>.gn>.nw>.n')].filter(n=>+n.dataset.m<=K);if(!kids.length)return;const all=[...g.querySelectorAll(':scope>.gn>.nw>.n')];
const rs=kids.map(R);const gl=g.dataset.lab;const px=pr.left+pr.width/2,py=pr.bottom;const top=rs[0].top;const busY=top-42;
const xs=rs.map(r=>r.left+r.width/2);const x0=Math.min(...xs,px),x1=Math.max(...xs,px);
const st={{stroke:'{NOTTE}','stroke-width':3,fill:'none'}};
mk('path',{{...st,d:`M${{px}} ${{py}} V${{busY}}`}});if(x1>x0)mk('path',{{...st,d:`M${{x0}} ${{busY}} H${{x1}}`}});
xs.forEach((x,i)=>{{mk('path',{{...st,d:`M${{x}} ${{busY}} V${{rs[i].top-2}}`}});mk('path',{{...st,fill:'{NOTTE}',d:`M${{x}} ${{rs[i].top-2}} l-9 -16 h18 z`}});}});
if(gl)lab((Math.min(...xs)+Math.max(...xs))/2,busY,gl.replace(/\|/g,' '));
kids.forEach(n=>{{if(!gl&&n.dataset.lab){{const r=R(n);lab(r.left+r.width/2, busY, n.dataset.lab.replace(/\|/g,' '))}}}});
}})}});
return [document.getElementById('tree').scrollWidth, Math.max(...ns.map(n=>R(n).bottom)), Math.min(...ns.map(n=>R(n).left)), Math.max(...ns.map(n=>R(n).right))]}})()"""
    return body, css, js
def mappa(out, titolo, root, k, leg=True):
    body, css, js = map_html(titolo, root, k, leg)
    return shot(body, out, css=css, js=js)
