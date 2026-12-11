import json,subprocess,os,hashlib,sys
from playwright.sync_api import sync_playwright
B='/work/lez10/b'
def sh(c,**k): return subprocess.run(c,capture_output=True,text=True,**k)
def dur(f): return float(sh(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).stdout)
def shoot(html,tot,out,js=None,fps=30,coarse=6):
    """Rende html (funzione render(t)) in mp4 muto a fps; i tratti fermi si ripetono (campionamento a 6 fps, poi tutti i fotogrammi dove cambia)."""
    n=int(round(tot*fps)); 
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+html); pg.wait_for_timeout(500)
        pg.evaluate("Promise.all([document.fonts.load('40px Fig'),document.fonts.load('30px FigB'),document.fonts.load('54px Bri'),document.fonts.load('30px FigS')])")
        if js: pg.evaluate(js)
        def snap(i):
            pg.evaluate(f"render({i/fps})"); return pg.screenshot(type='png')
        step=max(1,fps//coarse); frames={}; hs={}
        keys=list(range(0,n,step))+[n-1]
        for i in keys:
            b=snap(i); frames[i]=b; hs[i]=hashlib.md5(b).hexdigest()
        ks=sorted(set(keys)); need=set(ks)
        for a,b in zip(ks,ks[1:]):
            if hs[a]!=hs[b]: need.update(range(a,b+1))
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(fps),'-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        last=None
        for i in range(n):
            if i in need:
                last=frames.get(i) or snap(i); frames[i]=last
            else:
                # ultimo fotogramma noto a sinistra
                j=max(k for k in ks if k<=i); last=frames[j]
            ff.stdin.write(last)
            if i not in keys and i in frames and i%step: frames.pop(i,None)
        ff.stdin.close(); ff.wait(); br.close()
    return tot

import re,glob
VOX='/work/voci/scambio/moda-chimica-III-IV-lez10/vox'
def vox(n):
    f=f'{VOX}/{n}.wav'
    return f if os.path.exists(f) else None
def gaps(f,n=-34,d=0.16):
    a=sh(['ffmpeg','-nostats','-i',f,'-af',f'silencedetect=n={n}dB:d={d}','-f','null','-']).stderr
    st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',a)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',a)]
    return [(s,e) for s,e in zip(st,en)]
def sent_times(f,sents):
    """tempi d'inizio (s dall'inizio della voce) di ogni frase: gap di silenzio più vicini alla proporzione dei caratteri"""
    D=dur(f); L=[len(s)+1 for s in sents]; tot=sum(L); cum=0; tgt=[]
    for l in L[:-1]: cum+=l; tgt.append(cum/tot*D)
    G=[(s+e)/2 for s,e in gaps(f) if s>0.3 and e<D-0.2]; out=[0.0]; used=set()
    for t in tgt:
        c=[g for g in G if g not in used and g>out[-1]+0.4]
        if not c: out.append(min(D-0.5,t)); continue
        g=min(c,key=lambda g:abs(g-t)); used.add(g); out.append(g)
    return out,D
def placeholder(n,text,wps=2.6):
    """voce provvisoria muta di durata stimata (solo per il montaggio di prova)"""
    f=f'/work/lez10/s/ph_{n}.wav'
    if not os.path.exists(f):
        d=len(text.split())/wps+0.8
        sh(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=48000:cl=mono','-t',f'{d:.2f}',f])
    return f
