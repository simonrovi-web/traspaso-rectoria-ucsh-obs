#!/usr/bin/env python3
"""Panel de muestra (MATERIAL_RECTORIA.html): parte del panel de la Titulación UCSH (base/MATERIAL_UCSH.html),
con las imágenes, textos, colores y logo del Traspaso de Mando de Rectoría 2027–2030."""
import re, base64, io, os
import fuente_kit
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); IMG = '/tmp/rect_assets/'
s = open(os.path.join(H, 'base', 'MATERIAL_UCSH.html')).read()
def R(a, b, n=None):
    global s
    c = s.count(a); assert c >= 1 and (n is None or c == n), (a[:90], c); s = s.replace(a, b)
def uri(path, w=None, fmt=None):
    im = Image.open(path)
    if w: im.thumbnail((w, w * 2), Image.LANCZOS)
    b = io.BytesIO()
    if fmt == 'png' or path.endswith('.png'): im.save(b, 'PNG', optimize=True); t = 'png'
    else: im.convert('RGB').save(b, 'JPEG', quality=84); t = 'jpeg'
    return 'data:image/%s;base64,%s' % (t, base64.b64encode(b.getvalue()).decode())
PLACA = uri(os.path.join(H, 'logo_placa.png'), 700)
ORIG = uri('/mnt/user-data/uploads/8e829ea8-image.png', 900)
def setimg(alt, data, newalt=None, n=1):
    global s
    pat = re.compile(r'<img src="data:image/[a-z]+;base64,[A-Za-z0-9+/=]+" alt="' + re.escape(alt) + '"')
    m = pat.findall(s); assert len(m) == n, (alt, len(m))
    s = pat.sub(lambda _: '<img src="' + data + '" alt="' + (newalt or alt) + '"', s)
J = lambda n: uri(IMG + n + '.jpg')

# ---- colores
# ---- logos
setimg('Universidad Católica Silva Henríquez', PLACA)
setimg('Logo UCSH a color', ORIG, 'Logo UCSH original')
setimg('Logo UCSH en blanco y oro', PLACA, 'Logo UCSH sobre placa blanca')
setimg('UCSH', PLACA)
lg = re.findall(r'var LOGO="(data:image/png;base64,[A-Za-z0-9+/=]+)"', s); assert len(lg) == 1
s = s.replace('var LOGO="' + lg[0] + '"', 'var LOGO="' + uri(os.path.join(H, 'logo_placa.png'), 300) + '"')
R('<span style="display:block;font:500 34px/1 Ubuntu,sans-serif;letter-spacing:14px;margin-right:-14px;margin-bottom:14px;color:\'+OR2+\'">CEREMONIA DE</span>Titulación</div>',
  '<span style="display:block;font:500 34px/1 Ubuntu,sans-serif;letter-spacing:14px;margin-right:-14px;margin-bottom:14px;color:\'+OR2+\'">CEREMONIA DE</span>Traspaso de Mando</div>')
R('font:700 170px/0.95 &quot;Cormorant Garamond&quot;', 'font:700 132px/0.95 &quot;Cormorant Garamond&quot;')
R('style="width:\'+(w||240)+\'px"', 'style="width:\'+(w||300)+\'px"')
# ---- cabecera y hero
R('<title>Material Titulación UCSH</title>', '<title>Material Traspaso de Mando UCSH</title>')
R('content="Pantallas, gráficos en vivo, transiciones y herramientas de control para la transmisión de la Ceremonia de Titulación UCSH en OBS."',
  'content="Pantallas, gráficos en vivo, transiciones y herramientas de control para la transmisión de la Ceremonia de Traspaso de Mando de Rectoría UCSH 2027–2030 en OBS."')
R('<h1 id="h-hero">Titulación UCSH en pantalla</h1>', '<h1 id="h-hero">Traspaso de Mando UCSH en pantalla</h1>')
R('<p class="lead">El kit para transmitir la ceremonia, titulado por titulado.</p>', '<p class="lead">El kit para transmitir la ceremonia de Rectoría 2027–2030, momento a momento. Miércoles 6 de enero de 2027, Sede Central UCSH.</p>')
setimg('Escena ESTUDIO con carrera en pantalla, lower third del titulado, mensaje y mosca', J('estudio'), 'Escena ESTUDIO con momento en pantalla, lower third, mensaje y mosca')
setimg('Pantalla Carrera', J('programa'), 'Pantalla Programa')
setimg('Pantalla Nómina', J('traspaso'), 'Pantalla Traspaso')
R("names=['ESTUDIO','CARRERA','NOMINA']", "names=['ESTUDIO','PROGRAMA','TRASPASO']")
R('<span id="hero-now">Escena ESTUDIO, pasando a CARRERA con la transición Telón.</span>', '<span id="hero-now">Escena ESTUDIO, pasando a PROGRAMA con la transición Telón.</span>')
# ---- identidad
R('<p class="lead">Colores y logo tomados de ucsh.cl, en clave académica: azul institucional, el oro del logo y nombres con serifa.</p>',
  '<p class="lead">Estilo institucional, sobrio y académico: azul institucional de base, dorado en detalles y acentos, texto en blanco puro. El logo se usa tal cual, sin cambiar sus colores.</p>')
R('<td class="nm">Azul UCSH</td><td><code>#004577</code></td><td class="use">Fondos, tarjetas y barras</td>', '<td class="nm">Azul institucional</td><td><code>#005596</code></td><td class="use">Base: fondos, tarjetas y barras (Pantone 2187 C)</td>')
R('<td class="nm">Azul profundo</td><td><code>#012A4A</code></td>', '<td class="nm">Azul profundo</td><td><code>#003B6F</code></td>')
R('<td class="nm">Oro</td><td><code>#F0B808</code></td><td class="use">Marcos finos, etiquetas y el titulado actual</td>', '<td class="nm">Dorado institucional</td><td><code>#F5A623</code></td><td class="use">Detalles y acentos: marcos, etiquetas y el momento actual (Pantone 7408 C)</td>')
R('<td class="nm">Celeste</td><td><code>#14A2F1</code></td>', '<td class="nm">Celeste</td><td><code>#3FA9F5</code></td>')
R('<td class="nm">Blanco</td><td><code>#FFFFFF</code></td><td class="use">Nombres y textos</td>', '<td class="nm">Blanco puro</td><td><code>#FFFFFF</code></td><td class="use">Todos los textos</td>')
R('<p>Nombres de los titulados, carreras y títulos de pantalla.</p>', '<p>Nombres, momentos del programa y títulos de pantalla.</p>')
R('<span>Logo de ucsh.cl, a color</span>', '<span>Logo original de la universidad</span>')
R('<span>Versión blanco y oro para fondos azules</span>', '<span>Sobre fondos azules va en su placa blanca, sin alterar colores</span>')
# ---- pantallas (6)
i = s.index('<div data-switch>'); j = s.index('<p class="hint" style="margin-top:var(--space-lg)">Haz clic', i)
SC = [('inicio', 'Inicio', 'INICIO', 'Ceremonia de Traspaso de Mando, Rectoría Período 2027–2030 y cuenta regresiva.'),
      ('momento', 'Momento', 'MOMENTO', 'Presenta cada momento del programa y a quien interviene, con su cargo.'),
      ('programa', 'Programa', 'PROGRAMA', 'El programa completo de la ceremonia; el momento actual se marca en dorado.'),
      ('traspaso', 'Traspaso', 'TRASPASO', 'Quien entrega y quien asume la Rectoría, con sus períodos.'),
      ('pausa', 'Pausa', 'PAUSA', '“Volvemos en unos minutos” con cuenta regresiva y lo que viene.'),
      ('final', 'Final', 'FINAL', 'Cierre de la transmisión: gracias por acompañarnos.')]
tabs = ''.join('<button type="button" role="tab" id="t-%s" aria-controls="p-%s" aria-selected="%s"%s>%s</button>' % (k, k, 'true' if n == 0 else 'false', '' if n == 0 else ' tabindex="-1"', t) for n, (k, t, _, _) in enumerate(SC))
panes = ''.join('<div class="pane" role="tabpanel" id="p-%s" aria-labelledby="t-%s"><figure class="media r169"><img src="%s" alt="%s" tabindex="0" role="button" aria-label="Ver %s en grande" loading="lazy" decoding="async" width="1280" height="720"></figure><div class="cap"><h3>%s</h3><small>Escena %s</small><p>%s</p></div></div>' % (k, k, J(k), t, t.lower(), t, sc, d) for k, t, sc, d in SC)
s = s[:i] + '<div data-switch>\n   <div class="seg" role="tablist" aria-label="Pantallas">' + tabs + '</div>\n   <div class="panels">' + panes + '</div>\n  </div>\n  ' + s[j:]
R('<p class="lead">Por cada carrera: primero la carrera, después la nómina mientras pasan sus titulados. La lista se pega en CONTROL_EN_VIVO.</p>',
  '<p class="lead">El programa de la ceremonia guía todo: MOMENTO anuncia cada parte, PROGRAMA muestra el orden y TRASPASO marca el cambio de mando. El programa se pega en CONTROL_EN_VIVO.</p>')
# ---- gráficos en vivo
setimg('Todo junto en ESTUDIO', J('estudio'))
R('<span>Carrera en pantalla, lower third del titulado, mensaje y mosca al mismo tiempo.</span>', '<span>Momento en pantalla, lower third, mensaje y mosca al mismo tiempo.</span>')
setimg('Lower third del titulado', J('lt'), 'Lower third')
R('<h3>Lower third del titulado</h3><span>Nombre, carrera y distinción. Con SIGUIENTE pasa solo al titulado que sigue.</span>', '<h3>Lower third</h3><span>Nombre, cargo y momento. Con SIGUIENTE sale solo el de quien interviene.</span>')
setimg('Repetición', J('replay'))
setimg('Carrera en pantalla', J('tema'), 'Momento en pantalla')
R('<h3>Carrera en pantalla</h3><span>La carrera que se está titulando, arriba a la izquierda.</span>', '<h3>Momento en pantalla</h3><span>El momento del programa, arriba a la izquierda.</span>')
setimg('Mensaje inferior', J('mensaje'))
R('<span>Felicitaciones y avisos; si el texto es largo, se desplaza.</span>', '<span>Avisos y saludos; si el texto es largo, se desplaza.</span>')
setimg('Mosca', J('mosca'))
s = s.replace('aria-label="Ver lower third del titulado en grande"', 'aria-label="Ver lower third en grande"').replace('aria-label="Ver carrera en pantalla en grande"', 'aria-label="Ver momento en pantalla en grande"')
# ---- PiP
setimg('PiP presentación más cámara', J('pip_Presentacion')); setimg('PiP esquina', J('pip_Esquina')); setimg('PiP cámara más video vertical', J('pip_Vertical'))
setimg('PiP dos cámaras', J('pip_Dos')); setimg('PiP tres cámaras', J('pip_Tres'))
R('<span>Una cámara chica sobre cualquier pantalla completa, como la nómina.</span>', '<span>Una cámara chica sobre cualquier pantalla completa, como el programa.</span>')
R('<span>Para saludos de familias grabados con el celular.</span>', '<span>Para saludos grabados con el celular.</span>')
R('<span>Quien entrega el título y quien lo recibe.</span>', '<span>El rector saliente y el rector entrante.</span>')
R('<p class="lead">Cinco marcos para discursos, presentaciones y saludos.', '<p class="lead">Cinco marcos para discursos, presentaciones y saludos.')
# ---- transiciones
s = s.replace('<code>UCSH_Stinger_', '<code>RECT_Stinger_')
R('<p>Un círculo azul se expande desde el centro con un anillo de oro.</p>', '<p>Un círculo azul se expande desde el centro con un anillo dorado.</p>')
R('<p>Franjas diagonales azules y oro cruzan la pantalla.</p>', '<p>Franjas diagonales azules y doradas cruzan la pantalla.</p>')
# ---- control
setimg('CONTROL_EN_VIVO', J('control')); setimg('PANEL_MIDI', J('midi'))
R('<p>La lista de titulados por carrera, lower thirds, carrera en pantalla, mensajes, mosca, PiP, pantallas, escenas, transiciones y repeticiones.</p>',
  '<p>El programa de la ceremonia, el traspaso de mando, lower thirds, momento en pantalla, mensajes, mosca, PiP, pantallas, escenas, transiciones y repeticiones.</p>')
R('<p>Cualquier acción en un pad del controlador: titulado siguiente, lower third, escenas a vista previa, transiciones y repeticiones.</p>',
  '<p>Cualquier acción en un pad del controlador: momento siguiente, lower third, escenas a vista previa, transiciones y repeticiones.</p>')
R('<li>CARRERA</li><li>NOMINA</li>', '<li>MOMENTO</li><li>PROGRAMA</li><li>TRASPASO</li>')
R('<li><span>Pegar la <b>lista de titulados</b> desde Excel: carrera, nombre y distinción.</span></li>', '<li><span>Pegar el <b>programa de la ceremonia</b>: momento, persona y cargo. Escribir los nombres del <b>traspaso</b>.</span></li>')
R('<li><span>Durante la ceremonia: <b>SIGUIENTE ▶</b> por cada titulado; CARRERA y NOMINA al cambiar de carrera.</span></li>', '<li><span>Durante la ceremonia: <b>SIGUIENTE ▶</b> por cada momento; MOMENTO y PROGRAMA para anunciarlo; TRASPASO en el cambio de mando.</span></li>')
R('<p>Kit de transmisión de la Ceremonia de Titulación UCSH. Identidad tomada de ucsh.cl.</p>', '<p>Kit de transmisión de la Ceremonia de Traspaso de Mando de Rectoría UCSH 2027–2030. Producción NOVA AUDIOVISUAL.</p>')
for a, b in [('#004577', '#005596'), ('#012A4A', '#003B6F'), ('#011C33', '#00264A'), ('#F0B808', '#F5A623'), ('#FFD24D', '#FFC35C'), ('#D9A400', '#D98A0B'), ('#14A2F1', '#3FA9F5')]:
    s = s.replace(a, b)
left = re.findall(r'.{30}(?:[Tt]itulad|Titulaci|[Cc]arrera|[Nn]ómina|NOMINA|UCSH_|[Dd]istinci|familias).{30}', re.sub(r'base64,[A-Za-z0-9+/=]+', '', s))
print('restos:', left)
R('<div class="spec"><small>Nombres y títulos</small><span class="face">Cormorant Garamond</span><p>Nombres, momentos del programa y títulos de pantalla.</p></div>',
  '<div class="spec"><small>Tipografía de marca</small><span class="face">Frequenz</span><p>Todo el texto del kit va en una sola familia: Frequenz, la tipografía de la UCSH.</p></div>')
R('<div class="spec"><small>Texto</small><span class="face face--alt">Ubuntu</span><p class="alt">La letra de ucsh.cl: etiquetas, fechas y datos.</p></div>',
  '<div class="spec"><small>En esta versión</small><span class="face face--alt">Figtree</span><p class="alt">Provisoria y parecida a Frequenz, hasta recibir sus archivos.</p></div>' if fuente_kit.ORIGEN != 'Frequenz' else '')
s = fuente_kit.aplicar(s)
out = os.path.join(os.path.dirname(H), 'MATERIAL_RECTORIA.html'); open(out, 'w').write(s); print(out, round(len(s) / 1e6, 1), 'MB')
