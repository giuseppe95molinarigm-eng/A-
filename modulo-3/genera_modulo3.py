from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
base = "/home/user/A-/modulo-3/"
im = Image.open(base+"originale/modulo3_originale.png").convert("RGB")
W, H = im.size
BEIGE=(246,241,233); WHITE=(255,255,255)
d = ImageDraw.Draw(im)
# clear middle area: rebuild bands
d.rectangle((0,238,W,1028), fill=BEIGE)
d.rectangle((0,364,W,823), fill=WHITE)

CW, CH, GAP = 590, 660, 45
X0 = (W - (3*CW + 2*GAP))//2
Y0 = 262
SRC_X = (55, 765)
pages = [
  ("p64.png", 5,   740,  (229,184,179), -2.0, "Emotion Vocabulary Builder", (199,109,105)),
  ("p90.png", 222, 1005, (202,206,175),  1.2, "Cycle Map Worksheet",        (133,142,102)),
  ("p100.png",28,  True,  (187,179,200),  1.5, "Boundary Practice Sheet",    (72,64,94)),
]
font = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 46)
scale = CW/(SRC_X[1]-SRC_X[0])
src_h = round(CH/scale)
for i,(fn,y0,fade,tape,ang,label,lc) in enumerate(pages):
    x = X0 + i*(CW+GAP)
    # shadow
    sh = Image.new("L",(W,H),0); ImageDraw.Draw(sh).rectangle((x+4,Y0+12,x+CW-4,Y0+CH+10),fill=95)
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    im.paste(Image.new("RGB",(W,H),(120,105,95)),(0,0),sh)
    pg = Image.open(base+"pagine/"+fn).convert("RGBA")
    bg = Image.new("RGBA", pg.size, (255,255,255,255)); pg = Image.alpha_composite(bg,pg).convert("RGB")
    pc = pg.crop((SRC_X[0], y0, SRC_X[1], y0+src_h))
    if fade is not True:
        ImageDraw.Draw(pc).rectangle((0, fade-y0, pc.width, pc.height), fill=WHITE)
    crop = pc.resize((CW,CH), Image.LANCZOS)
    if fade is True:
        a = np.array(crop).astype(float); n=110
        t = np.linspace(0,1,n)**1.4
        a[-n:] = a[-n:]*(1-t[:,None,None]) + 255*t[:,None,None]
        crop = Image.fromarray(a.astype(np.uint8))
    im.paste(crop,(x,Y0))
    ImageDraw.Draw(im).rectangle((x,Y0,x+CW-1,Y0+CH-1), outline=(226,220,212))
    # tape
    tw, th = 185, 52
    tp = Image.new("RGBA",(tw,th),tape+(225,))
    tp = tp.rotate(ang, expand=True, resample=Image.BICUBIC)
    im.paste(tp,(x+CW//2-tp.width//2, Y0-26), tp)
    # label
    dd = ImageDraw.Draw(im)
    b = font.getbbox(label); lw = b[2]-b[0]
    dd.text((x+CW//2-lw//2, 933), label, font=font, fill=lc)
im.save(base+"export/modulo3_1940x1200.png", optimize=True)
im.save(base+"export/modulo3_1940x1200.jpg", quality=92, subsampling=0)
im.resize((970,600), Image.LANCZOS).save(base+"export/modulo3_970x600.jpg", quality=92, subsampling=0)
print("scale",scale,"src_h",src_h)
