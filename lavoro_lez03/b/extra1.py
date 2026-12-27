# extra1.py: timeline, vtt, quiz/scheda, dispensa della Parte 1 (dopo la codifica finale, usa lista.txt)
import sys,re,json,subprocess,os
sys.path.insert(0,'/home/user/work/b')
from prof import keep,Map,RANGE,segs
W='/home/user/work/'; PI=W+'p1/'
P=re.findall(r"file '(.+)'",open(PI+'lista.txt').read())
du=lambda f:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
name=lambda f:os.path.basename(f)[:-4]
def timeline():
    tl=[];t=0
    for f in P:
        d=du(f); n=name(f)
        if 'Sigla_Laboratori' in f: n='SIG'
        elif 'Sigla_finale' in f: n='FIN'
        pad=0 if n in ('SIG','FIN') else 0.4
        tl.append([n,round(t+pad,3),round(d-2*pad,3)]); t+=d
    return tl,t
def rename(tl):
    m={'COV':'COV1'}; out=[]
    for n,t,l in tl:
        mm=re.match(r'^(TIT|PROF|AN|PIL|QUIZ)(\d)$',n)
        if mm:
            k=mm.group(2); n={'TIT':'T','PROF':'D','AN':'AN','PIL':'P','QUIZ':'Q'}[mm.group(1)]+k
        n=m.get(n,n); out.append([n,t,l])
    return out
FIX=[('esagome','sagome'),('spasata','svasata'),('vissibilità','vestibilità'),('visibilità','vestibilità'),('sormontoni','sormonti'),('mini gonna','minigonna'),('GON.','gonna.'),('carta modello','cartamodello'),('cartamodelli','cartamodelli')]
def vtt(tl,out):
    st={n:t for n,t,l in tl}; lines=['WEBVTT\n']
    ts=lambda s:'%02d:%02d:%06.3f'%(s//3600,(s%3600)//60,s%60)
    for n in range(1,7):
        base=st[f'D{n}']; M=Map(keep(n)); a,b=RANGE[n]
        words=[]
        for i in range(a,b+1):
            for t,w in segs[i]['parole']: words.append([t,w])
        # unisci pezzi di parola
        ww=[];
        for t,w in words:
            if w.startswith(' ') or not ww: ww.append([t,w.strip()])
            else: ww[-1][1]+=w
        blk=[];cur=[]
        def flush():
            nonlocal cur
            if cur: blk.append(cur); cur=[]
        for t,w in ww:
            txt=' '.join(x[1] for x in cur+[[t,w]])
            if cur and (len(txt)>80 or t-cur[0][0]>5.5): flush()
            cur.append([t,w])
            if w.endswith(('.','?','!',':')) and len(cur)>3: flush()
        flush()
        for k,c in enumerate(blk):
            s0=base+M(c[0][0]); s1=base+M(blk[k+1][0][0]) if k+1<len(blk) else s0+min(5,max(1.5,len(c)*0.4))
            s1=min(s1,s0+6.5)
            if s1-s0<0.8: s1=s0+0.8
            text=' '.join(x[1] for x in c)
            for a_,b_ in FIX: text=text.replace(a_,b_)
            # 2 righe max 42
            words_=text.split(); l1='';l2=''
            for x in words_:
                if len((l1+' '+x).strip())<=42 and not l2: l1=(l1+' '+x).strip()
                else: l2=(l2+' '+x).strip()
            lines.append(f'{ts(s0)} --> {ts(s1)}\n{l1}'+(f'\n{l2}' if l2 else '')+'\n')
    open(out,'w').write('\n'.join(lines))
if __name__=='__main__':
    tl,tot=timeline(); tl=rename(tl); json.dump(tl,open(PI+'timeline_Parte1.json','w'))
    print(round(tot/60,2),'min'); vtt(tl,PI+'Laboratori_Lez3_Parte1.vtt')
    print([x for x in tl if x[0].startswith('D')])
