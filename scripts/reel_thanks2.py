import reel_real as R
from reel_real import *
from PIL import Image, ImageDraw
CW, CY = 1000, 620; CH = int(CW*576/1024)
m = Image.new("L", (CW, CH), 0); ImageDraw.Draw(m).rounded_rectangle([0,0,CW-1,CH-1], radius=40, fill=255); m.save(f"{TMP}/mask.png")
def story_png(line, path, kicker=None):
    im = Image.new("RGBA", (Wr, Hr), (0,0,0,0)); d = ImageDraw.Draw(im)
    y = CY + CH + 50
    if kicker: pill(d, (80, y), kicker, font(SB, 30), Y, G); y += 80
    f = font(MIJA, 66)
    for ln in wrap(d, line, f, 900): d.text((80, y), ln, font=f, fill=C); y += 76
    assert y <= 1520, y
    im.save(path); return path
orig = R.seg
def seg(i, src, ss, dur, txt=None, still=False, line=None, kicker=None, **k):
    if still: return orig(i, src, ss, dur, txt=txt, still=True)
    out = f"{TMP}/s{i:02d}.mp4"; p = story_png(line, f"{TMP}/st{i:02d}.png", kicker)
    flt = (f"[0:v]split[a][b];[a]scale={Wr}:{Hr}:force_original_aspect_ratio=increase,crop={Wr}:{Hr},boxblur=30:3,eq=brightness=-0.05:saturation=0.8[bg0];"
           f"color=c=0x235D4E@0.62:s={Wr}x{Hr}:d={dur}[tint];[bg0][tint]overlay[bg];"
           f"[b]scale={CW}:{CH}:flags=lanczos,{GRADE},unsharp=5:5:0.6,format=rgba[fv];[2:v]format=gray[mk];[fv][mk]alphamerge[card];"
           f"[bg][card]overlay=(W-w)/2:{CY}[v1];[1:v]format=rgba,fade=t=in:st=0.15:d=0.4:alpha=1[t];[v1][t]overlay,fps={FPS},setsar=1[o]")
    run(f"ffmpeg -loglevel error -y -ss {ss} -t {dur} -i '{src}' -loop 1 -t {dur} -i {p} -loop 1 -t {dur} -i {TMP}/mask.png -filter_complex \"{flt}\" -map [o] -an -t {dur} -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p {out}")
    return out
R.seg = seg
_b = R.build
def build2(name, segs, music, out_dir):
    import reel_real
    old = reel_real.seg
    reel_real.seg = lambda i, **kw: seg(i, **kw)
    return _b(name, segs, music, out_dir)
T = "/home/claude/raw/tg/"; A = dict(audio=True)
segs = [
 dict(src=T+"foto.jpg", ss=0, dur=3.2, still=True, txt=dict(pill="27 de noviembre", lines=["Así vivimos", "Thanksgiving"])),
 dict(src=T+"in.mov", ss=4.5, dur=5.5, line="Abrimos cantando en inglés para dar gracias", kicker="Thanksgiving en Mi Nación", **A),
 dict(src=T+"in.mov", ss=124.5, dur=8.5, line="Nuestros alumnos contaron la historia de Thanksgiving", kicker="Al micrófono", **A),
 dict(src=T+"in.mov", ss=140.0, dur=7.0, line="Empezó como una forma de dar gracias por la cosecha", **A),
 dict(src=T+"in.mov", ss=184.5, dur=8.5, line="En 1620, los peregrinos cruzaron el océano en barco", **A),
 dict(src=T+"in.mov", ss=229.5, dur=8.5, line="Para celebrar la cosecha, compartieron una gran comida", **A),
]
print(build2("thanksgiving", segs, "/home/claude/reel/src/shorelines45.mp3", "/home/claude/colegiominacionsocialmedia/assets/2026-11/reels-real"))
