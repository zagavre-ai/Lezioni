import sys,json,subprocess,os
sys.path.insert(0,'/home/user/work/build')
import piano,cards,rendi
B='/home/user/work/build'; O=B+'/pezzi'; os.makedirs(O,exist_ok=True)
LABEL={1:'ARGOMENTO 1 · STORIA, ARTE E MOSAICI',2:'ARGOMENTO 2 · TESSUTI E ABBIGLIAMENTO CIVILE',3:'ARGOMENTO 3 · ACCONCIATURE E COSTUME NELL\'ARTE BIZANTINA',4:'ARGOMENTO 4 · COSTUME RELIGIOSO E LITURGIA'}
MATERIA='Ideazione, progettazione e industrializzazione dei prodotti di moda'
GAIN_DB=0.9
def sh(c): subprocess.run(c,check=True)
def run(rid,page0=1,solo_still=None):
    arg=[r for r in piano.RUNS if r[0]==rid][0]; _,ag,a,b=arg
    iv,cut=piano.keeps(a,b); D=piano.total(iv)
    sl=json.loads(json.dumps(cards.RUN[rid]['slides']))
    # tempi uscita
    for s in sl:
        for c in s['cards']: c['t']=round(piano.src2out(iv,c['t']),3)
    for i,s in enumerate(sl):
        s['t0']=(-1.0 if i==0 else sl[i]['cards'][0]['t']-0.5)
    for i,s in enumerate(sl):
        s['t1']=(sl[i+1]['t0']+0.4 if i+1<len(sl) else D+2)
        s['pg']=page0+i
    # media: gruppi di slide consecutive con la stessa immagine
    media=[];cur=None
    for i,s in enumerate(sl):
        g=cards.RUN[rid]['slides'][i]['img']
        if g is None: cur=None; continue
        if cur is not None and cur['key']==json.dumps(g,sort_keys=True):
            media[-1]['t1']=s['t1']
        else:
            m=dict(g); m['t0']=s['t0']; m['t1']=s['t1']; m['key']=json.dumps(g,sort_keys=True); media.append(m); cur={'key':m['key']}
    for m in media: m.pop('key',None)
    foot=lambda pg: MATERIA+' · Pagina %d'%pg
    P=dict(label=LABEL[ag],band=dict(name='Prof.ssa Piera Caputi',subject=MATERIA),slides=sl,media=media,footer=MATERIA+' · Pagina '+str(page0),footerBase=MATERIA)
    ev=[]
    for s in sl:
        ev+= [s['t0'],s['t1']-0.4]+[c['t']-0.1 for c in s['cards']]+[c['t']+0.5 for c in s['cards']]
    for m in media: ev+=[m['t0'],m['t1']-0.45]
    html=B+'/slide.html'
    plate=f'{O}/{rid}_plate.mp4'
    if solo_still is not None:
        info=rendi.rendi(html,P,D,f'{O}/{rid}_still.png',still=solo_still); print('bottom',info); return
    info=rendi.rendi(html,P,D,plate,events=ev)
    print(rid,'durata',round(D,2),'bottom',info)
    json.dump(dict(rid=rid,D=D,iv=iv,slides=[dict(title=s['title'],pg=s['pg'],t0=s['t0'],cards=[c['t'] for c in s['cards']]) for s in sl],cuts=cut),open(f'{O}/{rid}_info.json','w'),ensure_ascii=False)
    # composizione: plate + tondo + audio
    n=len(iv)
    vf=''.join(f"[1:v]trim={x:.3f}:{y:.3f},setpts=PTS-STARTPTS,crop=60:60:780:407[t{i}];" for i,(x,y) in enumerate(iv))
    vf+=''.join(f'[t{i}]' for i in range(n))+f"concat=n={n}:v=1:a=0,fps=30,hqdn3d=1.2:1.2:3:3,scale=128:128:flags=lanczos,unsharp=5:5:0.7:5:5:0.0,eq=contrast=1.06:saturation=1.08:gamma=1.02,format=yuva420p[tv];"
    vf+="[2:v]format=gray,scale=128:128[mk];[tv][mk]alphamerge[tm];[0:v][tm]overlay=1606:128:shortest=1[ov];"
    vf+=f"[ov]fade=t=in:st=0:d=0.35:color=white,fade=t=out:st={D-0.35:.3f}:d=0.35:color=white,format=yuv420p[vo];"
    af=''.join(f"[3:a]atrim={x:.3f}:{y:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={max(0,y-x-0.015):.3f}:d=0.015[a{i}];" for i,(x,y) in enumerate(iv))
    af+=''.join(f'[a{i}]' for i in range(n))+f"concat=n={n}:v=0:a=1,volume={GAIN_DB}dB,aformat=channel_layouts=stereo,aresample=48000[ao]"
    out=f'{O}/{rid}.mp4'
    sh(['ffmpeg','-v','error','-y','-i',plate,'-i',piano.SRC,'-loop','1','-i',B+'/mask.png','-i',B+'/clean.wav','-filter_complex',vf+af,'-map','[vo]','-map','[ao]','-t',f'{D:.3f}',
        '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000',out])
    os.remove(plate)
    return D
if __name__=='__main__':
    rid=sys.argv[1]; run(rid,int(sys.argv[2]) if len(sys.argv)>2 else 1, float(sys.argv[3]) if len(sys.argv)>3 else None)
