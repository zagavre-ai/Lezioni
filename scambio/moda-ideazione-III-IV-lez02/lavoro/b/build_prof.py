import sys,re,json,os,glob; sys.path.insert(0,'/tmp/claude-0/s/185325064225/scratchpad/w/b')
from lib import *
PIECES=json.load(open(W+'/pieces.json')); AL=json.load(open(W+'/align.json'))
MAT='Ideazione, progettazione e industrializzazione dei prodotti di moda'
TOP=[
 ("Introduzione: storia dell'Egitto",["Dono del Nilo","Antico Regno","Medio Regno","Nuovo Regno","Conquista romana"]),
 ("La civiltà egizia: società, tessuti e colori",["Piramide sociale","Lino","Lana impura","Telai","Significato dei colori"]),
 ("L'abbigliamento maschile",["Perizoma","Skentis o shendit","Coda cerimoniale","Kalasiris","Visir e sacerdoti"]),
 ("L'abbigliamento femminile",["Padrona della casa","Kalasiris fasciante","Rete di perline","Doppia veste","Maniche a pipistrello"]),
 ("Calzature, gioielli e cura del corpo",["Tab-tebs","Hosokh e menat","Ureo","Rasatura e parrucche","Khol e udjat"]),
 ("Il costume reale e i ruoli sociali",["Tutankhamon","Ankhesenamon","Corona atef","Kalasiris ampia","Visir"]),
 ("L'evoluzione delle vesti",["Periodo predinastico","Skentis a campana","Kherouef","Papiro di Hunefer","Doppia veste"]),
 ("Copricapi, parrucche, insegne e moda di oggi",["Klaft e nemes","Parrucche","Amuleti","Hedjet, deshret, pschent","Cartella colori"]),
]
TERMS=['skentis','shendit','kalasiris','hosokh','menat','klaft','nemes','ureo','uraeus','khol','natron','suabu','udjat','udiat','pschent','lino','tab-tebs','perizoma','hedjet','deshret','kheperesh']
def clean(u):
    t=u['t'].strip()
    if u['k']=='b':
        t=t[0].upper()+t[1:]
        if t.endswith(';'): t=t[:-1]+'.'
    t=re.sub(r'(\d)\.(\d\d)\s*metri',r'\1,\2 metri',t)
    t=t.replace('a.C.','a.C. (avanti Cristo)')
    t=t.replace('henné','hennè') if False else t
    h=t.replace('&','&amp;').replace('<','&lt;')
    h=re.sub(r'\b('+'|'.join(TERMS)+r')\b',lambda m:'<b>'+m.group(1)+'</b>',h,flags=re.I)
    return h,t
def nt(piece,t):
    rem=sum(min(max(t-r0,0),r1-r0) for r0,r1 in piece['removed'])
    return t-piece['a']-rem
def groups_for(k,br,units):
    P=PIECES[k]; L=P['b']-P['a']-sum(r1-r0 for r0,r1 in P['removed'])
    cards=[]
    for u in units:
        h,t=clean(u); cards.append({'u':u,'html':h,'on':max(0,nt(P,u['t0'])-0.25)})
    # gruppi: max 3 card, altezza <= 800
    # misura
    br.pg.goto('file://'+B+'/tpl_prof.html'); br.pg.wait_for_timeout(200)
    out=[];i=0
    while i<len(cards):
        g=[cards[i]];i+=1
        while i<len(cards) and len(g)<3:
            g2=g+[cards[i]]
            hs=br.pg.evaluate('([t,w,f])=>measure(t,w,f)',[[c['html'] for c in g2],1250,40])
            if sum(hs)+26*(len(hs)-1)<=800 and (cards[i]['on']-g2[0]['on'])<80: g=g2;i+=1
            else: break
        out.append(g)
    return out,L
def render_piece(k,pagestart):
    P=PIECES[k]; units=[a for a in AL if P['a']-0.5<=a['t0']<P['b']-0.3 and a['p']>1 and (a['score']>=2.0 or (a['t'].endswith(':') and a['score']>=0.5))]
    # card piu' brevi di 3 parole escluse
    units=[u for u in units if len(u['t'].split())>=3]
    title,kw=TOP[k]; page=pagestart; clips=[]
    with Br() as br:
        groups,L=groups_for(k,br,units)
        imgs_by_page={}
        for f in sorted(glob.glob(W+'/img2/s*.png')):
            m=re.match(r's(\d+)_',os.path.basename(f)); imgs_by_page.setdefault(int(m.group(1)),[]).append(f)
        shown=set(); cur_imgs=None;cur_pg=None
        for gi,g in enumerate(groups):
            s0=0 if gi==0 else g[0]['on']
            s1=L if gi==len(groups)-1 else groups[gi+1][0]['on']
            pg=g[0]['u']['p']
            ims=[]
            if pg in imgs_by_page and pg not in shown: ims=imgs_by_page[pg]; shown.add(pg); cur_imgs=ims; cur_pg=pg
            elif pg==cur_pg: ims=cur_imgs
            has=bool(ims); cw=760 if has else 1250
            fs=40
            hs=br.pg.evaluate('([t,w,f])=>measure(t,w,f)',[[c['html'] for c in g],cw,fs])
            while sum(hs)+26*(len(hs)-1)>800 and fs>30:
                fs-=2; hs=br.pg.evaluate('([t,w,f])=>measure(t,w,f)',[[c['html'] for c in g],cw,fs])
            top=190;cards=[]
            for j,c in enumerate(g):
                on=c['on']-s0; off=(g[j+1]['on']-s0) if j+1<len(g) else (s1-s0)+1
                cards.append({'html':c['html'],'top':top,'on':max(on,0.0),'off':off}); top+=hs[j]+26
            images=[]
            if has:
                n=len(ims); H=800
                from PIL import Image
                tot=[Image.open(f).size for f in ims]
                hh=min(H//n-16,640)
                y=190+ (H-(hh*n+16*(n-1)))//2
                for f,(iw,ih) in zip(ims,tot):
                    ww=int(min(580,hh*iw/ih+0)); hq=int(min(hh,580*ih/iw))
                    images.append({'src':f,'x':860+(580-ww)//2,'y':y,'w':ww,'h':hq}); y+=hq+16
            data={'kicker':'Il costume egiziano','title':title,'foot':f'{MAT} · Pagina {page}','tx':1670,'ty':170,'kw':kw,'cards':cards,'cw':cw,'fs':fs,'images':images,'first':gi==0}
            dur_g=s1-s0
            ev=[0]+[c['on'] for c in cards]
            out=f'{W}/sl_{k}_{gi:02d}.mp4'
            render(br,B+'/tpl_prof.html',data,ev,dur_g,out)
            clips.append((out,dur_g,page,g[0]['u']['i'],len(g),round(dur_g,1))); page+=1
    json.dump(clips,open(f'{W}/clips_{k}.json','w'))
    return clips,page
if __name__=='__main__':
    k=int(sys.argv[1]); ps=int(sys.argv[2]) if len(sys.argv)>2 else 1
    c,p=render_piece(k,ps); print(k,len(c),'slide, prossima pagina',p); print([x[5] for x in c])
