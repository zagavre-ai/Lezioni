# sottotitoli .vtt del docente, nei tempi del video finale; trascrizione automatica con i termini corretti a mano
import sys,os,re,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,'..')
import lez
TL,OUT=sys.argv[1:3]
M='/tmp/claude-0/s/586711158675/scratchpad/m'
segs=json.load(open(M+'/trasc.json'))
FIX=[(r'[Hh]e+b+[ie]?n+g+\s*[Hh]ou?se|[Hh]ebb?inghouse|Hebinghaus|Hebbinghaus|Hebbing\s*house|Hebing\s*House|Ebbinghouse|Ebbinghous','Ebbinghaus'),
 (r'\bBartre\b|\bBartle+t+\b|Bartleth','Bartlett'),(r'Alan Badley|Badley|Baddley','Baddeley'),(r'Frederick','Frederic'),
 (r'ipertonica timesica|ipertonica\s+timesica|ipertimesica','ipertimesica'),(r'viso spaziale|visospaziale|viso-spaziale','visuo-spaziale'),
 (r'\bM ABT\b|\bM\s?ABT\b','MBT'),(r'ememoria','memoria'),(r'\bamnestiche\b','mnestiche'),(r'effetto Ebbing\w+','effetto Ebbinghaus'),
 (r'Alois Alzheimer nel 1906','Alois Alzheimer nel 1906')]
def clean(t):
    t=re.sub(r'[\u0400-\u04FF]+','',t)
    for a,b in FIX:t=re.sub(a,b,t)
    t=re.sub(r'\b(Yeah|Uh|Hm|Mmm)\b\.?','',t).strip()
    return re.sub(r'\s+',' ',t)
def ts(s):
    h,r=divmod(s,3600);m,r=divmod(r,60);return '%02d:%02d:%06.3f'%(h,m,r)
tl={n:(t,d) for n,t,d in json.load(open(TL))}
out=['WEBVTT','']
for k,(a,b) in lez.D.items():
    if k not in tl:continue
    t0,_=tl[k];aq=round(a*30)/30
    words=[]
    for s in segs:
        if s['fine']<a or s['inizio']>b:continue
        # parole del segmento
        cur=None;ws=[]
        for t,tk in s['parole']:
            if tk.startswith(' ') or cur is None:
                if cur:ws.append(cur)
                cur=[t,tk.strip()]
            else:cur[1]+=tk
        if cur:ws.append(cur)
        txt=clean(' '.join(w for _,w in ws))
        if not txt or not re.search('[a-zA-Zàèéìòù]',txt):continue
        # blocchi per segmento, max ~84 caratteri
        toks=txt.split();ws=[w for w in ws if re.search('[A-Za-zàèéìòù]',w[1])] or ws
        n=len(toks);i=0
        while i<n:
            L=0;j=i
            while j<n and L+len(toks[j])+1<=80:L+=len(toks[j])+1;j+=1
            j=max(j,i+1)
            # tempo: proporzionale sulle parole del segmento
            t_in=ws[min(len(ws)-1,int(i*len(ws)/n))][0];t_out=(ws[min(len(ws)-1,int(j*len(ws)/n))][0] if j<n else s['fine'])
            if t_out-t_in<1.0:t_out=t_in+1.0
            if t_out-t_in>6:t_out=t_in+6
            if t_in<a or t_in>b:i=j;continue
            txtb=' '.join(toks[i:j]);half=txtb.rfind(' ',0,len(txtb)//2+10) if len(txtb)>42 else -1
            if half>0:txtb=txtb[:half]+'\n'+txtb[half+1:]
            out.append('%s --> %s\n%s\n'%(ts(t0+t_in-aq),ts(t0+min(t_out,b)-aq),txtb));i=j
open(OUT,'w').write('\n'.join(out));print(len(out)//2,'sottotitoli')
