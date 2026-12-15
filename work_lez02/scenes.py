import json,os,subprocess,sys,re,math
sys.path.insert(0,'/home/user/w/prod')
import engine
W='/home/user/w/';O=W+'out/';H=W+'prod/html/';SN='/home/user/Lezioni/kit/suoni/'
VOX=W+'voci/scambio/moda-laboratori-III-IV-lez02/vox/'
pl=json.load(open(W+'prod/plan.json'));TX={x['nome']:x['testo'] for x in json.load(open(W+'testi_old.json'))}
for x in json.load(open(W+'voci/scambio/moda-laboratori-III-IV-lez02/testi_voci.json')):TX[x['nome']]=x['testo']
MAT=pl['MAT'];MB=pl['MAT_B'];FULL=MAT+' · '+MB
FR=30
def fr(t):return round(t*FR)/FR
MISSING=set()
def vdur(n):
    f=VOX+n+'.wav'
    if os.path.exists(f):
        return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    MISSING.add(n);return round(len(TX[n])*0.068+0.4,2)
def seq(names,lead=0.9,gap=0.45):
    t=lead;st=[]
    for n in names:
        d=vdur(n);st.append((n,round(t,3),d));t+=d+gap
    return st,t
def mixwav(out,T,items):
    """items: (file,start_s). voci reali con fade 20/40ms; file mancante -> silenzio"""
    ins=[];fl=[];k=0
    for f,s in items:
        if not os.path.exists(f):continue
        ins+=['-i',f];fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.02,adelay={int(s*1000)}|{int(s*1000)}[a{k}]');k+=1
    if k==0:
        subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',f'{T:.3f}',out],check=True);return
    fc=';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(k))+f'amix=inputs={k}:normalize=0,apad,atrim=0:{T:.3f}[a]'
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',fc,'-map','[a]','-ar','48000',out],check=True)
def scene(name,html,P,steps,T,extra_audio=(),events=None):
    T=fr(T);vid=O+name+'.mp4';wav=O+name+'.wav'
    json.dump({'html':html,'P':P,'T':T},open(O+name+'.spec.json','w'),ensure_ascii=False)
    if not os.path.exists(vid+'.ok'):
        engine.render_scene(H+html,P,T,events if events is not None else [0]+[s[1] for s in steps],vid)
        open(vid+'.ok','w').write('1')
    mixwav(wav,T,[(VOX+n+'.wav',s) for n,s,d in steps]+list(extra_audio))
    return {'name':name,'video':vid,'audio':wav,'dur':T}
PAGES={}
def titolo(a,pg):
    return scene(f'T{a}','blu.html',{'mode':'titolo','kicker':f'ARGOMENTO {a}','title':pl['TIT'][a-1],'materia':FULL,'pagina':pg},[],4.0,[(SN+'titolo.wav',0.0)],events=[0])
def lines_scene(name,kicker,title,names,labels,pg,jingle,T_extra=1.2,mode='lines'):
    st,t=seq(names);T=t+T_extra
    lines=[{'text':lb,'t':s} for lb,(n,s,d) in zip(labels,st)]
    P={'mode':mode,'kicker':kicker,'title':title,'lines':lines,'materia':FULL,'pagina':pg}
    return scene(name,'blu.html',P,st,T,[(SN+jingle,0.0)])
def split1(t,sep):
    i=t.find(sep);return (t[:i].strip(),t[i+len(sep):].strip()) if i>0 else ('',t)
def pillola(a,pg):
    names=[f'SC{a}_{i}' for i in range(1,7) if f'SC{a}_{i}' in TX];labs=[]
    for n in names:
        h,b=split1(TX[n],'. ');labs.append(f'<b>{h}</b> · {b}')
    return lines_scene(f'P{a}','RIPASSO',pl['TIT'][a-1],names,labs,pg,'repaso.wav')
def approf(a,pg):
    t0=TX[f'AN{a}_0'];title=split1(t0,': ')[1].rstrip('.')
    names=[f'AN{a}_{i}' for i in (1,2,3)];st,t=seq([f'AN{a}_0']+names)
    items=[]
    for n,(nn,s,d) in zip(names,st[1:]):
        h,b=split1(TX[n],': ');items.append({'h':h,'tx':b.rstrip('.')+'.','t':s})
    rit=f'RIT_0';
    # ritorno alla prof: voce RIT_0 in fondo
    d=vdur(rit);ts=t;steps=st+[(rit,round(ts,3),d)]
    P={'kicker':'APPROFONDIMENTO','title':title,'items':items,'materia':FULL,'pagina':pg}
    return scene(f'AN{a}','an.html',P,steps,ts+d+1.0,[(SN+'trans.wav',0.0)] if False else [],events=[0]+[s for _,s,_ in st])
def quiz(a,pg):
    q=json.load(open(W+'voci/scambio/moda-laboratori-III-IV-lez02/quiz.json'))[f'Q{a}']
    P={'mode':'card','kicker':'METTITI ALLA PROVA','title':'Quiz','sub':q['title'].split('·')[-1].strip()+' · 5 domande · per continuare serve almeno l\'80%','materia':FULL,'pagina':pg}
    return scene(f'Q{a}','blu.html',P,[],4.5,[(SN+'quiz.wav',0.5)],events=[0])
def glossario(p,pg):
    names=[f'GL{p}_{i}' for i in range(1,9)];st,t=seq([f'GL{p}_0']+names)
    items=[]
    for n,(nn,s,d) in zip(names,st[1:]):
        h,b=split1(TX[n],': ');items.append({'h':h,'tx':b.rstrip('.')+'.','t':s})
    P={'kicker':'GLOSSARIO','title':'Le parole chiave di questa parte','items':items,'cols':2,'materia':FULL,'pagina':pg}
    return scene(f'GLO{p}','an.html',P,st,t+1.2,[(SN+'repaso.wav',0.0)],events=[0]+[s for _,s,_ in st])
def riepilogo(p,names,labels,pg):
    return lines_scene(f'RIE{p}','RIEPILOGO','Gli argomenti di questa parte',names,labels,pg,'repaso.wav')
def verifica(pg):
    names=['VER_0'];st,t=seq(names)
    P={'mode':'card','kicker':'VERIFICA FINALE','title':'Verifica di sbarramento','sub':'12 domande · serve almeno l\'80%: 10 risposte giuste su 12','materia':FULL,'pagina':pg}
    return scene('VER','blu.html',P,st,t+1.2,[(SN+'quiz.wav',0.5)],events=[0])
def spiegone(pg):
    names=[f'RPR2_{i}' for i in range(1,7)];labs=[TX[n] for n in names]
    st,t=seq(['RPR2_0']+names);
    P={'mode':'lines','kicker':'PRIMA DI CONTINUARE','title':'Ripasso della parte precedente','lines':[{'text':l,'t':s} for l,(n,s,d) in zip(labs,st[1:])],'materia':FULL,'pagina':pg}
    return scene('RCP','blu.html',P,st,t+1.2,[(SN+'repaso.wav',0.0)])
