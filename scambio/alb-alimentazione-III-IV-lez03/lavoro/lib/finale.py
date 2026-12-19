import sys, json, re, os, subprocess
sys.path.insert(0,'/home/work/lib')
from topics import T
from align import segmenti_tema, norm
from monta import frasi, TXT, wav
from cifre import cifre
SC='/home/work/sc/'; SG='/home/work/seg/'
SIG='/home/user/Lezioni/scambio/caputi/sigle/Sigla_Scienza_alimentazione_15s.mp4'
SIGF='/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
PARTI={1:dict(prima=['sig','cop','T0']+sum([[f'tit{n}',f'T{n}',f'ap{n}',f'pil{n}',f'quiz{n}'] for n in range(1,7)],[])+['sigf']),
       2:dict(prima=['sig','spieg']+sum([[f'tit{n}',f'T{n}',f'ap{n}',f'pil{n}',f'quiz{n}'] for n in range(7,10)],[])+['gloss','rfin','ver','sigf'])}
def path(k):
    if k=='sig': return SIG
    if k=='sigf': return SIGF
    if re.fullmatch(r'T\d',k): return SG+f't{k[1:]}.mp4'
    m={'cop':'cop','spieg':'spieg','gloss':'gloss','rfin':'rfin','ver':'ver'}
    return SC+(m.get(k,k))+'.mp4'
CORR={'camut':'kamut','tretticale':'triticale','tricale':'triticale','marata':'quinoa','cariossidi':'cariossidi','giapponica':'japonica','nyacina':'niacina','livorazione':'lavorazione','triaffilatura':'trafilatura','laminazione':'laminazione','cragers':'cracker','Chopin':'Chopin','vena':'avena'}
def vtt_t(t): h=int(t//3600); m=int(t%3600//60); s=t%60; return f'{h:02d}:{m:02d}:{s:06.3f}'
def spezza(cues,a,b,tx,mx=14):
    w=tx.split(); n=max(1,-(-len(w)//mx)); k=-(-len(w)//n); tot=len(w); d=max(b-a,0.5*n)
    for i in range(n):
        ch=w[i*k:(i+1)*k]
        if ch: cues.append((a+d*i*k/tot,a+d*min((i+1)*k,tot)/tot-0.02,' '.join(ch)))
def sottotitoli(parte, offs, out):
    cues=[]
    for k,o in offs:
        if re.fullmatch(r'T\d',k):
            t=T[int(k[1:])]; segs,d=segmenti_tema(t)
            for i,sg in enumerate(segs):
                a=o+sg['t']; b=(o+segs[i+1]['t']-0.05) if i+1<len(segs) else a+3
                tx=sg['testo']
                for x,y in CORR.items(): tx=re.sub(r'\b'+x+r'\b',y,tx,flags=re.I) if x.lower()!=y.lower() else tx
                spezza(cues,a,b,tx)
        else:
            nome={'cop':'INTRO1','spieg':'SPIEGONE','gloss':'GLOSS','rfin':'RFIN','ver':'VERIFICA'}.get(k)
            m=re.fullmatch(r'(ap|pil|quiz)(\d)',k)
            if m: nome={'ap':'AP','pil':'PIL','quiz':'QUIZ'}[m.group(1)]+(m.group(2) if m.group(1)!='quiz' else '')
            if nome and nome in TXT:
                from kore import trascrivi, onset
                fs=frasi(TXT[nome]); tot=sum(len(x) for x in fs); ons=[]; c=0
                dd=dur(wav(nome))
                for x in fs: ons.append(dd*c/tot); c+=len(x)
                lead={'cop':0.8,'spieg':1.8,'gloss':2.2,'rfin':2.2,'ver':2.2}.get(k, 1.8 if k.startswith('ap') else 2.2 if k.startswith('pil') else 4.0)
                dd=dur(wav(nome))
                for i,f in enumerate(fs):
                    a=o+lead+ons[i]; b=o+lead+(ons[i+1] if i+1<len(ons) else dd)
                    spezza(cues,a,b,cifre(f))
    with open(out,'w') as f:
        f.write('WEBVTT\n\n')
        for a,b,tx in cues: f.write(f'{vtt_t(a)} --> {vtt_t(b)}\n{tx}\n\n')
    return len(cues)
def main(parte):
    L=PARTI[parte]['prima']; offs=[]; t=0.0; lst=f'/home/work/fin/lista{parte}.txt'; os.makedirs('/home/work/fin',exist_ok=True)
    with open(lst,'w') as f:
        for k in L:
            p=path(k); d=dur(p); offs.append((k,t)); t+=d; f.write(f"file '{p}'\n")
    json.dump(offs,open(f'/home/work/fin/offs{parte}.json','w'))
    print('durata prevista',t/60,'min'); return offs,t
if __name__=='__main__':
    main(int(sys.argv[1]))
