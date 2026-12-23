import json,re,os,subprocess,html,math,sys
from playwright.sync_api import sync_playwright
W='/home/user/w'
TOP=json.load(open(f'{W}/pr/edl.json')); segs=json.load(open(f'{W}/trasc.json'))
AL=json.load(open(f'{W}/pr/allineate.json')); PG={int(k):v for k,v in json.load(open(f'{W}/pr/pagine.json')).items()}
IMG={5:['image2.png','image3.png','image4.png'],8:['image5.png'],9:['image6.png'],10:['image7.png','image8.png'],12:['image9.png'],14:['image10.png'],16:['image11.png','image12.png'],19:['image13.png'],20:['image14.png'],21:['image15.jpeg'],22:['image16.jpeg'],23:['image17.jpeg'],27:['image18.jpeg'],28:['image19.png'],29:['image20.jpeg']}
TIT={1:'Civiltà greca, arte e tessuti',2:'Costume arcaico e classificazione degli abiti',3:'Costume classico ed ellenistico',4:'Equipaggiamento militare',5:'Accessori, capelli e cura del corpo',6:'Mantelli, figure e ornamenti'}
KW={1:['Polis','Acropoli','Agorà','Conocchia','Fuso'],2:['Endymata','Epiblemata','Peplo dorico','Apoptygma','Kolpos'],3:['Chitone ionico','Himation','Clamide','Egkyklion','Strofio'],4:['Corazza','Pendagli','Schinieri','Elmo corinzio','Elmo attico'],5:['Krepis','Embades','Endromis','Coturno','Petaso'],6:['Tribon','Strigile','Greca (meandro)','Cane corrente','Treccia']}
MATERIA='Ideazione, progettazione e industrializzazione dei prodotti di moda'
def out_t(T,t):
    for a,b,o in T['M']:
        if t<=b: return o+max(0,t-a)
    return T['dur']
def fix(s):
    s=s.strip(); s=s[0].upper()+s[1:]
    return html.escape(s)
CSS=open(f'{W}/pr/base.css').read() if os.path.exists(f'{W}/pr/base.css') else ''
def page(title,cards,on,img,kw,num):
    ch=''
    for k,c in enumerate(cards):
        cls='card on' if k==on else 'card dim'
        ch+=f'<div class="{cls}">{fix(c)}</div>'
    imgs=''
    if img:
        imgs='<div class="imgs">'+''.join(f'<img src="file://{W}/pptx/ppt/media/{f}">' for f in img)+'</div>'
    kws=''.join(f'<span>{html.escape(x)}</span>' for x in kw)
    wid=820 if img else 1300
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
.cards{{position:absolute;left:60px;top:250px;width:{wid}px;display:flex;flex-direction:column;gap:22px}}
.card{{position:relative;width:{wid}px}}
</style></head><body><div class="k">LA PROFESSORESSA SPIEGA</div><div class="rule"></div>
<div id="tt">{html.escape(title)}</div>
<div class="cards">{ch}</div>{imgs}
<div class="ring"></div><div id="nome">Prof.ssa Piera Caputi</div><div id="ruolo">{MATERIA}<br><span>Tecnico Sistema Moda · III-IV anno</span></div>
<div id="kwt">PAROLE CHIAVE</div><div id="kw">{kws}</div>
<div class="foot">{MATERIA.upper()} · Pagina {num}</div></body></html>'''
open(f'{W}/pr/base.css','w').write('''
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530;font-family:Figtree}
.k{position:absolute;left:60px;top:36px;font:700 22px Figtree;letter-spacing:.14em;color:#2060AF}
.rule{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#CBD5E1}
.foot{position:absolute;left:60px;bottom:24px;font:700 20px Figtree;color:#2060AF;letter-spacing:.04em}
#tt{position:absolute;left:60px;top:100px;width:1330px;font:800 56px/1.1 "Bricolage Grotesque";color:#2060AF}
.card{box-sizing:border-box;padding:20px 30px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;font:400 40px/1.4 Figtree;color:#0B1530}
.card.dim{opacity:.6}
.card.on{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600;background:#fff}
.imgs{position:absolute;left:930px;top:250px;width:470px;height:760px;display:flex;flex-direction:column;gap:16px;align-items:center;justify-content:flex-start}
.imgs img{max-width:470px;max-height:360px;object-fit:contain;border-radius:10px;box-shadow:0 8px 22px rgba(60,70,90,.28)}
.imgs:has(img:only-child) img{max-height:700px}
.ring{position:absolute;left:1500px;top:150px;width:280px;height:280px;border-radius:50%;box-shadow:0 10px 26px rgba(60,70,90,.35);border:5px solid #fff;box-sizing:border-box;outline:3px solid #2060AF}
#nome{position:absolute;left:1455px;top:470px;width:370px;padding:10px 0;text-align:center;background:#FFE600;color:#0B1530;font:700 30px Figtree;transform:rotate(-2deg);border-radius:4px}
#ruolo{position:absolute;left:1455px;top:545px;width:370px;text-align:center;font:600 22px/1.25 Figtree;color:#2060AF}
#ruolo span{font-weight:400;color:#0B1530;font-size:20px}
#kwt{position:absolute;left:1455px;top:700px;font:700 20px Figtree;letter-spacing:.14em;color:#2060AF}
#kw{position:absolute;left:1455px;top:735px;width:370px;display:flex;flex-wrap:wrap;gap:10px}
#kw span{font:700 26px Figtree;background:#FFF9C2;border:2px solid #E6D400;border-radius:10px;padding:5px 14px}
''')

def lines(c,wid): return math.ceil(len(c)*0.55*40/(wid-60))
if __name__=='__main__':
    os.makedirs(f'{W}/out/png',exist_ok=True)
    plan={}
    slidenum=0
    br=sync_playwright().start().chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
    for T in TOP:
        n=T['n']; a,b=T['segs']; t0s=segs[a]['inizio']-0.25; t1s=segs[b]['fine']+0.25
        its=[x for x in AL if t0s<=x['t0']<=t1s]
        # group
        groups=[];cur=[]
        for x in its:
            p=PG.get(x['i']); img=IMG.get(p)
            if cur:
                prevp=PG.get(cur[-1]['i']);
                lim=820 if IMG.get(prevp) else 1300
                tot=sum(lines(c['testo'],lim)+1 for c in cur)+lines(x['testo'],lim)+1
                if len(cur)>=3 or tot>11 or (IMG.get(p)!=IMG.get(prevp) and p!=prevp and (IMG.get(p) or IMG.get(prevp))):
                    groups.append(cur);cur=[]
            cur.append(x)
        if cur:groups.append(cur)
        states=[];  # (out_start,png)
        states.append((0.0,None))
        for g in groups:
            slidenum+=1
            p=PG.get(g[0]['i']); img=IMG.get(p)
            for j,x in enumerate(g):
                f=f'{W}/out/png/A{n}_{slidenum:03d}_{j}.png'
                open(f'{W}/out/tmp.html','w').write(page(TIT[n],[y['testo'] for y in g[:j+1]],j,img,KW[n],slidenum)); pg.goto(f'file://{W}/out/tmp.html'); pg.wait_for_timeout(80)
                pg.screenshot(path=f)
                states.append((max(0.0,out_t(T,x['t0'])-0.2),f))
        f0=f'{W}/out/png/A{n}_000.png'
        open(f'{W}/out/tmp.html','w').write(page(TIT[n],[],-1,None,KW[n],max(1,slidenum))); pg.goto(f'file://{W}/out/tmp.html'); pg.wait_for_timeout(80); pg.screenshot(path=f0)
        states[0]=(0.0,f0)
        # dedupe monotone
        L=[];
        for s,f in states:
            if L and s<=L[-1][0]+0.05: L[-1]=(L[-1][0],f)
            else: L.append((s,f))
        txt=''
        for k,(s,f) in enumerate(L):
            e=L[k+1][0] if k+1<len(L) else T['dur']
            txt+=f"file '{f}'\nduration {e-s:.3f}\n"
        txt+=f"file '{L[-1][1]}'\n"
        open(f'{W}/out/list_A{n}.txt','w').write(txt)
        plan[n]={'slides':len(groups),'stati':len(L)}
        print(n,plan[n],flush=True)
    br.close()
