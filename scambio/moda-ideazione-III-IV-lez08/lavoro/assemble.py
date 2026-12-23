import subprocess,json,os,sys,numpy as np,wave
B='/home/user/work/build'; K='/home/user/Lezioni'
SIG=K+'/scambio/caputi/sigle/Sigla_Ideazione_progettazione_moda_15s.mp4'; SIGF=K+'/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
def P(n): return f'{B}/pezzi/{n}.mp4'
def S(n): return f'{B}/schede/{n}.mp4'
ORD=[('SIGLA','sig'),('COP',S('COP')),
('T1',S('T1')),('D01',P('R01')),('A1',S('INS_A1')),('D02',P('R02')),('M1',S('MAPPA1')),('P1',S('P1')),('Q1',S('Q1')),
('T2',S('T2')),('D03',P('R03')),('A2',S('INS_A2')),('D04',P('R04')),('L2',S('SAP_L2')),('M2',S('MAPPA2')),('P2',S('P2')),('Q2',S('Q2')),
('T3',S('T3')),('D05',P('R05')),('D06',P('R06')),('D07',P('R07')),('A3',S('INS_A3')),('D08',P('R08')),('L1',S('SAP_L1')),('M4',S('MAPPA4')),('P3',S('P3')),('Q3',S('Q3')),
('T4',S('T4')),('D09',P('R09')),('A4',S('INS_A4')),('D10',P('R10')),('M3',S('MAPPA3')),('P4',S('P4')),('Q4',S('Q4')),
('GLOS',S('GLOS')),('RIEP',S('RIEP')),('MFIN',S('MFIN')),('VER',S('VER')),('SIGF','sigf'),('CINTRO',S('CINTRO')),('COMP',S('COMP'))]
def sh(c): subprocess.run(c,check=True)
def dur(f,st='v'):
    return float(subprocess.check_output(['ffprobe','-v','error','-select_streams',st+':0','-show_entries','stream=duration','-of','csv=p=0',f]))
def nfr(f): return int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v:0','-show_entries','stream=nb_read_packets','-of','csv=p=0',f]))
os.makedirs(B+'/asm',exist_ok=True)
def prep(name,src):
    if src in('sig','sigf'):
        f=SIG if src=='sig' else SIGF; out=f'{B}/asm/{name}.mp4'
        if not os.path.exists(out):
            D=dur(f); sh(['ffmpeg','-v','error','-y','-i',f,'-vf',f'fade=t=in:st=0:d=0.35,fade=t=out:st={D-0.35}:d=0.35,format=yuv420p','-r','30','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-b:a','192k','-ar','48000','-ac','2',out])
        return out
    return src
def pcm(f,d):
    p=f+'.pcm'
    sh(['ffmpeg','-v','error','-y','-i',f,'-vn','-ac','2','-ar','48000','-f','f32le',p]); a=np.fromfile(p,dtype='<f4').reshape(-1,2); os.remove(p)
    n=int(round(d*48000)); 
    if len(a)<n: a=np.vstack([a,np.zeros((n-len(a),2),'f4')])
    return a[:n]
def main():
    tl=[];vids=[];t=0;aud=[];joins=[]
    for name,src in ORD:
        f=prep(name,src); d=nfr(f)/30.0
        tl.append([name,round(t,3),round(d,3)]); vids.append(f); aud.append(pcm(f,d)); joins.append(t); t+=d
    A=np.vstack(aud)
    w=wave.open(K+'/kit/suoni/trans.wav'); tr=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype('f4')/32768; tr=tr.reshape(-1,w.getnchannels())
    if tr.shape[1]==1: tr=np.repeat(tr,2,1)
    if w.getframerate()!=48000: raise SystemExit('trans sr')
    for j in joins[1:]:
        s=int((j-1.0)*48000); e=min(len(A),s+len(tr)); A[s:e]+=tr[:e-s]
    A=np.clip(A,-1,1); A.astype('<f4').tofile(B+'/asm/audio.f32')
    open(B+'/asm/list.txt','w').write(''.join(f"file '{v}'\n" for v in vids))
    json.dump(tl,open(B+'/asm/timeline_Parte1.json','w'))
    sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',B+'/asm/list.txt','-f','f32le','-ar','48000','-ac','2','-i',B+'/asm/audio.f32','-map','0:v','-map','1:a','-c:v','copy','-af','alimiter=limit=0.8:attack=3:release=40:level=disabled','-c:a','aac','-b:a','192k','-ar','48000',B+'/asm/Ideazione_Lez08_Parte1_1080p.mp4'])
    print('tot',t,len(tl))
if __name__=='__main__': main()
