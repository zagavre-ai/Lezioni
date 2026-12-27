# pezzo D: la prof con le card sincronizzate
import json,re,subprocess,os,sys
sys.path.insert(0,os.path.dirname(__file__))
from cfg import *
from eng import *
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
GAP=18; MAXH=770
def esc(t):
    t=t.replace('&','&amp;').replace('<','&lt;')
    t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
    t=t.replace(' ,',',').replace(' ;',';').replace(' .','.')
    return t
def cap(t):
    m=re.match(r'^((?:<b>)?)(.)',t)
    return t if not m else m.group(1)+m.group(2).upper()+t[m.end():]
def clean(t):
    t=t.strip().rstrip(';')
    if t.startswith('**'): pass
    return t
def measure(sents):
    css=open(W+'code/d.css').read()
    html='<style>'+css+'</style><div id="m">'+''.join(f'<div class="card" style="opacity:1;position:relative">{cap(esc(clean(s)))}</div>' for s in sents)+'</div>'
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path=CHROME,args=['--no-sandbox']);pg=br.new_page(viewport={'width':1920,'height':1080})
        open(W+'code/_m.html','w').write(html);pg.goto('file://'+W+'code/_m.html');pg.wait_for_timeout(500)
        hs=pg.evaluate("[...document.querySelectorAll('.card')].map(e=>e.getBoundingClientRect().height)");br.close()
    return hs
def groups(rs,hs):
    G=[];cur=[];h=0
    for r,x in zip(rs,hs):
        if cur and (len(cur)>=3 or h+x+GAP>MAXH): G.append(cur);cur=[];h=0
        cur.append(r);h+=x+GAP
    if cur:G.append(cur)
    return G
def keywords(g):
    out=[]
    for r in g:
        for m in re.findall(r'\*\*(.+?)\*\*',r['t']):
            m=m.strip(' ,.;')
            if m and m.lower() not in [o.lower() for o in out] and len(m)<42: out.append(m)
    return out[:5]
ITEMS=json.load(open(W+'b/items.json'))
def seq_for(a,b):
    """sequenza ordinata di eventi nel tratto [a,b): ('f',res) oppure ('fig',[files],t1prev,t0next)"""
    out=[];j=-1;pend=[]
    nres=[r for r in RES]
    for it in ITEMS:
        if it['k']=='f':
            j+=1
            if pend:
                t1=nres[j-1]['t1'] if j>0 else 0.0
                out.append(('fig',pend,t1,nres[j]['t0']));pend=[]
            out.append(('f',nres[j]))
        elif not it.get('omit'):
            pend.append(it)
    if pend: out.append(('fig',pend,nres[-1]['t1'],nres[-1]['t1']+8))
    sel=[]
    for e in out:
        t=e[1]['t0'] if e[0]=='f' else e[2]
        if a<=t<b:
            if e[0]=='f' and e[1]['score']<0.3: continue
            sel.append(e)
    return sel
def build(k,page0,outdir):
    a,b=BND[k-1],BND[k]
    segs=keep(a,b); em=EMap(segs); L=em.total+1.3
    sel=seq_for(a,b)
    sents=[dict(e[1]) for e in sel if e[0]=='f']
    if k==1: sents[0]['t0']=1.3
    hs=measure([r['t'] for r in sents]); hmap={r['i']:h for r,h in zip(sents,hs)}
    data=[];cur=[];h=0;page=page0
    def flush():
        nonlocal cur,h,page
        if cur:
            cards=[{'html':cap(esc(clean(r['t']))),'t':round(em(r['t0']-0.05),3)} for r in cur]
            data.append({'cards':cards,'kw':keywords(cur),'page':page,'start':cards[0]['t']});page+=1
        cur=[];h=0
    for e in sel:
        if e[0]=='f':
            r=sents[[x['i'] for x in sents].index(e[1]['i'])]
            x=hmap[r['i']]
            if cur and (len(cur)>=3 or h+x+GAP>MAXH): flush()
            cur.append(r);h+=x+GAP
        else:
            if e[3]-e[2]<3.0:
                open(W+'out/figure_saltate.txt','a').write(f"argomento {k}: figura {[f['file'] for f in e[1]]} mostrata dalla prof per meno di 3 s ({e[3]-e[2]:.1f})\n");continue
            flush()
            fs=em(e[2])
            fe=max(em(e[3]),fs+5.0)
            data.append({'cards':[],'figs':[ '/tmp/claude-0/s/954032300264/scratchpad/lez5/'+f['file'] for f in e[1]],'dims':[f['wh'] for f in e[1]],'kw':[],'page':page,'start':round(fs,3),'fend':round(fe,3)});page+=1
    flush()
    # garantisce l'ordine e i tempi: ogni gruppo comincia dopo la fine del precedente
    for i,d in enumerate(data):
        if i>0:
            pe=data[i-1].get('fend',None)
            if pe and d['start']<pe:
                d['start']=pe
                if d['cards']:
                    shift=pe-d['cards'][0]['t']
                    for c in d['cards']: c['t']=round(max(c['t'],pe+ (c['t']-d['cards'][0]['t'])),3)
    for i,d in enumerate(data):
        d['end']=data[i+1]['start'] if i+1<len(data) else L
    tmpl=open(W+'code/d.html').read().replace('<link rel="stylesheet" href="d.css">','<style>'+open(W+'code/d.css').read()+'</style>')
    html=tmpl.replace('/*DATA*/',json.dumps({'groups':data,'title':TOP[k-1],'subj':SUBJ,'subj_up':SUBJ_UP,'prof':PROF,'L':L},ensure_ascii=False))
    hp=f'{outdir}/D{k}.html'; open(hp,'w').write(html)
    return segs,em,data,hp,sents
def compose(k,segs,L,slides,out,mask):
    """slides: mp4 muto delle slide; aggiunge tondo e audio della prof"""
    n=len(segs); fc=[]
    for i,(s,e) in enumerate(segs):
        fc.append(f'[0:v]trim={s:.3f}:{e:.3f},setpts=PTS-STARTPTS,null[v{i}]')
        fc.append(f'[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS[a{i}]')
    fc.append(''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[tv][ta]')
    fc.append('[tv]scale=272:272:flags=lanczos,eq=contrast=1.04:saturation=1.08,unsharp=5:5:0.5,format=rgba[tvr]')
    fc.append('[2:v]format=gray,scale=272:272[mk]')
    fc.append('[tvr][mk]alphamerge[tc]')
    fc.append('[1:v][tc]overlay=1519:164:shortest=0[ov]')
    fc.append('[ta]highpass=f=70,afftdn=nr=5:nf=-45:tn=0,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.02,apad=whole_dur=%.3f,atrim=0:%.3f[aa]'%(L,L))
    fc.append(f'[ov]fade=t=in:st=0:d=0.3,fade=t=out:st={L-0.3:.3f}:d=0.3[vo]')
    subprocess.run(['ffmpeg','-v','error','-y','-i',W+'L5_t.mkv','-i',slides,'-loop','1','-i',mask,'-filter_complex',';'.join(fc),'-map','[vo]','-map','[aa]','-t',f'{L:.3f}','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','256k','-ar','48000',out],check=True)
def mask(path):
    S=272;im=Image.new('L',(S*4,S*4),0);ImageDraw.Draw(im).ellipse((0,0,S*4-1,S*4-1),fill=255);im.resize((S,S),Image.LANCZOS).save(path)
if __name__=='__main__':
    k=int(sys.argv[1]);page0=int(sys.argv[2]) if len(sys.argv)>2 else 1
    od=W+'out';os.makedirs(od,exist_ok=True)
    segs,em,data,hp,rs=build(k,page0,od); L=em.total+1.3
    print('gruppi',len(data),'carte',sum(len(d['cards']) for d in data),'fig',sum(1 for d in data if d.get('figs')),'L',round(L,1))
    mp=od+'/mask.png';mask(mp)
    sl=f'{od}/D{k}_slides.mp4'
    n,shots=render_scene(hp,L,sl); print('frames',n,'shots',shots)
    compose(k,segs,L,sl,f'{od}/D{k}.mp4',mp)
    json.dump({'L':L,'groups':data,'segs':segs},open(f'{od}/D{k}.json','w'),ensure_ascii=False)
    print('ok')
