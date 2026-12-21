import json,math,os,sys
sys.path.insert(0,'/home/user/w/b')
from lib import *
SRC=f'{W}/mat/Lezione 6/Lezione 6 - Tagli e piazzamento.mp4'
PLAN=json.load(open(f'{W}/plan.json')); SHORT=[tuple(x) for x in PLAN['short']]
FR=json.load(open(f'{W}/frasi_t.json'))
WIN={1:(0,31),2:(31,295),3:(295,493),4:(493,636),5:(636,729),6:(729,865),7:(865,920),8:(920,1058),9:(1058,1130),10:(1130,1221),11:(1221,1272),12:(1272,1346),13:(1346,1406),14:(1406,1526),15:(1526,1615),16:(1615,1825),17:(1825,1860),18:(1860,2042),19:(2042,2060),20:(2060,2163),21:(2163,2304),22:(2304,2397),23:(2397,2442),24:(2442,2443),25:(2443,2739),26:(2739,2746),27:(2746,2840),28:(2840,2954),29:(2954,3062),30:(3062,3183),31:(3183,3300),32:(3300,3336)}
FIGS={3,5,7,8,9,10,11,12,13,14,16,17,19,22,23,24,26,31,32}
KW=[(0,180,["Produzione in serie","Sviluppo taglie","Capo prototipo","Piano taglie","Pubblico di riferimento"]),
(180,300,["Piano taglie equilibrato","Poche taglie sopra e sotto","Tabella misure","Vestibilità","Proporzioni"]),
(300,420,["Scatti","+2 cm di altezza","4 cm nelle semicirconferenze","Aliquote","Diritto filo"]),
(420,495,["Linee di start","Punti di intersezione","Schema di distribuzione","Aliquote in mm","Tabella misure"]),
(495,640,["Radice del piano taglie","Linee di start","Aliquote in mm","Assi X e Y","Settori di costruzione"]),
(640,760,["Caso a sé","Figura umana","Unità antropometriche","Taglie estreme","Prove di indosso"]),
(760,830,["Sviluppo manuale","Sviluppo con software","Aliquote","Risultato finale","Linee di start"]),
(830,975,["Metodo F","Metodo C","Metodo P","Sistema proporzionale","Mezzeria e ripresa"]),
(975,1140,["Gonna base","Prototipo taglia 42","Piano dalla 38 alla 48","Dima di fine ripresa","Metodo P"]),
(1140,1350,["Gonna con linea jeans","Baschina","Tasche","Cintura","Linee di start"]),
(1350,1420,["Pantaloni base","Metodo P","Diritto filo","Livello inforcatura","Aliquote"]),
(1420,1620,["Grafico di sviluppo","Scorporo delle taglie","Punteruolo","Taglio del contorno","Perforazione mista"]),
(1620,1790,["Piazzamento industriale","Altezza utile","Sfrido, cioè lo scarto","Verso del tessuto","Consumi"]),
(1790,1865,["Cinque classi","Classe 1","Classe 4","Classe 5","Diritto, rovescio e verso"]),
(1865,2000,["DF, cioè diritto filo","Ordito","Trama","Sbieco","Disposizione congiunta"]),
(2000,2060,["Efficienza","Sfrido","Grado di efficienza","Piazzamento computerizzato","Verso obbligato"]),
(2060,2174,["Tessuti scozzesi","Righe orizzontali (barré)","Stampa piazzata","Bordo decorato","Studio specifico"]),
(2174,2310,["Linguaggio codificato","Simboli","Combaciata o baciata","Non combaciata","Stesso verso"]),
(2310,2446,["Monotaglia","Pluritaglia","Disposizione libera","Taglie a versi opposti","Taglie obbligate"]),
(2446,2640,["Misure di sicurezza","Altezza utile","Altezza di sicurezza","Lunghezza del materasso","3 cm + 3 cm"]),
(2640,2760,["Lunghezza netta","Ricarichi","Percentuale di difettosità","Reso del capo","Qualità del tessuto"]),
(2760,2875,["Sagome più grandi per prime","Diritto filo","Controllo dei pezzi","Classi da 1 a 5","Misure di sicurezza"]),
(2875,2997,["Procedimento a tratto","Gessi e matite","Procedimento a matrice","Carta numerata","Fotocopia"]),
(2997,3185,["Procedimento computerizzato","Penna ottica","Software dedicato","Grado di efficienza","Piccoli pezzi nascosti"]),
(3185,3340,["Alt. = altezza utile","Lungh. = lunghezza","Eff. = efficienza","Piazz. = numero di sagome","PE = stagione"])]
def kw_at(t):
    for a,b,k in KW:
        if a<=t<b: return k
    return KW[-1][2]
def kept(a,b):
    iv=[];cur=a
    for pa,pb in SHORT:
        if pb<=a or pa>=b: continue
        x,y=pa+0.3,pb-0.3
        if x>cur+0.5 and y<b-0.3: iv.append((cur,x)); cur=y
    iv.append((cur,b)); return iv
def outmap(iv):
    acc=0;m=[]
    for s,e in iv: m.append((s,e,acc)); acc+=e-s
    def f(t):
        for s,e,o in m:
            if s<=t<=e: return o+t-s
        for s,e,o in m:
            if t<s: return o
        return acc
    return f,acc
def hest(text): return math.ceil(len(text)/60)*56+46
def prof_piece(name,a,b,titolo,page0,cover=None,dry=False):
    iv=kept(a,b); f,T=outmap(iv)
    sents=[x for x in FR if a-0.01<=x['t']<b-1.0]
    # periodi figura
    figs=[]
    for s,(w0,w1) in WIN.items():
        if s not in FIGS: continue
        lo,hi=max(w0,a),min(w1,b)
        if hi-lo<6: continue
        ss=[x for x in FR if x['slide']==s and lo<=x['t']<hi]
        if ss: st=max(lo,ss[-1]['t']+0.55*(w1-ss[-1]['t'])) if w1-ss[-1]['t']>14 else None
        else: st=lo
        if st is None or hi-st<6: continue
        figs.append((st,hi,s))
    figs.sort()
    # costruisci schermate
    scr=[]; cur=None; fi=0
    def close():
        nonlocal cur
        if cur: scr.append(cur); cur=None
    events=[(x['t'],'c',x) for x in sents]+[(g[0],'f',g) for g in figs]
    events.sort(key=lambda e:(e[0],e[1]!='f'))
    figend=None
    for t,k,x in events:
        if k=='f':
            close(); scr.append({'fig':f"{W}/figs/s{x[2]:02d}.png",'ts':x[0],'te':x[1],'cards':[]}); figend=x[1]; continue
        if figend and t<figend: continue    # frase parlata mentre la figura e' in corso: non si mostra
        h=hest(x['testo'])
        if cur and (len(cur['cards'])>=3 or cur['h']+h+26>800):
            close()
        if not cur: cur={'cards':[],'h':0,'ts':t}
        cur['cards'].append({'ts':t,'text':x['testo']}); cur['h']+=h+26
    close()
    # tempi in uscita
    S=[]
    for i,s in enumerate(scr):
        t0=f(s['ts']) if s.get('fig') else f(s['cards'][0]['ts'])-0.3
        S.append({'t0':max(0,t0),'fig':s.get('fig'),'cards':[{'t':max(0,f(c['ts'])-0.1),'text':c['text']} for c in s['cards']],'src':s.get('ts'),'te':s.get('te')})
    S[0]['t0']=0
    for i,s in enumerate(S):
        s['t1']=(S[i+1]['t0']+0.35) if i+1<len(S) else T
        if s['fig'] and s['te']: s['t1']=min(s['t1'],f(s['te'])+0.35) if i+1<len(S) else T
        srct=s['src'] if s['src'] else (s['cards'][0]['t'] if s['cards'] else a)
        s['kw']=kw_at(a+ (s['t0']) if False else (s['src'] or a))[:5]
        s['page']=page0+i
    # kw per schermate con carte: usa tempo sorgente della prima carta
    for s,sc in zip(S,scr):
        tt=sc.get('ts') or sc['cards'][0]['ts']; s['kw']=kw_at(tt)
    ev=[s['t0'] for s in S]+[s['t1']-0.4 for s in S]+[c['t'] for s in S for c in s['cards']]
    data={'titolo':titolo,'slides':[{k:v for k,v in s.items() if k not in ('src','te')} for s in S]}
    if dry: return {'pages':1 if cover else len(S),'dur':T}
    if cover:
        cd=dict(cover); cd['T']=T
        mp=render_scene(f'{B}/kore.html',cd,T,[0.0,T-0.4],name,anim=0.55,every=15)
        S=[{'page':page0}]
    else:
        mp=render_scene(f'{B}/slide.html',data,T,ev,name)
    # composizione con tondo e audio
    n=len(iv); vf=[];af=[]
    for i,(s,e) in enumerate(iv):
        vf.append(f"[1:v]trim={s:.3f}:{e:.3f},setpts=PTS-STARTPTS[v{i}]")
        af.append(f"[1:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0,e-s-0.01):.3f}:d=0.01[a{i}]")
    fc=';'.join(vf+af)+';'+''.join(f'[v{i}]' for i in range(n))+f"concat=n={n}:v=1:a=0[tv0];"+''.join(f'[a{i}]' for i in range(n))+f"concat=n={n}:v=0:a=1[ac];"
    fc+="[tv0]crop=60:60:780:407,scale=124:124:flags=lanczos,hqdn3d=2:2:3:3,unsharp=5:5:0.9,eq=contrast=1.05:saturation=1.05,format=rgba[tv];[2:v]format=gray[mk];[tv][mk]alphamerge[tvm];[0:v][tvm]overlay=1658:188:shortest=1[vo];"
    fc+="[ac]highpass=f=80,afftdn=nr=8:nf=-45,aresample=48000[ao]"
    out=f'{OUT}/{name}.mp4'
    sh(['ffmpeg','-v','error','-y','-i',mp,'-i',SRC,'-loop','1','-framerate','30','-i',f'{B}/mask.png','-filter_complex',fc,'-map','[vo]','-map','[ao]','-c:v','libx264','-preset','veryfast','-crf','19','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-t',f'{T:.3f}',out])
    return {'file':out,'dur':T,'pages':len(S),'iv':iv,'screens':S}
if __name__=='__main__':
    from PIL import Image,ImageDraw
    m=Image.new('L',(124,124),0); ImageDraw.Draw(m).ellipse((0,0,123,123),fill=255); m.save(f'{B}/mask.png')
    a,b=float(sys.argv[1]),float(sys.argv[2])
    r=prof_piece(sys.argv[3],a,b,sys.argv[4],1)
    print(r['file'],r['dur'],r['pages'])
