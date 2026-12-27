import json,sys
P=json.load(open('polys.json'))
SW2=sys.argv[3] if len(sys.argv)>3 else '0.8';SW3=sys.argv[4] if len(sys.argv)>4 else '0.8'
fillf=sys.argv[1];out=sys.argv[2]
fill=open(fillf).read() if fillf!='none' else '<rect width="3196" height="1312" fill="#e5e5e4"/>'
o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3196 1312" width="3196" height="1312">',fill,'<g id="inchiostro">']
for L,gid in (('c','tracciato-c'),('1','tracciato-ombra-e-pieghe'),('a','tracciato-a'),('2','tracciato-medio'),('b','tracciato-b'),('P','fondo-greca'),('G','greca-rossa'),('3','tracciato-scuro'),('m1','ritocco-1'),('m2','ritocco-2'),('m3','ritocco-3'),('m4','ritocco-4'),('m5','ritocco-5'),('m6','ritocco-6')):
    o.append('<g id="%s" fill-rule="evenodd" stroke-linejoin="round">'%gid)
    for p in sorted([p for p in P if p['L']==L],key=lambda p:(p['k'],p['x'])):
        sw={'c':SW2,'1':'1','a':SW2,'2':SW2,'b':SW2,'G':'0','P':'0.3','3':SW3,'m1':'0.8','m2':'0.8','m3':'0.8','m4':'0.8','m5':'0.8','m6':'0.8'}[L] if p['k']=='T' else '0.3'
        o.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s"/>'%(p['d'],p['c'],p['c'],sw))
    o.append('</g>')
o.append('</g></svg>')
open(out,'w').write('\n'.join(o))
