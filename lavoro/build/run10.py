import sys; sys.path.insert(0,'/tmp/claude-0/w/build')
import lez10
from lez10 import *
import prof
def Q(k): return scene_quiz('Q%d'%k,k,'QUIZ %d'%k,('Quiz · '+TOPICS[k-1],"5 domande · per continuare serve almeno l'80%"))
OLD=json.load(open(B+'/pages.json')) if os.path.exists(B+'/pages.json') else []
FIRST={}
for _p,_n in OLD:
    k=os.path.basename(_p)[:len('00_XXXX')].split('_')
    key='_'.join(os.path.basename(_p).split('_')[:2]) if not os.path.basename(_p).startswith('01_cover') else '01_cover'
    FIRST[key]=min(FIRST.get(key,10**6),_n)
def setp(name):
    k='_'.join(name.split('_')[:2]) if name!='01_cover' else name
    if k in FIRST: PAGE[0]=FIRST[k]-1
def build():
    PAGE[0]=1
    sc=[]; A=sc.append
    _orig_np=scn.newpage
    setp('00_sigla'); A(scene_sigla('00_sigla')); setp('01_cover'); A(scene_cover_kore('01_cover')); setp('02_intro'); A(prof.scene_intro_prof('02_intro')); setp('03_argomenti'); A(scene_argomenti('03_argomenti'))
    setp('04_T1'); A(scene_title('04_T1',1)); setp('05_D1'); A(prof.scene_prof('05_D1','D1')); setp('06_AP1'); A(scene_ap('06_AP1','AP_T1',SEC(1),*AP['AP_T1'])); setp('07_MAP1'); A(scene_map('07_MAP1','MAP_T1','MAP_T1')); setp('08_PIL1'); A(scene_pillola('08_PIL1','PIL_T1',1)); A(Q(1))
    setp('09_T2'); A(scene_title('09_T2',2)); setp('10_D2A'); A(prof.scene_prof('10_D2A','D2A')); setp('11_AP2A'); A(scene_ap('11_AP2A','AP_T2A',SEC(2),*AP['AP_T2A'])); setp('12_D2B'); A(prof.scene_prof('12_D2B','D2B')); setp('13_AP2B'); A(scene_ap('13_AP2B','AP_T2B',SEC(2),*AP['AP_T2B'])); setp('14_MAP2'); A(scene_map('14_MAP2','MAP_T2','MAP_T2')); setp('15_PIL2'); A(scene_pillola('15_PIL2','PIL_T2',2)); A(Q(2))
    setp('16_T3'); A(scene_title('16_T3',3)); setp('17_D3'); A(prof.scene_prof('17_D3','D3')); setp('18_AP3'); A(scene_ap('18_AP3','AP_T3',SEC(3),*AP['AP_T3'])); setp('19_MAP3'); A(scene_map('19_MAP3','MAP_T3','MAP_T3')); setp('20_PIL3'); A(scene_pillola('20_PIL3','PIL_T3',3)); A(Q(3))
    setp('21_T4'); A(scene_title('21_T4',4)); setp('22_D4'); A(prof.scene_prof('22_D4','D4')); setp('23_AP4'); A(scene_ap('23_AP4','AP_T4',SEC(4),*AP['AP_T4'])); setp('24_MAP4'); A(scene_map('24_MAP4','MAP_T4','MAP_T4')); setp('25_PIL4'); A(scene_pillola('25_PIL4','PIL_T4',4)); A(Q(4))
    setp('26_T5'); A(scene_title('26_T5',5)); setp('27_D5'); A(prof.scene_prof('27_D5','D5')); setp('28_AP5'); A(scene_ap('28_AP5','AP_T5',SEC(5),*AP['AP_T5'])); setp('29_MAP5'); A(scene_map('29_MAP5','MAP_T5','MAP_T5')); setp('30_PIL5'); A(scene_pillola('30_PIL5','PIL_T5',5)); A(Q(5))
    setp('31_GLOS'); A(scene_glossario('31_GLOS')); setp('32_RIP'); A(scene_ripasso('32_RIP')); setp('33_MAPF'); r=scene_map('33_MAPF','MAP_FIN','MAP_FIN'); r['tl']='MF'; A(r); setp('34_VER'); A(scene_verifica('34_VER'))
    setp('35_FIN'); A(scene_finale('35_FIN')); setp('36_CI'); A(lez10.scene_compiti_intro('36_CI')); setp('37_COMP'); A(lez10.scene_compiti('37_COMP'))
    return sc
if __name__=='__main__':
    sc=build()
    json.dump(sc,open(B+'/scenes.json','w'),indent=1)
    newnames={os.path.basename(p) for p,n in PAGES}
    merged=[[p,n] for p,n in OLD if os.path.basename(p) not in newnames]+[[p,n] for p,n in PAGES]
    json.dump(merged,open(B+'/pages.json','w'))
    print('PRONTO',sum(s['dur'] for s in sc)/60,'min',flush=True)
