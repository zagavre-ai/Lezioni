import json, sys, re
sys.path.insert(0,'.')
import maps, vt, slide
from maps_data import MAPS
def make(mid, voice_text, wordt, total_voice, lead=0.8):
    """wordt: tempo per parola del testo voce (secondi dall'inizio della voce)"""
    m=MAPS[mid]; tw=re.findall(r"[\wàèéìòùÀÈÉÌÒÙ'’]+",voice_text)
    D,f=maps.html(mid,[],0)
    nodes=maps.build(mid)[1]
    cues=[];pos=0
    for n in nodes:
        i=vt.find(tw,n['k'],pos)
        if i is None: i=vt.find(tw,n['k'],0)
        if i is None: print('chiave non trovata',mid,n['k']); i=pos
        cues.append(i); pos=i+1
    ts=[wordt[i]+lead for i in cues]
    # fine di ogni nodo: inizio del successivo (o fine voce)
    end=total_voice+lead
    cu=[[ts[k], (ts[k+1] if k+1<len(ts) else end)] for k in range(len(ts))]
    cu[0][0]=min(cu[0][0],lead)
    total=end+4.0+0.6
    D['cues']=cu; D['total']=total
    tpl=open('map_tpl.html').read().replace('__DATA__',json.dumps(D,ensure_ascii=False))
    wins=[(c[0]-0.9,c[0]+0.7) for c in cu]
    return tpl,total,wins,f
if __name__=='__main__':
    V={v['nome']:v['testo'] for v in json.load(open('testi_voci.json'))}
    mid=sys.argv[1]; vt_=V[maps.MAPS[mid]['voce']]
    n=len(re.findall(r"[\wàèéìòùÀÈÉÌÒÙ'’]+",vt_)); dur=n/2.6
    wordt=[i/n*dur for i in range(n)]
    tpl,total,wins,f=make(mid,vt_,wordt,dur)
    print(mid,'font',f,'total',round(total,1))
    open(f'/tmp/claude-0/s/579334707190/scratchpad/prod/map_{mid}.html','w').write(tpl.replace('render(t)','render(t)') )
    slide.shot(tpl.replace('</script></body>','render(%f)</script></body>'%(total-1)),f'/tmp/claude-0/s/579334707190/scratchpad/prod/map_{mid}.png')
