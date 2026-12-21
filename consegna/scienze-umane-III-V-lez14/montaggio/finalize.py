import sys,time,shutil
sys.path.insert(0,'/tmp/claude-0/s/891877534189/scratchpad/b')
from prof import *
PIECES={'D0':(0.9,16.6),'D1':(18.0,214.1),'D2a':(217.2,399.4),'D2b':(400.9,535.4),'D2c':(535.8,676.6),'D3a':(678.7,967.8),'D3b':(970.6,1149.7),'D3c':(1151.0,1271.1),'D4':(1274.5,1709.9)}
FIXT=[("Urkheimer","Horkheimer"),("Uckheimer","Horkheimer"),("Urheimer","Horkheimer"),("Bloomer","Blumer"),("Murrin","Morin"),("Outcold","Outcault"),("Wells","Welles"),("Laswell","Lasswell"),("Lumiere","Lumière"),("Mélier","Méliès"),("Fouilleton","feuilleton"),("Ballet Theory","bullet theory"),("ballet theory","bullet theory"),("Emil Berliner","Emile Berliner"),("Emile Berniner","Emile Berliner"),("Dagherrotipo","dagherrotipo")]
def vtt(TL,out):
    T0={n:t for n,t,l in TL}; cues=[]
    for n,(a,b) in PIECES.items():
        subs=subr(a,b); cum=0; base=T0[n]; offs=[]
        for x,y in subs: offs.append((x,y,base+cum)); cum+=y-x
        # parole
        words=[]
        for s in SEG:
            if s['fine']<a-0.1 or s['inizio']>b+0.1: continue
            txt=s['testo'].strip()
            for x,y,o in offs:
                if x-0.01<=s['inizio']<=y:
                    st=o+s['inizio']-x; en=o+min(s['fine'],y)-x
                    for f,g in FIXT: txt=txt.replace(f,g)
                    cues.append((st,en,txt)); break
    cues.sort()
    def ts(t): h,r=divmod(t,3600); m,r=divmod(r,60); return '%02d:%02d:%06.3f'%(h,m,r)
    with open(out,'w') as f:
        f.write('WEBVTT\n\n')
        for st,en,t in cues:
            if en-st<0.4: en=st+0.8
            # righe da 42 caratteri
            ws=t.split(); ln=[''];
            for w in ws:
                if len(ln[-1])+len(w)+1>42: ln.append('')
                ln[-1]=(ln[-1]+' '+w).strip()
            f.write('%s --> %s\n%s\n\n'%(ts(st),ts(en),'\n'.join(ln[:2])))
    print('cue',len(cues))
if __name__=='__main__':
    C=json.load(open(B+'clips.json'))
    lst=B+'concat_final.txt'
    open(lst,'w').write(''.join("file '%s'\n"%f for n,f in C))
    V=B+'out/Scienze-umane_Lez14_Parte1_1080p.mp4'
    T=B+'out/_concat.mp4'; sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',T])
    sh(['ffmpeg','-v','error','-y','-i',T,'-c:v','copy','-af','alimiter=limit=0.66:level=disabled:attack=2:release=50','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',V]); os.remove(T)
    t0=0;TL=[]
    for n,f in C: d=dur(f); TL.append([n,round(t0,3),round(d,3)]); t0+=d
    json.dump(TL,open(B+'out/timeline_Parte1.json','w'),ensure_ascii=False)
    print('durata',round(dur(V)/60,2),'min', 'MB',round(os.path.getsize(V)/1e6))
    vtt(TL,B+'out/Scienze-umane_Lez14_Parte1_1080p.vtt')
