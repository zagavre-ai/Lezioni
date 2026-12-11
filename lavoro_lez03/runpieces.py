import json,sys,subprocess
P=json.load(open('plan.json'))['PI']
for k in sys.argv[1:]:
    s,e=P[k]
    if k=='P0':
        import profpiece
        profpiece.compose('P0',s,e,['-i','/home/user/w/b/clips/COP2.mkv'])
    else:
        subprocess.run(['python3','profpiece.py',k,str(s),str(e)],check=True)
