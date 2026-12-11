import json,re,os,subprocess,html as H
from PIL import ImageFont
W='/tmp/claude-0/s/646679560834/scratchpad/work'
FREG=ImageFont.truetype('/root/.fonts/Figtree-Regular.ttf',40)
FBOLD=ImageFont.truetype('/root/.fonts/Figtree-Bold.ttf',40)
MATERIA='Chimica applicata e nobilitazione dei materiali per i prodotti della moda'
MATERIA_UP=MATERIA.upper()
TITOLO='Coloranti e stampe'
DOCENTE='Prof.ssa Piera Caputi'
ARGS=['La luce e il colore','Coloranti: struttura e classificazione','Coloranti naturali e sintetici','Tintura e stampa tessile','Analisi dei coloranti']
def fix(s):
    s=s.replace('4000 A° (Angstrom) e 7000 A˚','4000 Å (angstrom) e 7000 Å').replace('Caesalpina','Caesalpinia')
    return s
def cap(s):
    return s[0].upper()+s[1:] if s else s
def toks(s):
    out=[];bold=False
    for part in re.split(r'(⟦|⟧)',s):
        if part=='⟦': bold=True
        elif part=='⟧': bold=False
        elif part:
            for w in re.findall(r'\S+',part): out.append((w,bold))
    return out
def nlines(s,width=1200):
    lines=1;cur=0
    for w,b in toks(s):
        f=FBOLD if b else FREG
        ww=f.getlength(w+' ')
        if cur+ww>width and cur>0: lines+=1;cur=ww
        else: cur+=ww
    return lines
def card_h(s): return nlines(s)*60+50
def to_html(s):
    out=''
    for part in re.split(r'(⟦.*?⟧)',s):
        if part.startswith('⟦'): out+='<b>'+H.escape(part[1:-1])+'</b>'
        else: out+=H.escape(part)
    return out
def keyterms(s):
    return [t.strip(' -') for t in re.findall(r'⟦(.*?)⟧',s)]
def dur(path):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',path],capture_output=True,text=True).stdout)
def pages():
    G=json.load(open(W+'/groups.json'))
    P={};p=3
    for k in range(1,6):
        P[f'A{k}']=p; p+=len(G[f'A{k}'])
        P[f'appr{k}']=p;P[f'map{k}']=p+1;P[f'pil{k}']=p+2;P[f'quiz{k}']=p+3;p+=4
    P['concl']=p;p+=len(G['concl'])
    for n in ['gloss','ripf','mapf','ver','comp']: P[n]=p;p+=1
    P['tot']=p-1
    return P
