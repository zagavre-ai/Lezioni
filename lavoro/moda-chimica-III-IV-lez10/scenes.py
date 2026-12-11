import json,sys,os
sys.path.insert(0,'/work/lez10')
from lib import *
W='/work/lez10'; SND='/home/user/Lezioni/kit/suoni'
def norm(n):
    f=vox(n)
    if not f: return None
    o=f'{W}/s/vn_{n}.wav'
    if not os.path.exists(o):
        sh(['ffmpeg','-v','error','-y','-i',f,'-ar','48000','-ac','1','-af','loudnorm=I=-16:TP=-1.5:LRA=7',o])
    return o
def voice(n,text=None):
    f=norm(n)
    if f: return f,True
    return placeholder(n,text or 'x'),False
def make_scene(name,html,data,tot,events,fade='white',final_hold=None,reuse=True):
    """events: [(file,start_s,gain_db)] ; rende html con data -> mp4 con audio. Ritorna dict."""
    out=f'{W}/s/{name}.mp4'
    key=json.dumps([data,tot,[(os.path.basename(e[0]),round(e[1],2)) for e in events],os.path.getmtime(html) if os.path.exists(html) else 0],ensure_ascii=False,sort_keys=True)
    import hashlib; h=hashlib.md5(key.encode()).hexdigest()
    if reuse and os.path.exists(out) and os.path.exists(out+'.'+h): return dict(mp4=out,dur=dur(out))
    shoot(html,tot,f'{W}/s/{name}_v.mp4',js='init('+json.dumps(data,ensure_ascii=False)+')')
    ins=[];fl=[]
    for k,(f,st,g) in enumerate(events):
        ins+=['-i',f]; ms=int(st*1000)
        fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=mono,afade=t=in:d=0.03,volume={g}dB,adelay={ms}[a{k}]')
    n=len(events)
    if n:
        fc=';'.join(fl)+';'+''.join(f'[a{k}]' for k in range(n))+f'amix=inputs={n}:normalize=0,apad=whole_dur={tot},atrim=0:{tot},afade=t=out:st={tot-0.05:.3f}:d=0.05[a]'
    else: fc=f'anullsrc=r=48000:cl=mono,atrim=0:{tot}[a]'
    col='white' if fade=='white' else '0x0B1530'
    cmd=['ffmpeg','-v','error','-y']+ins+['-i',f'{W}/s/{name}_v.mp4','-filter_complex',fc+f';[{n}:v]fade=t=in:st=0:d=0.3:color={col},fade=t=out:st={tot-0.3:.3f}:d=0.3:color={col}[v]','-map','[v]','-map','[a]','-t',f'{tot:.3f}','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000',out]
    r=sh(cmd)
    if r.returncode: print(r.stderr[-600:]); raise SystemExit
    os.remove(f'{W}/s/{name}_v.mp4')
    for x in glob.glob(out+'.*'): os.remove(x)
    open(out+'.'+h,'w').write('1')
    return dict(mp4=out,dur=dur(out))
TR=SND+'/trans.wav'; TIT=SND+'/titolo.wav'; REP=SND+'/repaso.wav'; QUIZ=SND+'/quiz.wav'
MAT='CHIMICA APPLICATA E NOBILITAZIONE DEI MATERIALI PER I PRODOTTI DELLA MODA'
def sentences(n):
    d=json.load(open('/work/voci/scambio/moda-chimica-III-IV-lez10/testi_voci.json')); 
    return d.get(n)
def title_scene(n,titolo):
    return make_scene(f'tit{n}',W+'/blue.html',{'label':f'ARGOMENTO {n}','title':titolo,'foot':MAT},4.2,[(TIT,0.3,0)],fade='blue')
def quiz_scene(n,label='METTITI ALLA PROVA',titolo=None):
    return make_scene(f'quiz{n}',W+'/blue.html',{'label':label,'title':titolo or f'Quiz · argomento {n}','foot':MAT+' · serve almeno l’80% per continuare'},5.3,[(QUIZ,0.5,0)],fade='blue')
def lines_scene(name,label,title,vname,sents,html_lines,jingle=REP,lead=3.7,hold=1.5,fade='blue',text_for_ph=None):
    f,real=voice(vname,' '.join(sents))
    st,D=sent_times(f,sents)
    lines=[{'html':h,'t':lead+st[i]} for i,h in enumerate(html_lines) if h]
    tot=lead+D+hold
    ev=[(f,lead,0)]+([(jingle,0.2,0)] if jingle else [])
    r=make_scene(name,W+'/blue.html',{'label':label,'title':title,'lines':lines,'foot':MAT},tot,ev,fade=fade)
    r['real']=real; return r
def sent_split(t): return [s for s in re.split(r'(?<=[.?!])\s+',t.strip()) if s]
def new_text(n):
    for d in json.load(open('/work/voci/scambio/moda-chimica-III-IV-lez10/testi_voci_2.json')):
        if d['nome']==n: return d['testo']
def appro_scene(k,page,q,img=None):
    n=f'A{k}'; txt=new_text(n); ss=sent_split(txt)
    f,real=voice(n,txt)
    st,D=sent_times(f,ss) if real else ([D_*i/len(ss) for D_ in [len(txt.split())/2.6+0.8] for i in range(len(ss))],len(txt.split())/2.6+0.8)
    lead=1.8; cards=[{'html':s,'t':lead+st[i]} for i,s in enumerate(ss)]
    tot=lead+D+2.4
    d={'label':'APPROFONDIMENTO','q':q,'cards':cards,'page':page,'img':img}
    r=make_scene(f'app{k}',W+'/appro.html',d,tot,[(TR,0,0),(f,lead,0),(TR,tot-2.1,0)])
    r['real']=real; return r
