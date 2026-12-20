import sys; sys.path.insert(0,'/tmp/claude-0/w/build')
import lez10
from lez10 import *
import prof
def Q(k): return scene_quiz('Q%d'%k,k,'QUIZ %d'%k,('Quiz · '+TOPICS[k-1],"5 domande · per continuare serve almeno l'80%"))
def build():
    PAGE[0]=1
    sc=[]; A=sc.append
    A(scene_sigla('00_sigla')); A(scene_cover_kore('01_cover')); A(prof.scene_intro_prof('02_intro')); A(scene_argomenti('03_argomenti'))
    A(scene_title('04_T1',1)); A(prof.scene_prof('05_D1','D1')); A(scene_ap('06_AP1','AP_T1',SEC(1),*AP['AP_T1'])); A(scene_map('07_MAP1','MAP_T1','MAP_T1')); A(scene_pillola('08_PIL1','PIL_T1',1)); A(Q(1))
    A(scene_title('09_T2',2)); A(prof.scene_prof('10_D2A','D2A')); A(scene_ap('11_AP2A','AP_T2A',SEC(2),*AP['AP_T2A'])); A(prof.scene_prof('12_D2B','D2B')); A(scene_ap('13_AP2B','AP_T2B',SEC(2),*AP['AP_T2B'])); A(scene_map('14_MAP2','MAP_T2','MAP_T2')); A(scene_pillola('15_PIL2','PIL_T2',2)); A(Q(2))
    A(scene_title('16_T3',3)); A(prof.scene_prof('17_D3','D3')); A(scene_ap('18_AP3','AP_T3',SEC(3),*AP['AP_T3'])); A(scene_map('19_MAP3','MAP_T3','MAP_T3')); A(scene_pillola('20_PIL3','PIL_T3',3)); A(Q(3))
    A(scene_title('21_T4',4)); A(prof.scene_prof('22_D4','D4')); A(scene_ap('23_AP4','AP_T4',SEC(4),*AP['AP_T4'])); A(scene_map('24_MAP4','MAP_T4','MAP_T4')); A(scene_pillola('25_PIL4','PIL_T4',4)); A(Q(4))
    A(scene_title('26_T5',5)); A(prof.scene_prof('27_D5','D5')); A(scene_ap('28_AP5','AP_T5',SEC(5),*AP['AP_T5'])); A(scene_map('29_MAP5','MAP_T5','MAP_T5')); A(scene_pillola('30_PIL5','PIL_T5',5)); A(Q(5))
    A(scene_glossario('31_GLOS')); A(scene_ripasso('32_RIP')); r=scene_map('33_MAPF','MAP_FIN','MAP_FIN'); r['tl']='MF'; A(r); A(scene_verifica('34_VER'))
    A(scene_finale('35_FIN')); A(lez10.scene_compiti_intro('36_CI')); A(lez10.scene_compiti('37_COMP'))
    return sc
if __name__=='__main__':
    sc=build()
    json.dump(sc,open(B+'/scenes.json','w'),indent=1)
    json.dump([[p,n] for p,n in PAGES],open(B+'/pages.json','w'))
    print('PRONTO',sum(s['dur'] for s in sc)/60,'min',flush=True)
