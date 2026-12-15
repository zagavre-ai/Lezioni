import json,sys,os,subprocess
from pack import *
pk=json.load(open(B+'packed.json'))
def render_topic(k,page0,pg):
    sl=pk[k]; d=P[str(k)]['dur']; nfr=round(d*FPS); d=nfr/FPS
    starts=[0.0]+[tmap(k,s[0]['t0'])-0.4 for s in sl[1:]]
    ends=starts[1:]+[d]
    allruns=[];
    for i,s in enumerate(sl):
        sd=ends[i]-starts[i]
        data={'title':TITLES[k],'label':'LA PROFESSORESSA SPIEGA','foot':f'{MAT} · Pagina {page0+i}','dur':sd,'kw':kws(k,s),
              'cards':[{'html':fmt(c)[0],'t0':tmap(k,c['t0'])-starts[i]} for c in s]}
        pg.evaluate('(s)=>setSlide(s)',data)
        ev=[0,sd-0.3]+[c['t0'] for c in data['cards']]
        runs=frames(pg,sd,ev,f'{B}fr/s{k+1}_{i}')
        allruns+=runs
    # normalizza il totale dei fotogrammi
    tot=sum(n for _,n in allruns)
    if tot!=nfr:
        f,n=allruns[-1]; allruns[-1]=(f,n+nfr-tot)
    return seq_to_video(allruns,f'{B}clip/slides{k+1}.mp4'),len(sl)
if __name__=='__main__':
    ks=[int(x)-1 for x in sys.argv[1].split(',')]; p0=[int(x) for x in sys.argv[2].split(',')]
    with sync_playwright() as p:
        br,pg=browser(p); open(B+'page.html','w').write(page_html()); pg.goto('file://'+B+'page.html'); pg.wait_for_timeout(600)
        for k,p_ in zip(ks,p0): print(k+1,render_topic(k,p_,pg),flush=True)
        br.close()
