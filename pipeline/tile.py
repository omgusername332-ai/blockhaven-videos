# usage: python3 tile.py out.jpg cols img1 img2 ...  -> grid contact sheet
import sys
from PIL import Image
out,cols,fs=sys.argv[1],int(sys.argv[2]),sys.argv[3:]
ims=[Image.open(f) for f in fs];w,h=ims[0].size;rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(w*cols,h*rows))
for i,im in enumerate(ims):S.paste(im.resize((w,h)),((i%cols)*w,(i//cols)*h))
S.save(out,quality=85)
