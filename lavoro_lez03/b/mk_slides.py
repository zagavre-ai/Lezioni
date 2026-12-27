# mk_slides.py N...  -> /home/user/work/s/Tn/*.png + Tn.json  (stati statici: ogni stato = una card accesa)
import json,sys,os,re,html
sys.path.insert(0,'/home/user/work/b')
from prof import keep,Map,RANGE,segs
from contenuti import T as TOP,MATERIA
from playwright.sync_api import sync_playwright
W='/home/user/work/'
cards_all=json.load(open(W+'b/cards_raw.json'))
CSS='''
@font-face{font-family:Fig;src:url(file:///root/.fonts/Figtree-Regular.ttf)}
@font-face{font-family:FigS;src:url(file:///root/.fonts/Figtree-SemiBold.ttf)}
@font-face{font-family:FigB;src:url(file:///root/.fonts/Figtree-Bold.ttf)}
@font-face{font-family:Bri;src:url(file:///root/.fonts/BricolageGrotesque-ExtraBold.ttf)}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#fff;color:#0B1530}
.k{position:absolute;left:60px;top:36px;font:700 22px FigB;letter-spacing:.14em;color:#2060AF}
.rule{position:absolute;left:60px;right:60px;top:78px;height:2px;background:#CBD5E1}
.foot{position:absolute;left:60px;bottom:22px;font:600 22px FigS;color:#2060AF;letter-spacing:.04em}
#tt{position:absolute;left:60px;top:98px;width:1300px;font:800 50px/1.1 Bri;color:#2060AF}
.card{position:absolute;left:60px;width:1300px;box-sizing:border-box;padding:20px 30px;border-radius:16px;background:#F4F6FA;border:3px solid #CBD5E1;font:400 40px/1.42 Fig;color:#0B1530;box-shadow:0 6px 14px rgba(100,116,139,.18)}
.card b{font-family:FigB}
.card.dim{opacity:.55}
.card.on{border-color:#2060AF;box-shadow:0 0 0 7px #FFE600}
.card.on::before{content:"";position:absolute;left:-14px;top:-14px;width:26px;height:26px;border-radius:50%;background:#FFE600;border:3px solid #2060AF}
#ring{position:absolute;left:1570px;top:260px;width:140px;height:140px;border-radius:50%;box-shadow:0 0 0 5px #fff,0 0 0 9px #2060AF,0 8px 18px rgba(100,116,139,.35)}
#nome{position:absolute;left:1455px;top:440px;width:370px;padding:10px 0;text-align:center;background:#FFE600;color:#0B1530;font:700 30px FigB;transform:rotate(-3deg);border-radius:4px}
#ruolo{position:absolute;left:1455px;top:500px;width:370px;text-align:center;font:600 22px/1.25 FigS;color:#2060AF}
'''
def load(pg,h):
    open('/home/user/work/s/_tmp.html','w').write(h); pg.goto('file:///home/user/work/s/_tmp.html'); pg.evaluate("Promise.all(['40px Fig','40px FigS','40px FigB','40px Bri'].map(f=>document.fonts.load(f))).then(()=>document.fonts.ready).then(()=>1)")
    pg.wait_for_timeout(120)
def page(title,cards,active,pagina):
    cs=''.join(f'<div class="card {"on" if i==active else "dim"}" style="top:{c["y"]}px">{c["html"]}</div>' for i,c in enumerate(cards))
    return f'<!doctype html><meta charset=utf-8><style>{CSS}</style><div class=k>LA PROFESSORESSA SPIEGA</div><div class=rule></div><div id=tt>{html.escape(title)}</div>{cs}<div id=ring></div><div id=nome>Prof.ssa Piera Caputi</div><div id=ruolo>Laboratori tecnologici<br>ed esercitazioni</div><div class=foot>{html.escape(MATERIA)} · Pagina {pagina}</div>'
def fmt(t):
    t=html.escape(t)
    t=re.sub(r'\n•\s*','<br>• ',t)
    return t
def main(ns,pagina0=1):
    out={}
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
        os.makedirs(W+'s',exist_ok=True)
        pagina=pagina0
        for n in ns:
            title=[t for t in TOP if t['n']==n][0]['titolo']
            iv=keep(n); M=Map(iv)
            cs=[dict(c) for c in cards_all if c['tp']==n]
            # tempi: ancore, poi interpolazione per lunghezza
            t0=iv[0][0]; t1=iv[-1][1]
            for c in cs: c['ts']=None if c['t'] is None else min(max(c['t'],t0),t1)
            idx=[i for i,c in enumerate(cs) if c['ts'] is not None]
            if not idx or idx[0]!=0: cs[0]['ts']=t0; idx=[0]+[i for i in idx if i!=0]
            idx=sorted(set(idx))
            # monotona
            last=t0
            for i in idx:
                cs[i]['ts']=max(cs[i]['ts'],last); last=cs[i]['ts']
            for a,b in zip(idx,idx[1:]+[None]):
                tb=t1 if b is None else cs[b]['ts']
                grp=cs[a:(b if b is not None else len(cs))]
                L=sum(len(c['txt']) for c in grp); acc=0
                for c in grp:
                    c['ts']=cs[a]['ts']+(tb-cs[a]['ts'])*acc/L; acc+=len(c['txt'])
            for i,c in enumerate(cs): c['to']=M(c['ts'])
            # misura altezze
            for c in cs:
                load(pg,'<meta charset=utf-8><style>'+CSS+'</style><div class=card id=x style="position:relative;left:0">'+fmt(c['txt'])+'</div>')
                c['h']=pg.evaluate("document.getElementById('x').offsetHeight"); c['html']=fmt(c['txt'])
            # impacchetta: max 3 card, altezza <= 760
            slides=[];cur=[];h=0
            for c in cs:
                if cur and (len(cur)>=3 or h+c['h']+24>740): slides.append(cur);cur=[];h=0
                cur.append(c); h+=c['h']+24
            if cur: slides.append(cur)
            os.makedirs(f'{W}s/T{n}',exist_ok=True); states=[]
            for si,sl in enumerate(slides):
                y=250
                for c in sl: c['y']=y; y+=c['h']+24
                for j,c in enumerate(sl):
                    fn=f'{W}s/T{n}/s{si:02d}_{j}.png'
                    load(pg,page(title,sl[:j+1],j,pagina))
                    pg.screenshot(path=fn)
                    end=(sl[j+1]['to'] if j+1<len(sl) else (slides[si+1][0]['to'] if si+1<len(slides) else M.dur))
                    states.append({'png':fn,'t0':0 if (si==0 and j==0) else c['to'],'t1':end,'pagina':pagina,'txt':c['txt']})
                pagina+=1
            for k in range(len(states)):
                if k+1<len(states): states[k]['t1']=states[k+1]['t0']
                else: states[k]['t1']=M.dur
            out[n]={'dur':M.dur,'states':states,'pagine':pagina-1,'ncard':len(cs)}
            json.dump(out[n],open(f'{W}s/T{n}.json','w'),ensure_ascii=False,indent=0)
            print(n,'card',len(cs),'slide',len(slides),'stati',len(states),'dur',round(M.dur,1),'max stato',round(max(s['t1']-s['t0'] for s in states),1))
        br.close()
    return pagina
if __name__=='__main__':
    main([int(x) for x in sys.argv[1:]])
