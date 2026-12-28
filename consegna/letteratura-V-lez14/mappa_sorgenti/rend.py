import sys,subprocess,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import schermate as M
D=os.path.dirname(os.path.abspath(__file__))
def render(S,vis,hl,out):
    h=f'{D}/_t.html'; open(h,'w').write(M.html(S,vis,hl,D))
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',
      '--window-size=1920,1080','--virtual-time-budget=3000',f'--screenshot={out}',f'file://{h}'],check=True,capture_output=True)
def ids(n):
    r=[n['id']]
    for k in n.get('k',[]): r+=ids(k)
    return r
if __name__=='__main__':
    for S in M.SCREENS+[M.OVER]:
        if S.get('over'):
            allv=ids({'id':'x','k':S['kr']+S['kl']});render(S,allv,None,f'{D}/prova_{S["id"]}.png');continue
        allv=ids(S['root']);render(S,allv,S['steps'][-1][0],f'{D}/prova_{S["id"]}.png')
