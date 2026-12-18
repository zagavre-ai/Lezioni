import sys; sys.path.insert(0,'/tmp/w/build')
import content as K, json
rows=[]
def lastwords(c1):
    ws=[(t,w) for s in K.SEG for t,w in s['parole'] if t<c1]
    return ' '.join(w for t,w in ws[-8:])
def firstwords(c0):
    ws=[(t,w) for s in K.SEG for t,w in s['parole'] if t>=c0]
    return ' '.join(w for t,w in ws[:6])
c0,c1=K.cut(0.9,154.5)
P=dict(K.PEZZI_PROF); P['INTRO']={'c0':c0,'c1':c1}
for n,p in P.items():
    print('| %s | %.1f–%.1f s | %s… | …%s | sì |'%(n,p['c0'],p['c1'],firstwords(p['c0']),lastwords(p['c1'])))
