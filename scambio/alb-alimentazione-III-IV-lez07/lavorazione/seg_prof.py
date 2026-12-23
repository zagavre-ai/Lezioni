import json, sys
sys.path.insert(0,'/tmp/w/prod')
from engine import *
from lez import *
S=json.load(open(f'{PR}/slides.json'))
PG=page_order(S)
def seg_prof(name, prev=None, out=None):
    p=[x for x in S if x['name']==name][0]
    out=out or f'{SEG}/{name}.mp4'
    d=p['dur']; tot=HP+d+TP
    specs=[]
    for i,s in enumerate(p['slides']):
        sp={'kicker':p['kicker'],'title':s['title'],'kw':s['kw'],'materia':MATERIA.upper(),'page':PG[f'{name}:{i}'],
            't0':s['t0']+HP,'t1':s['t1']+HP+ (TP if i==len(p['slides'])-1 else 0),
            'cards':[{'t':c['t']+HP,'html':c['html']} for c in s['cards']]}
        specs.append(sp)
    wins=[]
    for sp in specs:
        wins+=[(sp['t0'],sp['t0']+0.5),(sp['t1']-0.3,sp['t1'])]+[(c['t'],c['t']+0.5) for c in sp['cards']]
        for i,c in enumerate(sp['cards']): wins.append((c['t']-0.02,c['t']+0.05))
    cur={'i':-1}
    pg=Page(f'{HTML}/slide.html')
    def fn(t):
        i=0
        for k,sp in enumerate(specs):
            if sp['t0']<=t+1e-6: i=k
        js=''
        if i!=cur['i']:
            js=f"load({json.dumps(sp_load(specs[i]))});"; cur['i']=i
        return js+f"draw({t})"
    def sp_load(sp): return sp
    # per sicurezza ricarica la slide giusta prima di ogni foto
    def fn2(t):
        i=0
        for k,sp in enumerate(specs):
            if sp['t0']<=t+1e-6: i=k
        return f"load({json.dumps(specs[i])});draw({t})"
    lst,n=render_frames(pg,fn2,tot,wins,f'{W}/ov_{name}')
    pg.close()
    m=mask_png()
    fc=(f"[1:v]tpad=start_duration={HP}:start_mode=clone:stop_duration={TP}:stop_mode=clone,setsar=1,format=yuv420p[t];"
        "[2:v]format=gray[m];[t]format=yuva420p[ty];[ty][m]alphamerge[ta];"
        "[0:v][ta]overlay=1510:110:shortest=1[b];[b][3:v]overlay=0:0:format=auto,fps=30,format=yuv420p[v];"
        f"[4:a]adelay={int(HP*1000)}|{int(HP*1000)},apad,atrim=0:{tot:.3f},afade=t=in:d=0.02,afade=t=out:st={tot-0.05:.3f}:d=0.04[a]")
    raw=f'{SEG}/raw_{name}.mkv'
    sh(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'color=c=white:s=1920x1080:r=30','-ss',f"{p['ca']:.3f}",'-t',f'{d:.3f}','-i',f'{W}/prof_tondo.mp4',
        '-loop','1','-framerate','30','-i',m,'-f','concat','-safe','0','-i',lst,'-ss',f"{p['ca']:.3f}",'-t',f'{d:.3f}','-i',f'{W}/prof_audio.wav',
        '-filter_complex',fc,'-map','[v]','-map','[a]','-t',f'{tot:.3f}']+RAWV+['-c:a','pcm_s16le',raw])
    return raw,n
if __name__=='__main__':
    import time; t=time.time()
    for nm in sys.argv[1:]:
        if os.path.exists(f'{SEG}/raw_{nm}.mkv'): continue
        o=seg_prof(nm); print(o, round(time.time()-t), flush=True)
