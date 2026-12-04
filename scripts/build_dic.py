"""Diciembre 2026: posts enfocados en engagement (guardar, comentar, compartir) y leads (visita / WhatsApp)."""
import sys, json, math
sys.path.insert(0, "/home/claude/scripts")
import posts as P_
P_.OUT = "/home/claude/colegiominacionsocialmedia/assets/2026-12/"
from posts import *
M2 = "/home/claude/media/dic/"
def ph(n): return Image.open(M2 + n).convert("RGB")
TAGS = "#ColegioMiNación #Coyoacán #Preescolar #Primaria"
WA = "💬 WhatsApp: 56 5292 2720\n📞 55 5911 1865 (9:00 a. m. a 3:30 p. m.)"
posts = []
def add(slug, fecha, hora, tipo, objetivo, slides, caption, nota=""):
    for k, s in enumerate(slides, 1): P_.save(s, slug, k)
    posts.append(dict(slug=slug, fecha=fecha, hora=hora, tipo=tipo, pilar=objetivo, estado="listo", n=len(slides), caption=caption, nota=nota))

def wm(im, bg, pos="br", size=700, a=.09):
    """Marca de agua: sello grande y tenue."""
    dark = bg in (G, B, P)
    s = sello(dark, size).rotate(-12, resample=Image.BICUBIC, expand=True)
    al = s.split()[3].point(lambda v: int(v * a)); s.putalpha(al)
    x, y = (W - int(size * .62), H - int(size * .62)) if pos == "br" else (-int(size * .38), H - int(size * .66))
    im.paste(s, (x, y), s)

def L_pola(photo, eyebrow_t, title, sub, bg, fg, acc, focus=(.5, .5), n=0, i=0, rot=-3, swipe_=False):
    im = Image.new("RGB", (W, H), bg); wm(im, bg, "bl"); d = ImageDraw.Draw(im)
    pw, phh = 760, 620
    card = Image.new("RGB", (pw + 44, phh + 120), C)
    card.paste(cover(photo, pw, phh, focus), (22, 22))
    card = card.convert("RGBA").rotate(rot, resample=Image.BICUBIC, expand=True)
    sh = Image.new("RGBA", card.size, (0, 0, 0, 0)); sh.paste((0, 0, 0, 60), mask=card.split()[3])
    im.paste(sh, ((W - card.width) // 2 + 14, 96 + 18), sh); im.paste(card, ((W - card.width) // 2, 96), card)
    d = ImageDraw.Draw(im); heart(d, W - 150, 120, 40, P if bg != P else Y); sparkle(d, 120, 820, 26, acc)
    y = 96 + card.height + 30
    eyebrow(d, (80, y), eyebrow_t, acc); y += 52
    f = fit_font(d, title, MIJA, W - 160, 2, 76, 52); y = text_block(d, (80, y), title, f, fg, W - 160, 1.08)
    if sub: text_block(d, (80, y + 14), sub, font(SL, 34), fg, W - 160, 1.3)
    if swipe_: swipe(d, acc)
    page_dots(d, n, i, H - 40, acc, mix(bg, fg, .45))
    return im

def L_num(bg, fg, acc, num, title, body, n, i):
    im = Image.new("RGB", (W, H), bg); wm(im, bg); d = ImageDraw.Draw(im)
    d.text((80, 150), num, font=font(MIJA, 300), fill=acc)
    f = fit_font(d, title, MIJA, W - 160, 3, 84, 56); y = text_block(d, (80, 520), title, f, fg, W - 160, 1.08)
    text_block(d, (80, y + 30), body, font(SL, 40), fg, W - 170, 1.36)
    lg = logo("verdeclaro" if bg in (G, B, P) else "verde", 200); im.paste(lg, (80, H - lg.height - 64), lg)
    page_dots(d, n, i, H - 40, acc, mix(bg, fg, .45))
    return im

def L_quote(bg, fg, acc, quote, who, n, i):
    im = Image.new("RGB", (W, H), bg); wm(im, bg); d = ImageDraw.Draw(im)
    d.text((70, 120), "“", font=font(MIJA, 360), fill=acc)
    f = fit_font(d, quote, MIJA, W - 160, 5, 88, 56); y = text_block(d, (80, 470), quote, f, fg, W - 160, 1.12)
    pill(d, (80, y + 50), who, font(SB, 34), acc, G if acc in (Y, LG, C) else C)
    smiley(d, W - 160, H - 190, 60, acc, G if acc in (Y, LG, C) else C)
    page_dots(d, n, i, H - 40, acc, mix(bg, fg, .45))
    return im

def L_vs(bg, fg, acc, a, b, n, i, ask="¿Cuál es tu hijo?"):
    im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)
    eyebrow(d, (80, 150), ask, acc)
    for k, (t, col) in enumerate([(a, Y if bg != Y else C), (b, LG if bg != LG else C)]):
        y0 = 260 + k * 470
        d.rounded_rectangle([80, y0, W - 80, y0 + 380], radius=44, fill=col)
        d.text((140, y0 + 60), "AB"[k], font=font(MIJA, 90), fill=G)
        f = fit_font(d, t, MIJA, W - 360, 2, 80, 52); text_block(d, (260, y0 + 80), t, f, G, W - 360, 1.08)
    d.text((W // 2, 260 + 425), "o", font=font(MIJA, 70), fill=fg, anchor="mm")
    d.text((80, H - 200), "Respóndenos en comentarios: A o B 👇".replace(" 👇", ""), font=font(SB, 38), fill=fg)
    page_dots(d, n, i, H - 40, acc, mix(bg, fg, .45))
    return im

only = set(sys.argv[1:])
def want(s): return not only or s in only

# 1 · Hoy: checklist para visitar una escuela (guardar + lead)
if want("d01-checklist-visita"):
    n = 7; it = [
        ("01", "Que tu hijo se sienta en confianza", "Observa cómo lo reciben y si quiere quedarse a jugar."),
        ("02", "Espacios para jugar y explorar", "Patios, áreas verdes y salones pensados para su edad."),
        ("03", "Cómo aprenden los idiomas", "Pregunta cuántas horas al día y con qué programas."),
        ("04", "Cómo se comunican con las familias", "Que puedas hablar con maestras y dirección cuando lo necesites."),
        ("05", "Los valores en el día a día", "Más allá del discurso: respeto, convivencia y acompañamiento."),
    ]
    sl = [L_photo_full(ph("p7.jpg"), "Guárdalo para tu visita", "5 cosas que tienes que ver al visitar una escuela", None, (.5, .5), Y, n, 0, swipe_=True)]
    cols = [(G, C, Y), (C, G, P), (B, C, Y), (LG, G, G), (P, C, Y)]
    fotos = [("v5_5.jpg", (.5, .55)), ("v6_8.jpg", (.5, .6)), ("compu2.jpg", (.5, .5)), ("p6.jpg", (.5, .5)), ("biblioteca1.jpg", (.5, .6))]
    for k, (num, t, b) in enumerate(it): sl.append(L_pola(ph(fotos[k][0]), num, t, b, *cols[k], fotos[k][1], n, k + 1, rot=(-3 if k % 2 else 3)))
    sl.append(L_cta(C, G, G, "Ven a ver todo esto en persona", "Agenda tu visita a Mi Nación antes de vacaciones. Preescolar en Fresno 172 y primaria en San Felipe, Coyoacán.", n, 6, btn="Agenda tu visita"))
    add("d01-checklist-visita", "2026-12-04", "18:00", "Carrusel", "Leads + guardados", sl,
        f"¿Estás buscando escuela para el próximo ciclo? 🏫\n\nGuarda este post 📌 y llévalo a tus visitas: estas 5 cosas te dicen mucho más que un folleto.\n\n1️⃣ Que tu hijo se sienta en confianza\n2️⃣ Espacios para jugar y explorar\n3️⃣ Cómo aprenden los idiomas\n4️⃣ Cómo se comunican con las familias\n5️⃣ Los valores en el día a día\n\n¿Quieres ver todo esto en Mi Nación? Agenda tu visita antes de vacaciones:\n{WA}\n\n¿Cuál agregarías tú? Cuéntanos en comentarios 👇\n\n{TAGS}")

# 3 · Preguntas frecuentes (leads)
if want("d03-preguntas-frecuentes"):
    n = 7; qa = [
        ("¿Qué niveles tienen?", "Preescolar en Fresno 172, Santa Úrsula Coapa, y primaria en San Felipe, Pedregal de Santa Úrsula. Los dos en Coyoacán."),
        ("¿Qué idiomas aprenden?", "Español, inglés y francés, todos los días."),
        ("¿Tienen certificación de inglés?", "Sí: el colegio cubre el costo de la certificación Cambridge English. Pregunta a admisiones en qué grado se presenta."),
        ("¿Puedo conocer el colegio antes?", "Claro. Agenda una visita y pregunta por la semana de experiencia sin costo (sujeta a disponibilidad)."),
        ("¿Cómo pido informes?", "Por WhatsApp al 56 5292 2720, por teléfono al 55 5911 1865 o en colegiominacion.com."),
    ]
    cols = [(C, G, B), (B, C, Y), (LG, G, G), (Y, G, P), (G, C, Y)]
    sl = [L_photo_full(ph("fachada2.jpg"), "Admisiones", "Las preguntas que más nos hacen las familias", "Desliza: aquí están las respuestas.", (.5, .35), Y, n, 0, swipe_=True)]
    fotos = [("p7.jpg", (.5, .5)), ("biblioteca2.jpg", (.5, .4)), ("compu1.jpg", (.5, .5)), ("p4.jpg", (.5, .5)), ("fachada1.jpg", (.5, .3))]
    for k, (q, a) in enumerate(qa): sl.append(L_pola(ph(fotos[k][0]), f"Pregunta {k+1:02d}", q, a, *cols[k], fotos[k][1], n, k + 1, rot=(3 if k % 2 else -3)))
    sl.append(L_cta(C, G, G, "¿Tienes otra pregunta?", "Escríbenos por WhatsApp o déjala en comentarios y te respondemos.", n, 6, btn="Pide informes"))
    add("d03-preguntas-frecuentes", "2026-12-09", "13:00", "Carrusel", "Leads", sl,
        f"Las preguntas que más nos hacen las familias, respondidas 👇\n\n✔️ Niveles y planteles\n✔️ Idiomas\n✔️ Certificación Cambridge English\n✔️ Cómo conocer el colegio\n✔️ Cómo pedir informes\n\n¿Te quedó alguna duda? Déjala en comentarios o escríbenos:\n{WA}\n\n{TAGS}")

# 4 · Papás Presentes: ideas para vacaciones (compartir/guardar)
if want("d04-ideas-vacaciones"):
    n = 8; ideas = [
        ("Cocinen juntos", "Una receta sencilla: medir, mezclar y probar también es aprender."),
        ("Lean antes de dormir", "Diez minutos diarios. Que tu hijo elija el cuento."),
        ("Juegos en otro idioma", "Canciones o juegos en inglés o francés para no perder el ritmo."),
        ("Un diario de vacaciones", "Un dibujo o una frase al día sobre lo que vivieron."),
        ("Ayudar en casa", "Una tarea a su medida: poner la mesa, regar plantas."),
        ("Den las gracias", "Antes de dormir, cada quien dice algo por lo que está agradecido."),
    ]
    cols = [(C, G, P), (B, C, Y), (LG, G, G), (Y, G, P), (P, C, Y), (G, C, Y)]
    sl = [L_photo_full(ph("p2.jpg"), "Papás Presentes", "6 ideas para unas vacaciones en familia", "Sin pantallas y sin gastar de más.", (.5, .45), Y, n, 0, swipe_=True)]
    fotos = {1: ("tarjeta.jpg", (.5, .45)), 2: ("compu2.jpg", (.5, .5)), 5: ("tg_prim.jpg", (.5, .4))}
    for k, (t, b) in enumerate(ideas):
        if k in fotos: sl.append(L_pola(ph(fotos[k][0]), f"{k+1:02d}", t, b, *cols[k], fotos[k][1], n, k + 1, rot=(3 if k % 2 else -3)))
        else: sl.append(L_num(*cols[k], f"{k+1:02d}", t, b, n, k + 1))
    sl.append(L_cta(C, G, G, "Papás Presentes es para todas las familias", "Gratuito y abierto, seas o no parte del colegio. Encuéntralo en colegiominacion.com/papas-presentes", n, 7, btn="Conócelo"))
    add("d04-ideas-vacaciones", "2026-12-11", "18:00", "Carrusel", "Compartidos + guardados", sl,
        f"6 ideas para disfrutar las vacaciones en familia 💛\n\n🍪 Cocinen juntos\n📚 Lean antes de dormir\n🎵 Juegos en inglés o francés\n✏️ Un diario de vacaciones\n🏡 Ayudar en casa\n🙏 Den las gracias\n\nGuárdalo 📌 y compártelo con esa familia que también necesita ideas.\n\nPapás Presentes es gratuito y abierto a todas las familias: colegiominacion.com/papas-presentes\n\n#PapásPresentes {TAGS}")

# 5 · Recorrido por el preescolar (contenido real + comentarios)
if want("d05-recorrido-preescolar"):
    n = 6
    t = [("p7.jpg", "Área de juegos", "Resbaladillas, casitas y pasto para correr.", (.5, .55), (Y, G, P)),
         ("p4.jpg", "Nuestro patio", "Aquí celebramos, jugamos y nos reunimos con las familias.", (.5, .5), (B, C, Y)),
         ("v1_8.jpg", "Cada rincón con color", "Murales y decoraciones hechas para ellos.", (.5, .4), (LG, G, G)),
         ("p6.jpg", "Espacios para convivir", "Las familias son parte de la vida del colegio.", (.5, .5), (P, C, Y))]
    sl = [L_photo_full(ph("v6_8.jpg"), "Preescolar · Fresno 172", "Un recorrido por nuestro preescolar", "Desliza y conoce sus espacios.", (.5, .55), Y, n, 0, swipe_=True)]
    for k, (f, ti, b, fo, c) in enumerate(t): sl.append(L_pola(ph(f), f"{k+1:02d}", ti, b, *c, fo, n, k + 1, rot=(3 if k % 2 else -3)))
    sl.append(L_cta(C, G, G, "Ven a recorrerlo en persona", "Agenda tu visita y conoce el preescolar con tu hijo.", n, 5, btn="Agenda tu visita"))
    add("d05-recorrido-preescolar", "2026-12-13", "11:00", "Carrusel", "Contenido real + comentarios", sl,
        f"Te llevamos de recorrido por nuestro preescolar en Fresno 172 🌳\n\n🛝 Área de juegos\n🎉 Nuestro patio\n🎨 Rincones llenos de color\n🤝 Espacios para convivir con las familias\n\n¿Qué espacio le gustaría más a tu hijo? Cuéntanos en comentarios 👇\n\nAgenda tu visita y recórrelo en persona:\n{WA}\n\n{TAGS}")

# 6 · Lo que dicen nuestros alumnos (prueba social)
if want("d06-alumnos-dicen"):
    n = 5
    q = [("Me gusta por mis amigos y por los maestros.", "Amaya · 3.º de primaria", G, C, Y),
         ("Me gusta venir a la escuela porque es divertido. Son muy pacientes.", "Valentina · primaria", B, C, Y),
         ("Mis clases favoritas: inglés y francés.", "Alumna de primaria", P, C, Y)]
    sl = [L_pola(ph("grupo.jpg"), "En sus palabras", "Lo que dicen nuestros alumnos", "Nadie lo cuenta mejor que ellos.", C, G, P, (.5, .3), n, 0, rot=-3, swipe_=True)]
    caras = ["amaya_c.jpg", "valentina_c.jpg", "frances_c.jpg"]
    for k, (t, w, *c) in enumerate(q): sl.append(L_pola(ph(caras[k]), w, "“" + t + "”", None, *c, (.5, .45), n, k + 1, rot=(3 if k % 2 else -3)))
    sl.append(L_cta(C, G, G, "¿Quieres que tu hijo lo viva?", "Agenda tu visita y conoce a nuestros maestros.", n, 4, btn="Agenda tu visita"))
    add("d06-alumnos-dicen", "2026-12-16", "13:00", "Carrusel", "Prueba social + leads", sl,
        f"Le preguntamos a nuestros alumnos qué es lo que más les gusta de Mi Nación 💚\n\n💬 \"Me gusta por mis amigos y por los maestros.\" · Amaya, 3.º\n💬 \"Me gusta venir a la escuela porque es divertido.\" · Valentina\n💬 \"Mis clases favoritas: inglés y francés.\"\n\n¿Quieres que tu hijo lo viva? Agenda tu visita:\n{WA}\n\n{TAGS}")

# 7 · Agenda tu visita antes de vacaciones (lead)
if want("d07-visita-vacaciones"):
    add("d07-visita-vacaciones", "2026-12-18", "17:00", "Post", "Leads", [
        L_photo_full(ph("p4.jpg"), "Antes de vacaciones", "Agenda tu visita y conoce Mi Nación", "Escríbenos por WhatsApp: 56 5292 2720", (.5, .5), Y)],
        f"Antes de que empiecen las vacaciones, ven a conocernos 🏫💚\n\nRecorre los espacios, conoce a nuestros maestros y resuelve tus dudas en persona. Pregunta también por la semana de experiencia sin costo (sujeta a disponibilidad).\n\nAgenda tu visita:\n{WA}\n\n{TAGS}")

# 8 · Felices fiestas
if want("d08-felices-fiestas"):
    add("d08-felices-fiestas", "2026-12-24", "10:00", "Post", "Comunidad", [
        L_photo_full(ph("fachada_navidad.jpg"), "Colegio Mi Nación", "Felices fiestas", "Gracias a cada familia por caminar con nosotros este año.", (.5, .3), Y)],
        f"De parte de toda la comunidad de Mi Nación: ¡felices fiestas! 🎄💚\n\nGracias a cada familia por confiar en nosotros. Que estos días estén llenos de juego, descanso y abrazos.\n\n{TAGS}")

# 9 · Año nuevo
if want("d09-anio-nuevo"):
    add("d09-anio-nuevo", "2026-12-31", "10:00", "Post", "Comunidad + leads", [
        L_photo_full(ph("fachada1.jpg"), "Hola, 2027", "Un año más para aprender juntos", "¿Buscas escuela para el próximo ciclo? En enero te esperamos.", (.5, .3), Y)],
        f"¡Feliz año nuevo! ✨\n\nGracias por un 2026 lleno de aprendizajes, celebraciones y familias presentes. Vamos por un 2027 con más juego, más idiomas y más comunidad. 💚\n\n¿Buscas escuela para el próximo ciclo? Escríbenos y agenda tu visita en enero:\n{WA}\n\n{TAGS}")

json.dump(posts, open("/home/claude/colegiominacionsocialmedia/plan/2026-12/posts.json", "w"), ensure_ascii=False, indent=1)
print(len(posts), "posts")
