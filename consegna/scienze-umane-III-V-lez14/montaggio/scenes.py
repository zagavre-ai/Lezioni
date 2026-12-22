from prof import *
import lib, lib2
from lib2 import *
Q=json.load(open(B+'quiz_argomenti.json'))
TITLE="L'industria culturale e la comunicazione di massa"
ARGS=["L'industria culturale e le sue origini","Dalla stampa popolare al cinema e alla musica","Il Novecento: la cultura di massa e le teorie","L'era digitale e i nuovi media"]
LEAD=1.3; TAIL=0.7
def tag(vn): return 'R' if voice(vn)[2] else 'P'
def states_from(times,builder,D,name):
    """times: istanti di inizio di ogni passo k=1..n ; stato 0 prima"""
    pts=[0]+list(times)+[D]; out=[]
    for k in range(len(times)+1):
        d=pts[k+1]-pts[k]
        if d<=0.001: continue
        out.append((png(builder(k),'%s_%d'%(name,k)),d))
    return out
def voiced(name,vn,groups,builder,jingle=None,lead=LEAD,tail=TAIL,trans=True,extra_tail=0):
    p,d,real=voice(vn); tms,end=sent_times(vn,groups,lead)
    # i gruppi: il primo gruppo (k=0) può essere "intro": groups lista di n frasi per passo; k=0 = prima del primo passo
    D=lead+d+tail+extra_tail
    steps=tms[1:] if False else tms
    cname='%s_%s'%(name,tag(vn))
    st=states_from(tms[1:],builder,D,cname) if False else None
    return cname,p,D,tms
def scene_items(name,vn,groups,builder,lead=LEAD,tail=TAIL,trans=True,jingles=(),extra_tail=0,first_is_intro=False):
    p,d,real=voice(vn); tms,_=sent_times(vn,groups,lead); D=lead+d+tail+extra_tail
    cname='%s_%s'%(name,tag(vn))
    # passo k (1..n) inizia a tms[k-1]; se first_is_intro, il gruppo 0 non aggiunge item (k resta 0)
    if first_is_intro: starts=tms[1:]
    else: starts=tms
    st=states_from(starts,builder,D,cname)
    return render_overlay(cname,st,D,voices=[(p,lead)],jingles=jingles,trans=trans)
def approf(n,vn,title,groups):
    # groups: [(n_frasi, testo)]
    items=[t for _,t in groups]
    f=lambda k: lib2.bullets(title,'APPROFONDIMENTO',items,k,fs=44,lh=60,y0=330)
    return scene_items('AP_'+vn,vn,[g for g,_ in groups],f)
def pillola(vn,title,groups):
    items=[t for _,t in groups]
    f=lambda k: lib2.bullets(title,'RIPASSO',items,k,fs=46,lh=62,y0=340)
    return scene_items('PI_'+vn,vn,[g for g,_ in groups],f,lead=3.7,trans=False,jingles=[(KIT+'suoni/repaso.wav',0.2,-6)])
def mappa(name,vn,M,chunks,steps):
    """chunks: lista di (testo_chunk, set_da_mostrare, cur); la voce è proporzionale ai caratteri"""
    full=VT[vn]; assert ' '.join(c[0] for c in chunks)==full,(vn,' '.join(c[0] for c in chunks)[:80])
    p,d,real=voice(vn); lead=LEAD; cum=0; st=[]; shown=set()
    for i,(t,add,cur) in enumerate(chunks):
        shown|=add; a=lead+vtime(vn,cum); cum+=len(t)+1; b=lead+(vtime(vn,cum) if i<len(chunks)-1 else d)
        if i==0: a=0
        st.append((png(mapimg(M,set(shown),cur).convert('RGB'),'%s_%d'%(name,i)),b-a))
    st.append((png(mapimg(M,set(shown),None).convert('RGB'),'%s_full'%name),0.7+4.0))
    D=sum(x for _,x in st)
    cname='%s_%s'%(name,tag(vn))
    o=OUT+cname+'.mp4'
    if os.path.exists(o): return o
    lst=B+'png/%s.txt'%cname; concat_list(st,lst)
    cmd=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-i',KIT+'suoni/trans.wav','-i',p,'-i',KIT+'suoni/titolo.wav']
    items=[(1,0,-8,'trans'),(2,lead,gain_for(p),'voce'),(3,D-4.0+0.9,-10,'j')]
    fg='[0:v]fps=30,fade=t=in:d=0.3,fade=t=out:st=%.3f:d=0.3,tpad=stop_mode=clone:stop_duration=0.6,format=yuv420p[v];'%(D-0.3)+audio_graph(items,D,0)
    sh(cmd+['-filter_complex',fg,'-map','[v]','-map','[aout]',]+tailopt(D)+ENC+[o]); return o
def maprow(M,ids_edges): return ids_edges
