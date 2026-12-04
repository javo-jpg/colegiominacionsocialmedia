from reel_real import build
T = "/home/claude/raw/tg2/"
segs = [
 dict(src=T+"v1.mp4", ss=6.0, dur=3.5, txt=dict(pill="Preescolar · Fresno", lines=["Thanksgiving", "en preescolar"])),
 dict(src=T+"v2.mp4", ss=2.0, dur=3.0, txt=dict(lines=["Decoramos el patio", "para dar gracias"])),
 dict(src=T+"v4.mp4", ss=4.0, dur=4.0, txt=dict(lines=["Las familias llegaron", "a celebrar"])),
 dict(src=T+"v5.mp4", ss=3.0, dur=4.0, txt=dict(lines=["Juegos y convivencia", "en el patio"])),
 dict(src=T+"v6.mp4", ss=6.0, dur=4.0, txt=dict(lines=["Gracias por estar,", "familias Mi Nación"])),
]
print(build("tg-preescolar", segs, "/home/claude/reel/src/lg25.mp3", "/home/claude/colegiominacionsocialmedia/assets/2026-12/reels"))
