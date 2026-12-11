# usage: python3 channel_art.py [dir]  (after node channel_art.js [dir]) -> pfp.png 800x800, banner.png 2560x1440
import sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
d=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'out','channel_art')
TITLE='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf';TAG=os.path.expanduser('~/.fonts/ComicNeue-Bold.ttf')
def text(im,xy,s,font,fill,stroke,sw,shadow=10):
    sh=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(sh).text((xy[0],xy[1]+shadow),s,font=font,fill=(0,0,0,150),anchor='mm',stroke_width=sw,stroke_fill=(0,0,0,150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(shadow*.8)));ImageDraw.Draw(im).text(xy,s,font=font,fill=fill,anchor='mm',stroke_width=sw,stroke_fill=stroke)
b=Image.open(f'{d}/banner_raw.png').convert('RGBA')
# mobile-safe area is the centre 1546x423 (y 508-931): title + tagline sit inside it, between the characters
text(b,(1280,660),'BLOCKHAVEN',ImageFont.truetype(TITLE,150),'#ffffff','#111111',16)
text(b,(1280,805),'STORIES THAT HIT DIFFERENT',ImageFont.truetype(TAG,66),'#ffe14a','#111111',9,6)
b.convert('RGB').save(f'{d}/banner.png')
Image.open(f'{d}/pfp_raw.png').convert('RGB').save(f'{d}/pfp.png')
print('saved',f'{d}/banner.png',f'{d}/pfp.png')
