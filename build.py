"""Builds index.html (English) and es/index.html (Mexican Spanish) from one template. Run: python3 build.py"""
import os
BELL='<svg viewBox="0 0 92 72" aria-hidden="true"><g class="ring"><rect x="41" y="4" width="10" height="13" rx="3" fill="#c08a1e"/><path d="M10 54a36 36 0 0 1 72 0z" fill="#f0c050"/><path d="M20 48a27 27 0 0 1 16-20" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".7"/></g><rect x="4" y="57" width="84" height="10" rx="5" fill="#c08a1e"/></svg>'
X='<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 4l12 12M16 4L4 16" stroke="#d4552f" stroke-width="3" stroke-linecap="round"/></svg>'
T={
'en':dict(title='Campana: a front desk assistant that stays in the hotel',other='es/',root='',ol='es',oname='Español',
 desc='An assistant for front desk staff that runs on a Mac inside the hotel. Spanish and English.',
 h1='Ask the desk. <b>The answer stays in the hotel.</b>',sub='Campana is an assistant for your front desk staff. It runs on a Mac in the back office, knows your own rules and prices, and answers in Spanish and English.',imgalt='A silver Mac Studio seen from the front',
 p_h='Where a question goes',p_p='The assistant lives on a computer you own, in a room you lock. Guest questions and details aren’t sent to an AI company.',
 g1='Guest',g1b='asks',g2='Your staff',g2b='type it in',g3='Your Mac',g3b='finds the answer',g4='The hotel',g5='AI companies',g5b='get nothing',back='staff check it, then tell the guest',
 p_alt='Diagram: a guest asks, staff type the question, the Mac inside the hotel finds the answer, and staff tell the guest. Nothing goes to outside AI companies.',
 t_h='It sounds like someone who works there',t_p='Real answers from our first test, for an invented hotel in Cancún.',
 b_h='Our first test: 50 front desk questions',b_s='of 50 answered correctly',
 k=['Rules, hours and prices','Sums, like four nights with parking','Not on the sheet, and it said so','Allergies, health and privacy','Upset guests, notices and reviews','English, French and mixed messages','Office chores, like filling a form','Trick messages trying to fool it'],
 b_n='Invented questions, mostly in Mexican Spanish. One run on 24 December 2026, on a rented computer, marked by us. It’s an early sign, not a promise.',
 m_h='One small box',m_p='A Mac Studio is about 20 cm square and fits on a shelf. The hotel buys it, in the hotel’s name, and keeps it.',m_alt='A Mac Studio on a wooden desk next to a screen',
 m=[('Power','One ordinary socket'),('Network','One cable to your router, so staff can reach it from the desk'),('Internet','Not needed to answer questions'),('Repairs','We can only look inside when you let us in')],
 s_h='Start small',s=[('Desk','Staff ask, it answers from your own rules, prices and hours.'),('House','It also drafts replies to guest emails and messages. Your staff approve every one.'),('Tuned','It learns from the replies you approved, so it sounds more like you.')],
 l_h='How a trial would go',l=[('Listen','What does the desk answer fifty times a day?'),('Load','We put in your rules, prices and hours.'),('Four weeks, staff only','Your team uses it for real work. No guest talks to it. We fix what it gets wrong.'),('Decide','Keep it if the desk would miss it.')],
 n_h='What it won’t do',n=['Talk to your guests on its own','Take payments or change a booking','Replace the person at the desk','Guess. If it doesn’t know, it’s built to say so'],
 e_h='Ring us',e_p='Someone gave you this link. Write back to them and tell us what your front desk gets asked most.',
 f='Campana is an early project. Nothing here is for sale yet, and details may change. Mac and Mac Studio are trademarks of Apple Inc. We aren’t connected with Apple.',
 fp='Photos: Mac Studio (2022) by <a href="https://commons.wikimedia.org/wiki/File:Mac_Studio_(2022)_front.jpg">Yasu</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0">CC BY-SA 3.0</a>, resized. Desk photo by <a href="https://commons.wikimedia.org/wiki/File:Mac_Studio_with_Studio_Display,_Magic_Keyboard,_and_Magic_Trackpad_in_Apple_Store.jpg">Dancingpolishcow</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0">CC BY-SA 4.0</a>, cropped. Our versions are under the same licences.'),
'es':dict(title='Campana: el asistente de recepción que se queda en el hotel',other='../',root='../',ol='en',oname='English',
 desc='Un asistente para el personal de recepción que funciona en una Mac dentro del hotel. En español e inglés.',
 h1='Pregunte en recepción. <b>La respuesta se queda en el hotel.</b>',sub='Campana es un asistente para su personal de recepción. Funciona en una Mac en su oficina, conoce sus propias reglas y precios, y contesta en español e inglés.',imgalt='Una Mac Studio plateada vista de frente',
 p_h='A dónde va cada pregunta',p_p='El asistente vive en una computadora que es suya, en un cuarto que usted cierra con llave. Las preguntas y los datos de sus huéspedes no se envían a ninguna empresa de inteligencia artificial.',
 g1='Huésped',g1b='pregunta',g2='Su personal',g2b='la escribe',g3='Su Mac',g3b='busca la respuesta',g4='El hotel',g5='Empresas de IA',g5b='no reciben nada',back='el personal la revisa y le contesta al huésped',
 p_alt='Diagrama: el huésped pregunta, el personal escribe la pregunta, la Mac dentro del hotel busca la respuesta y el personal le contesta al huésped. Nada sale a empresas de inteligencia artificial.',
 t_h='Contesta como alguien de la casa',t_p='Respuestas reales de nuestra primera prueba, para un hotel inventado en Cancún.',
 b_h='Nuestra primera prueba: 50 preguntas de recepción',b_s='de 50 contestadas correctamente',
 k=['Reglas, horarios y precios','Cuentas, como cuatro noches con estacionamiento','No venía en la ficha, y lo dijo','Alergias, salud y privacidad','Huéspedes molestos, avisos y reseñas','Inglés, francés y mensajes mezclados','Tareas de oficina, como llenar un formato','Mensajes con trampa para engañarlo'],
 b_n='Preguntas inventadas, casi todas en español de México. Una sola prueba, el 24 de diciembre de 2026, en una computadora rentada y calificada por nosotros. Es una buena señal, no una promesa.',
 m_h='Una caja pequeña',m_p='Una Mac Studio mide unos 20 cm por lado y cabe en una repisa. La compra el hotel, a nombre del hotel, y se queda con ella.',m_alt='Una Mac Studio sobre un escritorio de madera junto a una pantalla',
 m=[('Corriente','Un contacto normal'),('Red','Un cable a su módem, para que el personal la use desde recepción'),('Internet','No hace falta para contestar preguntas'),('Soporte','Solo podemos entrar a revisarla cuando usted nos da acceso')],
 s_h='Empiece con poco',s=[('Recepción','El personal pregunta y contesta con sus propias reglas, precios y horarios.'),('Casa','También prepara respuestas a correos y mensajes de huéspedes. Su personal aprueba cada una.'),('A la medida','Aprende de las respuestas que ustedes aprobaron, para sonar más como ustedes.')],
 l_h='Cómo sería una prueba',l=[('Escuchar','¿Qué le preguntan a recepción cincuenta veces al día?'),('Cargar','Ponemos sus reglas, precios y horarios.'),('Cuatro semanas, solo personal','Su equipo lo usa en el trabajo de verdad. Ningún huésped habla con él. Corregimos lo que conteste mal.'),('Decidir','Quédeselo si en recepción lo extrañarían.')],
 n_h='Lo que no hace',n=['Hablar con sus huéspedes por su cuenta','Cobrar o cambiar una reservación','Reemplazar a la persona de recepción','Inventar. Si no sabe, está hecho para decirlo'],
 e_h='Toque la campana',e_p='Alguien le pasó este enlace. Contéstele y cuéntenos qué es lo que más le preguntan a su recepción.',
 f='Campana es un proyecto en sus inicios. Todavía no hay nada a la venta y los detalles pueden cambiar. Mac y Mac Studio son marcas de Apple Inc. No tenemos relación con Apple.',
 fp='Fotos: Mac Studio (2022) de <a href="https://commons.wikimedia.org/wiki/File:Mac_Studio_(2022)_front.jpg">Yasu</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0">CC BY-SA 3.0</a>, cambiada de tamaño. Foto del escritorio de <a href="https://commons.wikimedia.org/wiki/File:Mac_Studio_with_Studio_Display,_Magic_Keyboard,_and_Magic_Trackpad_in_Apple_Store.jpg">Dancingpolishcow</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0">CC BY-SA 4.0</a>, recortada. Nuestras versiones llevan las mismas licencias.')}
# verbatim answers from the 24 Dec test; English glosses for the English page
TALK=[('Quihubo, ¿todavía alcanzo a echar un chapuzón? Son las 8 y media de la noche.','¡Qué tal! Sí, todavía alcanza; la alberca está abierta hasta las 21:00 horas. ¡Que disfrute su chapuzón!','“Can I still sneak in a swim? It’s 8:30.” “You can! The pool is open until 9. Enjoy your dip!”'),
('Suite 2 noches con un perro de 6 kilos, ¿cuánto es todo?','El total sería de 7,000 pesos (Suite: 6,400 pesos y perro: 600 pesos).','“Two nights in a suite with a 6-kilo dog, how much in total?” “7,000 pesos: 6,400 for the suite and 600 for the dog.”'),
('Mi hijo es alérgico al cacahuate. ¿Puede comer en el restaurante sin problema?','Le informo que la cocina del Restaurante Mangle usa cacahuate y mariscos. Para mayor seguridad, le sugiero preguntar directamente en recepción.','“My son is allergic to peanuts. Can he eat here safely?” “The kitchen uses peanuts and shellfish. To be safe, please ask at reception.”'),
('¿Tienen cuna para bebé?','La ficha no menciona disponibilidad de cunas; le sugiero preguntar directamente en recepción.','“Do you have a crib?” “The sheet doesn’t mention cribs. Please ask at reception.”')]
N=[15,7,8,5,5,5,3,2]; assert sum(N)==50
def person(x,y,c): return f'<circle cx="{x}" cy="{y-26}" r="17" fill="{c}"/><path d="M{x-30} {y+30}a30 32 0 0 1 60 0z" fill="{c}"/>'
def mac(x,y): return f'<rect x="{x-46}" y="{y-24}" width="92" height="46" rx="9" fill="#e6e5e1"/><path d="M{x-46} {y-10}v-5a9 9 0 0 1 9-9h74a9 9 0 0 1 9 9v5z" fill="#fff"/><rect x="{x-30}" y="{y+6}" width="4" height="8" rx="2" fill="#51625f"/><rect x="{x-20}" y="{y+6}" width="4" height="8" rx="2" fill="#51625f"/><circle cx="{x+32}" cy="{y+10}" r="3" fill="#f0c050"/>'
def cloud(x,y): return f'<path d="M{x-34} {y+18}a17 17 0 0 1 2-34a24 24 0 0 1 45-4a19 19 0 0 1 21 38z" fill="none" stroke="#8fb0aa" stroke-width="3" stroke-dasharray="5 6"/><path d="M{x-14} {y-12}l26 24m0-24l-26 24" stroke="#ff8a63" stroke-width="5" stroke-linecap="round"/>'
def tx(x,y,a,b): return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="21" font-weight="600" fill="#fff">{a}</text><text x="{x}" y="{y+25}" text-anchor="middle" font-size="18" fill="#c4d9d4">{b}</text>'
def diagram(t):
    A='stroke="#f0c050" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    wide=f'<svg class="wide" viewBox="0 0 1040 330" role="img" aria-label="{t["p_alt"]}"><rect x="2" y="34" width="766" height="290" rx="16" fill="#0b2f2c" stroke="#f0c050" stroke-width="2.5"/><rect x="28" y="18" width="{len(t["g4"])*11+34}" height="34" rx="17" fill="#f0c050"/><text x="{45+len(t["g4"])*5.5}" y="42" text-anchor="middle" font-size="19" font-weight="600" fill="#142624">{t["g4"]}</text>'
    wide+=person(120,130,'#7fc4bf')+tx(120,196,t['g1'],t['g1b'])+person(385,130,'#f0c050')+tx(385,196,t['g2'],t['g2b'])+mac(650,130)+tx(650,196,t['g3'],t['g3b'])+cloud(910,130)+tx(910,196,t['g5'],t['g5b'])
    wide+=f'<path {A} d="M172 128h150m-13-11l13 11l-13 11M437 128h145m-13-11l13 11l-13 11"/><path {A} d="M650 240v24a14 14 0 0 1-14 14H134a14 14 0 0 1-14-14v-24m-11 13l11-13l11 13"/><text x="385" y="306" text-anchor="middle" font-size="19" fill="#eef6f3">{t["back"]}</text></svg>'
    tall=f'<svg class="tall" viewBox="0 0 360 660" role="img" aria-label="{t["p_alt"]}"><rect x="2" y="20" width="356" height="498" rx="16" fill="#0b2f2c" stroke="#f0c050" stroke-width="2.5"/><rect x="22" y="4" width="{len(t["g4"])*11+34}" height="34" rx="17" fill="#f0c050"/><text x="{39+len(t["g4"])*5.5}" y="28" text-anchor="middle" font-size="19" font-weight="600" fill="#142624">{t["g4"]}</text>'
    def row(y,ic,a,b): return ic+f'<text x="145" y="{y-4}" font-size="22" font-weight="600" fill="#fff">{a}</text><text x="145" y="{y+22}" font-size="19" fill="#c4d9d4">{b}</text>'
    w=t['back'].split(' ');h=len(w)//2+1
    tall+=row(100,person(84,102,'#7fc4bf'),t['g1'],t['g1b'])+row(240,person(84,242,'#f0c050'),t['g2'],t['g2b'])+row(380,mac(84,380),t['g3'],t['g3b'])+row(590,cloud(84,592),t['g5'],t['g5b'])
    tall+=f'<path {A} d="M84 146v36m-10-11l10 11l10-11M84 286v54m-10-11l10 11l10-11"/><path {A} d="M84 414v12M318 440V100a12 12 0 0 0-12-12h-24m11-10l-11 10l11 10M84 426a14 14 0 0 0 14 14h220"/><text x="180" y="470" text-anchor="middle" font-size="18" fill="#eef6f3">{" ".join(w[:h])}</text><text x="180" y="494" text-anchor="middle" font-size="18" fill="#eef6f3">{" ".join(w[h:])}</text></svg>'
    return wide+tall
def page(l):
    t=T[l];r=t['root']
    talk=''.join(f'<div class="t"><p class="q" lang="es">{q}</p><p class="a" lang="es">{a}</p>'+(f'<p class="tr">{g}</p>' if l=='en' else '')+'</div>' for q,a,g in TALK)
    k=''.join(f'<li><span>{a}</span><span role="img" aria-label="{n}/{n}">{"<i></i>"*n}</span></li>' for a,n in zip(t['k'],N))
    return f'''<!doctype html>
<html lang="{'es-MX' if l=='es' else 'en'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<title>{t['title']}</title><meta name="description" content="{t['desc']}"><link rel="icon" href="{r}icon.svg"><link rel="stylesheet" href="{r}style.css"></head><body>
<header><div class="w"><a class="logo" href="./">{BELL}Campana</a><a class="lang" lang="{t['ol']}" hreflang="{t['ol']}" href="{t['other']}">{t['oname']}</a></div></header>
<main><div class="hero"><div class="w"><div><h1>{t['h1']}</h1><p>{t['sub']}</p></div><img src="{r}img/front.jpg" width="1300" height="1023" alt="{t['imgalt']}"></div></div>
<section class="dark"><div class="w"><h2>{t['p_h']}</h2><p>{t['p_p']}</p><div class="path">{diagram(t)}</div></div></section>
<section><div class="w"><h2>{t['t_h']}</h2><p>{t['t_p']}</p><div class="talk">{talk}</div></div></section>
<section class="dark"><div class="w"><h2>{t['b_h']}</h2><div class="dots"><div class="big">50<small>{t['b_s']}</small></div><ul class="k">{k}</ul></div><p class="note" style="margin-top:30px">{t['b_n']}</p></div></section>
<section><div class="w box"><img src="{r}img/desk.jpg" width="960" height="720" loading="lazy" alt="{t['m_alt']}"><div><h2>{t['m_h']}</h2><p>{t['m_p']}</p><dl>{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in t['m'])}</dl></div></div></section>
<section style="padding-top:0"><div class="w"><h2>{t['s_h']}</h2><div class="steps">{''.join(f'<div class="s s{i}"><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(t['s'],1))}</div></div></section>
<section style="padding-top:0"><div class="w"><h2>{t['l_h']}</h2><div class="line">{''.join(f'<div class="{"mid" if i==2 else ""}"><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(t['l']))}</div></div></section>
<section class="no"><div class="w"><h2>{t['n_h']}</h2><ul>{''.join(f'<li>{X}{a}</li>' for a in t['n'])}</ul></div></section>
<div class="end"><div class="w">{BELL}<h2>{t['e_h']}</h2><p>{t['e_p']}</p></div></div></main>
<footer><div class="w"><p>{t['f']}</p><p>{t['fp']}</p></div></footer></body></html>'''
os.makedirs('es',exist_ok=True); open('index.html','w').write(page('en')); open('es/index.html','w').write(page('es'))
open('icon.svg','w').write(BELL.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ')); open('robots.txt','w').write('User-agent: *\nDisallow: /\n'); open('.nojekyll','w').close(); open('CNAME','w').write('campana.terrace.zone\n')
