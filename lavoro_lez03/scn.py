# Runner delle scene animate: HTML con render(t) + STEPS (tempi delle voci) -> mp4 1080p30 con voci mixate.
import json, subprocess, os, sys, wave, contextlib
from playwright.sync_api import sync_playwright
B='/home/user/w/b'; VOX=B+'/vox'
def vdur(n):
    f=f'{VOX}/{n}.wav'
    if os.path.exists(f):
        return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    return None
def placeholder(name,text):
    f=f'{VOX}/{name}.wav'
    if not os.path.exists(f):
        d=max(1.2,len(text)*0.068)
        subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'anullsrc=r=48000:cl=mono','-t',f'{d:.2f}',f'{VOX}/_ph_{name}.wav'])
        return d
    return None
TXT=json.load(open('/home/user/w/wt_voci/scambio/moda-chimica-III-IV-lez03/testi_voci.json'))
def sentence_steps(name, lead=0.9, gap=0.0):
    """voce a blocco con frasi: i tempi delle frasi vengono dalle pause nel file (come da LEGGIMI della master).
    Con voce segnaposto: durata stimata per frase."""
    fr=TXT[name]; f=f'{VOX}/{name}.wav'
    if os.path.exists(f):
        import numpy as np
        raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
        x=np.frombuffer(raw,np.float32); n=len(x)//160
        e=20*np.log10(np.sqrt((x[:n*160].reshape(n,160)**2).mean(1))+1e-9)
        sil=e<-45
        # intervalli di silenzio >=0.18 s
        iv=[];i=0
        while i<n:
            if sil[i]:
                j=i
                while j<n and sil[j]: j+=1
                if (j-i)>=18 and i>5 and j<n-5: iv.append((i*0.01,j*0.01))
                i=j
            else: i+=1
        total=n*0.01
        # sceglie le len(fr)-1 pause più lunghe come confini di frase
        k=len(fr)-1
        cut=sorted(sorted(iv,key=lambda a:-(a[1]-a[0]))[:k]) if k>0 else []
        starts=[0.0]+[b-0.02 for a,b in cut]
        while len(starts)<len(fr): starts.append(starts[-1]+1)
        ends=[a for a,b in cut]+[total]
        return [(lead+starts[i], ends[i]-starts[i]) for i in range(len(fr))], total, f
    # segnaposto: stime
    t=0;res=[]
    for s in fr:
        d=max(1.5,len(s)*0.068); res.append((lead+t,d)); t+=d+0.55
    return res,t,None
def render_scene(html, data, steps, tot, out, audio=[], nproc=1, vf=None):
    """html: percorso; data: dict passato a init(data); steps: lista (t,d); audio: lista (file, t_inizio, gain_db)"""
    vid=out.rsplit('.',1)[0]+'_muto.mp4'
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+html); pg.wait_for_timeout(500)
        pg.evaluate("d=>init(d)",{**data,'steps':[[s[0],s[1]] for s in steps],'tot':tot})
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',vid],stdin=subprocess.PIPE)
        N=int(round(tot*30))
        for i in range(N):
            pg.evaluate(f"render({i/30})"); ff.stdin.write(pg.screenshot(type='jpeg',quality=93))
        ff.stdin.close(); ff.wait(); br.close()
    ins=[];flt=[];k=0
    for f,t0,g in audio:
        ins+=['-i',f]; flt.append(f'[{k}:a]aresample=48000,pan=stereo|c0=c0|c1=c0,volume={g}dB,adelay={int(t0*1000)}|{int(t0*1000)}[a{k}]'); k+=1
    if k:
        fc=';'.join(flt)+';'+''.join(f'[a{i}]' for i in range(k))+f'amix=inputs={k}:normalize=0:duration=longest,apad,atrim=0:{tot:.3f}[a]'
        subprocess.run(['ffmpeg','-v','error','-y']+ins+['-i',vid,'-filter_complex',fc,'-map',f'{k}:v','-map','[a]','-c:v','copy','-c:a','pcm_s16le','-ar','48000','-shortest',out],check=True)
    else:
        subprocess.run(['ffmpeg','-v','error','-y','-i',vid,'-f','lavfi','-i',f'anullsrc=r=48000:cl=stereo','-shortest','-c:v','copy','-c:a','aac','-b:a','192k',out],check=True)
    os.remove(vid)
