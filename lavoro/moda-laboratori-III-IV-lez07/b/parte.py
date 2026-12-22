"""assembla una Parte: elenco di pezzi (mp4+wav) -> video finale unico (una sola codifica), timeline, audio a -16 LUFS"""
import json,os,re,subprocess,sys
sys.path.insert(0,'/home/user/w/b')
from eng import sh
W='/home/user/w/'; OUT=W+'out/'; K='/home/user/Lezioni/kit/'
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def sigla(src,pid):
    """porta un mp4 del kit allo stesso formato dei pezzi: 1920x1080 30 fps, audio wav mono 48k"""
    sh(f"ffmpeg -v error -y -i {src} -vf scale=1920:1080,fps=30,format=yuv420p -an -c:v libx264 -preset veryfast -crf 17 {OUT}{pid}.mp4")
    sh(f"ffmpeg -v error -y -i {src} -vn -ac 1 -ar 48000 {OUT}{pid}.wav")
def assemble(nome,items,titoli,out_dir,trans_gain=-11):
    """items: id dei pezzi in ordine; titoli: {id:'etichetta timeline'}"""
    os.makedirs(out_dir,exist_ok=True)
    import gaps
    t=0;tl=[];starts=[];KEEP={}
    for pid in items:
        d=min(dur(OUT+pid+'.mp4'),dur(OUT+pid+'.wav')); d=int(d*30+1e-6)/30; cuts=[(round(a*30)/30,round(b*30)/30) for a,b in gaps.tagli(pid)] if pid in gaps.IDX else []
        kept=[];cur=0.0
        for a,b in cuts: kept.append((cur,a)); cur=b
        kept.append((cur,d)); KEEP[pid]=kept
        dk=sum(b-a for a,b in kept); starts.append(t); tl.append({'id':pid,'inizio':round(t,3),'durata':round(dk,3),'titolo':titoli.get(pid,pid),'pause_accorciate':[(round(a,2),round(b,2)) for a,b in cuts]}); t+=dk
    # audio: concat wav + trans a ogni giunzione (entra 1.1 s prima del cambio)
    segs=[(p,a,b) for p in items for a,b in KEEP[p]]
    ins=''.join(f"-i {OUT+p}.wav " for p,_,_ in segs)
    fs=''.join(f"[{i}:a]atrim=start={a:.5f}:end={b:.5f},asetpts=PTS-STARTPTS,aresample=48000[s{i}];" for i,(p,a,b) in enumerate(segs))
    fs+=''.join(f"[s{i}]" for i in range(len(segs)))+f"concat=n={len(segs)}:v=0:a=1[o]"
    open(out_dir+'/fa.txt','w').write(fs)
    base=out_dir+'/base.wav'; sh(f"ffmpeg -v error -y {ins} -filter_complex_script {out_dir}/fa.txt -map '[o]' -ar 48000 -ac 1 {base}")
    ev=[(K+'suoni/trans.wav',max(0,s-1.1),trans_gain) for s in starts[1:]]
    ins=f"-i {base} "+''.join(f"-i {f} " for f,_,_ in ev)
    fl=''.join(f"[{i+1}:a]aresample=48000,aformat=channel_layouts=mono,volume={g}dB,adelay={int(s*1000)}|{int(s*1000)}[t{i}];" for i,(f,s,g) in enumerate(ev))
    fl+='[0:a]'+''.join(f'[t{i}]' for i in range(len(ev)))+f"amix=inputs={len(ev)+1}:normalize=0:dropout_transition=0[m]"
    mixed=out_dir+'/mix.wav'; sh(f"ffmpeg -v error -y {ins} -filter_complex \"{fl}\" -map '[m]' -ar 48000 -ac 1 {mixed}")
    # -16 LUFS integrato, picco <= -1.5 dBTP (due passi)
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',mixed,'-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
    fin=out_dir+'/fin.wav'
    sh(f"ffmpeg -v error -y -i {mixed} -af \"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true\" -ar 48000 {fin}")
    vl=out_dir+'/v.txt'; open(vl,'w').write(''.join(f"file '{OUT+p}.mp4'\ninpoint {a:.4f}\noutpoint {b:.4f}\n" for p in items for a,b in KEEP[p]))
    mp4=f"{out_dir}/{nome}.mp4"
    sh(f"ffmpeg -v error -y -f concat -safe 0 -i {vl} -i {fin} -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 19 -r 30 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart -shortest {mp4}")
    json.dump(tl,open(out_dir+'/timeline_raw.json','w'),ensure_ascii=False,indent=1)
    return mp4,tl
