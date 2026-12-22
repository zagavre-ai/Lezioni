import sys,json,os,subprocess
W='/home/user/w/'
ARG=['Il confezionamento industriale','Punti di cucitura e cuciture','Macchine da cucire e automazione','I componenti standardizzati','Il ciclo di confezione e la qualità']
Q=json.load(open(W+'dati/quiz.json'))
n=int(sys.argv[1]); od=W+f'parte{n}'; nm=f'Laboratori_Lez7_Parte{n}_1080p'
args=[1,2,3] if n==1 else [4,5]
qa={f'Q{k}':{'title':f'Quiz · {ARG[k-1]}','soglia':0.8,'domande':[{'domanda':q['domanda'],'opzioni':q['opzioni'],'corretta':q['corretta']} for q in Q[k-1]['domande']]} for k in args}
json.dump(qa,open(od+f'/quiz_Parte{n}.json','w'),ensure_ascii=False,indent=1)
tl=json.load(open(od+f'/timeline_Parte{n}.json'))
# timeline di consegna: T e Q come da kit
json.dump(tl,open(od+f'/timeline_Parte{n}.json','w'))
if n==2:
    V=json.load(open(W+'dati/verifica_finale.json'))
    json.dump(V,open(od+'/verifica_finale.json','w'),ensure_ascii=False,indent=1)
    C=[x for x in json.load(open(W+'dati/compiti.json'))] if os.path.exists(W+'dati/compiti.json') else None
subprocess.run(['python3','/home/user/Lezioni/kit/tools/scheda_da_timeline.py',f'{od}/{nm}.mp4',f'{od}/timeline_Parte{n}.json',f'{od}/quiz_Parte{n}.json',f'Confezionamento · Parte {n}',f'{od}/scheda_pubblicazione_Parte{n}.json','Laboratori tecnologici ed esercitazioni'])
