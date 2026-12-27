import os,sys
frags=['meander_frag.svg','inter_frag.svg','spiral_frag.svg','text_frag.svg']
bg='#EFEEEF'
body=''
for f in frags:
    p='/home/user/w/vec/work18/'+f
    if os.path.exists(p): body+=open(p).read()+'\n'
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3880 1088" width="3880" height="1088">\n<rect width="3880" height="1088" fill="{bg}"/>\n{body}</svg>\n'
open('/home/user/w/vec/image18.svg','w').write(svg)
print(len(svg))
