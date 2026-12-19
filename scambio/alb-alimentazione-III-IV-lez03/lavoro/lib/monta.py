import sys, json, re, os, subprocess
sys.path.insert(0,'/home/work/lib')
from kore import *
from cifre import cifre
V=json.load(open('/home/work/voci/nuove.json')); TXT={v['nome']:v['testo'] for v in V}
TXT['INTRO1']="Benvenuti alla lezione di Scienza e cultura dell'alimentazione: i cereali. Vedremo come sono fatti i cereali e la loro storia, il frumento e le farine, il pane e la pasta, il riso, il mais, gli altri cereali e i tuberi."
SU='/home/user/Lezioni/kit/suoni/'; IM='/home/work/img/'; SC='/home/work/sc/'; os.makedirs(SC,exist_ok=True)
def frasi(t): return [x.strip() for x in re.split(r'(?<=[.?!])\s+',t) if x.strip()]
def wav(n): return f'/home/work/vox/{n}.wav'
def fatto(out): return os.path.exists(out) and os.path.getsize(out)>10000
def copertina():
    out=SC+'cop.mp4'
    if fatto(out): return out
    righe=["Come sono fatti i cereali e la loro storia","Il frumento e le farine","Il pane e la pasta","Il riso","Il mais","Gli altri cereali e i tuberi"]
    scena('copertina','Scienza e cultura dell\'alimentazione','I cereali',righe,wav('INTRO1'),out,img=IM+'IMG_COPERTINA.png',lead=0.8,coda=2.4,suoni=[(SU+'trans.wav',0.4,1.0)])
    return out
def titolo(n):
    from topics import T
    out=SC+f'tit{n}.mp4'
    if fatto(out): return out
    d=5.4; subprocess.run(['ffmpeg','-v','error','-y','-i',f'/home/work/blu/titolo{n}.mp4','-i',SU+'trans.wav','-i',SU+'titolo.wav','-i',SU+'trans.wav','-filter_complex',
      f'[1:a]aresample=48000,adelay=0|0[a1];[2:a]aresample=48000,adelay=1600|1600[a2];[3:a]aresample=48000,adelay=3400|3400[a3];[a1][a2][a3]amix=inputs=3:normalize=0,apad,atrim=0:{d}[a]',
      '-map','0:v','-vf','fade=t=in:d=0.4,fade=t=out:st=5.0:d=0.4','-map','[a]','-t',str(d),'-c:v','libx264','-preset','veryfast','-crf','14','-c:a','aac','-b:a','192k','-ar','48000',out],check=True)
    return out
def approf(n):
    out=SC+f'ap{n}.mp4'
    if fatto(out): return out
    f=frasi(TXT[f'AP{n}']); tit=cifre(f[0]); righe=[cifre(x) for x in f[1:]]
    scena('cap','Approfondimento',tit,righe,wav(f'AP{n}'),out,img=IM+f'IMG_AP{n}.png',imgs=[IM+f'IMG_AP{n}.png']*len(righe),lead=1.8,coda=2.4,suoni=[(SU+'trans.wav',0,1.0),(SU+'trans.wav',-2.1,1.0)])
    return out

def pillola(n):
    out=SC+f'pil{n}.mp4'
    if fatto(out): return out
    f=frasi(TXT[f'PIL{n}']); tit=cifre(f[0].split(':',1)[1].strip().rstrip('.')); tit=tit[:1].upper()+tit[1:]
    scena('pillola','Ripasso',tit,[cifre(x) for x in f[1:]],wav(f'PIL{n}'),out,lead=2.2,coda=2.4,suoni=[(SU+'repaso.wav',0,1.0),(SU+'trans.wav',-2.1,1.0)])
    return out
def quiz(n):
    out=SC+f'quiz{n}.mp4'
    if fatto(out): return out
    d=4.0+6.66+1.4
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'/home/work/blu/quiz{n}.mp4','-i',SU+'quiz.wav','-i',wav('QUIZ'),'-filter_complex',
      f'[1:a]aresample=48000,adelay=500|500[a1];[2:a]aresample=48000,afade=t=in:d=0.03,afade=t=out:st=6.62:d=0.04,adelay=4000|4000[a2];[a1][a2]amix=inputs=2:normalize=0,apad,atrim=0:{d}[a]',
      '-map','0:v','-vf',f'tpad=stop_mode=clone:stop_duration=6,fade=t=in:d=0.3,fade=t=out:st={d-0.3}:d=0.3','-map','[a]','-t',str(d),'-c:v','libx264','-preset','veryfast','-crf','14','-c:a','aac','-b:a','192k','-ar','48000',out],check=True)
    return out
def verifica():
    out=SC+'ver.mp4'
    if fatto(out): return out
    d=2.2+6.77+1.4
    subprocess.run(['ffmpeg','-v','error','-y','-i','/home/work/blu/verifica.mp4','-i',SU+'trans.wav','-i',wav('VERIFICA'),'-filter_complex',
      f'[1:a]aresample=48000[a1];[2:a]aresample=48000,afade=t=in:d=0.03,afade=t=out:st=6.73:d=0.04,adelay=2200|2200[a2];[a1][a2]amix=inputs=2:normalize=0,apad,atrim=0:{d}[a]',
      '-map','0:v','-vf',f'tpad=stop_mode=clone:stop_duration=6,fade=t=in:d=0.3,fade=t=out:st={d-0.3}:d=0.3','-map','[a]','-t',str(d),'-c:v','libx264','-preset','veryfast','-crf','14','-c:a','aac','-b:a','192k','-ar','48000',out],check=True)
    return out
def glossario():
    out=SC+'gloss.mp4'
    if fatto(out): return out
    f=frasi(TXT['GLOSS']); scena('pillola','Parole chiave','Glossario',[cifre(x) for x in f[1:]],wav('GLOSS'),out,lead=2.2,coda=2.4,suoni=[(SU+'trans.wav',0,1.0),(SU+'trans.wav',-2.1,1.0)])
    return out
def ripasso():
    out=SC+'rfin.mp4'
    if fatto(out): return out
    f=frasi(TXT['RFIN']); scena('ripasso','Ripasso finale','Argomento per argomento',[cifre(x) for x in f[1:]],wav('RFIN'),out,lead=2.2,coda=2.4,suoni=[(SU+'repaso.wav',0,1.0),(SU+'trans.wav',-2.1,1.0)])
    return out
def spiegone():
    out=SC+'spieg.mp4'
    if fatto(out): return out
    f=frasi(TXT['SPIEGONE'])[1:]; righe=[cifre(x) for x in f]; imgs=[]; cur=1
    for x in f:
        l=x.lower()
        if re.search('molitura|abburattamento',l): cur=4
        elif re.search('pane|pasta',l) and 'frumento' not in l: cur=5
        elif re.search('infine il riso|indica',l): cur=6
        elif 'adesso continuiamo' in l: cur=7
        elif re.search('valore nutritivo|glucidi',l): cur=3
        elif 'frumento' in l and 'tenero' in l: cur=3
        elif re.search('storia|orzo',l): cur=2
        elif re.search('cariosside|crusca|endosperma|monocotiledoni',l): cur=1
        imgs.append(IM+f'IMG_AP{cur}.png')
    scena('cap','Ripasso','Cosa abbiamo visto finora',righe,wav('SPIEGONE'),out,img=imgs[0],imgs=imgs,lead=1.8,coda=2.4,suoni=[(SU+'trans.wav',0,1.0),(SU+'trans.wav',-2.1,1.0)])
    return out
if __name__=='__main__':
    for w in sys.argv[1:]:
        print(w, globals()[w.rstrip('0123456789')](*( [int(re.sub(r'\D','',w))] if re.search(r'\d',w) else [] )),flush=True)
