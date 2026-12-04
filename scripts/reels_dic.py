import sys
from reel_real import build
P="/home/claude/raw/prim/"; T="/home/claude/raw/tg2/"; O="/home/claude/colegiominacionsocialmedia/media/ofrendas/"; OUT="/home/claude/colegiominacionsocialmedia/assets/2026-12/reels"
which = sys.argv[1]
if which == "recorrido":
    segs = [
     dict(src=P+"VID_141741.mp4", ss=1.5, dur=3.2, txt=dict(pill="Colegio Mi Nación", lines=["Recórrelo en", "20 segundos"])),
     dict(src=T+"v6.mp4", ss=5.0, dur=2.6, txt=dict(lines=["Juegos en preescolar"])),
     dict(src=T+"v2.mp4", ss=2.0, dur=2.4, txt=dict(lines=["Nuestro patio"])),
     dict(src=P+"VID_133916.mp4", ss=8.0, dur=2.6, txt=dict(lines=["La biblioteca"])),
     dict(src=P+"VID_140142.mp4", ss=18.0, dur=2.6, txt=dict(lines=["Computación"])),
     dict(src=P+"VID_135524.mp4", ss=9.0, dur=2.6, txt=dict(lines=["Salones con luz"])),
     dict(src=P+"VID_141821.mp4", ss=4.0, dur=2.6, txt=dict(lines=["¿Vienes a conocerlo?"], y=1260)),
    ]
    print(build("recorrido", segs, "/home/claude/reel/src/lg25.mp3", OUT))
else:
    segs = [
     dict(src=P+"VID_141802.mp4", ss=2.0, dur=2.8, txt=dict(pill="Gracias, 2026", lines=["Nuestro año", "en Mi Nación"])),
     dict(src=O+"1_altar_kinder.jpg", ss=0, dur=2.2, still=True, txt=dict(lines=["Día de Muertos"], y=1260)),
     dict(src=O+"2_altar_primaria.jpg", ss=0, dur=2.0, still=True),
     dict(src=P+"VID_133838.mp4", ss=4.0, dur=2.4, txt=dict(lines=["Leer juntos"])),
     dict(src=P+"VID_140041.mp4", ss=14.0, dur=2.4, txt=dict(lines=["Aprender haciendo"])),
     dict(src=T+"big1.mp4", ss=20.0, dur=3.0, txt=dict(lines=["Thanksgiving"]), audio=True),
     dict(src=T+"v4.mp4", ss=4.0, dur=2.6, txt=dict(lines=["Familias presentes"])),
     dict(src=P+"VID_134517.mp4", ss=11.6, dur=3.8, audio=True),
    ]
    print(build("anio-2026", segs, "/home/claude/reel/src/sh30.mp3", OUT))
