# -*- coding: utf-8 -*-
# Scene bianche animate (approfondimenti, schemi, glossario, mappa, compiti, copertina) con voce Kore.
import os, sys, re, json, subprocess, shutil, html
sys.path.insert(0, '/home/user/w/b')
import contenuti as c, slides
from slides import esc, frame, NAVY
OUT = '/home/user/w/out'; VOX = '/home/user/w/vox'; os.makedirs(VOX, exist_ok=True); os.makedirs(OUT + '/sc', exist_ok=True)
PAGE = json.load(open('/home/user/w/b/pagine.json'))
SUONI = '/home/user/Lezioni/kit/suoni/'
def sh(cmd): return subprocess.run(cmd, check=True, capture_output=True, text=True).stdout
def dur_of(f): return float(sh(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
def sentences(t): return [s for s in re.split(r'(?<=[.?!])\s+', t.strip()) if s]
# ---------- voci ----------
def vox(name):
    f = f'{VOX}/{name}.wav'
    if not os.path.exists(f):                      # SEGNAPOSTO: silenzio della durata stimata (13,5 caratteri al secondo)
        d = len(c.VOCI[name]) / 13.5 + 0.5
        sh(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=48000:cl=mono','-t',f'{d:.2f}',f'{VOX}/_ph_{name}.wav'])
        os.rename(f'{VOX}/_ph_{name}.wav', f'{VOX}/{name}.wav.placeholder'); return f'{VOX}/{name}.wav.placeholder'
    return f
def is_ph(name): return not os.path.exists(f'{VOX}/{name}.wav')
def sent_times(name):
    """(inizio, fine) di ogni frase della voce: da trascrizione se la voce è vera (cache), altrimenti proporzionale ai caratteri"""
    ss = sentences(c.VOCI[name]); d = dur_of(vox(name))
    cf = f'{VOX}/{name}.align.json'
    if not is_ph(name) and os.path.exists(cf): return json.load(open(cf)), d
    tot = sum(len(s) for s in ss); t = 0; out = []
    for s in ss:
        l = d * len(s) / tot; out.append((round(t, 3), round(t + l, 3))); t += l
    return out, d
# ---------- HTML delle scene ----------
PASTEL = dict(pesca=('#FFE3D1', '#E8895A'), celeste=('#D6EAFB', '#4C9BE0'), paglia=('#FFF3C2', '#D9B400'), menta=('#D3F2E0', '#3DB47A'), lilla=('#E6DCF7', '#8F6CD0'))
def items_html(items, arrows):
    h = ''
    for i, it in enumerate(items):
        f, b = PASTEL[it.get('col', 'celeste')]
        num = f"<div class=nb>{it['n']}</div>" if it.get('n') else ''
        h += (f"<div class='it{" hn" if it.get("n") else ""}' data-i={i} style='left:{it['x']}px;top:{it['y']}px;width:{it['w']}px;height:{it['h']}px;background:{f};border-color:{b}'>"
              f"{num}<div class=h1 style='font-size:{it.get('fs',36)}px'>{esc(it['h1'])}</div>" + (f"<div class=tx style='font-size:{it.get('fs2',30)}px'>{it['tx']}</div>" if it.get('tx') else '') + "</div>")
    ar = ''
    for k, a in enumerate(arrows):
        ar += f"<line class=ar data-at={a['at']} x1={a['x1']} y1={a['y1']} x2={a['x2']} y2={a['y2']} stroke='{NAVY}' stroke-width=6 marker-end='url(#m)'/>"
    svg = f"<svg class=abs style='left:0;top:0' width=1920 height=1080><defs><marker id=m markerWidth=8 markerHeight=8 refX=5 refY=4 orient=auto><path d='M0,0 L8,4 L0,8 z' fill='{NAVY}'/></marker></defs>{ar}</svg>"
    return svg + h
SC_CSS = """
.it{position:absolute;border:4px solid;border-radius:22px;padding:18px 24px;box-shadow:0 12px 30px rgba(60,70,95,.12);opacity:0}
.it .h1{font-weight:800;line-height:1.15;color:#0B1530}.it .tx{font-weight:500;margin-top:8px;line-height:1.25;color:#0B1530}
.it.hn{padding-right:78px}.it .nb{position:absolute;right:16px;top:12px;width:44px;height:44px;border-radius:50%;background:#0B1530;color:#fff;font-weight:800;font-size:26px;display:flex;align-items:center;justify-content:center}
.it.cur{border-color:#FFE600;box-shadow:0 0 0 6px #FFE600,0 16px 36px rgba(60,70,95,.2)}
.ar{opacity:0}
.tag{position:absolute;right:80px;top:140px;padding:8px 20px;border-radius:30px;background:#2060AF;color:#fff;font-weight:800;font-size:22px;letter-spacing:.14em;text-transform:uppercase}
.row{position:absolute;left:80px;width:1760px;opacity:0}
.legend{position:absolute;right:80px;top:140px;width:380px}.legend div{display:flex;align-items:center;gap:12px;font-weight:700;font-size:22px;margin-bottom:8px}.legend i{width:30px;height:22px;border-radius:6px;border:3px solid;display:block}
"""
JS_ITEMS = """
window.R=function(s,p){const it=[...document.querySelectorAll('.it')];
 it.forEach((e,i)=>{ if(i<s-1){e.style.opacity=1;e.style.transform='none';e.classList.remove('cur')}
   else if(i==s-1){e.style.opacity=Math.min(1,p*1.6);e.style.transform='translateY('+((1-p)*26)+'px)';e.classList.add('cur')}
   else {e.style.opacity=0}});
 document.querySelectorAll('.ar').forEach(a=>{const at=+a.dataset.at;a.style.opacity=(at<s-1)?1:(at==s-1?p:0)});
 return 0}
"""
def approf_html(kind, arg, titolo, page):
    I = []; A = []
    if kind == 'tabella':
        cols = [('Anoressia nervosa', 'pesca', ["Si mangia pochissimo", "Fobia di ingrassare", "Visione distorta del corpo", "Poca consapevolezza della gravità"]),
                ('Bulimia nervosa', 'celeste', ["Abbuffate incontrollabili", "Vomito autoindotto", "Abuso di lassativi", "Esercizio fisico estenuante"]),
                ('Alimentazione incontrollata', 'menta', ["Abbuffate compulsive", "Nessuna compensazione", "Sovrappeso o obesità", "Colpa e bassa autostima"])]
        for i, (t, col, L) in enumerate(cols):
            I.append(dict(x=80 + i * 600, y=330, w=560, h=600, col=col, h1=t, fs=40, tx='<br>'.join('• ' + esc(x) for x in L), fs2=34))
    elif kind == 'scala':
        S = [("Ambulatorio", "Servizio ambulatoriale", 'celeste'), ("Centro diurno", "Pasti assistiti", 'menta'), ("Trattamento residenziale", "Riabilitativo", 'paglia'), ("Ricovero ospedaliero", "Parametri vitali compromessi: alimentazione artificiale", 'pesca')]
        for i, (t, x, col) in enumerate(S):
            I.append(dict(x=80 + i * 445, y=640 - i * 120, w=415, h=250, col=col, n=i + 1, h1=t, fs=36, tx=esc(x), fs2=30))
        I.append(dict(x=80, y=905, w=1760, h=62, col='lilla', h1="Più il disturbo è grave, più la cura è intensa: chiedi aiuto presto", fs=32))
    elif kind == 'ciclo':
        I = [dict(x=80, y=330, w=520, h=190, col='celeste', n=1, h1="Uso della sostanza", fs=40),
             dict(x=700, y=330, w=520, h=190, col='paglia', n=2, h1="Tolleranza", fs=40, tx="Serve una quantità sempre maggiore per gli stessi effetti", fs2=30),
             dict(x=1320, y=330, w=520, h=190, col='pesca', n=3, h1="Astinenza", fs=40, tx="Sofferenza fisica e psicologica se si smette", fs2=30),
             dict(x=80, y=640, w=860, h=250, col='menta', h1="Interrompere: per scelta o per intervento di altri", fs=36, tx="Voluta (disintossicarsi) o forzata (centri di assistenza, famiglie). Sempre meglio con i professionisti.", fs2=32),
             dict(x=980, y=640, w=860, h=250, col='lilla', h1="Tra i giovani", fs=36, tx="Spesso nasce dal desiderio di conformarsi al gruppo dei pari, per essere accettati.", fs2=32)]
        A = [dict(at=1, x1=600, y1=425, x2=694, y2=425), dict(at=2, x1=1220, y1=425, x2=1314, y2=425)]
    elif kind == 'spirale':
        I = [dict(x=80, y=330, w=840, h=130, col='celeste', n=1, h1="Perde il controllo dell'impulso di giocare", fs=36),
             dict(x=330, y=490, w=840, h=130, col='paglia', n=2, h1="Investe quantità crescenti di denaro, all'insaputa della famiglia", fs=34),
             dict(x=580, y=650, w=840, h=130, col='pesca', n=3, h1="Smettere porta ansia e irritabilità", fs=36),
             dict(x=830, y=810, w=840, h=130, col='lilla', n=4, h1="Rischio e sfida prevalgono sul divertimento", fs=36),
             dict(x=80, y=810, w=700, h=130, col='menta', h1="Un tempo il flipper al bar, oggi il gioco sul cellulare", fs=32)]
        A = [dict(at=1, x1=500, y1=460, x2=500, y2=486), dict(at=2, x1=750, y1=620, x2=750, y2=646), dict(at=3, x1=1000, y1=780, x2=1000, y2=806)]
    elif kind == 'tessere':
        T = [("Cyberrelazionale", "Si sostituiscono i rapporti affettivi reali con relazioni virtuali, esclusive", 'celeste'),
             ("Gioco d'azzardo online", "Include i videogiochi e lo shopping compulsivo", 'paglia'),
             ("Gioco al computer", "Giochi di ruolo e di simulazione, in forma anonima, con identità fittizie", 'menta'),
             ("Sovraccarico cognitivo", "Navigazione compulsiva alla ricerca di stimoli e informazioni: compromette la capacità decisionale", 'pesca')]
        for i, (t, x, col) in enumerate(T):
            I.append(dict(x=80 + (i % 2) * 900, y=330 + (i // 2) * 320, w=860, h=290, col=col, n=i + 1, h1=t, fs=42, tx=esc(x), fs2=32))
    elif kind == 'catena':
        I = [dict(x=80, y=320, w=1760, h=130, col='lilla', h1="Alleanza educativa: famiglia, scuola, associazioni e mass media", fs=38),
             dict(x=80, y=520, w=410, h=380, col='celeste', n=1, h1="Genitori ed educatori", fs=34, tx="Colgono i campanelli d'allarme: perfezionismo, isolamento, cambi del sonno", fs2=28),
             dict(x=540, y=520, w=410, h=380, col='paglia', n=2, h1="Psicoterapia", fs=34, tx="Cognitivo-comportamentale: lavora sui pensieri profondi e sul condizionamento", fs2=28),
             dict(x=1000, y=520, w=410, h=380, col='pesca', n=3, h1="Farmaci", fs=34, tx="Negli adulti, mirati e sotto stretto controllo medico", fs2=28),
             dict(x=1460, y=520, w=380, h=380, col='menta', n=4, h1="SerD", fs=34, tx="Servizi pubblici per le dipendenze: cure e riabilitazione gratuite", fs2=28)]
        A = [dict(at=2, x1=492, y1=710, x2=536, y2=710), dict(at=3, x1=952, y1=710, x2=996, y2=710), dict(at=4, x1=1412, y1=710, x2=1456, y2=710)]
    inner = (f"<div class=lab>{arg+1:02d} · {esc(c.ARG[arg]['lab'])}</div><div class=ttl style='font-size:60px'>{esc(titolo)}</div><div class=bar style='top:262px'></div>"
             f"<div class=tag>Approfondimento</div>{items_html(I, A)}")
    return frame(inner, JS_ITEMS, page, css_extra=SC_CSS), len(I)
def schema_html(arg, page):
    rows = ''.join(f"<div class='card row' data-i={i} style='top:{330+i*100}px;padding:14px 26px 14px 90px;font-size:36px'><div class=dot style='top:14px'>{i+1}</div>{esc(r)}</div>" for i, r in enumerate(c.SCHEMI[arg]))
    js = """window.R=function(s,p){document.querySelectorAll('.row').forEach((e,i)=>{if(i<s-1){e.style.opacity=1;e.className='card row'+(s>0?' dim':'');e.style.transform='none'}else if(i==s-1){e.className='card row on';e.style.opacity=Math.min(1,p*1.6);e.style.transform='translateY('+((1-p)*20)+'px)'}else{e.style.opacity=0}});
     if(s==99)document.querySelectorAll('.row').forEach(e=>{e.className='card row';e.style.opacity=1});return 0}"""
    inner = f"<div class=lab>PILLOLA DI PSICOLOGIA</div><div class=ttl style='font-size:60px'>{esc(c.ARG[arg]['t'])}</div><div class=bar style='top:262px'></div>{rows}"
    return frame(inner, js, page, css_extra=SC_CSS)
def gloss_html(page):
    rows = ''.join(f"<div class='card row' data-i={i} style='left:{80+(i%2)*900}px;width:860px;top:{330+(i//2)*124}px;padding:12px 22px 12px 22px;font-size:30px;line-height:1.2;height:112px'><b style='font-size:34px'>{esc(t)}</b><br>{esc(d)}</div>" for i, (t, d) in enumerate(c.GLOSSARIO))
    js = """window.R=function(s,p){document.querySelectorAll('.row').forEach((e,i)=>{if(i<s-1){e.style.opacity=1;e.className='card row dim';e.style.transform='none'}else if(i==s-1){e.className='card row on';e.style.opacity=Math.min(1,p*1.6);e.style.transform='translateY('+((1-p)*20)+'px)'}else{e.style.opacity=0}});
     if(s==99)document.querySelectorAll('.row').forEach(e=>{e.className='card row';e.style.opacity=1});return 0}"""
    css = SC_CSS + ".card.on{padding:10px 20px!important}"
    inner = f"<div class=lab>GLOSSARIO · PAROLE CHIAVE</div><div class=ttl style='font-size:60px'>Glossario</div><div class=bar style='top:262px'></div>{rows}"
    return frame(inner, js, page, css_extra=css)
def map_html(page):
    I = [dict(x=640, y=330, w=640, h=110, col='pesca', h1="Disagi adolescenziali", fs=46),
         dict(x=80, y=500, w=560, h=150, col='paglia', h1="DCA: disturbo del comportamento alimentare", fs=36),
         dict(x=80, y=740, w=560, h=220, col='menta', h1="Fattori scatenanti: perfezionismo, cura maniacale di sé", fs=36),
         dict(x=680, y=500, w=560, h=150, col='paglia', h1="GAP: gioco d'azzardo patologico - ludopatia", fs=36),
         dict(x=680, y=740, w=560, h=220, col='menta', h1="Fattori scatenanti: voglia di rischiare, scommessa su vittoria dopo una perdita", fs=34),
         dict(x=1280, y=500, w=560, h=150, col='paglia', h1="IAD: dipendenza da Internet", fs=36),
         dict(x=1280, y=740, w=560, h=220, col='lilla', h1="Navigazione compulsiva, isolamento, relazioni solo online", fs=36)]
    A = [dict(at=1, x1=800, y1=442, x2=400, y2=494), dict(at=2, x1=360, y1=652, x2=360, y2=734), dict(at=3, x1=960, y1=442, x2=960, y2=494),
         dict(at=4, x1=960, y1=652, x2=960, y2=734), dict(at=5, x1=1120, y1=442, x2=1520, y2=494), dict(at=6, x1=1560, y1=652, x2=1560, y2=734)]
    # frecce: compaiono insieme al riquadro che raggiungono (at = indice del riquadro d'arrivo)
    A = [dict(at=1, x1=800, y1=442, x2=420, y2=494), dict(at=2, x1=360, y1=652, x2=360, y2=734), dict(at=3, x1=960, y1=442, x2=960, y2=494),
         dict(at=4, x1=960, y1=652, x2=960, y2=734), dict(at=5, x1=1120, y1=442, x2=1500, y2=494), dict(at=6, x1=1560, y1=652, x2=1560, y2=734)]
    leg = ''.join(f"<div><i style='background:{PASTEL[k][0]};border-color:{PASTEL[k][1]}'></i>{n}</div>" for k, n in [('pesca', 'Concetto centrale'), ('paglia', 'Parole chiave'), ('menta', 'Esempi'), ('lilla', 'Conseguenze')])
    inner = (f"<div class=lab>MAPPA CONCETTUALE</div><div class=ttl style='font-size:54px;width:1300px'>Quali sono i disagi adolescenziali e che cosa li scatena?</div>"
             f"<div class=legend style='top:150px'>{leg}</div>{items_html(I, A)}")
    return frame(inner, JS_ITEMS, page, css_extra=SC_CSS)
def compiti_html(k, page):
    base = 0 if k == 0 else 2
    cards = ''.join(f"<div class='card row' data-i={i} style='top:{200+i*370}px;font-size:40px;padding:26px 30px 26px 96px'><div class=dot>{base+i+1}</div><b>Compito {base+i+1}.</b> {esc(c.COMPITI[base+i])}</div>" for i in range(2))
    js = """window.R=function(s,p){document.querySelectorAll('.row').forEach((e,i)=>{if(i<s-1){e.style.opacity=1;e.className='card row dim';e.style.transform='none'}else if(i==s-1){e.className='card row on';e.style.opacity=Math.min(1,p*1.6);e.style.transform='translateY('+((1-p)*20)+'px)'}else{e.style.opacity=0}});
      const f=document.getElementById('fin');if(f)f.style.opacity=(s>=3)?Math.min(1,p*1.6):0;if(s==99)document.querySelectorAll('.row').forEach(e=>{e.className='card row';e.style.opacity=1});return 0}"""
    fin = "<div id=fin class=abs style='left:80px;top:925px;width:1760px;font-weight:800;font-size:30px;color:#2060AF;opacity:0'>Svolgi i compiti qui sotto e premi «Consegna»: arrivano al docente nel tuo quaderno dei compiti.</div>" if k == 1 else ''
    return frame(f"<div class=lab>COMPITI</div>{cards}{fin}", js, page, css_extra=SC_CSS)
def cover_html(with_box):
    arg = ''.join(f"<div style='display:flex;gap:20px;align-items:center;margin:11px 0;font-size:36px;font-weight:600'><span style='width:14px;height:14px;border-radius:50%;background:#2060AF;flex:none'></span>{esc(a['t'])}</div>" for a in c.ARG)
    side = ("<div id=box></div><div id=fascia><div class=n>Giorgio Mazzotti</div><div class=m>Prof. di Psicologia</div></div>" if with_box else '')
    inner = (f"<div class=lab style='top:170px;font-size:26px'>PSICOLOGIA · VIDEOLEZIONE</div><div class=ttl style='top:220px;font-size:66px;width:1330px;white-space:nowrap'>{esc(c.TITOLO)}</div><div class=bar style='top:312px'></div>"
             f"<div class=abs style='left:80px;top:372px;width:1306px;background:#fff;border:2px solid #D9DEE9;border-radius:26px;box-shadow:0 16px 40px rgba(60,70,95,.12);padding:30px 44px'><div style='font-weight:800;letter-spacing:.2em;font-size:24px;color:#2060AF;margin-bottom:10px'>ARGOMENTI</div>{arg}</div>{side}")
    return frame(inner, "window.R=function(){return 0}", 1)
# ---------- render di una scena ----------
def render_states(R, htm, tag, states, dur, out, anim=0.4, afps=15):
    """states = [(t_inizio, stato)]; per ogni cambio anima p da 0 a 1 in `anim` s (a afps), poi tiene fermo."""
    R.load(htm, tag); d = f'{OUT}/sc/{tag}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    lines = []; n = 0
    def fr(state, p):
        nonlocal n
        n += 1; f = f'{d}/{n:05d}.jpg'; R.shot(f, state, p, fmt='jpg'); return f
    for i, (t0, s) in enumerate(states):
        t1 = states[i+1][0] if i+1 < len(states) else dur
        k = max(1, int(round(anim * afps))) if s != 0 and s != 99 else 1
        L = t1 - t0
        if L <= anim + .05: k = max(1, int(L * afps)); anim_d = L
        else: anim_d = k / afps
        for j in range(k):
            p = (j + 1) / k; lines.append(f"file '{fr(s, p)}'\nduration {1/afps:.5f}")
        hold = t1 - t0 - k / afps
        if hold > 0.01: lines.append(f"file '{d}/{n:05d}.jpg'\nduration {hold:.5f}")
    lines.append(f"file '{d}/{n:05d}.jpg'")
    open(f'{d}/l.txt', 'w').write('\n'.join(lines))
    sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{d}/l.txt','-vf','fps=30,format=yuv420p','-t',f'{dur:.4f}','-c:v','libx264','-preset','veryfast','-crf','17','-r','30',out])
    shutil.rmtree(d)
def norm_voice(name):
    """voce a -16 LUFS (una volta per file); restituisce il percorso del file pronto"""
    src = vox(name); dst = f'{OUT}/sc/v_{name}.wav'
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        sh(['ffmpeg','-v','error','-y','-i',src,'-af','aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,afade=t=in:d=0.03','-ac','1',dst])
    return dst
def mux(video, events, dur, out):
    """events = [(offset_s, wav, gain_db)]; audio mono->stereo, durata esatta"""
    ins = ['-i', video]; fl = []
    for i, (o, w, g) in enumerate(events):
        ins += ['-i', w]; fl.append(f"[{i+1}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB,adelay={int(o*1000)}|{int(o*1000)}[e{i}]")
    mix = ''.join(f'[e{i}]' for i in range(len(events)))
    fl.append(f"{mix}amix=inputs={len(events)}:normalize=0:duration=longest,apad,atrim=0:{dur:.4f}[a]" if events else f"anullsrc=r=48000:cl=stereo,atrim=0:{dur:.4f}[a]")
    sh(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fl),'-map','0:v','-map','[a]','-t',f'{dur:.4f}','-c:v','copy','-c:a','pcm_s16le','-ar','48000',out])

TIT_APP = {n: t for a, L in c.APPROF.items() for (n, t, k) in L}
KIND_T = {}
for _a, _L in c.APPROF.items():
    for (_n, _t, _k) in _L: KIND_T[_n] = (_t, [c.VOCI[_n]])
for _i in range(1, 6): KIND_T[f'S{_i}'] = ('Pillola di Psicologia · ' + c.ARG[_i-1]['t'], c.SCHEMI[_i-1])
KIND_T['GLOSS'] = ('Glossario · parole chiave', [f"{t}: {d}" for t, d in c.GLOSSARIO])
KIND_T['MAPPA'] = ('Quali sono i disagi adolescenziali e che cosa li scatena?', ["Disagi adolescenziali", "DCA: disturbo del comportamento alimentare", "Fattori scatenanti: perfezionismo, cura maniacale di sé", "GAP: gioco d'azzardo patologico - ludopatia", "Fattori scatenanti: voglia di rischiare, scommessa su vittoria dopo una perdita", "IAD: dipendenza da Internet", "Navigazione compulsiva, isolamento, relazioni solo online"])
KIND_T['COMP1'] = ('Compiti', c.COMPITI[:2]); KIND_T['COMP2'] = ('Compiti', c.COMPITI[2:])
