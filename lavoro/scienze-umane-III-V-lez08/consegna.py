# -*- coding: utf-8 -*-
import json, sys, os, subprocess, shutil
sys.path.insert(0,'/home/user/lav/src')
import core, lib, vtt
L='/home/user/lav/'; NAME='Scienze_umane_Lez8_Parte1_1080p'
def main():
    tl=json.load(open(L+'tl_pezzi.json')); out=[]
    for n,t,d in tl:
        if n.startswith('titolo'): n='T'+n[6:]
        elif n.startswith('quiz'): n='Q'+n[4:]
        elif n.startswith('P') and n[1:].isdigit(): n='D'+n[1:]
        elif n=='verifica': n='VERIFICA'
        elif n=='compiti_intro': n='COMPITI'
        out.append([n,round(t,3),round(d,3)])
    json.dump(out,open(L+'timeline_Parte1.json','w'),ensure_ascii=False)
    for g in ('/home/claude/v5/snd/',):
        os.makedirs(g,exist_ok=True); shutil.copy(lib.K+'suoni/quiz.wav',g+'quiz.wav')
    r=subprocess.run(['python3','/home/user/Lezioni/kit/tools/controllo_jingle.py',L+NAME+'.mp4',L+'timeline_Parte1.json'],capture_output=True,text=True)
    open(L+'controllo_jingle.txt','w').write(r.stdout+r.stderr)
    subprocess.run(['python3','/home/user/Lezioni/kit/tools/scheda_da_timeline.py',L+NAME+'.mp4',L+'timeline_Parte1.json',L+'quiz_argomenti.json','Scienze umane III-V · Lezione 8 · Sistemi economici e politici · Parte 1',L+'scheda_pubblicazione_Parte1.json','Scienze umane'],check=True)
    vtt.main(L+'tl_pezzi.json',L+NAME+'.vtt')
    print(r.stdout)
if __name__=='__main__': main()
