import json,os,subprocess,sys,re
sys.path.insert(0,'/home/user/w/prod')
from scenes import *
from PIL import Image,ImageDraw
SIG=f'/home/user/Lezioni/kit/sigle/Sigla_Laboratori_moda_15s.mp4';FINS='/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
PC=W+'prof_clean.mkv'
if not os.path.exists(W+'mask.png'):
    m=Image.new('L',(124,124),0);ImageDraw.Draw(m).ellipse((1,1,122,122),fill=255);m.save(W+'mask.png')
def sh(c):subprocess.run(c,check=True)
def overlay(base,tstart,s0,s1,out,T):
    """sovrappone il tondo (prof_clean [s0,s1]) su base a partire da tstart"""
    d=s1-s0
    sh(['ffmpeg','-v','error','-y','-i',base,'-ss',f'{s0:.3f}','-t',f'{d:.3f}','-i',PC,'-loop','1','-i',W+'mask.png',
        '-filter_complex',f'[1:v]setpts=PTS-STARTPTS+{tstart}/TB,format=yuv420p[tv];[2:v]format=gray,scale=124:124[m];[tv][m]alphamerge[tc];[0:v][tc]overlay=1598:168:eof_action=pass:format=auto[o]',
        '-map','[o]','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-r','30','-frames:v',str(round(T*FR)),out])
def profwav(s0,s1,out):
    sh(['ffmpeg','-v','error','-y','-ss',f'{s0:.3f}','-t',f'{s1-s0:.3f}','-i',PC,'-vn','-ac','2','-ar','48000',out])
def dpiece(a,pg0):
    d=pl['D'][a-1];t0,t1=d['t0'],d['t1'];T=fr(t1-t0)
    vid=O+f'D{a}.mp4'
    if not os.path.exists(vid+'.ok'):
        lst=O+f'D{a}.txt'
        open(lst,'w').write('\n'.join(f"file '{O}D{a}_{j}.mp4'" for j in range(len(d['slides']))))
        sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',O+f'D{a}_base.mp4'])
        overlay(O+f'D{a}_base.mp4',0,t0,t0+T,vid,T);open(vid+'.ok','w').write('1')
    wav=O+f'D{a}.wav';profwav(t0,t0+T,wav)
    return {'name':f'D{a}','video':vid,'audio':wav,'dur':T,'prof':True}
def cover(part,args):
    if part==1:
        st,t=seq(['INTRO1_N']);vn='INTRO1_N'
    else:
        st,t=seq(['INTRO2_N']);vn='INTRO2_N'
    vd=st[0][2];t_prof=fr(0.9+vd+0.6) if part==1 else 99999
    Tprof=pl['NB'][1] if part==1 else 0
    T=fr((t_prof+Tprof+0.4) if part==1 else (0.9+vd+1.5))
    P={'materia':MAT,'title':'Sartoria','sub':MB,'args':args,'t_list':1.6,'dt':max(0.5,(vd-1.5)/len(args)),'t_prof':t_prof,'materia_full':FULL}
    name=f'COV{part}';vid=O+name+'_b.mp4'
    json.dump({'html':'cov.html','P':P,'T':T},open(O+name+'.spec.json','w'),ensure_ascii=False)
    if not os.path.exists(vid+'.ok'):
        engine.render_scene(H+'cov.html',P,T,[0,1.6]+[1.6+i*P['dt'] for i in range(len(args))]+([t_prof] if part==1 else []),vid);open(vid+'.ok','w').write('1')
    fin=O+name+'.mp4'
    if part==1:
        if not os.path.exists(fin+'.ok'):overlay(vid,t_prof,0,Tprof,fin,T);open(fin+'.ok','w').write('1')
        profwav(0,Tprof,O+name+'_p.wav')
        mixwav(O+name+'.wav',T,[(VOX+vn+'.wav',0.9),(O+name+'_p.wav',t_prof)])
    else:
        fin=vid;mixwav(O+name+'.wav',T,[(VOX+vn+'.wav',0.9)])
    return {'name':name,'video':fin,'audio':O+name+'.wav','dur':T,'cover':True,'prof':part==1}
def clip(src,name,T):
    vid=O+name+'.mp4';wav=O+name+'.wav'
    if not os.path.exists(vid+'.ok'):
        sh(['ffmpeg','-v','error','-y','-i',src,'-vf','scale=1920:1080,fps=30,format=yuv420p','-an','-c:v','libx264','-preset','veryfast','-crf','17','-t',str(T),vid]);open(vid+'.ok','w').write('1')
    sh(['ffmpeg','-v','error','-y','-i',src,'-vn','-ac','2','-ar','48000','-t',str(T),wav])
    return {'name':name,'video':vid,'audio':wav,'dur':T,'clip':True}
RF1=[f'RF1_{i}' for i in range(1,7)];RF2=[f'RF2_{i}' for i in range(7,11)]
def build_part(part):
    pcs=[];pg=1
    args=range(1,7) if part==1 else range(7,11)
    pcs.append(clip(SIG,'SIG',15.0))
    pcs.append(cover(part,[pl['TIT'][a-1] for a in args]));pg=1
    if part==2:pg+=1;pcs.append(spiegone(pg))
    for a in args:
        pg+=1;pcs.append(titolo(a,pg))
        pcs.append(dpiece(a,pg+1));pg+=len(pl['D'][a-1]['slides'])
        pg+=1;pcs.append(approf(a,pg));pg+=1;pcs.append(pillola(a,pg));pg+=1;pcs.append(quiz(a,pg))
    pg+=1;pcs.append(glossario(part,pg))
    names=RF1 if part==1 else RF2
    labs=[TX[n] for n in names]
    pg+=1;pcs.append(riepilogo(part,names,labs,pg))
    if part==2:pg+=1;pcs.append(verifica(pg))
    pcs.append(clip(FINS,'FIN',5.0))
    return pcs
if __name__=='__main__':
    part=int(sys.argv[1]);pcs=build_part(part)
    json.dump(pcs,open(W+f'prod/pcs{part}.json','w'),indent=1)
    json.dump(sorted(MISSING),open(W+f'prod/missing{part}.json','w'))
    print(part,len(pcs),'pezzi; voci mancanti',sorted(MISSING))
