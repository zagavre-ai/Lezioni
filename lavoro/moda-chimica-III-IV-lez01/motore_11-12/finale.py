import sys,json,shutil; sys.path.insert(0,'/tmp/w/build')
from lezione import *
from assembla import assembla
from sottotitoli import vtt
info={}
for f in ['info_all.json','info_A0.json','info_A1.json']:
    p=f'{W}/p/{f}'
    if os.path.exists(p): info.update(json.load(open(p)))
D=lambda k:f'{W}/p/{k}.mp4'; Vv=lambda k:f'{W}/v/{k}.mp4'
ORDINE=[('SIG',SIG+'/Sigla_Chimica_moda_15s.mp4',0),('COP',Vv('COP'),0),('D_A0',D('A0'),1)]
def arg(i,seq):
    o=[(f'T{i}',Vv(f'T{i}'),0)]
    for s in seq:
        if s.startswith('A') and s[1:2].isdigit() and s not in('AN',) and not s.startswith('AN'): o.append((f'D_{s}',D(s),1))
        else: o.append((s,Vv(s),0))
    o+=[(f'P{i}',Vv(f'P{i}'),0),(f'Q{i}',Vv(f'Q{i}'),0)]
    return o
ORDINE+=arg(1,['A1','AN1','M1'])
ORDINE+=arg(2,['A2a','AN2','A2b','AN3','M2'])
ORDINE+=arg(3,['A3','AN4','M3'])
ORDINE+=arg(4,['A4','AN5'])
ORDINE+=arg(5,['A5a','AN6','A5b','AN7','A5c','M4'])
ORDINE+=[('GL',Vv('GL'),0),('RF',Vv('RF'),0),('MF',Vv('MF'),0),('VER',Vv('VER'),0),('FIN',Vv('FIN'),0),('SIGF',SIG+'/Sigla_finale_5s_con_avviso_diritti.mp4',0),('CI',Vv('CI'),0),('CO',Vv('CO'),0)]
def kore():
    """sottotitoli della voce narrante: [(t_assoluto,t_fine,testo)] dato offset di inizio pezzo"""
    return None
if __name__=='__main__':
    miss=[n for n,f,_ in ORDINE if not os.path.exists(f)]
    print('mancano file',miss)
    if miss: sys.exit(1)
    out=f'{W}/Chimica_Lez1_Parte1_1080p.mp4'
    tl,g=assembla(ORDINE,out)
    json.dump(tl,open(W+'/timeline_Parte1.json','w'),ensure_ascii=False)
    print('durata',sum(t[2] for t in tl),'gain',g)
