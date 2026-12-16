from lesson import *
r=R()
f,d=insert(r,'A1_APPROF',7); print(f,d)
q=VER[0]; import random
o=[q['giusta']]+q['sbagliate'][:3]
f,d=quiz(r,'VER_1','VER_1','Verifica',q['domanda'],o,0,'La risposta giusta è la A',8,1,n=8,after=True,sm=True,tag='VERIFICA FINALE',think=4.0); print(f,d)
