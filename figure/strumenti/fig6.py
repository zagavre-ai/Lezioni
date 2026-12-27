import sys; sys.path.insert(0,'/home/user/Lezioni/figure/strumenti')
from driver import *
T=[(0,'G'),(1,'Tracciato del dietro'),(2,'L1'),(3,'O2'),(4,'O3'),(5,'M1'),(6,'N'),(7,'H'),(8,'I'),(9,'L'),(10,'O'),(11,'O1'),(12,'M2'),(13,'M'),(14,'F'),(15,'D2'),(16,'C'),(17,'D'),(18,'B'),(19,'D1'),(20,'A'),(21,'A1'),(22,'Sagoma del dietro'),(23,'v.v. +6°'),(24,'Dietro'),(25,'CP1'),(26,'DF',{'rot':-90}),
 ((124,26,132,36),'E'),((144,121,159,133),'B1'),((83,196,98,208),'N1'),((140,196,155,208),'C1')]
rep=run(dict(n=6,fills=[(10,185,237)],texts=T))
print(rep)
