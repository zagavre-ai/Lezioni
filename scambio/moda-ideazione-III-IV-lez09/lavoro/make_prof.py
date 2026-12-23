import sys,os,json,subprocess
sys.path.insert(0,'/work/build')
import lesson_data as L, plan, prof, run_prof, pages
from engine import *
ORIG="/work/lez/Lezione 9/Lezione 9 - Il costume alto medievale.mp4"
OUT='/work/prof'
LABEL=L.TITOLO
TITLES={1:"I Longobardi in Italia",2:"L'abbigliamento dei Longobardi",3:"Carlo Magno e i Carolingi",4:"Soldato, corte e donne",5:"La dinastia ottoniana",6:"Dal Medioevo alla moda di oggi"}
def sh(cmd): subprocess.run(cmd,shell=True,check=True)
def make_mask():
    from PIL import Image,ImageDraw
    m=Image.new('L',(832,832),0);ImageDraw.Draw(m).ellipse((0,0,831,831),fill=255);m=m.resize((208,208),Image.LANCZOS);m.save(f'{OUT}/mask.png')
def tondo(pid,keeps):
    segs=[]
    for k,(a,b) in enumerate(keeps):
        o=f'{OUT}/{pid}_seg{k}.mkv'
        d=b-a
        vf="crop=58:58:781:408,scale=208:208:flags=lanczos,hqdn3d=2:2:3:3,eq=contrast=1.06:saturation=1.08:brightness=0.02,unsharp=5:5:0.8,fps=30"
        sh(f'ffmpeg -v error -y -ss {a:.3f} -t {d:.3f} -i "{ORIG}" -filter_complex "[0:v]{vf}[v];[0:a]afade=t=in:d=0.012,afade=t=out:st={max(0,d-0.012):.3f}:d=0.012[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 12 -preset veryfast -pix_fmt yuv420p -c:a pcm_s16le -ar 48000 {o}')
        segs.append(o)
    lst=f'{OUT}/{pid}_list.txt'; open(lst,'w').write(''.join(f"file '{s}'\n" for s in segs))
    sh(f'ffmpeg -v error -y -f concat -safe 0 -i {lst} -c copy {OUT}/{pid}_tondo.mkv')
    for s in segs: os.remove(s)
def audio(pid):
    f=f'{OUT}/{pid}_tondo.mkv'
    flt="highpass=f=90,afftdn=nr=8:nf=-42"
    r=subprocess.run(f'ffmpeg -v info -i {f} -vn -af "{flt},loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1',shell=True,capture_output=True,text=True).stdout
    j=json.loads(r[r.rindex('{'):r.rindex('}')+1])
    ln=f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    sh(f'ffmpeg -v error -y -i {f} -vn -af "{flt},{ln}" -ar 48000 -c:a pcm_s16le {OUT}/{pid}_a.wav')
def html_for(pid,v,pg):
    arg=v['arg']
    return prof.scena_html(pid,LABEL,TITLES[arg],run_prof.ARGT[arg][2],v['slides'],v['dur'],pg,f'{OUT}/{pid}.html')
def compose(pid,dur):
    sh(f'ffmpeg -v error -y -i {OUT}/{pid}_scena.mp4 -i {OUT}/{pid}_tondo.mkv -loop 1 -i {OUT}/mask.png -i {OUT}/{pid}_a.wav -filter_complex "[1:v][2:v]alphamerge[t];[0:v][t]overlay=1566:130:shortest=1[v]" -map "[v]" -map 3:a -t {dur:.3f} -c:v libx264 -preset veryfast -crf 14 -pix_fmt yuv420p -c:a pcm_s16le -ar 48000 {OUT}/{pid}.mkv')
if __name__=='__main__':
    only=sys.argv[1:]
    make_mask()
    R=run_prof.build_all({})
    jobs=[];meta={}
    for pid,v in R.items():
        if only and pid not in only: continue
        sl=html_for(pid,v,pages.PAGE[pid])
        ev=[]
        for s in sl:
            ev+= [s['t0']+0.2,s['t1']-0.2]+[c['t'] for c in s['cards']]+[m['t']+0.3 for m in s['imgs']]
        jobs.append((f'{OUT}/{pid}.html',v['dur'],ev,f'{OUT}/{pid}_scena.mp4',{'pre':0.7,'post':0.9}))
        meta[pid]=v
        json.dump({'slides':[{'page':s['page'],'t0':s['t0'],'t1':s['t1'],'cards':[c['t'] for c in s['cards']]} for s in sl],'dur':v['dur'],'keeps':v['keeps']},open(f'{OUT}/{pid}.json','w'))
    # audio/tondo in parallelo con la resa
    import threading
    def at():
        for pid,v in meta.items(): tondo(pid,v['keeps']); audio(pid)
    th=threading.Thread(target=at);th.start()
    render_many(jobs,procs=3)
    th.join()
    for pid,v in meta.items(): compose(pid,v['dur'])
    open(f'{OUT}/fatto','w').write('ok')
