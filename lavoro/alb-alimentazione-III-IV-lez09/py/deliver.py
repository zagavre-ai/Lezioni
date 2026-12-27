# -*- coding: utf-8 -*-
import sys,os,json,shutil,subprocess,hashlib,glob
sys.path.insert(0,'/tmp/claude-0/s/518906046507/scratchpad/lav/py')
from lib import *
import quizdata as QD, voci as VO
ASM=f'{LAV}/asm'; CON=f'{LAV}/consegna'; os.makedirs(CON,exist_ok=True)
KT=f'{KIT}/tools'
def jsons():
    q={k:{'title':t,'items':items} for k,(t,items) in QD.QUIZ.items()}
    json.dump(q,open(f'{CON}/quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
    json.dump({'title':'Verifica finale · Bevande','soglia':0.8,'items':QD.verifica()},open(f'{CON}/verifica.json','w'),ensure_ascii=False,indent=1)
    json.dump({'titolo':QD.COMPITI_TITOLO,'esercizi':[{'testo':t} for t in VO.COMPITI]},open(f'{CON}/compiti.json','w'),ensure_ascii=False,indent=1)
def parte(n):
    base=f'Scienza_alimentazione_Lez9_Parte{n}_1080p'; mp4=f'{ASM}/{base}.mp4'
    shutil.copy(f'{ASM}/timeline_Parte{n}.json',f'{CON}/timeline_Parte{n}.json')
    subprocess.run([sys.executable,f'{LAV}/py/subs.py',str(n),f'{CON}/{base}.vtt'],check=True)
    subprocess.run([sys.executable,f'{KT}/scheda_da_timeline.py',mp4,f'{CON}/timeline_Parte{n}.json',f'{CON}/quiz_argomenti.json',f'Bevande · Parte {n}',f'{CON}/scheda_pubblicazione_Parte{n}.json',MATERIA],check=True)
    # video a pezzi da 90 MB + sha256
    for f in glob.glob(f'{CON}/{base}.mp4.parte_*'): os.remove(f)
    subprocess.run(['split','-b','90M','-d','-a','2',mp4,f'{CON}/{base}.mp4.parte_'],check=True)
    h=hashlib.sha256()
    lines=[]
    for f in sorted(glob.glob(f'{CON}/{base}.mp4.parte_*')):
        d=hashlib.sha256(open(f,'rb').read()).hexdigest(); lines.append(f'{d}  {os.path.basename(f)}')
    open(f'{CON}/{base}.mp4.sha256','w').write('\n'.join(lines)+'\n')
    with open(mp4,'rb') as fh:
        for ch in iter(lambda:fh.read(1<<24),b''): h.update(ch)
    open(f'{CON}/{base}.mp4.sha256_intero','w').write(f'{h.hexdigest()}  {base}.mp4\n')
if __name__=='__main__':
    jsons()
    for n in map(int,sys.argv[1:]): parte(n)
