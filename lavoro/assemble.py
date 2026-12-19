# -*- coding: utf-8 -*-
import sys
from build4 import *
K='/home/user/Lezioni/kit/'
def conv(src,out,fade_out=False):
    if os.path.exists(out): return out
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf','fps=30,scale=1920:1080,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','19','-g','60','-r','30','-c:a','pcm_s16le','-ar','48000','-ac','2',out],check=True); return out
COLORS={'white':'0xFFFFFF','dark':'0x0B1530','black':'0x000000'}
def bridge(c0,c1,d,with_trans):
    out=WD+'clips/br_%s_%s_%d.mkv'%(c0,c1,int(with_trans))
    if os.path.exists(out): return out,d
    inp=['-f','lavfi','-t','%.2f'%d,'-i','color=c=%s:s=1920x1080:r=30'%COLORS[c0],'-f','lavfi','-t','%.2f'%d,'-i','color=c=%s:s=1920x1080:r=30'%COLORS[c1]]
    vf='[0:v][1:v]xfade=transition=fade:duration=%.2f:offset=0[v]'%(d-0.1) if c0!=c1 else '[0:v]null[v]'
    if with_trans: inp+=['-i',snd('trans')]; af='[2:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=0.8,apad,atrim=0:%.2f[a]'%d
    else: inp+=['-f','lavfi','-t','%.2f'%d,'-i','anullsrc=r=48000:cl=stereo']; af='[2:a]anull[a]'
    subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',vf+';'+af,'-map','[v]','-map','[a]','-t','%.2f'%d,'-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-g','60','-c:a','pcm_s16le','-ar','48000',out],check=True)
    return out,d
def main(skip_prof=True):
    clips=[]  # (nome, file, colore_ini, colore_fin, head_trans, tipo)
    def add(n,f,c0,c1,head,kind='n'): clips.append(dict(nome=n,file=f,c0=c0,c1=c1,head=head,tipo=kind,dur=dur(f)))
    sg=conv(WD+'sigla.mp4',WD+'clips/c_sigla.mkv'); add('Sigla','%s'%sg,'black','black',None)
    o,_=build_cover(); add('Copertina',o,'white','white','trans')
    add('Introduzione del docente',WD+'clips/prof_INTRO.mkv','white','white',None,'prof')
    o,_=build_arg_slide(); add('Di cosa parliamo',o,'white','white','trans')
    for k in (1,2,3,4):
        o,_=build_title(k); add('Argomento %d · titolo'%k,o,'dark','dark','titolo','titolo')
        add('Argomento %d · docente'%k,WD+'clips/prof_A%d.mkv'%k,'white','white',None,'prof')
        o,_=build_approf(k); add('Argomento %d · approfondimento'%k,o,'dark','dark','trans','approf')
        o,_=build_map(k,{1:7,2:11,3:16,4:22}[k]); add('Argomento %d · mappa'%k,o,'white','white','trans','mappa')
        o,_=build_pillola(k); add('Argomento %d · ripasso'%k,o,'dark','dark','repaso','pillola')
        o,_=build_quizcard('quiz',k); add('Argomento %d · quiz'%k,o,'dark','dark','quiz','quiz')
    o,_=build_gloss(); add('Glossario',o,'dark','dark','trans','glossario')
    o,_=build_ripasso(); add('Ripasso finale',o,'dark','dark','trans','ripasso')
    o,_=build_quizcard('verifica'); add('Verifica di sbarramento',o,'dark','dark','quiz','verifica')
    sf=conv(K+'sigle/Sigla_finale_5s_con_avviso_diritti.mp4',WD+'clips/c_sigla_fin.mkv'); add('Sigla finale',sf,'black','black',None)
    o,_=build_compiti_intro(); add('Compiti',o,'dark','dark','titolo','compiti_intro')
    o,_=build_compiti(); add('Compiti del docente',o,'dark','dark','trans','compiti')
    o,_=build_compiti_fine(); add('Compiti · consegna',o,'dark','dark','trans','compiti_fine')
    seq=[];t=0.0;tl=[]
    for i,c in enumerate(clips):
        if i>0:
            p=clips[i-1]; need=(c['head'] not in ('trans',)) and c['tipo']!='titolo' or c['head'] in ('titolo','repaso','quiz')
            need=c['head'] is None or c['head'] in ('titolo','repaso','quiz')
            if p['nome']=='Sigla finale': need=False
            if need: f,d=bridge(p['c1'],c['c0'],1.5,True); seq.append(f); t+=d
            elif p['c1']!=c['c0']: f,d=bridge(p['c1'],c['c0'],0.8,False); seq.append(f); t+=d
        tl.append(dict(nome=c['nome'],tipo=c['tipo'],t0=round(t,3),t1=round(t+c['dur'],3))); seq.append(c['file']); t+=c['dur']
    lst=WD+'clips/concat.txt'
    with open(lst,'w') as f:
        for s in seq: f.write("file '%s'\n"%s)
    json.dump(tl,open(WD+'timeline_clips.json','w'),ensure_ascii=False,indent=1)
    print('durata totale %.1f s = %.1f min'%(t,t/60))
    out=WD+'finale.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c:v','copy','-af','alimiter=limit=0.85:level=disabled:attack=3:release=50','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',out],check=True)
    return out,tl
if __name__=='__main__': main()
