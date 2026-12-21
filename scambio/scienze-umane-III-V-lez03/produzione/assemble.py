import sys,os,json,re; sys.path.insert(0,'/home/user/lav/build')
from core import *
from order import ORDER
import lez, voci
OUTD=W+'/out'; os.makedirs(OUTD,exist_ok=True)
VID=OUTD+'/Scienze_umane_Lez3_Parte1_1080p.mp4'
def frames(f): return int(sh(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0',f]).strip())
def main(encode=True):
    t=0.0; TL=[]; lst=OUTD+'/concat.txt'
    with open(lst,'w') as f:
        for n in ORDER:
            p=f'{PIECES}/{n}.mkv'; d=dur(p); TL.append([n,round(t,3),round(d,3)]); t+=d; f.write(f"file '{p}'\n")
    json.dump(TL,open(OUTD+'/timeline_raw.json','w'))
    if encode:
        sh(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',lst,'-c:v','libx264','-preset','veryfast','-crf','21','-g','60','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',VID])
    print('durata',round(t,2),'s',round(t/60,1),'min')
    return TL
def vtt(TL):
    st={n:(a,d) for n,a,d in TL}; W_=json.load(open(W+'/words.json'))
    FIX=[('Homo Hilis','Homo habilis'),('Homo Erectus','Homo erectus'),("l'Homo Hilis","l'Homo habilis"),('Chataloju','Çatal Hüyük'),('Ver Gordon Child','Vere Gordon Childe'),('pigmeni','pigmei'),('Radcliffe Brown','Radcliffe-Brown'),('antropologia struttural funzionale','antropologia strutturale funzionale')]
    cues=[]
    def ts(x): h=int(x//3600);m=int(x%3600//60);return '%02d:%02d:%06.3f'%(h,m,x%60)
    blkpiece={0:'P0',1:'P1',2:'P2',3:'P3',4:'P4'}
    for b,(a,e) in lez.BLK.items():
        s0=st[blkpiece[b]][0]
        ws=[(t,w) for t,w in W_ if a<=t<e]
        cur=[]; 
        def flush():
            if not cur: return
            txt=' '.join(w for _,w in cur)
            for x,y in FIX: txt=txt.replace(x,y)
            t0=s0+cur[0][0]-a; t1=min(s0+cur[-1][0]-a+0.7,s0+(e-a))
            L=[];line=''
            for w in txt.split():
                if len(line)+len(w)+1>42 and line: L.append(line);line=w
                else: line=(line+' '+w).strip()
            L.append(line); cues.append((t0,t1,'\n'.join(L)))
        for i,(t,w) in enumerate(ws):
            cur.append((t,w))
            n=len(' '.join(x for _,x in cur))
            gap=(ws[i+1][0]-t) if i+1<len(ws) else 9
            if n>=70 or (w[-1] in '.?!' and n>=25) or gap>1.0 and n>=20: flush(); cur=[]
        flush()
    # voci Kore
    def add_voice(piece,off,name):
        p,d=voice(name); txt=voci.V[name]; a=st[piece][0]+off
        ss=sentences(txt); tot=sum(len(x) for x in ss); t=a
        for s in ss:
            dd=d*len(s)/tot; L=[];line=''
            for w in s.split():
                if len(line)+len(w)+1>42 and line: L.append(line);line=w
                else: line=(line+' '+w).strip()
            L.append(line); cues.append((t,t+dd,'\n'.join(L))); t+=dd
    add_voice('CV0',0.8,'BENVENUTO')
    for n in (1,2,3,4):
        add_voice(f'AP{n}',0.7,f'A{n}_APPROF')
        add_voice(f'RP{n}',2.6,f'A{n}_RIP')
        for k in range(1,len(__import__('maps').MAPS[n]['steps'])+1): pass
    # compiti
    import pieces4
    stc,dc=sent_times('COMPITI',voci.V['COMPITI']); c=stc[2]-0.12; QS=pieces4.QS
    def wrap(tx):
        L=[];line=''
        for w in tx.split():
            if len(line)+len(w)+1>42 and line: L.append(line);line=w
            else: line=(line+' '+w).strip()
        L.append(line); return '\n'.join(L)
    for i in range(4):
        base=st['CO1'][0] if i<2 else st['CO2'][0]; off=0 if i<2 else c
        t0=base+0.7+stc[i]-off; t1=(base+0.7+stc[i+1]-off-0.1) if i not in (1,3) else (base+0.7+(c if i==1 else dc)-off)
        cues.append((t0,t1,wrap(QS[i])))
    pf,df=voice('COMPITI_FINE'); a=st['CO3'][0]+0.7; cues.append((a,a+df,wrap(voci.V['COMPITI_FINE'])))
    cues.sort()
    with open(OUTD+'/Scienze_umane_Lez3_Parte1.vtt','w') as f:
        f.write('WEBVTT\n\n')
        for t0,t1,tx in cues: f.write(f'{ts(t0)} --> {ts(t1)}\n{tx}\n\n')
    print(len(cues),'sottotitoli')
if __name__=='__main__':
    TL=main(encode='noenc' not in sys.argv)
