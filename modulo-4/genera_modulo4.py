from PIL import Image, ImageDraw, ImageFont
import numpy as np
base = "/home/user/A-/modulo-4/"
im = Image.open(base+"originale/modulo4_originale.png").convert("RGB")
d = ImageDraw.Draw(im)
d.rectangle((50, 368, 772, 422), fill=(255,255,255))   # erase old line 1 (leaf starts at x~785)
f = ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 41)
PURPLE, ROSE = (72,64,94), (199,109,105)
a, b = "Most days take about ", "5–10 minutes."
# align ink left edge to x=61 and cap top to y=379
t = Image.new("L", (900, 80)); ImageDraw.Draw(t).text((10, 0), a, font=f, fill=255)
arr = np.array(t); xs = np.nonzero(arr.max(0) > 60)[0]; ys = np.nonzero(arr.max(1) > 60)[0]
x = 61 - (xs.min()-10); y = 379 - ys.min()
d.text((x, y), a, font=f, fill=PURPLE)
d.text((x + f.getlength(a), y), b, font=f, fill=ROSE)
print("end x:", x + f.getlength(a+b))
im.save(base+"export/modulo4_1940x1200.png", optimize=True)
im.save(base+"export/modulo4_1940x1200.jpg", quality=92, subsampling=0)
im.resize((970,600), Image.LANCZOS).save(base+"export/modulo4_970x600.jpg", quality=92, subsampling=0)
im.crop((0,330,1060,500)).save("/tmp/claude-0/-home-user-A-/9d9e8fdd-fd6a-58d2-adec-51d3ac93e408/scratchpad/m4.png")
