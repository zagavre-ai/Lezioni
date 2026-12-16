from lib import *
r=R()
f,d=tline(r,'t_titolo','T1','blue','ARGOMENTO 1','Il marketing ristorativo e la clientela',[],3,jingle='titolo',tail=1.5); print(f,d)
f,d=tline(r,'t_pill','P1','blue','RIPASSO','Pillola di ripasso',[("Ripassiamo il marketing","Il <b>marketing</b> studia i bisogni del cliente per costruire l'offerta"),("Le quattro P","Le <b>4P</b>: product, price, place, promotion"),("Le quattro C","Le <b>4C</b> mettono al centro il cliente"),("Il piano di marketing","Il <b>piano di marketing</b> parte dall'analisi e finisce con la valutazione"),("Il target","Il <b>target</b> si distingue per capacità di spesa e stile di vita")],4,jingle='repaso'); print(f,d)
D=json.load(open('quiz_argomenti.json'))['1'][0]
f,d=quiz(r,'t_quiz','Q1_1','Il marketing ristorativo',D['domanda'],D['opzioni'],D['giusta'],D['spiegazione'],5,1); print(f,d)
