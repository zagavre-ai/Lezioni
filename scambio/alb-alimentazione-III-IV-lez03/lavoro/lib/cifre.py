import re
R=[("dall'ottantatré all'ottantacinque per cento","dall'83 all'85%"),("dal quattordici al quindici per cento","dal 14 al 15%"),("dal due al tre per cento","dal 2 al 3%"),
("dal sessanta al settanta per cento","dal 60 al 70%"),("dal settantacinque all'ottanta per cento","dal 75 all'80%"),
("millequattrocentonovantadue","1492"),("intorno a diecimila e a settemila anni avanti Cristo","intorno al 10.000 e al 7.000 a.C."),("intorno a diecimila e settemila anni avanti Cristo","intorno al 10.000 e al 7.000 a.C."),
("diecimila e settemila anni avanti Cristo","10.000 e 7.000 anni avanti Cristo"),
("circa il due per cento","circa il 2%"),("circa il settantacinque per cento","circa il 75%"),("circa il dieci per cento","circa il 10%"),("circa il settanta per cento","circa il 70%"),
("il dieci per cento","il 10%"),("il tre per cento","il 3%"),("settantacinque per cento","75%"),("il settanta per cento","il 70%"),
("centosettanta W","170 W"),("trecentocinquanta W","350 W"),("cento chilogrammi","100 chilogrammi"),("cento grammi","100 grammi"),("cinquantacinque","55"),("trecentoventi","320"),
("di due o tre volte","di 2 o 3 volte"),("tre D","3 D"),("si vedono tre parti","si vedono 3 parti"),("quattro fasi","4 fasi"),("cinque momenti operativi","5 momenti operativi"),("cinque momenti","5 momenti"),
("tipo zero zero, zero, uno, due e integrale","tipo 00, 0, 1, 2 e integrale"),("zero zero, zero, uno, due e integrale","00, 0, 1, 2 e integrale"),("tipo zero zero","tipo 00"),("zero zero, zero, uno, due","00, 0, 1, 2"),
("vitamine B1 e B2","vitamine B1 e B2"),("quattro","4"),("Cinque domande","5 domande"),("cinque domande","5 domande"),("l'ottanta per cento","l'80%"),("due file","2 file"),("cinque","5")]
def cifre(s):
    for a,b in R: s=s.replace(a,b)
    return s
LEFT=re.compile(r"\b(zero|uno|due|tre|quattro|cinque|sei|sette|otto|nove|dieci|cento|mille|per cento)\b")
if __name__=='__main__':
    import json
    for v in json.load(open('/home/work/voci/nuove.json')):
        t=cifre(v['testo']); m=LEFT.findall(t)
        if m: print(v['nome'],set(m))
