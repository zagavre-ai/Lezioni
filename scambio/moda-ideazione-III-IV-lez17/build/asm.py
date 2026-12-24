import json,subprocess,os,sys
P='/work/out/p/';PR='/work/out/prof_'
SIG='/work/caputi/scambio/caputi/sigle/Sigla_Ideazione_progettazione_moda_15s.mp4'
SF='/home/user/Lezioni/kit/sigle/Sigla_finale_5s_con_avviso_diritti.mp4'
TIT=['Il costume spagnolo','Il costume olandese','Il costume inglese','Il costume francese','La reinterpretazione contemporanea']
seq=[('SIGLA',SIG,'Sigla'),('COVER',P+'cover.mp4','Copertina'),('DINTRO',PR+'INTRO.mp4','Introduzione del docente')]
for i in range(1,6):
    seq+= [(f'T{i}',P+f'T{i}.mp4',TIT[i-1]),(f'D{i}',PR+f'A{i}.mp4','docente'),(f'AP{i}',P+f'AP{i}.mp4','Approfondimento'),(f'M{i}',P+f'M{i}.mp4','Mappa'),(f'P{i}',P+f'P{i}.mp4','Ripasso'),(f'Q{i}',P+f'Q{i}.mp4',f'Quiz {i} · {TIT[i-1]}')]
seq+=[('GLOSS',P+'GLOSS.mp4','Glossario'),('RIPFIN',P+'RIPFIN.mp4','Ripasso finale'),('VERIFICA',P+'VERIFICA.mp4','Verifica di sbarramento'),('SIGF',SF,'Sigla finale'),('COMPITI',P+'COMPITI.mp4','Compiti')]
du=lambda f:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
t=0;tl=[]
with open('/work/out/lista.txt','w') as L:
    for n,f,l in seq:
        d=du(f); L.write(f"file '{f}'\n")
        tl.append([n,round(t,3),round(d,3) if n.startswith('D') else l]); print(n,round(t,1),round(d,1)); t+=d
json.dump(tl,open('/work/out/timeline_Parte1.json','w'),ensure_ascii=False)
print('totale',t/60)
