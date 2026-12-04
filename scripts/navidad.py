from PIL import Image, ImageDraw, ImageFilter
import math, random
random.seed(4)
im = Image.open("/home/claude/media/dic/fachada1.jpg").convert("RGB")
W0, H0 = im.size
im = im.resize((W0, H0))
base = im.convert("RGBA")
glow = Image.new("RGBA", im.size, (0,0,0,0)); g = ImageDraw.Draw(glow)
top = Image.new("RGBA", im.size, (0,0,0,0)); d = ImageDraw.Draw(top)
# guirnalda de luces en dos arcos sobre el edificio
cols = [(255,214,102),(232,131,107),(84,158,187),(220,229,182),(255,240,200)]
for y0, sag, x0, x1 in [(int(H0*.12), int(H0*.05), 0, W0), (int(H0*.47), int(H0*.035), 0, W0)]:
    pts = [(x, y0 + sag*math.sin(math.pi*(x-x0)/(x1-x0))) for x in range(x0, x1, 4)]
    d.line(pts, fill=(30,40,35,255), width=max(2, W0//500))
    for k, x in enumerate(range(x0+20, x1, max(40, W0//28))):
        y = y0 + sag*math.sin(math.pi*(x-x0)/(x1-x0)) + W0//120
        c = cols[k % len(cols)]; r = max(8, W0//110)
        g.ellipse([x-r*4, y-r*4, x+r*4, y+r*4], fill=c+(120,))
        d.ellipse([x-r, y-r*1.4, x+r, y+r*1.4], fill=c+(255,))
glow = glow.filter(ImageFilter.GaussianBlur(W0//90))
# nieve suave
snow = Image.new("RGBA", im.size, (0,0,0,0)); s = ImageDraw.Draw(snow)
for _ in range(260):
    x, y, r = random.randint(0, W0), random.randint(0, int(H0*.85)), random.randint(2, W0//260+3)
    s.ellipse([x-r, y-r, x+r, y+r], fill=(255,255,255,random.randint(120,220)))
snow = snow.filter(ImageFilter.GaussianBlur(1.2))
warm = Image.new("RGBA", im.size, (255,190,120,28))
out = Image.alpha_composite(Image.alpha_composite(Image.alpha_composite(Image.alpha_composite(base, warm), glow), top), snow)
out.convert("RGB").save("/home/claude/media/dic/fachada_navidad.jpg", quality=93)
