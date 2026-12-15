import subprocess, numpy as np, os, json
from PIL import Image, ImageDraw
os.makedirs('out',exist_ok=True)
SRC='/work/lez05/Lezione.5.-.Made.in.Italy.mp4'
# maschera tonda
S=4;m=Image.new('L',(300*S,300*S),0);ImageDraw.Draw(m).ellipse((2*S,2*S,298*S,298*S),fill=255);m.resize((300,300),Image.LANCZOS).save('out/mask.png')
# cerchio dalla registrazione (centro 810,437; taglio 58x58 interno per evitare il bordo)
if not os.path.exists('out/circ_full.mp4'):
    subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-an','-vf','crop=52:52:784:412,scale=300:300:flags=lanczos,unsharp=5:5:0.8:5:5:0.0,eq=contrast=1.05:saturation=1.05,fps=30','-c:v','libx264','-preset','veryfast','-crf','10','-pix_fmt','yuv420p','out/circ_full.mp4'],check=True)
# audio pulito (senza guadagno): passa-alto 70 Hz + riduzione leggera del rumore
if not os.path.exists('out/prof_pulito.wav'):
    subprocess.run(['ffmpeg','-v','error','-y','-i','/work/lez05/orig.wav','-af','highpass=f=70,afftdn=nr=6:nf=-48:tn=0','-ar','48000','-ac','1','out/prof_pulito.wav'],check=True)
print('ok')
