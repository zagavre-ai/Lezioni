import json,re,math,subprocess,os,sys,collections
from PIL import ImageFont
sys.path.insert(0,'/tmp/lez/work')
import eng
W='/tmp/lez/work'
tr=json.load(open('/tmp/lez/w/trasc.json'))
ORIG='/tmp/lez/w/orig.mp4'
MAT='Ideazione, progettazione e industrializzazione dei prodotti di moda'
ARGS=[ # titolo, seg0, seg1, parole chiave, sent0, sent1
 dict(n=1,tit='La civiltà cretese e la sua società',s0=0,s1=42,kw=['Civiltà minoica','Re-sacerdote','Zoolatria','Palazzo di Cnosso','Lana e lino'],p0=0,p1=24),
 dict(n=2,tit="L'abbigliamento della civiltà minoica",s0=43,s1=165,kw=['Astuccio penico','Perizoma','Gonna a campana','Volants','Dea dei serpenti'],p0=25,p1=91),
 dict(n=3,tit='La civiltà micenea e il suo costume civile',s0=166,s1=197,kw=['Micenei (Achei)','Acropoli','Porta dei Leoni','Tholos','Oreficeria'],p0=92,p1=111),
 dict(n=4,tit="L'equipaggiamento militare miceneo",s0=198,s1=218,kw=['Corazze','Elmi','Scudi','Schinieri','Vaso dei guerrieri'],p0=112,p1=126),
]
FIX=[('a.C..','a.C.'),('42.7 cm','42,7 cm'),('2.20 metri','2,20 metri'),('Lineare','Lineare')]
def fixtxt(t):
    for a,b in FIX: t=t.replace(a,b)
    t=t.strip()
    t=t[0].upper()+t[1:]
    if t[-1] in ';:,': t=t[:-1]+'.' if t[-1]==';' else t
    return t
# ---------- allineamento frasi PDF -> tempo (orig) ----------
def sentence_times():
    A=json.load(open(f'{W}/align2.json'))
    segs=tr
    n=len(A)
    anchor=[a['seg'] for a in A]
    sim=[a['sim'] for a in A]
    start=[None]*n
    for i in range(n):
        s=anchor[i]
        start[i]=segs[s]['inizio']
    # distribuzione per frasi che condividono il segmento
    i=0
    while i<n:
        j=i
        while j+1<n and anchor[j+1]==anchor[i]: j+=1
        if j>i:
            a0=segs[anchor[i]]['inizio']
            nxt=segs[anchor[j]+1]['inizio'] if anchor[j]+1<len(segs) else segs[anchor[j]]['fine']
            if j+1<n and anchor[j+1]>anchor[i]: nxt=segs[anchor[j+1]]['inizio']
            L=[len(A[k]['t']) for k in range(i,j+1)]; tot=sum(L); acc=0
            for k in range(i,j+1):
                start[k]=a0+(nxt-a0)*acc/tot; acc+=L[k-i]
        i=j+1
    return A,start,sim

FONT=ImageFont.truetype('/root/.fonts/Figtree-Regular.ttf',40)
SIM=json.load(open(f'{W}/sim.json'))
SKIP=set([1,2,3,4,19,20,21,22,23,52,87,94,103,104,105])
IMG={37:'006',38:'006',58:'009',59:'010',60:'012',61:'013',62:'014',63:'015',65:'017',66:'017',68:'018',71:'020',76:'021',77:'021',78:'021',
     79:'023',80:'023',81:'023',82:'023',83:'023',84:'023',85:'023',86:'025',87:'025',88:'025',89:'025',90:'025',91:'025',109:'029',110:'029',
     119:'031',120:'031',121:'031',122:'031',123:'031',124:'031',125:'031',126:'031'}
IMGONLY={'006':[37,44]}   # slide solo immagine per queste frasi
def is_bullet(t): return t[0].islower()
def kept_times(ids,A):
    """tempo di inizio (orig) per le frasi tenute: ancora DP, ripartizione tra frasi con stesso segmento, spostamento indietro"""
    anc={i:A[i]['seg'] for i in ids}; st={}
    k=0
    while k<len(ids):
        j=k
        while j+1<len(ids) and anc[ids[j+1]]==anc[ids[k]]: j+=1
        grp=ids[k:j+1]; s=anc[grp[0]]
        a0=tr[s]['inizio']
        nxt=tr[anc[ids[j+1]]]['inizio'] if j+1<len(ids) else tr[min(s+1,len(tr)-1)]['inizio']
        if nxt<=a0: nxt=a0+len(grp)*3
        L=[len(A[x]['t']) for x in grp]; tot=sum(L); acc=0
        for x,l in zip(grp,L): st[x]=a0+(nxt-a0)*acc/tot; acc+=l
        k=j+1
    for n,i in enumerate(ids):
        if n==0: continue
        p=anc[ids[n-1]]; s=anc[i]
        if s==p: continue
        kk=s
        while kk-1>p and SIM[i][kk-1]>=0.10 and tr[kk]['inizio']-tr[kk-1]['fine']<1.6: kk-=1
        if kk!=s: st[i]=tr[kk]['inizio']
    return st
def build_cards(ai):
    a=ARGS[ai]; A=json.load(open(f'{W}/align2.json'))
    ids=[i for i in range(a['p0'],a['p1']+1) if i not in SKIP]
    cards=[]
    if ai==0:
        cards.append(dict(t0=tr[0]['inizio'],text="La lezione analizza l'evoluzione storica, sociale e strutturale del costume egeo, illustrando nel dettaglio l'abbigliamento maschile, femminile e militare delle civiltà cretese e micenea.",sent=[-1],img=None))
        ids=[x for x in ids if x!=0]
    st=kept_times(ids,A)
    t0min=tr[a['s0']]['inizio']
    k=0
    while k<len(ids):
        i=ids[k]; t=A[i]['t']
        if is_bullet(t):
            j=k; bl=[]
            while j<len(ids) and is_bullet(A[ids[j]]['t']) and (j==k or ids[j]==ids[j-1]+1): bl.append(ids[j]); j+=1
            if all(len(A[b]['t'])<60 for b in bl):
                cards.append(dict(t0=st[bl[0]],items=[fixtxt(A[b]['t']) for b in bl],sent=bl,img=IMG.get(bl[0])))
            else:
                for b in bl: cards.append(dict(t0=st[b],text=fixtxt(A[b]['t']),sent=[b],img=IMG.get(b)))
            k=j
        else:
            cards.append(dict(t0=st[i],text=fixtxt(t),sent=[i],img=IMG.get(i))); k+=1
    for c in cards: c['t0']=max(c['t0'],t0min)
    for c in range(1,len(cards)):
        if cards[c]['t0']<=cards[c-1]['t0']+1.2: cards[c]['t0']=cards[c-1]['t0']+1.2
    # frasi 37..44 = lista gonne + intro: slide solo immagine
    return cards
def fixtxt(t):
    for a,b in FIX: t=t.replace(a,b)
    t=t.strip(); t=t[0].upper()+t[1:]
    if t.endswith(';'): t=t[:-1]+'.'
    return t
def nlines(text,width):
    n=1; cur=''
    for w in text.split():
        t=(cur+' '+w).strip()
        if FONT.getlength(t)>width and cur: n+=1; cur=w
        else: cur=t
    return n
def ch(c,cw):
    iw=cw-60-6-6
    if c.get('items'): return sum(nlines(x,iw-34) for x in c['items'])*58+50
    return nlines(c['text'],iw)*58+50
def img_info(n):
    from PIL import Image
    im=Image.open(f'/tmp/lez/img/f{n}.png'); return im.size
def group_slides(cards):
    """raggruppa in slide: lista di dict(cards=[..],img=..,layout=..)"""
    slides=[];i=0
    while i<len(cards):
        c=cards[i]; img=c['img']
        if img=='006':
            # slide solo immagine: assorbe tutte le card con img 006
            j=i
            while j<len(cards) and cards[j]['img']=='006': j+=1
            slides.append(dict(cards=[],img='006',layout='only',t0=cards[i]['t0'],all=cards[i:j])); i=j; continue
        layout='none'
        if img:
            w,h=img_info(img); layout='side' if h>w*1.1 else 'under'
        cw=860 if layout=='side' else 1320
        maxc=3 if layout!='under' else 2
        avail=820 if layout!='under' else 330
        g=[c]; hh=ch(c,cw); j=i+1
        while j<len(cards) and len(g)<maxc and cards[j]['img']==img:
            h2=ch(cards[j],cw)
            if hh+22+h2>avail: break
            if cards[j]['t0']-g[0]['t0']>55: break
            g.append(cards[j]); hh+=22+h2; j+=1
        slides.append(dict(cards=g,img=img,layout=layout,t0=g[0]['t0'])); i=j
    return slides

import html as H
def slide_html(name,title,cards,img,layout,kw,page,dur,toff,tit_small=None):
    """cards: dict text/items, on0,on1 relativi alla slide"""
    def card_html(c,i):
        if c.get('items'):
            body='<ul>'+''.join(f'<li>{H.escape(x)}</li>' for x in c['items'])+'</ul>'
        else: body=H.escape(c['text'])
        return f'<div class="card" id="c{i}" style="position:relative;left:0;width:{CW}px">{body}</div>'
    CW=860 if layout=='side' else 1320
    ch_=''.join(card_html(c,i) for i,c in enumerate(cards))
    imgtag=f'<img id="im" src="file:///tmp/lez/img/g{img}.png">' if img else ''
    if layout=='only': inner=f'<div id="imbox" style="position:absolute;left:60px;top:190px;width:1320px;height:830px;display:flex;align-items:center;justify-content:center">{imgtag}</div>'
    elif layout=='side': inner=f'<div style="position:absolute;left:60px;top:190px;width:1320px;height:830px;display:flex;gap:30px"><div style="width:860px;display:flex;flex-direction:column;gap:22px">{ch_}</div><div id="imbox" style="flex:1;display:flex;align-items:flex-start;justify-content:center">{imgtag}</div></div>'
    elif layout=='under': inner=f'<div style="position:absolute;left:60px;top:190px;width:1320px;height:830px;display:flex;flex-direction:column;gap:22px"><div style="display:flex;flex-direction:column;gap:22px">{ch_}</div><div id="imbox" style="flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:4px">{imgtag}</div></div>'
    else: inner=f'<div style="position:absolute;left:60px;top:190px;width:1320px;display:flex;flex-direction:column;gap:22px">{ch_}</div>'
    kws=''.join(f'<div>{H.escape(k)}</div>' for k in kw)
    body=f'''<div class="k">{H.escape(tit_small or 'IL COSTUME EGEO')}</div><div class="rule"></div><div class="ttl">{H.escape(title)}</div>{inner}
<div id="ring" style="position:absolute;left:1521px;top:112px;width:268px;height:268px;border-radius:50%;border:7px solid #FFE600;background:#fff;box-shadow:0 8px 22px rgba(80,90,110,.3)"></div>
<div class="band" style="top:404px"><b>Prof.ssa Piera Caputi</b><span>{MAT}</span></div>
<div class="kw" style="top:640px"><h4>PAROLE CHIAVE</h4>{kws}</div>
<div class="foot">{MAT} · Pagina {page}</div>'''
    script=f'''const C={json.dumps([[c['on0'],c['on1']] for c in cards])};const DUR={dur};
function render(t){{const still=t<0;
const imb=document.getElementById('im');if(imb){{imb.style.maxWidth='100%';imb.style.maxHeight=(document.getElementById('imbox').clientHeight-8)+'px';imb.style.objectFit='contain';imb.style.borderRadius='10px';imb.style.boxShadow='0 6px 18px rgba(80,90,110,.2)';imb.style.opacity=still?1:ease((t-0.3)/0.5)*(1-ease((t-(DUR-0.25))/0.25));}}
C.forEach((c,i)=>{{const e=document.getElementById('c'+i);if(!e)return;let p=still?1:ease((t-0.15*i-0.1)/0.4)*(1-ease((t-(DUR-0.25))/0.25));
const on=!still&&t>=c[0]&&t<c[1];e.style.opacity=on||still?p:p*0.88;e.style.transform=`translateY(${{still?0:14*(1-ease((t-0.15*i-0.1)/0.4))}}px)`;
e.classList.toggle('on',on);if(!on&&!still)e.style.color='#5B6578';else e.style.color='#0B1530';
if(on&&!e.querySelector('.dot')){{const d=document.createElement('span');d.className='dot';e.insertBefore(d,e.firstChild)}}
if(!on){{const d=e.querySelector('.dot');if(d)d.remove()}}}});}}'''
    extra='.card li{margin:0 0 4px}'
    return eng.write_html(name,body,script,extra)

PIECES=[('D1',0,0,42),('D2a',1,43,113),('D2b',1,114,144),('D2c',1,145,165),('D3',2,166,197),('D4a',3,198,209),('D4b',3,210,218)]
def ranges(s0,s1):
    a=tr[s0]['inizio']-0.15
    b=tr[s1]['fine']+0.35
    if s1+1<len(tr): b=min(b,tr[s1+1]['inizio']-0.05)
    a=max(a,0.0)
    cuts=[]
    for i in range(s0,s1):
        g=tr[i+1]['inizio']-tr[i]['fine']
        if g>1.2 and tr[i]['testo'].strip()[-1:] in '.?!':
            cuts.append((tr[i]['fine']+0.3,tr[i+1]['inizio']-0.3))
    rs=[];cur=a
    for c0,c1 in cuts:
        rs.append((cur,c0)); cur=c1
    rs.append((cur,b))
    return rs,cuts
def mapper(rs):
    def f(t):
        acc=0
        for a,b in rs:
            if t<a: return acc
            if t<=b: return acc+(t-a)
            acc+=b-a
        return acc
    return f
_pagecount={}
def plan():
    out={}
    for name,ai,s0,s1 in PIECES:
        cards=build_cards(ai)
        a=tr[s0]['inizio']-0.2; b=tr[s1]['fine']+0.4
        if name!='D1' and ai==1 or True: pass
        cc=[c for c in cards if a<=c['t0']<b]
        out[name]=group_slides(cc) if name!='D4b' else [dict(layout='only',img='031',cards=[],all=[],t0=0.0)]
    return out
def mkpiece(name,ai,s0,s1,page0,outdir=f'{W}/out'):
    a=ARGS[ai]; rs,cuts=ranges(s0,s1); f=mapper(rs)
    dur=sum(y-x for x,y in rs)
    cards=build_cards(ai)
    lo=tr[s0]['inizio']-0.2; hi=tr[s1]['fine']+0.4
    cc=[c for c in cards if lo<=c['t0']<hi]
    for c in cc: c['pt']=max(f(c['t0']),0.3)
    slides=group_slides(cc)
    if name=='D4b': slides=[dict(layout='only',img='031',cards=[],all=[],t0=0.0)]
    vids=[];pages=[]
    for k,s in enumerate(slides):
        Ts=0.0 if k==0 else max(s['t0'] and f(s['t0'])-0.35,0)
        Te=dur if k+1==len(slides) else max(f(slides[k+1]['t0'])-0.35,0)
        s['Ts']=Ts; s['Te']=Te
    # card windows
    for k,s in enumerate(slides):
        cs=s['cards'] if s['layout']!='only' else s['all']
        arr=[]
        for i,c in enumerate(cs):
            on0=f(c['t0'])-s['Ts']
            on1=(f(cs[i+1]['t0'])-s['Ts']) if i+1<len(cs) else (s['Te']-s['Ts'])
            arr.append(dict(text=c.get('text'),items=c.get('items'),on0=max(on0,0.2),on1=on1))
        if s['layout']=='only': arr=[]
        sd=s['Te']-s['Ts']
        p=slide_html(f'{name}_{k}',a['tit'],arr,s['img'],s['layout'],a['kw'],page0+k,sd,0)
        mp=f'{outdir}/{name}_s{k}.mp4'
        ev=[0]+[x['on0'] for x in arr]+[x['on1'] for x in arr]+[sd-0.3]
        eng.render_scene(p,sd,ev,mp)
        eng.render_scene(p,0,[],f'{outdir}/{name}_s{k}.png',still=-1)
        vids.append(mp)
    lst=f'{outdir}/{name}_bg.txt'; open(lst,'w').write(''.join(f"file '{v}'\n" for v in vids))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',f'{outdir}/{name}_bg.mp4'],check=True)
    # tondo + audio
    n=len(rs)
    fv=''.join(f"[1:v]trim=start={x:.3f}:end={y:.3f},setpts=PTS-STARTPTS,fps=30[v{i}];" for i,(x,y) in enumerate(rs))
    fv+=''.join(f'[v{i}]' for i in range(n))+f"concat=n={n}:v=1:a=0,crop=60:60:781:408,scale=240:240:flags=lanczos,hqdn3d=1.2:1.2:2:2,unsharp=5:5:0.7,eq=contrast=1.06:saturation=1.08,scale=256:256:flags=lanczos,format=rgba[tv];[tv][2:v]alphamerge[tm];[0:v][tm]overlay=1527:118:shortest=1,format=yuv420p[vo];"
    fa=''.join(f"[1:a]atrim=start={x:.3f}:end={y:.3f},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.012,afade=t=out:st={max(0,y-x-0.012):.3f}:d=0.012[a{i}];" for i,(x,y) in enumerate(rs))
    fa+=''.join(f'[a{i}]' for i in range(n))+f"concat=n={n}:v=0:a=1,highpass=f=70,afftdn=nr=6:nf=-45,aformat=channel_layouts=stereo[ao]"
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{outdir}/{name}_bg.mp4','-i',ORIG,'-loop','1','-framerate','30','-i',f'{W}/assets/mask.png','-filter_complex',fv+fa,'-map','[vo]','-map','[ao]','-t',f'{dur:.3f}','-c:v','libx264','-preset','veryfast','-crf','18','-c:a','aac','-b:a','192k','-ar','48000',f'{outdir}/{name}.mp4'],check=True)
    json.dump(dict(rs=rs,cuts=cuts,dur=dur,slides=[dict(Ts=s['Ts'],Te=s['Te'],img=s['img'],layout=s['layout'],cards=[(c.get('text') or ' / '.join(c['items']))[:70] for c in (s['cards'] or s.get('all',[]))],t0=[round(c['t0'],1) for c in (s['cards'] or s.get('all',[]))]) for s in slides]),open(f'{outdir}/{name}.json','w'),ensure_ascii=False,indent=1)
    return dur,len(slides)
