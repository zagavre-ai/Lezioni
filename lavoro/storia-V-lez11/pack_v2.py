import sys, os, json, re, shutil, subprocess, datetime
sys.path.insert(0, '/home/user/work/build')
B = '/home/user/work/build'
W = '/home/user/work'
OUT = B + '/consegna_v2'
os.makedirs(OUT, exist_ok=True)
V = B + '/Storia_Lez11_Parte1_1080p.mp4'
V2 = B + '/Storia_Lez11_Parte1_1080p_v2.mp4'
if os.path.exists(V) and not os.path.exists(V2):
    os.rename(V, V2)
from subs import make_vtt
tl = json.load(open(B + '/tl_raw.json'))
n = make_vtt(tl['tl'], OUT + '/Storia_Lez11_Parte1_v2.vtt')
full = json.load(open(B + '/timeline_Parte1_full.json'))
json.dump(full['tl'], open(OUT + '/timeline_Parte1_v2.json', 'w'))
subprocess.run([sys.executable, '/home/user/Lezioni/kit/tools/scheda_da_timeline.py', V2, OUT + '/timeline_Parte1_v2.json',
                B + '/consegna/quiz_argomenti.json', "Storia V · L'URSS di Stalin (1924-1939)",
                OUT + '/scheda_pubblicazione_Parte1_v2.json', 'Storia V'], check=True)
st = {nm: s for nm, s, d in full['tl']}
sc = json.load(open(OUT + '/scheda_pubblicazione_Parte1_v2.json'))
sc['t_verifica'] = round(st['VF'], 3)
sc['t_compiti'] = round(st['CI'], 3)
json.dump(sc, open(OUT + '/scheda_pubblicazione_Parte1_v2.json', 'w'), ensure_ascii=False, indent=1)
print('vtt', n, 't_verifica', sc['t_verifica'], 't_compiti', sc['t_compiti'])
