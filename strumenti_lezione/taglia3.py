import json,subprocess,os,sys
S=json.load(open('sil.json'));tr=json.load(open('/tmp/claude-0/w/t/tr.json'))
os.makedirs('pz',exist_ok=True)
def near(t,mx=1.0):
    c=[(abs((a+b)/2-t),a,b) for a,b in S if abs((a+b)/2-t)<mx or a<=t<=b]
    return min(c)[1:] if c else None
def sil_after(t):  # silenzio che contiene o segue t entro 1.2s
    c=[(a,b) for a,b in S if b>t-0.05 and a<t+1.2]
    return c[0] if c else None
FILL={'yeah.','um','u','yeah','um.','u.'}
fill=[(s['inizio'],s['fine']) for s in tr if s['testo'].strip().lower() in FILL]
# pezzi: nome, argomento, [(inizio_primaParola, fine_ultimaParola)], rimozioni
P=[('INTRO',0,0.9,176.07,[]),
 ('T1a',1,177.13,451.2,[]),('T1b',1,452.55,615.0,[]),
 ('T2a',2,615.24,660.67,[]),('T2b',2,936.55,981.19,[]),
 ('T3a',3,666.5,764.51,[(748.0,750.6)]),('T3b',3,982.41,1088.0,[]),
 ('T4a',4,765.57,926.18,[]),('T4b',4,1088.84,1132.96,[]),('T4c',4,1134.09,1228.8,[])]
def atoms(a,b,rem):
    # inizio: 0.15 s prima della prima parola, dentro il silenzio; fine: dentro il silenzio dopo l'ultima parola
    s0=max(0,a-0.15)
    sl=sil_after(b); e0=min(sl[0]+0.35,(sl[0]+sl[1])/2) if sl and sl[0]>=b-0.4 else b+0.25
    cuts=[]  # intervalli da togliere
    for (x,y) in rem+[f for f in fill if a<f[0]<b]:
        n1=near(x-0.1) ; n2=near(y+0.1)
        if n1 and n2: cuts.append((min(n1[1],n1[0]+0.2+0.0)+0.0 if False else n1[0]+0.2, max(n2[0],n2[1]-0.2)))
    for (x,y) in S:
        if y-x>2.5 and s0<x and y<e0: cuts.append((x+0.5,y-0.5))
    cuts=sorted(c for c in cuts if c[1]>c[0]+0.05)
    out=[];cur=s0
    for x,y in cuts:
        if x>cur: out.append((cur,x)); cur=y
        else: cur=max(cur,y)
    out.append((cur,e0)); return out
res={}
for nome,arg,a,b,rem in P:
    at=atoms(a,b,rem); res[nome]={'arg':arg,'atomi':at,'durata':sum(y-x for x,y in at),'prima_parola':a,'ultima':b}
    print(nome,[(round(x,2),round(y,2)) for x,y in at],round(res[nome]['durata'],1))
json.dump(res,open('atomi.json','w'),indent=1)
if len(sys.argv)>1:
    for nome,r in res.items():
        if len(sys.argv)>2 and nome not in sys.argv[2:]:continue
        at=r['atomi'];n=len(at);fv='';fa=''
        for i,(x,y) in enumerate(at):
            fv+=f"[0:v]crop=185:139:'if(lt(t,10.7163),669,if(lt(t,10.7503),698,if(lt(t,10.7833),741,if(lt(t,10.8163),750,if(lt(t,10.8503),759,if(lt(t,10.8833),782,if(lt(t,10.9163),796,if(lt(t,11.0163),802,if(lt(t,11.0503),806,if(lt(t,11.1833),817,if(lt(t,11.2163),824,if(lt(t,11.2833),835,if(lt(t,11.3503),850,852)))))))))))))':'if(lt(t,10.7163),426,if(lt(t,10.7503),406,if(lt(t,10.7833),380,if(lt(t,10.8163),374,if(lt(t,10.8503),369,if(lt(t,10.8833),357,if(lt(t,10.9163),349,if(lt(t,11.0163),345,if(lt(t,11.0503),343,if(lt(t,11.1833),339,if(lt(t,11.2163),339,if(lt(t,11.2833),337,if(lt(t,11.3503),340,343)))))))))))))':exact=0,trim={x:.3f}:{y:.3f},setpts=PTS-STARTPTS[v{i}];"
            fa+=f"[0:a]atrim={x:.3f}:{y:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={y-x-0.02:.3f}:d=0.02[a{i}];"
        fv+=''.join(f'[v{i}]' for i in range(n))+f"concat=n={n}:v=1:a=0,scale=412:309:flags=lanczos,hqdn3d=1.2:1.2:3:3,unsharp=5:5:0.5,eq=contrast=1.04:saturation=1.05,fps=30[v];"
        fa+=''.join(f'[a{i}]' for i in range(n))+f"concat=n={n}:v=0:a=1,aresample=48000[a]"
        subprocess.run(['ffmpeg','-v','error','-y','-i','../v.mp4','-filter_complex',fv+fa,'-map','[v]','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv444p',f'pz/{nome}_cam.mp4','-map','[a]','-c:a','pcm_s16le',f'pz/{nome}_raw.wav'],check=True)
        print('fatto',nome,flush=True)
