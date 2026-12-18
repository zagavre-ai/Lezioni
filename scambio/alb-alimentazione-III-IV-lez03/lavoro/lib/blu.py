import sys, json, subprocess, os, html
from playwright.sync_api import sync_playwright
H="""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#0B1530;font-family:Figtree}
#bg{position:absolute;inset:0;background:radial-gradient(circle at 30% 30%,#1c4a9a 0,#0B1530 70%)}
.b{position:absolute;border-radius:50%;background:rgba(255,230,0,.10)}
.b2{background:rgba(96,150,230,.16)}
#k{position:absolute;left:160px;top:330px;font:700 30px Figtree;letter-spacing:.2em;color:#FFE600;opacity:0}
#t{position:absolute;left:160px;top:390px;width:1500px;font:800 112px/1.05 "Bricolage Grotesque";color:#fff;opacity:0}
#u{position:absolute;left:160px;top:0;height:8px;width:0;background:#FFE600;border-radius:4px}
#s{position:absolute;left:160px;width:1500px;font:600 44px/1.3 Figtree;color:#cfe0ff;opacity:0}
#f{position:absolute;left:60px;bottom:22px;font:600 20px Figtree;color:#9db7e8;letter-spacing:.05em}
</style></head><body><div id="bg"></div><div id="bs"></div>
<div id="k"></div><div id="t"></div><div id="u"></div><div id="s"></div><div id="f"></div>
<script>
const e=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
function init(k,t,s,f){document.getElementById('k').textContent=k;document.getElementById('t').textContent=t;document.getElementById('s').textContent=s;document.getElementById('f').textContent=f;
 let h='';for(let i=0;i<9;i++){const r=60+i*37;h+=`<div class="b ${i%2?'b2':''}" id="b${i}" style="width:${r}px;height:${r}px"></div>`}document.getElementById('bs').innerHTML=h}
function render(t){
 for(let i=0;i<9;i++){const el=document.getElementById('b'+i);const x=(i*230+t*(30+i*9))%2200-150;const y=900-((t*(22+i*7)+i*190)%1100);el.style.left=x+'px';el.style.top=y+'px'}
 const k=document.getElementById('k'),T=document.getElementById('t'),u=document.getElementById('u'),s=document.getElementById('s');
 k.style.opacity=e((t-0.2)/0.5);k.style.transform=`translateX(${-30*(1-e((t-0.2)/0.5))}px)`;
 T.style.opacity=e((t-0.45)/0.6);T.style.transform=`translateY(${40*(1-e((t-0.45)/0.6))}px)`;
 const th=T.offsetHeight;u.style.top=(390+th+24)+'px';u.style.width=(420*e((t-1.0)/0.7))+'px';
 s.style.top=(390+th+64)+'px';s.style.opacity=e((t-1.4)/0.6);s.style.transform=`translateY(${24*(1-e((t-1.4)/0.6))}px)`}
</script></body></html>"""
def scheda(kick,titolo,sub,dur,out,foot="SCIENZA E CULTURA DELL'ALIMENTAZIONE"):
    open('/home/work/blu.html','w').write(H)
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox']); pg=br.new_page(viewport={'width':1920,'height':1080})
        pg.goto('file:///home/work/blu.html'); pg.evaluate(f"init({json.dumps(kick)},{json.dumps(titolo)},{json.dumps(sub)},{json.dumps(foot)})")
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(int(dur*30)):
            pg.evaluate(f"render({i/30})"); ff.stdin.write(pg.screenshot(type='jpeg',quality=93))
        ff.stdin.close(); ff.wait(); br.close()
if __name__=='__main__':
    sys.path.insert(0,'/home/work/lib'); from topics import T
    os.makedirs('/home/work/blu',exist_ok=True)
    for t in T[1:]:
        scheda('NUOVO ARGOMENTO',t['titolo'],'',5.0,f"/home/work/blu/titolo{t['n']}.mp4")
        scheda('METTITI ALLA PROVA','Quiz',"Cinque domande · per continuare serve almeno l'80%",7.0,f"/home/work/blu/quiz{t['n']}.mp4")
    scheda('ULTIMO PASSO','Verifica finale',"Per superarla serve almeno l'80% di risposte giuste",7.0,"/home/work/blu/verifica.mp4")
    print('ok')
