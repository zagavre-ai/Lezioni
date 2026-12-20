import sys,json,os
from anim import *
import maps,dark,dark2,ap_build
from ap_build import ap1,ap2,ap3,ap4
def cover_piece():
    V=Voice('BENVENUTO');lead=0.9
    cues=[V.t(p) for p in ["la parentela le forme","le forme della discendenza","il matrimonio e","il genere"]]
    # cue: ogni argomento si accende quando e' nominato
    t_in=[lead+c-0.1 for c in cues];t_out=t_in[1:]+[lead+V.dur+0.3];D=lead+V.dur+1.0
    imgs={i:lib.cover(False,i) for i in range(4)};imgs[None]=lib.cover(False,None)
    def fn(t):
        act=[i for i in range(4) if t_in[i]<=t<t_out[i]];a=act[0] if act else None
        return a,(lambda:imgs[a])
    r=render('COVER',D,fn);r['audio']=[(V.wav,lead,1.0)];r['voice']=V;return r
ALL={}
def go(name,fn_):
    p='/home/user/work/pieces/%s.done'%name
    ALL[name]=fn_()
    json.dump({k:v for k,v in ALL[name].items() if k!='voice'},open('/home/user/work/pieces/%s.json'%name,'w'),default=str)
if __name__=='__main__':
    which=sys.argv[1:]
    jobs={
     'COVER':cover_piece,'AP1':ap1,'AP2':ap2,'AP3':ap3,'AP4':ap4,
     'MAP1':lambda:maps.build('MAP1','MAP1'),'MAP2':lambda:maps.build('MAP2','MAP2'),'MAP3':lambda:maps.build('MAP3','MAP3'),'MAP4':lambda:maps.build('MAP4','MAP4'),'MAPF':lambda:maps.build('MAPF','MAPF'),
     'PIL1':lambda:dark.pillola(1,'La parentela','PIL1'),'PIL2':lambda:dark.pillola(2,'Le forme della discendenza','PIL2'),'PIL3':lambda:dark.pillola(3,'Il matrimonio','PIL3'),'PIL4':lambda:dark.pillola(4,'Il genere','PIL4'),
     'GLOSS':dark2.glossario,'RIP':dark2.ripasso,'VERIFICA':dark2.verifica,'COMPITI_I':dark2.compiti_intro,'COMPITI':dark2.compiti,
     'TIT1':lambda:dark.titolo(1,'La parentela'),'TIT2':lambda:dark.titolo(2,'Le forme della discendenza'),'TIT3':lambda:dark.titolo(3,'Il matrimonio'),'TIT4':lambda:dark.titolo(4,'Il genere'),
     'QUIZ1':lambda:dark2.quizcard(1,'La parentela'),'QUIZ2':lambda:dark2.quizcard(2,'Le forme della discendenza'),'QUIZ3':lambda:dark2.quizcard(3,'Il matrimonio'),'QUIZ4':lambda:dark2.quizcard(4,'Il genere')}
    for k in (which or jobs): go(k,jobs[k])
    print('FATTO',which)
