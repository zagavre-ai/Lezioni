import json,sys
sys.path.insert(0,'.')
import slide
def html(D): return open('/tmp/claude-0/s/579334707190/scratchpad/prod/blue_tpl.html').read().replace('__DATA__',json.dumps(D,ensure_ascii=False))
if __name__=='__main__':
    D={'kind':'pill','tag':'IN BREVE · LE UOVA','title':'Ripasso','total':30,'cues':[[1,5],[5,9],[9,13],[13,17],[17,21]],
       'lines':[{'html':'L’albume è circa il <b>60%</b> dell’uovo e il tuorlo circa il <b>30%</b>.'},{'html':'L’<b>avidina</b> lega la biotina (vitamina H): la cottura la inattiva.'},{'html':'Il primo numero del codice sul guscio indica l’<b>allevamento</b>: 0, 1, 2 o 3.'},{'html':'Categoria <b>A</b> uova fresche, categoria <b>B</b> per l’industria; S, M, L, XL = peso.'},{'html':'Albume <b>schiumogeno</b>, tuorlo <b>emulsionante</b>, il calore <b>coagula</b>.'}]}
    slide.shot(html(D).replace('</script></body>','render(18)</script></body>'),'/tmp/claude-0/s/579334707190/scratchpad/prod/b1.png')
    D2={'kind':'title','tag':'ARGOMENTO 1','title':'Le uova e<br>gli ovoprodotti','sub':'Struttura, classificazione, conservazione e cucina','total':4}
    slide.shot(html(D2).replace('</script></body>','render(3)</script></body>'),'/tmp/claude-0/s/579334707190/scratchpad/prod/b2.png')
