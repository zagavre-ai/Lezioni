import sys,os,json,re,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
def cr(p,d): return json.load(open(OUT+'%s/controllo_rapido_Scienza_alimentazione_Lez5_Parte%d_1080p.json'%(d,p)))
rows=[]
for p,d in ((1,'ctl1'),(2,'ctl')):
    j=cr(p,d); v=OUT+'Scienza_alimentazione_Lez5_Parte%d_1080p.mp4'%p
    fr=round(dur(v)*30)
    rows.append('| %d | %.2f | %d | %d | %s | %s | %d | %s |'%(p,j['durata_min'],fr,j['peso_MB'],j['LUFS'],j['picco_dBTP'],len(j['pause_mute']),j['ESITO']))
tab=json.load(open(HERE+'/tabella_tagli.json'))
mm=lambda t:'%d:%02d'%(int(t//60),int(t%60))
tt='\n'.join('| %s | %s | %s | %s | %s | %s |'%(r[0],mm(r[1]),mm(r[2]),r[3],r[4],'sì' if r[5] else 'NO') for r in tab)
tim=json.load(open(OUT+'timbre.json'))
tb='\n'.join('| %s | %s | %s |'%(k,v[0],v[1]) for k,v in tim.items())
R=open(HERE+'/rapporto_template.md').read()
R=R.replace('{{TABELLA_PARTI}}','\n'.join(rows)).replace('{{TABELLA_TAGLI}}',tt).replace('{{TABELLA_TIMBRO}}',tb)
open(OUT+'RAPPORTO_REVISIONE.md','w').write(R); print('ok')
