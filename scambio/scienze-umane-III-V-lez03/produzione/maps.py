import sys; sys.path.insert(0,'/home/user/lav/build')
from core import *
import ui, voci
from prof import PAGE
COL={'pesca':('#FFD9C2','#F08A4B'),'cel':('#CFE8FA','#3C9BDC'),'pag':('#FFF3B0','#D9B800'),'men':('#CDEFD9','#3FAE6B'),'lil':('#E3D7F5','#8A63C9')}
LEG=[('pesca','Concetto centrale'),('cel','Date e sequenze'),('pag','Parole chiave'),('men','Esempi e opere'),('lil','Conseguenze')]
def B(id,x,y,w,h,t,c,fs=38,bul=None): return dict(id=id,x=x,y=y,w=w,h=h,t=t,c=c,fs=fs,bul=bul)
def Lb(id,x,y,t): return dict(id=id,x=x,y=y,t=t)
def Ed(id,pts,arrow=True): return dict(id=id,pts=pts,arrow=arrow)
MAPS={}
MAPS[1]=dict(title="Che cos'è l'economia di acquisizione?",
 boxes=[B('C',620,250,680,92,"L'ECONOMIA DI ACQUISIZIONE",'pesca',40),
  B('L',120,470,760,190,"una forma di economia basata sul «prelievo» dei prodotti dalla natura",'pag'),
  B('R',1000,470,800,200,"la prima strategia di sopravvivenza attuata dal genere umano, praticata oggi da un'esigua minoranza",'cel'),
  B('B1',250,860,400,100,"raccolta",'men'),B('B2',760,860,400,100,"caccia",'men'),B('B3',1270,860,400,100,"pesca",'men')],
 labels=[Lb('l1',960,420,"è"),Lb('l2',1150,765,"che si esplica attraverso")],
 edges=[Ed('eA',[(960,342),(960,420),(500,420),(500,470)]),Ed('eB',[(960,420),(1400,420),(1400,470)]),
  Ed('eC',[(500,660),(500,725),(960,725)],False),Ed('eD',[(1400,670),(1400,725),(960,725)],False),Ed('eE',[(960,725),(960,820)],False),
  Ed('eF',[(960,820),(450,820),(450,860)]),Ed('eG',[(960,820),(960,860)]),Ed('eH',[(960,820),(1470,820),(1470,860)])],
 steps=[dict(v=1,show=['C'],act=['C']),dict(v=2,show=['l1','eA','L'],act=['L']),dict(v=3,show=['eB','R'],act=['R']),
        dict(v=4,show=['eC','eD','eE','l2','eF','eG','eH','B1','B2','B3'],act=['B1','B2','B3'])])
MAPS[2]=dict(title="Che cos'è l'allevamento?",
 boxes=[B('C',700,250,520,92,"L'ALLEVAMENTO",'pesca',40),
  B('D',60,450,520,120,"la domesticazione degli animali",'pag',36),B('P',640,450,520,120,"società di pastori",'pag',36),
  B('I',1240,450,300,100,"intensivo",'cel',36),B('X',1570,450,300,100,"estensivo",'cel',36),
  B('DD',60,650,520,320,"",'cel',34,["mutazione genetica di alcune specie","caratteristiche specifiche di alcuni tipi di animali più docili e adattabili"]),
  B('PP',640,650,560,320,"",'cel',34,["stile di vita nomade o seminomade","instabilità","patrilinearità","assenza di stratificazione sociale o autorità centrale"]),
  B('II',1240,650,300,310,"gli animali sono allevati in stalle meccanizzate",'men',34),B('XX',1570,650,300,310,"gli animali sono allevati in grandi spazi aperti",'men',34)],
 labels=[Lb('l1',320,400,"presuppone"),Lb('l2',900,400,"è praticato da"),Lb('l3',1300,400,"oggi può essere"),Lb('l4',320,610,"favorita da"),Lb('l5',900,610,"caratterizzate da")],
 edges=[Ed('e1',[(960,342),(960,400),(320,400),(320,450)]),Ed('e2',[(960,400),(900,400),(900,450)]),Ed('e3',[(960,400),(1390,400),(1390,425),(1390,450)]),Ed('e3b',[(1390,425),(1720,425),(1720,450)]),
  Ed('e4',[(320,570),(320,650)]),Ed('e5',[(900,570),(900,650)]),Ed('e6',[(1390,550),(1390,650)]),Ed('e7',[(1720,550),(1720,650)])],
 steps=[dict(v=1,show=['C'],act=['C']),dict(v=2,show=['l1','e1','D','l4','e4','DD'],act=['D','DD']),dict(v=3,show=['l2','e2','P','l5','e5','PP'],act=['P','PP']),
        dict(v=4,show=['l3','e3','e3b','I','e6','II'],act=['I','II']),dict(v=5,show=['X','e7','XX'],act=['X','XX'])])
MAPS[3]=dict(title="Come è nata e come si è trasformata l'agricoltura?",
 boxes=[B('C',700,250,520,92,"L'AGRICOLTURA",'pesca',40),
  B('R',100,470,480,130,"la Rivoluzione neolitica",'pag'),B('P',100,740,480,220,"il passaggio da un'economia acquisitiva a un'economia produttiva",'cel',36),
  B('M1',690,470,272,290,"all'impiego di nuovi macchinari",'men',34),B('M2',980,470,272,290,"alla scoperta di nuove fonti di energia",'men',34),
  B('M3',1270,470,272,290,"alla ricerca scientifica",'men',34),B('M4',1560,470,272,290,"a una nuova attenzione per l'ambiente",'men',34)],
 labels=[Lb('l1',340,410,"inizia con"),Lb('l2',1261,410,"si è trasformata grazie"),Lb('l3',340,670,"la quale segna")],
 edges=[Ed('e1',[(960,342),(960,410),(340,410),(340,470)]),Ed('e2',[(960,410),(1696,410)],False),
  Ed('e3',[(826,410),(826,470)]),Ed('e3b',[(1116,410),(1116,470)]),Ed('e3c',[(1406,410),(1406,470)]),Ed('e3d',[(1696,410),(1696,470)]),
  Ed('e4',[(340,600),(340,740)])],
 steps=[dict(v=1,show=['C'],act=['C']),dict(v=2,show=['l1','e1','R'],act=['R']),dict(v=3,show=['l3','e4','P'],act=['P']),
        dict(v=4,show=['l2','e2','e3','M1'],act=['M1']),dict(v=5,show=['e3b','M2'],act=['M2']),dict(v=6,show=['e3c','M3'],act=['M3']),dict(v=7,show=['e3d','M4'],act=['M4'])])
MAPS[4]=dict(title="Come si articola la produzione industriale?",
 boxes=[B('C',620,250,680,92,"LA RIVOLUZIONE INDUSTRIALE",'pesca',40),
  B('Q',80,470,420,110,"quattro fasi",'cel'),B('PR',80,690,420,280,"la progressiva introduzione di:",'cel',34,["nuovi macchinari","nuove fonti di energia","nuove tecnologie"]),
  B('CP',600,470,400,110,"conseguenze positive",'lil',36),B('CN',1040,470,400,110,"conseguenze negative",'lil',36),B('NC',1480,470,400,110,"nuove criticità e opportunità",'lil',34),
  B('P1',600,690,400,280,"crescita demografica ed economica, sviluppo sociale e politico",'lil',34),B('P2',1040,690,400,280,"disuguaglianze sociali, rischi ambientali",'lil',34),
  B('P3',1480,690,400,280,"legate alla digitalizzazione e alla diffusione dell'IA, cioè l'intelligenza artificiale",'lil',34)],
 labels=[Lb('l1',290,410,"si articola in"),Lb('l2',1100,410,"presenta"),Lb('l3',290,635,"che prevedono")],
 edges=[Ed('e1',[(960,342),(960,410),(290,410),(290,470)]),Ed('e2',[(960,410),(1240,410),(1240,440),(800,440),(800,470)]),Ed('e2b',[(1240,440),(1240,470)],False),Ed('e2c',[(1240,440),(1680,440),(1680,470)],False),
  Ed('e3',[(290,580),(290,690)]),Ed('e4',[(800,580),(800,690)]),Ed('e5',[(1240,580),(1240,690)]),Ed('e6',[(1680,580),(1680,690)])],
 steps=[dict(v=1,show=['C'],act=['C']),dict(v=2,show=['l1','e1','Q'],act=['Q']),dict(v=3,show=['l3','e3','PR'],act=['PR']),
  dict(v=4,show=['l2','e2','CP','e4','P1'],act=['CP','P1']),dict(v=5,show=['e2b','CN','e5','P2'],act=['CN','P2']),dict(v=6,show=['e2c','NC','e6','P3'],act=['NC','P3'])])
MAPS[5]=dict(title="Quali sono le strategie di adattamento all'ambiente?",
 boxes=[B('C',460,250,1000,100,"STRATEGIE DI ADATTAMENTO ALL'AMBIENTE",'pesca',42),
  B('A',60,500,420,150,"L'ECONOMIA DI ACQUISIZIONE",'pag',36),B('B',540,500,420,150,"L'ALLEVAMENTO",'pag',36),B('G',1020,500,420,150,"L'AGRICOLTURA",'pag',36),B('H',1500,500,380,150,"LA RIVOLUZIONE INDUSTRIALE",'pag',34),
  B('A2',60,740,420,170,"raccolta, caccia e pesca",'men',36),B('B2',540,740,420,170,"domesticazione e società di pastori",'men',34),B('G2',1020,740,420,170,"rivoluzione neolitica e nuovi macchinari",'men',34),B('H2',1500,740,380,170,"quattro fasi: conseguenze positive e negative",'men',34)],
 labels=[],edges=[Ed('e1',[(960,350),(960,430),(270,430),(270,500)]),Ed('e2',[(960,430),(750,430),(750,500)]),Ed('e3',[(960,430),(1230,430),(1230,500)]),Ed('e4',[(960,430),(1690,430),(1690,500)]),
  Ed('f1',[(270,650),(270,740)]),Ed('f2',[(750,650),(750,740)]),Ed('f3',[(1230,650),(1230,740)]),Ed('f4',[(1690,650),(1690,740)])],
 steps=[dict(v=1,show=['C'],act=['C']),dict(v=2,show=['e1','A','f1','A2'],act=['A','A2']),dict(v=3,show=['e2','B','f2','B2'],act=['B','B2']),dict(v=4,show=['e3','G','f3','G2'],act=['G','G2']),dict(v=5,show=['e4','H','f4','H2'],act=['H','H2'])])
JS="""
const E=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
window.draw=function(t){const M=window.SP;
 const at={};M.steps.forEach(s=>{s.show.forEach(id=>{if(!(id in at))at[id]=s.t0});});
 M.boxes.concat(M.labels).forEach(o=>{const e=document.getElementById(o.id);const v=E((t-at[o.id])/.45);e.style.opacity=v;e.style.transform=(o.c?'':'translate(-50%,-50%) ')+'scale('+(.93+.07*v)+')';
   if(o.c){let act=false;M.steps.forEach(s=>{if(s.act.includes(o.id)&&t>=s.t0&&t<s.t1)act=true});
     e.style.background=act?'#FFE600':o.fill;e.style.borderColor=act?'#0B1530':o.line;e.style.boxShadow=act?'0 0 0 6px rgba(255,230,0,.45)':'none';}});
 M.edges.forEach(o=>{const e=document.getElementById(o.id);const len=e.getTotalLength();const v=E((t-(at[o.id]-0.2))/.5);e.style.strokeDasharray=len;e.style.strokeDashoffset=len*(1-v);e.style.opacity=(t>=at[o.id]-0.2)?1:0;
   const h=document.getElementById(o.id+'h');if(h)h.style.opacity=v>.98?1:0;});
}
"""
def render(k,out,fps=15):
    M=MAPS[k]; pre='A%d_M'%k if k<5 else 'MF'
    n=len(M['steps']); t=1.0; ev=[(0,K+'/suoni/trans.wav',-6)]
    for s in M['steps']:
        p,d=voice(f'{pre}{s["v"]}'); s['t0']=round(t,2); s['t1']=round(t+d,2); ev.append((t,p,0)); t+=d+0.55
    total=t-0.55+4.0
    ev.append((total-2.3,K+'/suoni/trans.wav',-6))
    if os.path.exists(out) and os.path.exists(out+'_finale.png'):
        wav=out.replace('.mp4','.wav'); audio_mix(ev,total,wav); return out,wav,total
    h=anim_head(M,k,total)
    svg='<svg style="position:absolute;left:0;top:0" width=1920 height=1080><defs><marker id=ah markerUnits=userSpaceOnUse markerWidth=20 markerHeight=20 refX=18 refY=10 orient=auto><path d="M0,1 L20,10 L0,19 z" fill="#0B1530"/></marker></defs>'
    for o in M['edges']:
        svg+='<polyline id=%s fill=none stroke="#0B1530" stroke-width=4 stroke-linejoin=round points="%s" %s style="opacity:0"/>'%(o['id'],' '.join('%d,%d'%p for p in o['pts']),'marker-end="url(#ah)"' if o['arrow'] else '')
    for o in M['boxes']:
        fill,line=COL[o['c']]; o['fill']=fill; o['line']=line
        inner=(('<div style="font-weight:800">%s</div>'%o['t'] if o['t'] else '') if o.get('bul') else o['t'])
        if o.get('bul'): inner+='<ul style="margin:10px 0 0 30px;font-weight:600">%s</ul>'%''.join('<li style="margin-bottom:8px">%s</li>'%b for b in o['bul'])
        weight=800 if o['id']=='C' else 700
        h+='<div id=%s style="position:absolute;left:%dpx;top:%dpx;width:%dpx;min-height:%dpx;background:%s;border:5px solid %s;border-radius:16px;padding:14px 20px;font-size:%dpx;font-weight:%d;line-height:1.18;display:flex;flex-direction:column;justify-content:center;text-align:%s;opacity:0;%s">%s</div>'%(o['id'],o['x'],o['y'],o['w'],o['h'],fill,line,o['fs'],weight,'left' if o.get('bul') else 'center','',inner)
    for o in M['labels']:
        h+='<div id=%s style="position:absolute;left:%dpx;top:%dpx;transform:translate(-50%%,-50%%);background:#fff;padding:2px 16px;font-size:36px;font-weight:500;color:#0B1530;opacity:0;white-space:nowrap">%s</div>'%(o['id'],o['x'],o['y'],o['t'])
    h=h.replace('<div class=kick>','__SVG__<div class=kick>',1).replace('__SVG__',svg+'</svg>')
    open(out+'.html','w').write(h)
    N=int(round(total*fps)); fr=out+'_f'; shutil.rmtree(fr,ignore_errors=True); os.makedirs(fr)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(args=["--allow-file-access-from-files"]); pg=b.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file://'+out+'.html'); pg.evaluate("document.fonts.ready"); pg.add_script_tag(content=JS); pg.evaluate("s=>{window.SP=s}",M)
        for i in range(N):
            pg.evaluate("t=>draw(t)",i/fps); pg.screenshot(path=f'{fr}/{i+1:05d}.jpg',type='jpeg',quality=92)
        pg.evaluate("t=>draw(t)",total); pg.screenshot(path=out+'_finale.png')
        b.close()
    sh(['ffmpeg','-y','-v','error','-framerate',str(fps),'-i',fr+'/%05d.jpg','-vf','fps=30,format=yuv420p','-frames:v',str(int(round(total*30))),'-c:v','libx264','-preset','veryfast','-crf','17',out]); shutil.rmtree(fr)
    wav=out.replace('.mp4','.wav'); audio_mix(ev,total,wav)
    return out,wav,total
def anim_head(M,k,total):
    h='<!doctype html><meta charset=utf-8><style>%s</style><body>'%ui.CSS+'<img id=logo src="data:image/svg+xml;base64,%s"><div id=hl></div><div id=fl></div>'%ui.LOGO
    h+='<div class=kick>MAPPA CONCETTUALE</div><div class=ttl style="font-size:52px;width:1400px;top:178px">%s</div>'%M['title']
    # legenda in alto a destra
    h+='<div style="position:absolute;right:80px;top:140px;width:360px">'+''.join('<div style="display:flex;align-items:center;gap:12px;margin-bottom:6px;font-size:23px;font-weight:600"><i style="width:30px;height:20px;border-radius:5px;background:%s;border:3px solid %s;display:inline-block"></i>%s</div>'%(COL[c][0],COL[c][1],l) for c,l in LEG)+'</div>'
    pg=PAGE['MAPPA%d'%k] if k<5 else PAGE['MAPPAF']
    h+='<div class=foot style="left:80px">SCIENZE UMANE</div><div class=foot style="right:80px">Pagina %d</div>'%pg
    return h
def piece(k):
    out,wav,total=render(k,f'{TMP}/map{k}.mp4')
    return enc(f'MP{k}',['-i',out],'[0:v]null[v]','v',total,wav)
if __name__=='__main__':
    for a in sys.argv[1:]: print(piece(int(a)))
