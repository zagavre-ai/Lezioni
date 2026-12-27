import sys, numpy as np
from PIL import Image
im=np.array(Image.open(sys.argv[1]).convert('RGB')).reshape(-1,3)
q=(im//12)*12+6
u,c=np.unique(q,axis=0,return_counts=True)
o=np.argsort(-c)[:int(sys.argv[2]) if len(sys.argv)>2 else 14]
for i in o: print(tuple(u[i]),c[i])
