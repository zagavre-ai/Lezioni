import json,re,os,sys
sys.path.insert(0,'/work/lez10')
from lib import *
from playwright.sync_api import sync_playwright
W='/work/lez10'
T=json.load(open(W+'/trasc.json'));segs=T if isinstance(T,list) else T['segmenti']
AL={o['k']:o for o in json.load(open(B+'/align2.json'))}
S=json.load(open(B+'/pdf_frasi.json'))
SUB=str.maketrans('0123456789','₀₁₂₃₄₅₆₇₈₉')
FIXLOG=[]
def fix(s):
    o=s
    s=s.replace('COONA','COONa').replace('Mitim','Mitin')
    s=re.sub(r'(?<=[A-Za-z\)])_(\d+)_?',lambda m:m.group(1).translate(SUB),s)
    def f(m):
        w=m.group(0)
        if re.fullmatch(r'(?:[A-Z][a-z]?\d*|\(|\)\d*)+',w) and re.search(r'\d',w) and re.search(r'[A-Z]',w):
            return re.sub(r'\d+',lambda x:x.group(0).translate(SUB),w)
        return w
    s=re.sub(r"[A-Za-z0-9\(\)]+",f,s)
    s=s.replace('— ','—')
    if s!=o: FIXLOG.append((o[:60],s[:60]))
    return s
GL={'ABS':'ABS = alchilbenzensolfonati','AOS':'AOS = olefino-solfonati','LAS':'LAS = Alchil-Solfonati Lineari','FR':'FR = flame retardant (ritardante di fiamma)'}
def gloss(s):
    g=[v for k,v in GL.items() if re.search(r'\b'+k+r'\b',s)]
    return ' · '.join(g)
def subclips(i0,i1):
    """intervalli sorgente [s,e] con pause >1,2 s portate a 0,6 s; tagli nelle pause"""
    cl=[];out=0;m={}
    s0=max(segs[i0]['inizio']-0.15,(segs[i0-1]['fine']+0.05) if i0>0 else 0)
    cur=[s0,None]
    for i in range(i0,i1+1):
        m[i]=out+(segs[i]['inizio']-cur[0])  # tempo di uscita dell'inizio seg (provvisorio, aggiornato sotto)
        if i<i1:
            g=segs[i+1]['inizio']-segs[i]['fine']
            if g>1.2:
                cur[1]=segs[i]['fine']+0.3; cl.append(cur); out+=cur[1]-cur[0]; cur=[segs[i+1]['inizio']-0.3,None]
    e=segs[i1]['fine']+0.2
    if i1+1<len(segs): e=min(e,segs[i1+1]['inizio']-0.05)
    cur[1]=e; cl.append(cur)
    # mappa tempi uscita
    off=0;mp={};
    for a,b in cl:
        for i in range(i0,i1+1):
            if a-0.4<=segs[i]['inizio']<=b+0.01 and i not in mp: mp[i]=off+max(0,segs[i]['inizio']-a)
        off+=b-a
    return cl,mp,off
def piece(name,i0,i1,titolo,label,base,dry=False,html='prof_scene.html',data=None):
    out=f'{W}/s/{name}.mp4'
    cl,mp,tot=subclips(i0,i1)
    cards=[]
    for k,o in AL.items():
        a=o['seg']
        if a is None or not(i0<=a<=i1): continue
        txt=fix(S[k]); cards.append({'t':round(mp.get(a,0),2),'html':txt,'gl':gloss(txt)})
    cards.sort(key=lambda c:c['t'])
    d={'titolo':titolo,'label':label,'cards':cards,'base':base}
    if data: d=data
    json.dump(d,open(f'{W}/s/{name}.json','w'),ensure_ascii=False)
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+W+'/'+html); pg.wait_for_timeout(400); pg.evaluate("Promise.all([document.fonts.load('40px Fig'),document.fonts.load('30px FigB'),document.fonts.load('54px Bri')])"); pg.evaluate('init('+json.dumps(d,ensure_ascii=False)+')')
        info=pg.evaluate('typeof SLINFO!=="undefined"?SLINFO:[]'); br.close()
    if dry: return dict(slides=info,dur=tot,n=len(info))
    if os.path.exists(out+'.ok'): return dict(mp4=out,dur=tot+0.0,slides=info,base=base,cl=cl)
    shoot(W+'/'+html,tot,W+f'/s/{name}_slide.mp4',js='init('+json.dumps(d,ensure_ascii=False)+')')
    # composizione: slide + tondo + audio
    n=len(cl); f=[]
    for k,(a,b) in enumerate(cl):
        f.append(f'[1:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{k}]')
        f.append(f'[2:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={max(0,b-a-0.015):.3f}:d=0.015[a{k}]')
    f.append(''.join(f'[v{k}][a{k}]' for k in range(n))+f'concat=n={n}:v=1:a=1[cv][ca]')
    f.append('[cv]scale=128:128:flags=lanczos,unsharp=5:5:0.7,format=rgba[tv]')
    f.append('[tv][3:v]alphamerge[tm]')
    f.append('[0:v][tm]overlay=1576:191:shortest=1,fade=t=in:st=0:d=0.3:color=white,fade=t=out:st=%.3f:d=0.3:color=white[ov]'%(tot-0.3))
    f.append(f'[ca]afade=t=in:d=0.12,afade=t=out:st={tot-0.15:.3f}:d=0.15[ao]')
    r=sh(['ffmpeg','-v','error','-y','-i',W+f'/s/{name}_slide.mp4','-i',W+'/tondo.mp4','-i',W+'/pulito.wav','-loop','1','-i',W+'/mask.png','-filter_complex',';'.join(f),'-map','[ov]','-map','[ao]','-t',f'{tot:.3f}','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000',out])
    if r.returncode: print(r.stderr[-800:]); raise SystemExit
    os.remove(W+f'/s/{name}_slide.mp4'); open(out+'.ok','w').write('1')
    return dict(mp4=out,dur=dur(out),slides=info,base=base,cl=cl)
if __name__=='__main__':
    from PIL import Image,ImageDraw
    m=Image.new('L',(128,128),0);ImageDraw.Draw(m).ellipse((1,1,126,126),fill=255);m.convert('RGB').save(W+'/mask.png')
    P=json.load(open(B+'/plan.json'))
    # prova: primo pezzo breve
    r=piece('prova',P['topics'][0]['a'],P['topics'][0]['a']+6,'Gli ausiliari tessili','ARGOMENTO 1 · LA PROFESSORESSA SPIEGA',2)
    print(r['dur'],r['slides'],FIXLOG)
