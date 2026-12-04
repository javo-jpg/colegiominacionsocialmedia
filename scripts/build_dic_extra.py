import sys, json
sys.argv = [sys.argv[0], "__none__"]
from build_dic import *
posts.clear()
lib = Image.open("/home/claude/zip/Entrega/Mockups/Libro.jpg").convert("RGB")
def run(slug, *a): add(slug, *a)

n=1; run("e01-libro-diciembre","2026-12-07","18:00","Post","Comunidad + Papás Presentes",[
 L_pola(lib,"Papás Presentes · Diciembre","El libro del mes: Atrévete a disciplinar","De James Dobson. Para acompañar a nuestros hijos con cariño y límites claros.",LG,G,P,(.5,.5),0,0,rot=-3)],
 f"📚 El libro de diciembre en Papás Presentes: Atrévete a disciplinar, de James Dobson.\n\nUna lectura para acompañar a nuestros hijos con cariño y con límites claros.\n\n¿Ya lo leíste? Cuéntanos en comentarios qué idea te quedó 👇\n\nPapás Presentes es gratuito y abierto a todas las familias: colegiominacion.com/papas-presentes\n\n#PapásPresentes {TAGS}")

fot=[("p2.jpg",(.4,.45)),("p3.jpg",(.4,.45)),("p1.jpg",(.5,.5)),("p6.jpg",(.5,.5)),("p5.jpg",(.5,.5))]
n=6; sl=[L_photo_full(ph("p2.jpg"),"Preescolar · Fresno 172","Thanksgiving en preescolar, en fotos","Gracias a las familias que vinieron.",(.4,.45),Y,n,0,swipe_=True)]
for k,(f,fo) in enumerate(fot[1:]): sl.append(L_photo_full(ph(f),"Thanksgiving",["Familias presentes","Un patio lleno","Convivir y dar gracias","Decorado para ellos"][k],None,fo,Y,n,k+1))
sl.append(L_cta(C,G,G,"¿Quieres ser parte?","Agenda tu visita al preescolar antes del 18 de diciembre.",n,5,btn="Agenda tu visita"))
run("e02-tg-fotos","2026-12-08","18:00","Carrusel","Comunidad + visitas",sl,
 f"Así se vivió Thanksgiving en nuestro preescolar 🦃💛\n\nGracias a todas las familias que vinieron a celebrar con nosotros. ¿Te encontraste en alguna foto? Etiquétate 👇\n\nAgenda tu visita antes del 18 de diciembre:\n{WA}\n\n#Thanksgiving #Preescolar {TAGS}")

n=5; sl=[L_photo_full(ph("compu2.jpg"),"Español · Inglés · Francés","Tres idiomas, todos los días","Así suena un día en Mi Nación.",(.5,.5),Y,n,0,swipe_=True),
 L_pola(ph("frances_c.jpg"),"Francés","“Mis clases favoritas: inglés y francés.”","Alumna de primaria",B,C,Y,(.5,.45),n,1,rot=3),
 L_pola(ph("biblioteca2.jpg"),"Inglés","Leer, cantar y jugar en inglés","Con programas como LUCA para lectoescritura en español e inglés.",Y,G,P,(.5,.45),n,2,rot=-3),
 L_type(G,C,Y,"Cambridge English","El colegio cubre el costo de la certificación","Pregunta a admisiones en qué grado se presenta.","globe",n,3),
 L_cta(C,G,G,"¿Quieres que tu hijo crezca con tres idiomas?","Agenda tu visita y conoce las clases.",n,4,btn="Agenda tu visita")]
run("e03-tres-idiomas","2026-12-14","13:00","Carrusel","Leads",sl,
 f"Hola · Hello · Bonjour 👋\n\nEn Mi Nación los niños aprenden en español, inglés y francés todos los días. Y el colegio cubre el costo de la certificación Cambridge English (pregunta a admisiones en qué grado se presenta).\n\n¿Qué idioma le gustaría más a tu hijo? Cuéntanos 👇\n\nAgenda tu visita antes del 18 de diciembre:\n{WA}\n\n{TAGS}")

n=6; cols=[(G,C,Y),(B,C,Y),(P,C,Y),(LG,G,G),(Y,G,P)]
sl=[L_photo_full(ph("fachada1.jpg"),"Primaria · San Felipe","Así se aprende en primaria","Desliza y entra a nuestros salones.",(.5,.3),Y,n,0,swipe_=True)]
for k,(f,t,fo) in enumerate([("biblioteca1.jpg","Trabajo en equipo",(.5,.55)),("biblioteca2.jpg","Biblioteca: leer y platicar",(.5,.45)),("compu1.jpg","Computación con propósito",(.5,.5)),("grupo.jpg","Compañeros que se vuelven amigos",(.5,.3))]):
    sl.append(L_pola(ph(f),"Primaria",t,None,*cols[k],fo,n,k+1,rot=(3 if k%2 else -3)))
sl.append(L_cta(C,G,G,"Ven a conocer la primaria","San Felipe MZ532 LT4 (271), Pedregal de Santa Úrsula. Regresamos a clases el 7 de enero.",n,5,btn="Agenda tu visita"))
run("e04-primaria-salones","2026-12-17","18:00","Carrusel","Contenido real + leads",sl,
 f"Entra con nosotros a la primaria de Mi Nación 📚✏️\n\nBiblioteca, computación, salones llenos de luz y compañeros que se vuelven amigos.\n\n¿Quieres conocerla en persona? Agenda tu visita:\n{WA}\n\n#Primaria {TAGS}")

run("e05-ultimo-dia","2026-12-18","13:00","Post","Comunidad",[
 L_pola(ph("tg_prim.jpg"),"Hoy cerramos el año","¡Felices vacaciones! Nos vemos el 7 de enero","Gracias por un semestre increíble.",Y,G,P,(.5,.35),0,0,rot=-3)],
 f"¡Último día de clases del año! 🎉\n\nGracias a nuestros alumnos, maestros y familias por un semestre lleno de aprendizajes. Descansen, jueguen y disfruten. Nos vemos el 7 de enero 💚\n\n{TAGS}")

n=7; qs=["¿Qué fue lo mejor de tu año?","¿Qué aprendiste que no sabías?","¿A quién quieres darle las gracias?","Si pudieras pedir un deseo para la familia, ¿cuál sería?","¿Qué quieres aprender en 2027?"]
cols=[(G,C,Y),(B,C,Y),(P,C,Y),(LG,G,G),(Y,G,P)]
sl=[L_photo_full(ph("p3.jpg"),"Papás Presentes","5 preguntas para la cena de Navidad","Para platicar en familia, sin pantallas.",(.4,.45),Y,n,0,swipe_=True)]
for k,q in enumerate(qs): sl.append(L_type(*cols[k],f"Pregunta {k+1}",q,None,"chat",n,k+1,big=96))
sl.append(L_cta(C,G,G,"Este mes leemos Atrévete a disciplinar","Papás Presentes es gratuito y abierto a todas las familias.",n,6,btn="Conócelo"))
run("e06-preguntas-navidad","2026-12-20","11:00","Carrusel","Guardados + compartidos",sl,
 f"5 preguntas para platicar en la cena de Navidad 🎄💬\n\n1. ¿Qué fue lo mejor de tu año?\n2. ¿Qué aprendiste que no sabías?\n3. ¿A quién quieres darle las gracias?\n4. Si pudieras pedir un deseo para la familia, ¿cuál sería?\n5. ¿Qué quieres aprender en 2027?\n\nGuárdalo 📌 y compártelo con tu familia.\n\n#PapásPresentes {TAGS}")

run("e07-mejor-momento","2026-12-21","12:00","Post","Comentarios",[
 L_pola(ph("grupo.jpg"),"Cuéntanos","¿Cuál fue el mejor momento del año de tu hijo?","Te leemos en comentarios.",B,C,Y,(.5,.3),0,0,rot=3)],
 f"Ya estamos de vacaciones y nos encantaría saber… ¿cuál fue el mejor momento del año de tu hijo en Mi Nación? 💚\n\nCuéntanos en comentarios 👇 ¡Nos vemos el 7 de enero!\n\n{TAGS}")

run("e08-visitas-enero","2026-12-26","11:00","Post","Leads",[
 L_photo_full(ph("fachada2.jpg"),"Ciclo 2027–2028","¿Buscas escuela? Agenda tu visita para enero","Regresamos a clases el 7 de enero.",(.5,.35),Y)],
 f"¿Estás buscando escuela para el próximo ciclo? 🏫\n\nAprovecha las vacaciones para escribirnos y agenda tu visita a partir del 7 de enero, cuando regresamos a clases.\n\n{WA}\n\n{TAGS}")

n=6; ph6=[("1_altar_kinder.jpg","Día de Muertos",(.5,.5)),("biblioteca1.jpg","Leer y aprender juntos",(.5,.55)),("tg_prim2.jpg","Thanksgiving en primaria",(.5,.35)),("p2.jpg","Familias presentes",(.4,.45))]
from posts import PH as _PH
sl=[L_photo_full(Image.open("/home/claude/colegiominacionsocialmedia/media/ofrendas/3_cempasuchil.jpg").convert("RGB"),"Gracias, 2026","Nuestro año en fotos","Desliza y revive algunos momentos.",(.5,.5),Y,n,0,swipe_=True)]
cl6=[(G,C,Y),(B,C,Y),(P,C,Y),(LG,G,G)]
for k,(f,t,fo) in enumerate(ph6):
    im_=Image.open("/home/claude/colegiominacionsocialmedia/media/ofrendas/"+f).convert("RGB") if f.startswith("1_") else ph(f)
    sl.append(L_pola(im_,"2026",t,None,*cl6[k],fo,n,k+1,rot=(3 if k%2 else -3)))
sl.append(L_cta(C,G,G,"Gracias por este año","Nos vemos el 7 de enero. ¿Quieres ser parte en 2027? Escríbenos.",n,5,btn="Pide informes"))
run("e09-anio-fotos","2026-12-28","12:00","Carrusel","Comunidad",sl,
 f"Nuestro 2026 en fotos 📸💚\n\nOfrendas, lecturas, Thanksgiving y muchas familias presentes. Gracias por hacerlo posible.\n\n¿Cuál fue tu momento favorito? Cuéntanos 👇\n\n{TAGS}")

n=7; pr=[("Leer 10 minutos al día","Juntos, antes de dormir."),("Una comida sin pantallas","Para platicar cómo les fue."),("Decir gracias más seguido","En casa también se practica."),("Un rato de juego cada semana","Sin prisa y sin celular."),("Límites claros, con cariño","Como propone el libro del mes, Atrévete a disciplinar.")]
sl=[L_photo_full(ph("p6.jpg"),"Papás Presentes","5 propósitos en familia para 2027",None,(.5,.5),Y,n,0,swipe_=True)]
for k,(t,b) in enumerate(pr): sl.append(L_num(*cols[k],f"{k+1:02d}",t,b,n,k+1))
sl.append(L_cta(C,G,G,"¿Cuál van a intentar?","Cuéntanos en comentarios. Papás Presentes es para todas las familias.",n,6,btn="Conócelo"))
run("e10-propositos","2026-12-29","18:00","Carrusel","Guardados + comentarios",sl,
 f"5 propósitos en familia para 2027 ✨\n\n📚 Leer 10 minutos al día\n🍽️ Una comida sin pantallas\n🙏 Decir gracias más seguido\n🎲 Un rato de juego cada semana\n💛 Límites claros, con cariño\n\n¿Cuál van a intentar? Cuéntanos 👇\n\n#PapásPresentes {TAGS}")

run("e11-regreso","2026-12-30","12:00","Post","Comunidad + leads",[
 L_photo_full(ph("fachada1.jpg"),"7 de enero","Te esperamos de regreso a clases","¿Quieres conocernos? Agenda tu visita para enero.",(.5,.3),Y)],
 f"El 7 de enero regresamos a clases y ya los estamos esperando 💚\n\n¿Quieres conocer Mi Nación? Escríbenos y agenda tu visita para enero:\n{WA}\n\n{TAGS}")

json.dump(posts, open("/home/claude/colegiominacionsocialmedia/plan/2026-12/posts_extra.json","w"), ensure_ascii=False, indent=1)
print(len(posts))
