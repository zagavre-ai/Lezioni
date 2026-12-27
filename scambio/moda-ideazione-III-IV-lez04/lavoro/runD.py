import sys,os;sys.path.insert(0,'/tmp/lez/work');import prof
P={'D1':3,'D2a':14,'D2b':30,'D2c':40,'D3':49,'D4a':61,'D4b':68}
for name in sys.argv[1:]:
    if os.path.exists(f'/tmp/lez/work/out/{name}.ok'): continue
    for n,ai,s0,s1 in prof.PIECES:
        if n==name:
            r=prof.mkpiece(n,ai,s0,s1,P[n]); print(n,r,flush=True); open(f'/tmp/lez/work/out/{name}.ok','w').write(str(r))
