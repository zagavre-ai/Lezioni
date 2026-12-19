# -*- coding: utf-8 -*-
import sys,re,os,subprocess,json;sys.path.insert(0,'/tmp/w/b')
from piece import *
from lib import render
from maps import M
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4,landscape
from PIL import Image,ImageDraw
import html as H
subprocess.run(['ffmpeg','-v','error','-y','-ss','20','-i',f'{W}/pc/t1_cam.mp4','-frames:v','1',f'{W}/png/camstill.png'])
cam=Image.open(f'{W}/png/camstill.png').convert('RGB').crop((0,0,412,309));mk=Image.open(f'{W}/g/mask.png')
sids=[]
for s in ORDER:
    if s not in sids: sids.append(s)
jobs=[]
for s in sids:
    p=f'{W}/g/h/pd_{s}.html'
    h=cover_html(False) if s=='cover' else slide_html(s,-1,PAGE[s],True,pk_of(s))
    if s=='cover': h=re.sub(r'<div class="ar">.*?</div></div>','',h,flags=re.S) if False else h
    open(p,'w').write(h);jobs.append({'html':p,'png':f'{W}/png/pd_{s}.png'})
# copertina dispensa/mappe: solo materia e titolo
for nm,lab in [('cov_disp',''),('cov_map','MAPPE')]:
    h=cover_html(False);h=re.sub(r'<div class="ar">.*?</p></div>','',h,flags=re.S)
    if lab: h=h.replace('PSICOLOGIA · VIDEOLEZIONE',f'{lab} · PSICOLOGIA')
    h=h.replace('class="bar" style="top:470px"','class="bar" style="top:470px"')
    p=f'{W}/g/h/{nm}.html';open(p,'w').write(h);jobs.append({'html':p,'png':f'{W}/png/{nm}.png'})
render(jobs)
for s in sids:
    if s=='cover': continue
    im=Image.open(f'{W}/png/pd_{s}.png').convert('RGB');im.paste(cam,(1428,148),mk);im.save(f'{W}/png/pd_{s}.png')
def txt(s):
    if s=='cover': return ['Psicologia','Il metodo di studio']
    a,t,lead,cards=SCR[s];out=[t]
    if lead: out.append(re.sub('<[^>]+>','',lead))
    out+=[re.sub('<[^>]+>','',(l+': ' if l else '')+x) for l,x in cards];return out
def pdf(out,pages):
    c=canvas.Canvas(out,pagesize=landscape(A4));pw,ph=landscape(A4);h=pw*9/16;y0=(ph-h)/2
    for img,lines in pages:
        c.drawImage(img,0,y0,pw,h)
        if lines:
            t=c.beginText(20,ph-y0-30);t.setTextRenderMode(3);t.setFont('Helvetica',10)
            for l in lines: t.textLine(l)
            c.drawText(t)
        c.showPage()
    c.setTitle('Psicologia · Il metodo di studio');c.save()
pages=[(f'{W}/png/cov_disp.png',txt('cover'))]+[(f'{W}/png/pd_{s}.png',txt(s)) for s in sids if s!='cover']
# pagina argomenti non necessaria: la copertina del video ha già la lista
pdf(f'{W}/Psicologia_Lez7_dispensa_A4.pdf',pages)
mp=[(f'{W}/png/cov_map.png',['MAPPE','Psicologia','Il metodo di studio'])]
for k in ['MAP1','MAP2','MAP3','MAP4','MAPF1','MAPF2','MAPF3']:
    mp.append((f'{W}/png/mp_{k}_fin.png',[M[k]['titolo']]+[re.sub('<br>',' ',v[5]) for v in M[k]['nodi'].values()]))
pdf(f'{W}/Psicologia_Lez7_mappe_A4.pdf',mp);print('pdf ok',len(pages),len(mp))
