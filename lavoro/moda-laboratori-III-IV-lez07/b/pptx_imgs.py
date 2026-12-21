import re,glob,os
M='/home/user/w/pptx/ppt/media/'
def _load():
    d={}
    for f in glob.glob('/home/user/w/pptx/ppt/slides/_rels/slide*.xml.rels'):
        n=int(re.findall(r'slide(\d+)',f)[0]); imgs=[x for x in re.findall(r'media/(image\d+\.\w+)',open(f).read()) if x!='image1.jpeg']
        d[n]=[M+i for i in imgs]
    return d
D=_load()
OVR={5:[5,7],6:[],8:[14,15],13:[22,23]}
def images_for(page):
    if page in OVR: return [M+'image%d.png'%i for i in OVR[page]]
    return D.get(page,[])
