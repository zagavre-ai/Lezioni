import sys;sys.path.insert(0,'/home/user/Lezioni/lez05')
import prof,plan
for ch in sys.argv[1:]:
    P=plan.P1 if ch in ('D0','D1a','D1b','D2a','D2b','D3a','D3b','D3c') else plan.P2
    lab,tit,kw=prof.META[ch]
    prof.build(ch,lab,tit,kw,P[ch])
