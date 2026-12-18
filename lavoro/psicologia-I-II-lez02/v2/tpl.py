from lib import *
from scheda import *
from content import *
from docente import *
import numpy as np
PAN='#14295E';BORD='#3F62B0'
def dwrap(inner):return inner
def lab(t,y=70):return f'<div style="position:absolute;left:100px;top:{y}px;font:700 30px Figtree;letter-spacing:.16em;color:#FFE600">{E_(t)}</div>'
def head(t,y=120,fs=66):return f'<div class="bri" style="position:absolute;left:100px;top:{y}px;width:1720px;font-size:{fs}px;line-height:1.05;color:#fff">{E_(t)}</div>'
def dfoot(p):return foot(p,True)
def lines_html(label,hd,lines,act,pag,top=300,fs=40,pad=18,gap=22):
    h=lab(label)+head(hd)
    h+=f'<div style="position:absolute;left:100px;top:{top}px;width:1720px;display:flex;flex-direction:column;gap:{gap}px">'
    for i,t in enumerate(lines):
        if i>act:break
        on=(i==act);bd='6px solid #FFE600' if on else f'2px solid {BORD}'
        dot='<div style="position:absolute;left:-16px;top:-16px;width:32px;height:32px;border-radius:50%;background:#FFE600;border:4px solid #0B1530"></div>' if on else ''
        h+=f'<div style="position:relative;padding:{pad}px 34px;background:{PAN};border:{bd};border-radius:16px;font:{700 if on else 600} {fs}px/1.25 Figtree;color:{"#fff" if on else "#C8D6F5"}">{dot}{E_(t)}</div>'
    h+='</div>'+dfoot(pag);return h
def states_lines(prefix,label,hd,lines,pag,fs=40,top=300):
    n=[]
    for j in range(len(lines)):
        nm=f'{prefix}_{j}';shots([(nm,lines_html(label,hd,lines,j,pag,top,fs),True)]);n.append(png(nm))
    # stato finale senza evidenziazione
    nm=f'{prefix}_end';shots([(nm,lines_html(label,hd,lines,99,pag,top,fs),True)]);n.append(png(nm))
    return n
def ph_time(text,st,ph,start=0):
    """istante (s) di una frase-chiave nel testo, interpolando dentro la sua frase. st = (S,times,dur)"""
    S,tm,d=st;i=text.lower().find(ph.lower(),start)
    if i<0:return None,start
    # frase che contiene l'indice
    pos=0
    for k,s in enumerate(S):
        j=text.find(s,pos)
        if j<0:j=pos
        if i<j+len(s)+1:
            end=tm[k+1] if k+1<len(tm) else d
            return tm[k]+(end-tm[k])*max(0,(i-j))/max(1,len(s)),i+1
        pos=j+len(s)
    return d*0.9,i+1
def vst(name,text):
    p,d=voice(name,text);S=sentences(text);return p,d,(S,sent_times(p,text,d),d)
