import sys; sys.path.insert(0,'/tmp/claude-0/s/185325064225/scratchpad/w/b')
from kore import *
import math
def est_h(txt,w,fs,pad=36,lh=1.3):
    cpl=max(8,int((w-60)/(fs*0.46))); lines=sum(max(1,math.ceil(len(p)/cpl)) for p in txt.split('\n')); return int(lines*fs*lh+pad)
def run_scene(br,tpl,data,events,total,name,items,fadecol,full=False,anim=0.5):
    vid=f'{W}/s/{name}_v.mp4'
    render(br,B+'/'+tpl,data,events,total,vid,anim=anim,full=full)
    mix(items,total,f'{W}/s/{name}_a')
    out=finish(vid,f'{W}/s/{name}_a.wav',name,total,fadecol)
    os.remove(vid); os.remove(f'{W}/s/{name}_a.wav'); return out
def lines_layout(texts,x=80,y0=250,w=1760,fs=44,gap=22):
    out=[];y=y0
    for t in texts:
        h=est_h(t,w-84,fs,pad=34); out.append((x,y,w,h)); y+=h+gap
    return out
# ---------------- scene
def scene_cover(br):
    v=V('INTRO'); lead=1.8; total=lead+v['dur']+1.6
    d={'kind':'cover','label':'Videolezione','title':TITLE,'sub':MAT,'lines':TOPICS,'img':img('IMG_COPERTINA'),'t0':0.6}
    return run_scene(br,'tpl_dark.html',d,[],total,'cover',[(SU+'/trans.wav',0,-6),(v['path'],lead,0)],'0x0B1530',full=True),total
def scene_args(br):
    v=V('ARG'); lead=1.2; total=lead+v['dur']+1.6
    keys=['primo','secondo','terzo','quarto','quinto','sesto','settimo']
    ts=[tkey(v,k,default=lead*0+ 1+ i*(v['dur']/7)) for i,k in enumerate(keys)]
    lay=lines_layout(TOPICS,y0=240,fs=44)
    items=[]
    for i,(x,y,w,h) in enumerate(lay):
        on=lead+ts[i]-0.2; off=(lead+ts[i+1]-0.2) if i<6 else lead+v['dur']
        items.append({'x':x,'y':y,'w':w,'html':TOPICS[i],'show':0.4+i*0.12,'on':on,'off':off})
    d={'kind':'lines','label':'In questa lezione','title':'Gli argomenti','items':items,'fs':44,'t0':0.2}
    return run_scene(br,'tpl_dark.html',d,[],total,'args',[(SU+'/trans.wav',0,-6),(v['path'],lead,0)],'0x0B1530',full=True),total
def scene_title(br,k):
    d={'kind':'title','label':'Argomento','title':TOPICS[k-1],'t0':2.0}
    total=5.0
    return run_scene(br,'tpl_dark.html',d,[],total,f'title{k}',[(SU+'/trans.wav',0,-6),(SU+'/titolo.wav',2.0,-3)],'0x0B1530',full=True),total
def scene_quiz(br,k,name=None,label='Quiz',sub='5 domande · per continuare serve almeno l\'80%'):
    d={'kind':'title','label':label,'title':(TOPICS[k-1] if k else name),'sub':sub,'t0':0.2}
    total=3.0
    return run_scene(br,'tpl_dark.html',d,[],total,f'quiz{k}' if k else 'verifica',[(SU+'/quiz.wav',0.5,-3,1.5)],'0x0B1530',full=True),total
def scene_pill(br,k):
    v=V(f'R{k}'); lines=PIL[k]; lead=2.3; total=lead+v['dur']+1.8
    # istanti: frasi della voce dopo «Ripassiamo.»
    sents=[s.strip() for s in re.split(r'(?<=[.!?])\s+',TV[f'R{k}'])][1:]
    assert len(sents)==len(lines),(k,len(sents),len(lines))
    nw=[len(s.split()) for s in sents]; cum=0; ts=[]
    allw=v['words']; first=1 if norm(allw[0][1]).startswith('ripass') else 0
    tot=sum(nw); body=allw[first:]
    for n in nw:
        j=min(len(body)-1,int(round(cum/tot*len(body)))); ts.append(body[j][0]); cum+=n
    lay=lines_layout(lines,y0=250,fs=44)
    items=[]
    for i,(x,y,w,h) in enumerate(lay):
        on=lead+ts[i]-0.15; off=(lead+ts[i+1]-0.15) if i+1<len(ts) else lead+v['dur']
        items.append({'x':x,'y':y,'w':w,'html':lines[i],'show':lead-1.0+i*0.15,'on':on,'off':off})
    d={'kind':'lines','label':'Ripasso','title':TOPICS[k-1],'items':items,'fs':44,'t0':0.2}
    return run_scene(br,'tpl_dark.html',d,[],total,f'pill{k}',[(SU+'/repaso.wav',0,-3,1.6),(v['path'],lead,0)],'0x0B1530',full=True),total
def scene_app(br,k,page):
    v=V(f'A{k}'); a=APP[k]; lead=1.7; total=lead+v['dur']+1.4
    ims=[img(x) for x in a['imgs']]
    from PIL import Image
    sizes=[Image.open(p).size for p in ims]; port=sizes[0][0]<sizes[0][1]
    imgs=[]
    if len(ims)==1:
        if port: imgs=[{'src':ims[0],'x':60,'y':190,'w':640,'h':810}]; cx,cw=760,1100
        else: imgs=[{'src':ims[0],'x':60,'y':190,'w':1040,'h':810}]; cx,cw=1160,700
    else:
        imgs=[{'src':ims[0],'x':60,'y':190,'w':1040,'h':395},{'src':ims[1],'x':60,'y':605,'w':1040,'h':395}]; cx,cw=1160,700
    caps=[];y=220
    ts=[tkey(v,c[1],default=1+i*v['dur']/len(a['caps'])) for i,c in enumerate(a['caps'])]
    # monotone
    for i in range(1,len(ts)):
        if ts[i]<=ts[i-1]: ts[i]=ts[i-1]+0.8
    for i,(txt,key) in enumerate(a['caps']):
        h=est_h(txt,cw,40,pad=36); on=lead+ts[i]-0.2; off=(lead+ts[i+1]-0.2) if i+1<len(ts) else lead+v['dur']
        caps.append({'html':txt,'x':cx,'y':y,'w':cw,'show':0.6+i*0.15,'on':on,'off':off}); y+=h+26
    d={'kicker':'Approfondimento','title':TOPICS[k-1],'foot':f'{MAT} · Pagina {page}','imgs':imgs,'caps':caps,'dur':total}
    return run_scene(br,'tpl_appr.html',d,[],total,f'app{k}',[(SU+'/trans.wav',0,-6),(v['path'],lead,0)],'white',full=True),total
def scene_map(br,k,page):
    M=MAPS[k]; v=V(f'M{k}'); lead=1.7; total=lead+v['dur']+0.8+4.0
    nodes=[];t_after=0
    for (id_,kind,text,par,cx,top,w,key,conn) in M['nodes']:
        t=tkey(v,key,after=t_after,default=None)
        if t is None: t=t_after+1.0
        t_after=t+0.3; nodes.append({'id':id_,'kind':kind,'text':text,'parent':par,'cx':cx,'top':top,'w':w,'conn':conn,'on':lead+t-0.25})
    for i,n in enumerate(nodes): n['off']=nodes[i+1]['on'] if i+1<len(nodes) else lead+v['dur']+0.3
    nodes[0]['on']=lead+0.0
    d={'kicker':'Mappa · '+TITLE,'q':M['q'],'foot':f'{MAT} · Pagina {page}','nodes':nodes}
    out=run_scene(br,'tpl_map.html',d,[n['on'] for n in nodes]+[n['off'] for n in nodes],total,f'map{k}',[(SU+'/trans.wav',0,-6),(v['path'],lead,0)],'white',anim=0.5)
    # fotogramma finale della mappa (per spiegone e PDF mappe)
    br.pg.evaluate(f'render({total-1})'); br.pg.screenshot(path=f'{W}/s/map{k}_final.png')
    return out,total
