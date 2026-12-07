import sys,subprocess,struct,zlib
id_,size=sys.argv[1],int(sys.argv[2])
def rng(a,b):
    return subprocess.run(['gh','api','-H','Accept: application/octet-stream','-H',f'Range: bytes={a}-{b}',f'repos/zagavre-ai/Lezioni/releases/assets/{id_}'],capture_output=True).stdout
tail=rng(size-70000,size-1)
i=tail.rfind(b'PK\x05\x06'); eocd=tail[i:]
n,cdsz,cdoff=struct.unpack('<HII',eocd[10:20])
if cdoff==0xffffffff or n==0xffff:
    j=tail.rfind(b'PK\x06\x07'); loc=struct.unpack('<I Q I',tail[j+4:j+20]); 
    z=rng(loc[1],loc[1]+80); n,cdsz,cdoff=struct.unpack('<QQQ',z[32:56])
cd=rng(cdoff,cdoff+cdsz-1)
p=0;out=[]
while p<len(cd) and cd[p:p+4]==b'PK\x01\x02':
    csz=struct.unpack('<I',cd[p+20:p+24])[0];usz=struct.unpack('<I',cd[p+24:p+28])[0]
    nl,xl,cl=struct.unpack('<HHH',cd[p+28:p+34]);off=struct.unpack('<I',cd[p+42:p+46])[0]
    name=cd[p+46:p+46+nl].decode('utf8','replace');out.append((name,csz,usz,off))
    p+=46+nl+xl+cl
for o in out: print(o[0],o[1])
if len(sys.argv)>3:
    for name,csz,usz,off in out:
        if sys.argv[3] in name and name.endswith('.pdf'):
            h=rng(off,off+30+600); nl,xl=struct.unpack('<HH',h[26:30]); data0=off+30+nl+xl
            raw=rng(data0,data0+csz-1); meth=struct.unpack('<H',h[8:10])[0]
            d=zlib.decompress(raw,-15) if meth==8 else raw
            open(sys.argv[4],'wb').write(d); print('estratto',name,len(d))
