import json,os,sys,subprocess
from vox import TEXTS
sys.path.insert(0,'.')
from common import *
import vox
from rend import render_scene
OUT=W+'/b/out'; os.makedirs(OUT,exist_ok=True)
SND='/home/user/Lezioni/kit/suoni'
P=json.load(open(W+'/pages.json'))
JS_EASE="const ease=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};"
FOOT=lambda n:f'<div class="foot"><span>{MATERIA_UP}</span><span>Pagina {n}</span></div>'
BLUE_CSS='''body{background:#0B1530}
.bg{position:absolute;border-radius:50%;filter:blur(60px);opacity:.55}
#b1{width:900px;height:900px;background:#2060AF}#b2{width:700px;height:700px;background:#3a2d8f}#b3{width:500px;height:500px;background:#FFE600;opacity:.16}
.bfoot{position:absolute;left:60px;right:60px;bottom:22px;display:flex;justify-content:space-between;font:700 20px FigB;color:#9db8e0;letter-spacing:.04em}
.lab{position:absolute;left:100px;top:110px;font:700 28px FigB;letter-spacing:.16em;color:#FFE600}'''
BLUE_JS="function bg(t){const a=document.getElementById('b1'),b=document.getElementById('b2'),c=document.getElementById('b3');a.style.left=(-200+120*Math.sin(t*.45))+'px';a.style.top=(-250+90*Math.cos(t*.37))+'px';b.style.left=(1250+110*Math.cos(t*.4))+'px';b.style.top=(450+110*Math.sin(t*.52))+'px';c.style.left=(760+160*Math.sin(t*.3))+'px';c.style.top=(-120+70*Math.cos(t*.6))+'px'}"
def blue_head(extra_css=''):
    return f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file://{W}/b/base.css"><style>{BLUE_CSS}{extra_css}</style></head><body><div class="bg" id="b1"></div><div class="bg" id="b2"></div><div class="bg" id="b3"></div>'
def write(name,html):
    p=f'{OUT}/{name}.html'; open(p,'w').write(html); return p
def mux(video,layers,total,out,fade_in=0.3,fade_out=0.4,color='white'):
    """layers: [(wav,offset,gain)]  -> mp4 finale della scena con audio"""
    ins=[];fl=[];k=0
    for wav,off,g in layers:
        ins+=['-i',wav]
        d=vox_dur(wav)
        fl.append(f'[{k+1}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g},afade=t=in:d=0.02,afade=t=out:st={max(0,d-0.04):.3f}:d=0.04,adelay={int(off*1000)}|{int(off*1000)}[a{k}]'); k+=1
    if k: mix=';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(k))+f'amix=inputs={k}:normalize=0:dropout_transition=0,apad,atrim=0:{total:.3f}[ao]'
    else: mix=f'anullsrc=r=48000:cl=stereo,atrim=0:{total:.3f}[ao]'
    vf=f'[0:v]fade=t=in:st=0:d={fade_in}:color={color},fade=t=out:st={total-fade_out:.3f}:d={fade_out}:color={color}[vo]' if fade_in else f'[0:v]fade=t=out:st={total-fade_out:.3f}:d={fade_out}:color={color}[vo]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',video]+ins+['-filter_complex',vf+';'+mix,'-map','[vo]','-map','[ao]','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-t',f'{total:.3f}',out],check=True)
def vox_dur(p): return dur(p)
def finish(name,html,events,total,layers,blue=False,still=None,fade_in=0.3):
    p=write(name,html); v=f'{OUT}/{name}_m.mp4'; o=f'{OUT}/{name}.mp4'
    render_scene(p,events,total,v,still=still if still is not None else total-1.5)
    mux(v,layers,total,o,fade_in=fade_in,color='#0B1530' if blue else 'white')
    return o
TRANS=SND+'/trans.wav'
