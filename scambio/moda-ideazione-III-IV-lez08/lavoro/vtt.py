import json,re,sys
sys.path.insert(0,'/home/user/work/build')
import piano
FIX={'campaggi':'campagi','penula':'paenula','penola':'paenula','cappuzzo':'cappuccio','campuccio':'cappuccio','tabion':'tablion','maniation':'maniakion','riamata':'ricamata','ricomate':'ricamata',"l'oron":"il loron",'lauron':'loron','paglio':'pallio','clamidia':'clamide','fibola':'fibula','mandias':'mandyas','scramagion':'scramangion','remagi':'Re Magi','remaggi':'Re Magi','santagnese':"Sant'Agnese",'causula':'casula',"l'ecaristia":"l'eucaristia",'pentecosta':'pentecoste','imprezionito':'impreziosito','riffigurazione':'raffigurazione','sopravvissce':'sopravvisse','sopravvisste':'sopravvisse','sopravvista':'sopravvisse','friange':'frange','scintilio':'scintillio','segule':'segue','conciatura':'acconciatura','clavurei':'clavi purpurei','dalmata':'dalmatica'}
def fix(w):
    m=re.match(r"^([^\wàèéìòù']*)([\wàèéìòù']+)(.*)$",w)
    if not m: return w
    a,b,c=m.groups(); r=FIX.get(b.lower())
    if r: b=r[0].upper()+r[1:] if b[0].isupper() and r[0].islower() else r
    return a+b+c
def ts(t): h=int(t//3600);m=int(t%3600//60);s=t%60; return f'{h:02d}:{m:02d}:{s:06.3f}'
def words(seg):
    W=[]
    for t,tok in seg['parole']:
        if tok.startswith(' ') or not W: W.append([t,tok.strip()])
        else: W[-1][1]+=tok
    return W
def cues_prof(rid,off):
    info=json.load(open(f'pezzi/{rid}_info.json')); iv=info['iv']; iv=json.loads(iv) if isinstance(iv,str) else iv
    S=json.load(open('/home/user/work/out/trasc.json')); C=[]
    for sg in S:
        if sg['fine']<iv[0][0] or sg['inizio']>iv[-1][1]: continue
        W=[w for w in words(sg) if w[1]]
        for k in range(0,len(W),9):
            ch=W[k:k+9]; a=ch[0][0]; b=(W[k+9][0] if k+9<len(W) else sg['fine'])
            if not any(x<=a<=y for x,y in iv): continue
            C.append((off+piano.src2out(iv,a),off+piano.src2out(iv,min(b,iv[-1][1])),' '.join(fix(w[1]) for w in ch)))
    return C
def main(tl,extra=[]):
    C=[]
    for n,s,d in tl:
        if n.startswith('D'): C+=cues_prof('R'+n[1:],s)
    C+=extra; C.sort()
    out=['WEBVTT','']
    for a,b,t in C:
        if b-a<0.4: b=a+0.4
        out+= [f'{ts(a)} --> {ts(b)}',t,'']
    return '\n'.join(out)
if __name__=='__main__':
    tl=json.load(open('asm/timeline_Parte1.json')); open('asm/Ideazione_Lez08_Parte1.vtt','w').write(main(tl))
