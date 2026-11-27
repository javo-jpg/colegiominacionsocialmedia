from reel_real import build
T = "/home/claude/raw/tg/"
A = dict(audio=True, nostab=True)
segs = [
 dict(src=T+"foto.jpg", ss=0, dur=3.2, still=True, txt=dict(pill="Primaria San Felipe", lines=["Thanksgiving", "en Mi Nación"])),
 dict(src=T+"in.mov", ss=1.0, dur=4.5, **A),
 dict(src=T+"in.mov", ss=40.0, dur=4.0, **A),
 dict(src=T+"in.mov", ss=95.0, dur=4.0, **A),
 dict(src=T+"in.mov", ss=150.0, dur=4.0, **A),
 dict(src=T+"in.mov", ss=205.0, dur=4.5, **A),
]
print(build("thanksgiving", segs, "/home/claude/reel/src/littlegrin24.mp3", "/home/claude/colegiominacionsocialmedia/assets/2026-11/reels-real"))
