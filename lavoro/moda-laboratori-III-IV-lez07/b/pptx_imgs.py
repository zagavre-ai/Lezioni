import re,glob,os
M='/home/user/w/pptx/ppt/media/'
def _load():
    d={}
    for f in glob.glob('/home/user/w/pptx/ppt/slides/_rels/slide*.xml.rels'):
        n=int(re.findall(r'slide(\d+)',f)[0]); imgs=[x for x in re.findall(r'media/(image\d+\.\w+)',open(f).read()) if x!='image1.jpeg']
        d[n]=[M+i for i in imgs]
    return d
D=_load()
def images_for(page): return D.get(page,[])
