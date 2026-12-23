import json
sc=json.load(open('/tmp/claude-0/s/859877325679/scratchpad/w/scene_prof.json'))
NS={int(k):len(v['slides']) for k,v in sc.items()}
# ordine del video: (tipo, id)
P1=[('sigla',),('cover',),('T',1),('P',0),('A','A1_COTONI'),('P',1),('A','A1B_WATTEAU'),('P',2),('M',1),('R',1),('Q',1),
    ('T',2),('P',3),('A','A2_ROCOCO'),('P',4),('M',2),('R',2),('Q',2),
    ('T',3),('P',5),('A','A3_NEOCLASSICO'),('P',6),('A','A3B_BAUTA'),('P',7),('M',3),('R',3),('Q',3)]
P2=[('sigla',),('S',),('T',4),('P',8),('A','A4_SANSCULOTTES'),('P',9),('M',4),('R',4),('Q',4),
    ('T',5),('P',10),('A','A5_CONSOLATO'),('P',11),('M',5),('R',5),('Q',5),
    ('G',),('RF',),('MF',),('V',),('sigla_fine',),('CI',),('C',)]
def pages_of(e):
    t=e[0]
    if t=='P': return NS[e[1]]
    if t in('A','M','R','G','RF','MF','S'): return 1 if t!='S' else 3
    if t=='C': return 2
    return 0
def page_starts(seq):
    n=1;out=[]
    for e in seq: out.append(n);n+=pages_of(e)
    return out
ALL=P1+P2
PS=dict(zip([str(e) for e in ALL],page_starts(ALL)))
if __name__=='__main__':
    for e in ALL: print(e,pages_of(e),PS[str(e)])
