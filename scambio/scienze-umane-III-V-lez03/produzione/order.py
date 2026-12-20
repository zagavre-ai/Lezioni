ORDER=['SIGLA','CV0','P0']
for n in (1,2,3,4): ORDER+=[f'T{n}',f'P{n}',f'AP{n}',f'MP{n}',f'RP{n}',f'SC{n}',f'Q{n}']
ORDER+=['GL','RF','MP5','VER','SIGFIN','CI','CO1','CO2','CO3']
BLUE={'RF','VER','CI'}|{f'T{n}' for n in range(1,5)}|{f'RP{n}' for n in range(1,5)}|{f'Q{n}' for n in range(1,5)}
BLACK={'SIGLA','SIGFIN'}
def junc(a,b):
    if a in BLACK or b in BLACK: return 'black'
    if a in BLUE and b in BLUE: return '#0B1530'
    return 'white'
FCmap={}
for i,n in enumerate(ORDER):
    ci=junc(ORDER[i-1],n) if i>0 else 'white'; co=junc(n,ORDER[i+1]) if i+1<len(ORDER) else 'black'
    FCmap[n]=(ci,co)
