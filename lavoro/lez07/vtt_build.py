# Sottotitoli .vtt: parole del docente dalla trascrizione corretta (tempi di frase), voce Kore dai testi; tempi nel video FINALE
import sys,json,re
sys.path.insert(0,'/home/user/Lezioni/lavoro/lez07')
from scene_piano import *
from piano import PEZZI
def ts(t):
    h,r=divmod(t,3600);m,r=divmod(r,60);return '%02d:%02d:%06.3f'%(h,m,r)
def blocchi(testo,a,b,maxc=42):
    w=testo.split();righe=[];cur=''
    for x in w:
        if len(cur)+len(x)+1>maxc and cur: righe.append(cur);cur=x
        else: cur=(cur+' '+x).strip()
    if cur: righe.append(cur)
    bl=[righe[i:i+2] for i in range(0,len(righe),2)]
    tot=sum(len(' '.join(x)) for x in bl) or 1;out=[];t=a
    for x in bl:
        d=(b-a)*len(' '.join(x))/tot; out.append((t,t+d,'\n'.join(x))); t+=d
    return out
def cues(tl):
    st={n:s for n,s,l in tl};C=[]
    for n,s,l in tl:
        if n in PROF_SLIDES or n=='D0':
            p=[q for q in PEZZI if q[0]==n][0];ta=newt(src_inizio(p[2]))
            for f in F[p[2]:p[3]+1]:
                a=s+newt(f['t0'])-ta; b=s+newt(f['t1'])-ta
                C+=blocchi(f['testo'],a,max(b,a+0.8))
        else:
            key={'GL1':'GLOSS','COVER':'INTRO'}.get(n,n)
            if key in T and key in VT:
                dl=3.4 if key.startswith('RIP') else 0.0; off=COMPITI_OFF if key=='COMPITI' else 0.0
                ti=[t+dl for t in inizi(key,off)]; fr=T[key]
                for i,f in enumerate(fr):
                    a=s+ti[i]; b=s+(ti[i+1] if i+1<len(fr) else dl+VT[key]['dur']-off)-0.05
                    C+=blocchi(f,a,b)
    C.sort(key=lambda x:x[0]);out=['WEBVTT','']
    for i,(a,b,t) in enumerate(C):
        if i+1<len(C): b=min(b,C[i+1][0]-0.02)
        out+= [ts(a)+' --> '+ts(b),t,'']
    return '\n'.join(out),len(C)
if __name__=='__main__':
    tl=json.load(open(sys.argv[1])); v,n=cues(tl); open(sys.argv[2],'w').write(v); print(n,'cue')
