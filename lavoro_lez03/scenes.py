import sys,os,json,subprocess
sys.path.insert(0,'/home/user/w/b')
import scn,vsync
from screen import TXT,scr
B='/home/user/w/b';H=B+'/html/';VOX=B+'/vox/';SND=B+'/snd/';CL=B+'/clips/'
MAT='Chimica applicata e nobilitazione dei materiali per i prodotti della moda'
INFO={}
def vox_ok(n): return os.path.exists(f'{VOX}{n}.wav')
def faded(n):
    f=f'{VOX}{n}_f.wav'
    if not os.path.exists(f) or os.path.getmtime(f)<os.path.getmtime(f'{VOX}{n}.wav'):
        d=scn.vdur(n)
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'{VOX}{n}.wav','-af',f'afade=t=in:d=0.03,afade=t=out:st={d-0.03:.3f}:d=0.03','-ar','48000',f],check=True)
    return f
def timing(voice,lead):
    sents=TXT[voice]
    if vox_ok(voice):
        st=vsync.sync(voice,sents);d=scn.vdur(voice)
        steps=[(lead+st[i],(st[i+1] if i+1<len(st) else d)-st[i]) for i in range(len(st))]
        return steps,d,True
    t=0;steps=[]
    for s in sents:
        du=max(1.5,len(s)*0.068);steps.append((lead+t,du));t+=du+0.5
    return steps,t,False
def S(name,html,data,voice=None,lead=0.8,tail=1.2,jing=None,jt=0.0,tot=None):
    out=CL+name+'.mkv'
    steps=[];aud=[];real=True;vd=0
    if voice:
        steps,vd,real=timing(voice,lead)
        if real: aud.append((faded(voice),lead,0))
    if jing: aud.append((SND+jing,jt,-6 if jing!='quiz.wav' else -4))
    tot=tot or (lead+vd+tail)
    tot=round(tot*30)/30
    scn.render_scene(H+html,data,steps,tot,out,audio=aud)
    INFO[name]={'dur':tot,'voice':voice,'real':real}
    json.dump(INFO[name],open(CL+name+'.json','w'))
    print(name,round(tot,1),'voce vera' if real else 'SEGNAPOSTO',flush=True)
    return steps
if __name__=='__main__':
    which=sys.argv[1:]
    M=json.load(open(B+'/maps.json'))
    def lines_pill(v): s=scr(v);return [{'t':x,'h':0,'s':i+1} for i,x in enumerate(s[1:])]
    for w in which:
        if w.startswith('TI'):
            k=int(w[2:]);titles={1:'Origine, ciclo vitale e struttura della seta',2:'Le proprietà della seta',3:'Produzione industriale e finissaggio',4:'Classificazioni, analisi e manutenzione'}
            S(w,'titolo.html',{'kicker':'ARGOMENTO %d'%k,'title':titles[k],'sub':MAT},jing='titolo.wav',tot=3.6)
        elif w in ('COP','COP2'):
            ar=['Origine, ciclo vitale e struttura della seta','Le proprietà della seta','Produzione industriale e finissaggio','Classificazioni, analisi e manutenzione']
            d={'kicker':MAT,'title':'Seta','args':ar}
            if w=='COP': S(w,'copertina.html',d,voice='INTRO',lead=0.8,tail=1.0)
            else:
                d['off']=30;d['strip']=True;S(w,'copertina.html',d,tot=18.75)
        elif w=='CI':
            S(w,'titolo.html',{'kicker':'ULTIMO PASSO','title':'Compiti','sub':'Da svolgere e consegnare nel quaderno dei compiti'},jing='titolo.wav',tot=3.6)
        elif w.startswith('AN'):
            k=int(w[2:]);ttl={1:'Il filamento della seta',2:'Le proprietà esteriori',3:'Le proprietà meccaniche e chimiche',4:'Dal bozzolo alla seta sgommata',5:'Come si classifica la seta'}[k]
            imgs=json.load(open(B+'/imgs_%s.json'%w)) if os.path.exists(B+'/imgs_%s.json'%w) else []
            S(w,'an.html',{'title':ttl,'texts':scr(w),'imgs':imgs,'ph':not imgs,'foot':MAT,'kick':'APPROFONDIMENTO'},voice=w,tail=1.5)
        elif w.startswith('LS'):
            S(w,'an.html',{'title':'Lo sapevi?','texts':scr(w),'imgs':[],'ph':False,'wide':True,'foot':MAT,'kick':'CURIOSITÀ'},voice=w,tail=1.5)
        elif w.startswith('MAP'):
            d=M[w[3:]];d=dict(d);d['foot']=MAT
            S(w,'mappa.html',d,voice=w,lead=1.0,tail=4.0)
        elif w.startswith('PIL'):
            s=scr(w);S(w,'pill.html',{'kicker':'RIPASSO','title':s[0].rstrip('.'),'lines':lines_pill(w)},voice=w,lead=3.3,tail=1.5,jing='repaso.wav')
        elif w.startswith('Q') and len(w)==2:
            S(w,'quiz.html',{'kicker':'QUIZ','sub':'5 domande sull\'argomento appena visto','rule':'Per continuare serve almeno l\'80% di risposte giuste'},jing='quiz.wav',jt=0.5,tot=4.2)
        elif w=='VER':
            S(w,'quiz.html',{'kicker':'VERIFICA FINALE','sub':'Nove domande su tutta la lezione','rule':'Per superare la verifica serve almeno l\'80% di risposte giuste'},jing='quiz.wav',jt=0.5,tot=4.2)
        elif w=='GL1':
            it=[x.split(': ',1) for x in scr('GL1')[1:]]
            S(w,'glos.html',{'items':it,'foot':MAT},voice=w,lead=0.8,tail=1.5)
        elif w=='RF1':
            s=scr(w);S(w,'pill.html',{'kicker':'RIPASSO FINALE','title':'Ricapitoliamo la lezione','lines':[{'t':x,'h':0,'s':i+1} for i,x in enumerate(s[1:])],'small':38},voice=w,lead=3.3,tail=1.5,jing='repaso.wav')
        elif w=='MF':
            d=json.load(open(B+'/mapf.json'));d['foot']=MAT
            S(w,'mappa.html',d,voice=w,lead=1.0,tail=4.0)
        elif w=='SPIEGONE':
            imgs=json.load(open(B+'/imgs_SP.json')) if os.path.exists(B+'/imgs_SP.json') else []
            S(w,'an.html',{'title':'Ripasso della Parte precedente','texts':scr(w),'imgs':imgs,'ph':not imgs,'foot':MAT,'kick':'RIPASSO DELLA PARTE PRECEDENTE'},voice=w,lead=2.5,tail=1.5,jing='repaso.wav')
        elif w=='COMPITI':
            S(w,'an.html',{'title':'Compiti','texts':scr(w),'imgs':[],'ph':False,'wide':True,'foot':MAT,'kick':'COMPITI'},voice=w,lead=0.8,tail=2.0)
