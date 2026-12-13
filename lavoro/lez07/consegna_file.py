# file di consegna indipendenti dal video: Quiz txt, compiti.json, copia del test
import json,shutil,sys
D=sys.argv[1]
Q=json.load(open('/home/user/Lezioni/lavoro/lez07/quiz_argomenti.json'));T=json.load(open('/work/dati/testi_voci.json'))
out=['QUIZ DI FINE ARGOMENTO · CHIMICA APPLICATA E NOBILITAZIONE DEI MATERIALI PER I PRODOTTI DELLA MODA · scritti dal materiale della lezione','La risposta giusta è segnata con ✓.','']
for k in sorted(Q):
    out.append(Q[k]['title']);
    for i,it in enumerate(Q[k]['items'],1):
        out.append(f"{i}. {it['p']}");out.append(f"   ✓ {it['a']}")
        for w in it['w']: out.append(f"   - {w}")
        out.append(f"   Spiegazione: {it['ref']}")
    out.append('')
open(f'{D}/Quiz_Chimica_Lez7.txt','w').write('\n'.join(out))
json.dump({'titolo':'Fibre sintetiche','esercizi':[{'testo':t} for t in T['COMPITI'][1:5]]},open(f'{D}/compiti.json','w'),ensure_ascii=False,indent=1)
shutil.copy('/work/lez07/Lezione 7 - Fibre sintetiche.xlsx',f'{D}/Test_Chimica_Lez7.xlsx')
