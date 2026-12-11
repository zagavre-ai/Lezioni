import json
def q(p,a,w,ref): return {'p':p,'a':a,'w':w,'ref':ref}
Q={}
Q['Q1']={'title':'Quiz 1 · Origine, ciclo vitale e struttura della seta','items':[
q('Da quale insetto si ottiene la seta?','Dal baco da seta, il Bombyx mori',['Dall\'ape','Dalla cocciniglia','Dalla farfalla notturna selvatica soltanto'],'La seta è prodotta dal baco da seta, il Bombyx mori, che si nutre di foglie di gelso.'),
q('Di che cosa si nutre il baco da seta?','Di foglie di gelso',['Di foglie di quercia','Di cotone','Di cellulosa'],'Il baco da seta si nutre di foglie di gelso.'),
q('Come si chiamano le ghiandole in cui si forma la bava?','Seritteri',['Filiere','Bozzoli','Crisalidi'],'La secrezione avviene nei seritteri, due ghiandole serigene.'),
q('Quale sostanza gommosa riveste e incolla le due bave di fibroina?','La sericina',['La cheratina','La cellulosa','La lanolina'],'La sericina è una sostanza gommosa che riveste e incolla le due bave di fibroina.'),
q('Perché la seta ha un carattere anfotero?','Per i gruppi terminali acidi e basici: reagisce con acidi e con basi',['Perché contiene ponti disolfuro','Perché è insolubile in acqua','Perché è una fibra cellulosica'],'I gruppi terminali acidi e basici le danno un carattere anfotero: la seta reagisce sia con gli acidi sia con le basi.')]}
Q['Q2']={'title':'Quiz 2 · Le proprietà della seta','items':[
q('Quando la lucentezza della seta è massima?','Dopo la sgommatura',['Prima della stufatura','Sulla seta cruda','Dopo la cernita'],'La lucentezza è massima solo dopo la sgommatura, perché la sericina rende le bavelle opache e ruvide.'),
q('Che cos\'è il craquant?','Il fruscio della seta, ottenuto con un bagno di acido debole',['Un difetto del bozzolo','Un colorante naturale','Il peso perso con la sgommatura'],'Il craquant, o fruscio, nasce da un bagno di acido debole dopo il lavaggio saponoso.'),
q('Quanto va da 14 a 20 micron nella seta?','Il diametro medio di una bavella',['La lunghezza del bozzolo','Il titolo in denari','La temperatura di stufatura'],'La finezza: il diametro medio di una bavella va da 14 a 20 micron.'),
q('Che cosa fa la luce solare alla fibroina?','La degrada: ingiallimento e perdita di tenacità',['La rende più elastica','La rende più lucente','Non ha alcun effetto'],'La luce solare degrada la fibroina: ingiallimento e perdita di tenacità fino al 90%.'),
q('Come si comporta la seta con l\'umidità?','È molto igroscopica: assorbe fino al 30% di umidità senza apparire bagnata',['Non assorbe umidità','Si scioglie subito','Assorbe solo acqua calda'],'È molto igroscopica: assorbe fino al 30% di umidità senza apparire bagnata e sprigiona calore.')]}
Q['Q3']={'title':'Quiz 3 · Produzione industriale e finissaggio','items':[
q('A che cosa serve la stufatura?','A uccidere la crisalide con il vapore',['A sciogliere la sericina','A colorare il filo','A recuperare il peso perso'],'La stufatura uccide la crisalide con vapore a temperature crescenti, fino a 90 °C.'),
q('Che cosa si fa con la cernita?','Si eliminano i bozzoli difettosi',['Si dipana il filo','Si bolle la seta in sapone','Si spazzolano i bozzoli'],'Con la cernita si eliminano i bozzoli difettosi.'),
q('Che cosa fa la scopinatura?','Spazzola i bozzoli e trova il capo del filo',['Uccide la crisalide','Toglie la sericina','Carica la seta con sali metallici'],'La scopinatura spazzola i bozzoli e trova il capo del filo.'),
q('Che cosa rimuove la sgommatura?','La sericina',['La fibroina','Il colore','Il titolo'],'La sgommatura rimuove la sericina bollendo la seta in sapone neutro.'),
q('A che cosa serve la carica?','A recuperare il peso perso con la sgommatura, con sali metallici',['A uccidere la crisalide','A dare il fruscio','A classificare la seta'],'La carica recupera il peso perso con la sgommatura tramite sali metallici.')]}
Q['Q4']={'title':'Quiz 4 · Classificazioni, analisi e manutenzione','items':[
q('Come si chiamano le sete selvatiche?','Tussah',['Souple','Cascami','Bourette soltanto'],'Le sete selvatiche, o tussah, vengono da lepidotteri allo stato libero.'),
q('Quale unità misura la finezza del filo?','Il denaro',['Il micron','Il grado','Il chilo'],'La finezza si misura con il titolo; l\'unità è il denaro.'),
q('Quale seta è la più pregiata tra le selvatiche?','La yama-mai',['La mylitta','La tussah comune','La seta cruda'],'Tra le sete selvatiche la yama-mai è la più pregiata.'),
q('Con che odore brucia la seta?','Di corno bruciato',['Di carta','Di plastica','Di cera'],'La seta brucia lentamente, con odore di corno bruciato, e lascia un residuo carbonioso.'),
q('Che cos\'è il bisso?','Una secrezione di molluschi bivalvi',['Una seta di ragno','Un tipo di bozzolo','Un residuo della sgommatura'],'Il bisso è una secrezione di molluschi bivalvi.')]}
json.dump(Q,open('/home/user/w/b/quiz_argomenti.json','w'),ensure_ascii=False,indent=1)
