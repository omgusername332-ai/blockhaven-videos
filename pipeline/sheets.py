# usage: python3 sheets.py out.jpg NNN-a NNN-b ... -> stacks out/NNN/review.jpg (2/3 size)
import sys,os
from PIL import Image
R=os.path.dirname(os.path.abspath(__file__))
ims=[Image.open(f'{R}/out/{g}/review.jpg') for g in sys.argv[2:]]
ims=[im.resize((im.width*2//3,im.height*2//3)) for im in ims]
S=Image.new('RGB',(max(i.width for i in ims),sum(i.height for i in ims)+20*len(ims)),'white');y=0
for i in ims:S.paste(i,(0,y));y+=i.height+20
S.save(sys.argv[1])
