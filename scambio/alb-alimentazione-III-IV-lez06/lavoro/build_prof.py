import json, os, subprocess, sys
sys.path.insert(0,'.')
import slide
S='/tmp/claude-0/s/579334707190/scratchpad/'
SRC=S+'mat/Lezione 6/Lezione 6 - Derivati.mp4'
plan=json.load(open('plan.json'))
TITLE={'U':'Le uova e gli ovoprodotti','L':'Il latte','Y':'Lo yogurt','F':'I formaggi'}
def sh(c): 
    r=subprocess.run(c,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-800:]); raise SystemExit(1)
    return r
IMGWIN={'U1':[(572,722,'codice','Il codice sul guscio'),(976,1015,'salina','La soluzione salina'),(1011,1088,'uova','Freschezza dell’uovo sgusciato')],'Y':[(3063,3100,'latte','Dal latte intero ai suoi derivati')]}
def fmap(iv):
    acc=[0.0]
    for a,b in iv: acc.append(acc[-1]+(b-a))
    def f(t):
        for k,(a,b) in enumerate(iv):
            if t<=b: return acc[k]+max(0,min(t,b)-a)
        return acc[-1]
    return f
def img_html(titolo,imgs,card,page,cap):
    # imgs: lista di file; card: testo (una sola card accesa)
    import math
    im=''.join(f'<img src="file://{os.path.abspath(i)}" style="max-height:{h}px;max-width:1290px;display:block;margin:0 auto 10px">' for i,h in imgs)
    lines=max(1,math.ceil(len(card)/60.0)); ch=lines*58+44
    h=slide.slide_html(titolo,[card],0,page,kw=None,visible=1)
    h=h.replace('<div class="card on" style="top:215px','<div class="card on" style="top:%dpx'%(1000-ch))
    h=h.replace('<div id="nome">','<div style="position:absolute;left:60px;top:160px;width:1290px;text-align:center">'+im+'</div><div id="nome">',1)
    return h
def render_states(name):
    p=plan[name]; lst=[]
    f_=fmap(p['iv'])
    wins=[(f_(a),f_(b),k,c) for a,b,k,c in IMGWIN.get(name,[])]
    IM={'codice':[('vec/codice.svg',560)],'salina':[('vec/salina.svg',560)],'uova':[('vec/uova_fresco.png',265),('vec/uova_alterato.png',265)],'latte':[('vec/latte.svg',560)]}
    for s in p['slides']:
        for k,stt in enumerate(s['states']):
            # spezza lo stato alle finestre immagine
            pieces=[(stt['t0'],stt['t1'],None)]
            for w0,w1,key,cap in wins:
                np_=[]
                for a,b,w in pieces:
                    if w is not None or b<=w0 or a>=w1: np_.append((a,b,w)); continue
                    if a<w0: np_.append((a,w0,None))
                    np_.append((max(a,w0),min(b,w1),key))
                    if b>w1: np_.append((w1,b,None))
                pieces=np_
            for q,(a,b,w) in enumerate(pieces):
                if b-a<0.02: continue
                if w is None:
                    f=f"st/{name}_{s['page']:03d}_{k}.png"
                    if not os.path.exists(f):
                        h=slide.slide_html(TITLE[name[0]],s['cards'],stt['on'],s['page'],kw=s['kw'],visible=stt['vis'])
                        slide.shot(h,f)
                else:
                    f=f"st/{name}_{s['page']:03d}_{k}_{w}{q}.png"
                    if not os.path.exists(f):
                        cap=[c for x,y,kk,c in wins if kk==w][0]
                        slide.shot(img_html(TITLE[name[0]],IM[w],s['cards'][stt['on']],s['page'],cap),f)
                lst.append((f,b-a))
    return lst
def block(name):
    out=f'out/prof_{name}.mp4'
    if os.path.exists(out+'.ok'): return
    p=plan[name]; lst=render_states(name)
    with open(f'st/{name}.txt','w') as fh:
        for f,d in lst: fh.write(f"file '{os.path.abspath(f)}'\nduration {d:.4f}\n")
        fh.write(f"file '{os.path.abspath(lst[-1][0])}'\n")
    sv=f'st/{name}_slides.mp4'
    sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'st/{name}.txt','-vf','fps=30,format=yuv420p','-c:v','libx264','-preset','ultrafast','-crf','16',sv])
    iv=p['iv']
    vs='+'.join(f"gte(t\\,{a-0.002:.4f})*lt(t\\,{bb-0.002:.4f})" for a,bb in iv)
    au='+'.join(f"gte(t\\,{a:.4f})*lt(t\\,{bb:.4f})" for a,bb in iv)
    fc=(f"[1:v]select='{vs}',setpts=N/(30*TB)[cv];[1:a]aselect='{au}',asetpts=N/SR/TB[ca];"
        "[cv]crop=66:66:777:404,scale=124:124:flags=lanczos,unsharp=5:5:0.7,eq=contrast=1.04:saturation=1.06,format=rgba[cc];[2:v]format=gray[mk];[cc][mk]alphamerge[c];"
        "[0:v][c]overlay=1578:150:shortest=0,format=yuv420p[vo];"
        "[ca]aresample=48000,highpass=f=70,afftdn=nr=6:nf=-50,afade=t=in:st=0:d=0.03[ao]")
    open(f'st/{name}.fc','w').write(fc)
    sh(['ffmpeg','-v','error','-y','-i',sv,'-i',SRC,'-loop','1','-i','mask.png','-filter_complex_script',f'st/{name}.fc','-map','[vo]','-map','[ao]','-t',f"{p['dur']:.3f}",'-c:v','libx264','-preset','ultrafast','-crf','21','-c:a','aac','-b:a','192k','-ar','48000',out])
    open(out+'.ok','w').write('1'); print(name,'ok',p['dur'],flush=True)
if __name__=='__main__':
    for n in (sys.argv[1:] or ['U1']): block(n)
