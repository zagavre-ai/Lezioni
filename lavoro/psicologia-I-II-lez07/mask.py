from PIL import Image,ImageDraw
m=Image.new('L',(412,309),0);ImageDraw.Draw(m).rounded_rectangle((0,0,411,308),radius=18,fill=255);m.save('/tmp/w/g/mask.png')
