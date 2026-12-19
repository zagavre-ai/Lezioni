import sys,json,openpyxl
sys.path.insert(0,'.')
import content as C
W='/tmp/claude-0/s/068743447086/scratchpad/w/'
quiz={}
for n,(title,qs) in C.QUIZ.items():
    quiz[f'Q{n}']={'title':title,'items':[{'p':p,'a':a,'w':[w1,w2,w3],'ref':ref} for p,a,w1,w2,w3,ref in qs]}
json.dump(quiz,open(W+'b/out/quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
ws=openpyxl.load_workbook(W+'mat/PSICOLOGIA I+II/DOMANDE LEZIONE 15.xlsx').active
it=[{'p':r[0],'a':r[1],'w':[r[2],r[3],r[4]]} for r in list(ws.iter_rows(values_only=True))[1:] if r[0]]
json.dump({'title':'Verifica finale · '+C.TITOLO,'soglia':80,'items':it},open(W+'b/out/verifica_finale.json','w'),ensure_ascii=False,indent=1)
print(len(it),sum(len(v['items']) for v in quiz.values()))
