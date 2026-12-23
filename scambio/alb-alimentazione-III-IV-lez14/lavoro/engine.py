# -*- coding: utf-8 -*-
import os, re, json, subprocess, numpy as np
from playwright.sync_api import sync_playwright
VOX = '/work/lez/vox'; SC = '/work/lez/scene'; os.makedirs(SC, exist_ok=True)
SUON = '/home/user/Lezioni/kit/suoni'
TESTI = {v['nome']: v['testo'] for v in json.load(open('/work/out/testi_voci.json'))}
def frasi(testo): return [s for s in re.split(r'(?<=[.?!])\s+', testo.strip()) if s]
def dur(wav): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',wav],capture_output=True,text=True).stdout)
def norm(w): return re.sub(r'[^a-z0-9àèéìòù]', '', w.lower())
def voce(nome):
    """percorso wav: reale se c'è, altrimenti segnaposto muto proporzionale alle parole"""
    r = f'{VOX}/{nome}.wav'
    if os.path.exists(r): return r, True
    f = f'{VOX}/_fake_{nome}.wav'
    if not os.path.exists(f):
        n = len(TESTI[nome].split()); subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=48000:cl=mono','-t',str(n*0.40),f],check=True)
    return f, False
def asr_words(nome):
    j = f'{VOX}/{nome}.asr.json'
    if not os.path.exists(j): return None
    d = json.load(open(j)); W = []
    for s in d:
        cur = None
        for t, tok in s['parole']:
            if tok.startswith(' ') or cur is None:
                if cur: W.append(cur)
                cur = [t, tok.strip()]
            else: cur[1] += tok
        if cur: W.append(cur)
    return W
def steps_voce(nome):
    """[[inizio, durata]] per frase (tempi nel file voce, da 0)"""
    wav, reale = voce(nome); D = dur(wav); fr = frasi(TESTI[nome])
    W = asr_words(nome) if reale else None
    starts = []
    if W:
        p = 0
        for s in fr:
            tk = [norm(x) for x in s.split()][:3]; tk = [x for x in tk if x]
            found = None
            for i in range(p, len(W)):
                if norm(W[i][1]) == tk[0] and (len(tk) < 2 or (i+1 < len(W) and norm(W[i+1][1]) == tk[1])): found = i; break
            if found is None:
                for i in range(p, len(W)):
                    if norm(W[i][1]) == tk[0]: found = i; break
            if found is None: starts = None; break
            starts.append(W[found][0]); p = found + 1
    if not starts:
        n = [len(s.split()) for s in fr]; tot = sum(n); acc = 0; starts = []
        for k in n: starts.append(D * acc / tot); acc += k
    st = []
    for i, a in enumerate(starts):
        b = starts[i+1] if i+1 < len(starts) else D
        st.append([a, b - a if i+1 < len(starts) else D - a])
    return st, D
def render(data, steps, total, out, lead=0.0, w=1920, h=1080, fps=30):
    """steps: [[start,dur]] in tempo scena. Salva mp4 muto."""
    n = int(round(total * fps)); prev = None; last = None; cnt = 0
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = br.new_page(viewport={'width': w, 'height': h})
        pg.goto('file:///work/lez/scene.html'); pg.wait_for_timeout(300)
        pg.evaluate(f"setSteps({json.dumps(steps)},{json.dumps(data)},{total})"); pg.wait_for_timeout(400)
        bad = pg.evaluate("[...document.querySelectorAll('.node,.card')].filter(x=>x.scrollHeight>x.clientHeight+2).map(x=>x.textContent.slice(0,40))")
        if bad: print('!! OVERFLOW', out, bad, flush=True)
        ff = subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(fps),'-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',out], stdin=subprocess.PIPE)
        for i in range(n):
            s = pg.evaluate(f"render({i/fps})")
            if s != prev or last is None:
                last = pg.screenshot(type='jpeg', quality=94); prev = s; cnt += 1
            ff.stdin.write(last)
        ff.stdin.close(); ff.wait(); br.close()
    return n, cnt
def mix(out_wav, total, items):
    """items: [(wav, t_inizio)] -> wav stereo 48k lungo total"""
    ins = []; fl = []
    for i, (f, t) in enumerate(items):
        ins += ['-i', f]; ms = int(t*1000)
        fl.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.03,adelay={ms}|{ms}[a{i}]')
    fc = ';'.join(fl) + ';' + ''.join(f'[a{i}]' for i in range(len(items))) + f'amix=inputs={len(items)}:normalize=0,apad=whole_dur={total:.3f},atrim=0:{total:.3f}[o]'
    subprocess.run(['ffmpeg','-v','error','-y'] + ins + ['-filter_complex', fc, '-map', '[o]', out_wav], check=True)
def mp4(video, wav, out):
    subprocess.run(['ffmpeg','-v','error','-y','-i',video,'-i',wav,'-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-shortest',out], check=True)
