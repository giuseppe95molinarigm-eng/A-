from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
B = "/home/user/A-/modulo-5/"
im = Image.open(B+"originale/modulo5_originale.png").convert("RGB")
seal = im.crop((85,695,295,905)); leaves = im.crop((1600,765,1860,1095))
W, H = im.size
BG=(246,241,233); WHITE=(255,255,255); BORDER=(228,219,207); SHADE=(227,216,201)
PURPLE=(72,64,94); ROSE=(199,109,105); GREEN=(133,142,102)
SS=2
d = ImageDraw.Draw(im)
d.rectangle((0,228,W,1032), fill=BG)          # clear old cards, seal
d.rectangle((1580,700,W,1120), fill=BG)       # clear bottom-right leaves
FB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
ft, fd, fp = ImageFont.truetype(FB,35), ImageFont.truetype(FR,29), ImageFont.truetype(FB,20)

R = [
 ("SECURE Quick Reference Guide", "Review the six SECURE themes.", PURPLE, ["quick_reference-1","quick_reference-2","quick_reference-3"], "3 PAGES"),
 ("Printable SECURE Worksheets Pack", "Revisit structured reflection exercises.", ROSE, ["worksheets_pack-01","worksheets_pack-05","worksheets_pack-13"], "14 PAGES"),
 ("30-Day SECURE Progress Tracker", "Record practice and observations.", GREEN, ["progress_tracker-1","progress_tracker-2"], "4 PAGES"),
 ("Healthy Communication & Boundary Scripts", "Explore adaptable wording for needs and limits.", ROSE, ["boundary_scripts-1","boundary_scripts-2"], "6 PAGES"),
 ("Relationship Clarity Decision Guide", "Reflect on possible next steps.", PURPLE, ["clarity_guide-1","clarity_guide-2"], "4 PAGES"),
]
M, GAP = 34, 22
CW = (W - 2*M - 4*GAP)//5
CY0, CY1 = 240, 985
RAD = 22

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur+" "+w).strip()
        if font.getlength(t) <= width: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def page(name, h):
    p = Image.open(B+"render/"+name+".png").convert("RGB")
    w = round(h*p.width/p.height)
    p = p.resize((w,h), Image.LANCZOS)
    ImageDraw.Draw(p).rectangle((0,0,w-1,h-1), outline=(222,215,205))
    return p

def place(canvas, pg, cx, cy, ang):
    rgba = pg.convert("RGBA")
    rot = rgba.rotate(ang, expand=True, resample=Image.BICUBIC)
    # shadow
    sh = Image.new("L", canvas.size, 0)
    mask = rot.split()[3]
    x, y = cx-rot.width//2, cy-rot.height//2
    sh.paste(mask.point(lambda v: v*0.35), (x+3, y+9))
    sh = sh.filter(ImageFilter.GaussianBlur(9))
    canvas.paste(Image.new("RGB", canvas.size, (90,75,70)), (0,0), sh)
    canvas.paste(rot, (x,y), rot)

for i,(title,desc,col,pages,badge) in enumerate(R):
    x0 = M + i*(CW+GAP); x1 = x0+CW
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, CY0+12, x1, CY1+12), RAD, fill=SHADE)        # bottom shade
    d.rounded_rectangle((x0-10, CY0, x1-10, CY1), RAD, fill=col)          # colored accent
    d.rounded_rectangle((x0, CY0, x1, CY1), RAD, fill=WHITE, outline=BORDER, width=3)
    # mockup
    cx, cy, ph = (x0+x1)//2 + 2, CY0+200, 330
    imgs = [page(n, ph) for n in pages]
    if len(imgs) == 3:
        place(im, imgs[2], cx+34, cy+6, -8)
        place(im, imgs[1], cx-30, cy+4, 7)
    else:
        place(im, imgs[1], cx+26, cy+6, -6)
    place(im, imgs[0], cx-6 if len(imgs)==2 else cx, cy, 1.2 if len(imgs)==2 else 0)
    d = ImageDraw.Draw(im)
    # badge
    bw = fp.getlength(badge)+36; by = CY0+392
    bx = (x0+x1)//2 - bw/2
    d.rounded_rectangle((bx, by, bx+bw, by+36), 18, fill=col)
    d.text(((x0+x1)//2, by+18), badge, font=fp, fill=WHITE, anchor="mm")
    # title + desc
    tx = x0+26; tw = CW-48; y = CY0+455
    for ln in wrap(title, ft, tw):
        d.text((tx,y), ln, font=ft, fill=PURPLE); y += 41
    y += 14
    for ln in wrap(desc, fd, tw):
        d.text((tx,y), ln, font=fd, fill=PURPLE); y += 37
    print(title, "bottom", y)

def paste_deco(src, box_h, x, y):
    w = round(src.width*box_h/src.height); s2 = src.resize((w, box_h), Image.LANCZOS)
    a = np.array(s2).astype(int); m = (np.abs(a-np.array(BG)).sum(2) > 18).astype(np.uint8)*255
    mask = Image.fromarray(m).filter(ImageFilter.GaussianBlur(0.8))
    im.paste(s2, (x, y), mask)
paste_deco(seal, 132, 120, 1022)
paste_deco(leaves, 175, 1700, 1015)
im.save(B+"export/modulo5_1940x1200.png", optimize=True)
im.save(B+"export/modulo5_1940x1200.jpg", quality=92, subsampling=0)
im.resize((970,600), Image.LANCZOS).save(B+"export/modulo5_970x600.jpg", quality=92, subsampling=0)
