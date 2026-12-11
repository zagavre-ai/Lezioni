import sys,os,json,subprocess
sys.path.insert(0,'.')
from scn4 import *
from PIL import Image,ImageDraw
mk=f'{OUT}/mask.png'
if not os.path.exists(mk):
    im=Image.new('L',(228,228),0); ImageDraw.Draw(im).ellipse((1,1,226,226),fill=255); im.save(mk)
def compose(k,groups=None):
    G=json.load(open(W+'/groups.json'))[k] if groups is None else None
    plen=dur(f'{W}/piece/{k}.mov')
    files=[f'{OUT}/{k}_g{i}.mp4' for i in range(len(G))]
    lst=f'{OUT}/{k}_list.txt'; open(lst,'w').write('\n'.join(f"file '{f}'" for f in files))
    fc="[1:v]scale=228:228:flags=lanczos[c];[c][2:v]alphamerge[ca];[0:v][ca]overlay=1541:136:shortest=1[v];"+f"[v]fade=t=out:st={plen-0.4:.3f}:d=0.4:color=white[vo];[1:a]aformat=channel_layouts=stereo,aresample=48000[ao]"
    o=f'{OUT}/prof_{k}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-i',f'{W}/piece/{k}.mov','-loop','1','-framerate','30','-i',mk,'-filter_complex',fc,'-map','[vo]','-map','[ao]','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-t',f'{plen:.3f}',o],check=True)
    return o
def intro():
    plen=dur(f'{W}/piece/intro.mov')
    html=cover_html(True,1,card='Per terminare la produzione di un prodotto tessile si ricorre a diverse rifiniture di estetica come l’utilizzo di coloranti, tinture o stampe.',tcard=1.4)
    p=write('intro_cover',html); v=f'{OUT}/intro_m.mp4'
    render_scene(p,[0.2,0.4,0.8,1.4],plen,v)
    fc="[1:v]scale=228:228:flags=lanczos[c];[c][2:v]alphamerge[ca];[0:v][ca]overlay=1541:136:shortest=1[v];"+f"[v]fade=t=out:st={plen-0.4:.3f}:d=0.4:color=white[vo];[1:a]aformat=channel_layouts=stereo,aresample=48000[ao]"
    o=f'{OUT}/prof_intro.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-i',f'{W}/piece/intro.mov','-loop','1','-framerate','30','-i',mk,'-filter_complex',fc,'-map','[vo]','-map','[ao]','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-t',f'{plen:.3f}',o],check=True)
    return o
if __name__=='__main__':
    for k in sys.argv[1:]:
        print(intro() if k=='intro' else compose(k))
