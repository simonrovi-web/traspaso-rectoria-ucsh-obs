#!/usr/bin/env python3
"""Adapta el control, el panel MIDI, los PiP y los stingers del kit de Titulación UCSH (src/base/) a la
Ceremonia de Traspaso de Mando de Rectoría 2027–2030: paleta #005596 / #F5A623, canal propio 'rectoria',
fuentes 'RECT …', escenas MOMENTO / PROGRAMA / TRASPASO y la lista del programa de la ceremonia."""
import os, re, base64, io
import fuente_kit
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(H)
def rd(p): return open(os.path.join(H, 'base', p)).read()
def R(s, a, b, n=None):
    c = s.count(a)
    assert c >= 1 and (n is None or c == n), (a[:90], c)
    return s.replace(a, b)
def png(path, w):
    im = Image.open(os.path.join(H, path)); im.thumbnail((w, w * 3), Image.LANCZOS); b = io.BytesIO(); im.save(b, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
def logo_swap(s, w):
    imgs = re.findall(r'data:image/png;base64,[A-Za-z0-9+/=]{5000,}', s)
    assert len(set(imgs)) <= 1, len(set(imgs))
    if not imgs: return s
    return s.replace(imgs[0], png('logo_placa.png', w))

COL = [('rgba(240,184,8', 'rgba(245,166,35'), ('rgba(1,28,51', 'rgba(0,38,74'), ('rgba(0,69,119', 'rgba(0,85,150'), ('rgba(1,42,74', 'rgba(0,59,111'),
       ('rgba(1,20,38', 'rgba(0,24,48'), ('rgba(20,162,241', 'rgba(63,169,245'), ('#0A5A92', '#1170B8'), ('#004577', '#005596'), ('#012A4A', '#003B6F'),
       ('#011C33', '#00264A'), ('#F0B808', '#F5A623'), ('#FFD24D', '#FFC35C'), ('#C99A06', '#D98A0B'), ('#14A2F1', '#3FA9F5'), ('#D9A400', '#D98A0B'), ('#F5B301', '#F5A623'), ('#f5b301', '#F5A623')]
def colors(s):
    for a, b in COL: s = s.replace(a, b)
    return s
def channel(s):
    s = s.replace("'ucsh-live'", "'rect-live'").replace("'ucsh-ctl'", "'rect-ctl'").replace("'ucsh-cmd'", "'rect-cmd'")
    s = s.replace("BroadcastChannel('ucsh')", "BroadcastChannel('rectoria')").replace("addEventListener('ucsh',", "addEventListener('rectoria',")
    s = s.replace("event_name:'ucsh'", "event_name:'rectoria'")
    s = re.sub(r"'ucsh-midi-", "'rect-midi-", s)
    return s
NAMES = r'(?=[ _](?:Telon|Destello|Franjas|Marco|Inicio|Momento|Programa|Traspaso|Carrera|Nomina|Pausa|Final|Lower|Mensaje|Mosca|Repeticion|PiP|PIP|Stinger|Transicion|Overlay|T\'|B03|[A-Z][a-z]+_)|_)'
def prefix(s):
    s = re.sub(r'UCSH' + NAMES, 'RECT', s)
    s = s.replace('/^UCSH /.test', '/^RECT /.test')
    return s
os.makedirs(os.path.join(ROOT, 'Paneles'), exist_ok=True)

# ------------------------------------------------------------------ PiP y stingers
for f in sorted(os.listdir(os.path.join(H, 'base'))):
    if not f.startswith('UCSH_'): continue
    s = rd(f)
    s = colors(channel(s)).replace('Titulación UCSH ·', 'Traspaso de Mando UCSH ·')
    if 'Stinger' in f:
        s = R(s, 'font:700 170px/0.95 &quot;Cormorant Garamond&quot;', 'font:700 132px/0.95 &quot;Cormorant Garamond&quot;')
        s = R(s, '>CEREMONIA DE</span>Titulación</div>', '>CEREMONIA DE</span>Traspaso de Mando</div>')
        s = logo_swap(s, 300)
    else:
        s = s.replace('carreras', 'momentos')
        s = logo_swap(s, 420)
    s = prefix(s)
    left = re.findall(r'.{20}(?:Titulaci|titulad|[Cc]arrera|ucsh\b).{20}', re.sub(r'base64,[A-Za-z0-9+/=]+', '', s))
    assert not left, (f, left[:3])
    open(os.path.join(ROOT, 'Paneles', f.replace('UCSH_', 'RECT_')), 'w').write(fuente_kit.aplicar(s))

# ------------------------------------------------------------------ CONTROL EN VIVO
s = rd('CONTROL_EN_VIVO.html')
s = colors(channel(s))
s = logo_swap(s, 400)
s = R(s, '<title>UCSH · Control en vivo</title>', '<title>Traspaso de Mando UCSH · Control en vivo</title>')
s = R(s, '/* UCSH: la tabla de titulados necesita más ancho que el programa original */', '/* la tabla del programa necesita más ancho */')
# --- programa de la ceremonia
s = R(s, '<h2>Titulados por carrera <span class="sp"><span class="onair v" id="air-blk">TITULADO 1</span>', '<h2>Programa de la ceremonia <span class="sp"><span class="onair v" id="air-blk">MOMENTO 1</span>')
s = R(s, '<th>Carrera</th><th>Titulado</th><th>Distinción</th>', '<th>Momento</th><th>Persona</th><th>Cargo</th>')
s = R(s, 'Al pasar al siguiente titulado, mostrar su lower third', 'Al pasar al momento siguiente, mostrar el lower third de quien interviene')
s = R(s, 'Al cambiar de carrera, actualizar la carrera en pantalla', 'Al cambiar de momento, actualizar el momento en pantalla')
s = R(s, '<summary>Pegar la lista de titulados (uno por línea, desde Excel o texto)</summary>', '<summary>Pegar el programa (un momento por línea, desde Word, Excel o texto)</summary>')
i = s.index('Formato: <kbd>Carrera | Nombre completo | Distinción</kbd>'); j = s.index('</p>', i)
s = s[:i] + 'Formato: <kbd>Momento | Persona | Cargo</kbd>. Persona y cargo son opcionales (por ejemplo, <i>Himno Nacional</i> va solo). También sirve copiar tres columnas desde Excel. El orden de la lista es el orden de la ceremonia.' + s[j:]
s = R(s, 'placeholder="Trabajo Social | Nombre Apellido Apellido | Distinción máxima"', 'placeholder="Discurso del Rector entrante | Nombre Apellido | Rector UCSH 2027–2030"')
s = R(s, '<button class="pri" id="bpaste">Cargar titulados</button><button id="bdemo">↺ Lista de ejemplo</button>', '<button class="pri" id="bpaste">Cargar programa</button><button id="bdemo">↺ Programa de ejemplo</button>')
s = R(s, 'id="blt_cur" style="flex:1">Titulado actual</button>', 'id="blt_cur" style="flex:1">Quien interviene ahora</button>')
s = R(s, 'placeholder="Carrera o cargo"', 'placeholder="Cargo"')
s = R(s, 'placeholder="Distinción (opcional)"></div>', 'placeholder="Etiqueta (opcional, ej: Discurso)"></div>')
s = R(s, '<h2>Carrera en pantalla <span class="sp">', '<h2>Momento en pantalla <span class="sp">')
s = R(s, 'Etiqueta arriba a la izquierda con la carrera que se está titulando. Se actualiza sola al cambiar de carrera.', 'Etiqueta arriba a la izquierda con el momento del programa. Se actualiza sola al pasar al momento siguiente.')
s = R(s, '<label>Texto (vacío = carrera actual)</label><input id="tm_t" placeholder="Carrera actual">', '<label>Texto (vacío = momento actual)</label><input id="tm_t" placeholder="Momento actual">')
s = R(s, '<input id="or_k" value="Titulado">', '<input id="or_k" value="Momento">')
s = R(s, 'Momentos por titulado <span id="rb_count">', 'Momentos guardados por parte del programa <span id="rb_count">')
s = R(s, 'Guardar los archivos con el número del titulado (UCSH T003 …)', 'Guardar los archivos con el número del momento (RECT M03 …)')
s = R(s, '<button class="pri" id="rb_reel">▶ Resumen del titulado</button>', '<button class="pri" id="rb_reel">▶ Resumen del momento</button>')
s = R(s, '<button id="rb_clean">🗑 Borrar otros titulados</button>', '<button id="rb_clean">🗑 Borrar otros momentos</button>')
i = s.index('var DEMO=['); j = s.index('];', i) + 2
s = s[:i] + """var DEMO=[{t:'Ingreso de autoridades',o:'',c:''},
 {t:'Himno Nacional',o:'',c:''},
 {t:'Oración inicial',o:'Nombre Apellido',c:'Capellán'},
 {t:'Palabras de bienvenida',o:'Nombre Apellido',c:'Maestro/a de ceremonia'},
 {t:'Lectura del decreto de nombramiento',o:'Nombre Apellido',c:'Secretario/a General'},
 {t:'Palabras del Rector saliente',o:'Nombre Apellido',c:'Rector UCSH'},
 {t:'Juramento y toma de posesión',o:'Nombre Apellido',c:'Rector entrante 2027–2030'},
 {t:'Traspaso de la insignia rectoral',o:'',c:''},
 {t:'Discurso del Rector entrante',o:'Nombre Apellido',c:'Rector UCSH 2027–2030'},
 {t:'Himno de la Universidad y cierre',o:'',c:''}];""" + s[j:]
s = R(s, "S.ev=S.ev||{nombre:'Ceremonia de Titulación 2026',lema:'Universidad Católica Silva Henríquez',fecha:'Fecha de la ceremonia',hora:'19:00',lugar:'Lugar de la ceremonia',dir:'Dirección, Santiago',web:'ucsh.cl',hashtag:'#TitulaciónUCSH',kicker_ini:'Ceremonia de'};",
      "S.ev=S.ev||{nombre:'Ceremonia de Traspaso de Mando · Rectoría UCSH',nombre_corto:'Traspaso de Mando · Rectoría 2027–2030',lema:'Universidad Católica Silva Henríquez',cargo_ev:'Rectoría',periodo:'Período 2027–2030',fecha:'Miércoles 6 de enero de 2027',hora:'',lugar:'Sede Central UCSH',dir:'Santiago, Chile',web:'ucsh.cl',hashtag:'#RectoríaUCSH',kicker_ini:'Ceremonia de'};\n"
      "S.tr=S.tr||{kicker:'Traspaso de Mando',titulo:'Rectoría UCSH',s_lbl:'Rector saliente',s_nom:'',s_per:'',e_lbl:'Rector entrante',e_nom:'',e_per:'Período 2027–2030'};")
s = R(s, "S.tema=S.tema||{k:'Carrera',t:'',sub:false};", "S.tema=S.tema||{k:'Ahora',t:'',sub:false};")
s = R(s, "S.msgz=S.msgz||{label:'Felicitaciones',items:['Felicitaciones a todas y todos los titulados de la UCSH','Envía tu saludo por el chat de la transmisión'],every:10};",
      "S.msgz=S.msgz||{label:'UCSH',items:['Ceremonia de Traspaso de Mando · Rectoría 2027–2030','Sigue la transmisión en ucsh.cl'],every:10};")
s = R(s, "list:['#TitulaciónUCSH','ucsh.cl']}", "list:['#RectoríaUCSH','ucsh.cl']}")
s = R(s, "S.ora=S.ora||{kicker:'Titulado'};", "S.ora=S.ora||{kicker:'Momento'};")
s = R(s, "tema:{kicker:T(S.tema.k)||'Carrera',titulo:tt,sub:''},", "tema:{kicker:T(S.tema.k)||'Ahora',titulo:tt,sub:''},tr:S.tr,")
s = R(s, "$('air-blk').textContent='TITULADO '+(S.cur+1)+' DE '+S.ag.length;$('m_n').textContent='TITULADO '+(S.cur+1);",
      "$('air-blk').textContent='MOMENTO '+(S.cur+1)+' DE '+S.ag.length;$('m_n').textContent='MOMENTO '+(S.cur+1);")
s = R(s, "$('m_t').textContent=(it.o||'—')+(it.t?' · '+it.t:'');", "$('m_t').textContent=(it.t||'—')+(it.o?' · '+it.o:'');")
s = R(s, "placeholder=\"'+({t:'Carrera',o:'Nombre del titulado',c:'Distinción (opcional)'})[k]+'\"", "placeholder=\"'+({t:'Momento del programa',o:'Persona (opcional)',c:'Cargo (opcional)'})[k]+'\"")
s = R(s, "toast('Titulado '+(i+1)+': '+(it.o||''));", "toast('Momento '+(i+1)+': '+(it.t||''));")
s = R(s, "toast(S.ag.length+' titulados cargados en '+carreras().length+' carreras')", "toast(S.ag.length+' momentos cargados en el programa')")
s = R(s, "S.ag=OUT.filter(function(x){return x.o});", "S.ag=OUT.filter(function(x){return x.t});")
# pegar: una columna = un momento sin persona (en titulación era un encabezado de carrera)
s = R(s, "if(p.length===1){var h=/:$/.test(p[0]);if(nb||h||!CA){CA=p[0].replace(/:$/,'').trim();nb=false;return}OUT.push({t:CA,o:p[0],c:''});return}nb=false;if(p[0])CA=p[0];OUT.push({t:p[0]||CA,o:p[1]||'',c:p[2]||''})",
      "OUT.push({t:p[0]||'',o:p[1]||'',c:p[2]||''})")
s = R(s, "ltShow(p.n?{nombre:T(p.n),cargo:T(p.e),empresa:T(p.c)}:{nombre:T(p.o),cargo:T(p.t),empresa:T(p.c)})", "ltShow(p.n?{nombre:T(p.n),cargo:T(p.c),empresa:T(p.e)}:{nombre:T(p.o),cargo:T(p.c),empresa:''})")
s = R(s, "L.push({n:n,c:T(it.c),e:T(it.t),src:'ag',i:i})", "L.push({n:n,c:T(it.c),e:'',src:'ag',i:i})")
s = R(s, "'<span class=\"hint\">Agrega oradores en el programa.</span>'", "'<span class=\"hint\">Escribe en el programa quién interviene en cada momento.</span>'")
s = R(s, "+' titulados)':'';", "+' momentos)':'';")
s = R(s, '// nombre de archivo por bloque: OBS guarda los clips como "UCSH B03 Titulo <fecha>.mkv"', '// nombre de archivo por momento: OBS guarda los clips como "RECT M03 Momento <fecha>.mkv"')
s = R(s, "return ('UCSH T'+('0'+n).slice(-3)+' '+(it.o||'').slice(0,40))", "return ('RECT M'+('0'+n).slice(-2)+' '+(it.t||'').slice(0,40))")
# --- datos del evento: período y textos del traspaso
s = R(s, '<div><label>Lema / bajada</label><input id="ev_lema" class="ev"></div>',
      '<div class="row"><div class="f"><label>Cargo (pantalla de inicio)</label><input id="ev_cargo_ev" class="ev"></div><div class="f"><label>Período</label><input id="ev_periodo" class="ev"></div></div>'
      '<div><label>Título de la pantalla Programa</label><input id="ev_nombre_corto" class="ev"></div>')
# --- tarjeta TRASPASO
TR_CARD = '''  <!-- TRASPASO -->
  <section class="card">
    <h2>Traspaso de mando</h2>
    <p class="hint">Pantalla TRASPASO: quien entrega y quien asume la Rectoría. Los cambios se ven al instante.</p>
    <div class="row"><div class="f"><label>Arriba (pequeño)</label><input id="tr_kicker"></div><div class="f" style="flex:2"><label>Título</label><input id="tr_titulo"></div></div>
    <div><label>Nombre de quien entrega</label><input id="tr_s_nom" placeholder="Nombre Apellido Apellido"></div>
    <div class="row"><div class="f"><select id="tr_s_lbl" title="Etiqueta"><option>Rector saliente</option><option>Rectora saliente</option></select></div><div class="f"><input id="tr_s_per" placeholder="Período 20xx–2026" title="Período"></div></div>
    <div><label>Nombre de quien asume</label><input id="tr_e_nom" placeholder="Nombre Apellido Apellido"></div>
    <div class="row"><div class="f"><select id="tr_e_lbl" title="Etiqueta"><option>Rector entrante</option><option>Rectora entrante</option></select></div><div class="f"><input id="tr_e_per" placeholder="Período 2027–2030" title="Período"></div></div>
    <div class="row"><button class="pri" id="tr_go">Poner TRASPASO al aire</button><button id="tr_lt_s">Lower third de quien entrega</button><button id="tr_lt_e">Lower third de quien asume</button></div>
  </section>
'''
s = R(s, '  <!-- PANTALLAS -->\n', TR_CARD + '  <!-- PANTALLAS -->\n', 1)
TR_JS = r'''
// ---------- traspaso ----------
['kicker','titulo','s_lbl','s_nom','s_per','e_lbl','e_nom','e_per'].forEach(function(k){var el=$('tr_'+k);el.value=S.tr[k]||'';
 var f=function(){S.tr[k]=el.value;save();clearTimeout(window._trd);window._trd=setTimeout(push,250)};el.addEventListener('input',f);el.addEventListener('change',f)});
$('tr_go').onclick=function(){push();goScene('TRASPASO',false)};
$('tr_lt_s').onclick=function(){if(!T(S.tr.s_nom))return toast('Escribe el nombre de quien entrega');ltShow({nombre:T(S.tr.s_nom),cargo:[T(S.tr.s_lbl),T(S.tr.s_per)].filter(Boolean).join(' · '),empresa:''})};
$('tr_lt_e').onclick=function(){if(!T(S.tr.e_nom))return toast('Escribe el nombre de quien asume');ltShow({nombre:T(S.tr.e_nom),cargo:[T(S.tr.e_lbl),T(S.tr.e_per)].filter(Boolean).join(' · '),empresa:''})};
'''
s = R(s, '// ---------- pantallas completas ----------', TR_JS + '// ---------- pantallas completas ----------', 1)
# --- escenas e instalación
s = R(s, "{scene:'ESTUDIO',src:[['UCSH Carrera en pantalla','UCSH_Overlay_Tema']", "{scene:'ESTUDIO',src:[['UCSH Momento en pantalla','UCSH_Overlay_Tema']")
s = R(s, "{scene:'CARRERA',src:[['UCSH Carrera','UCSH_Carrera']]},\n {scene:'NOMINA',src:[['UCSH Nomina','UCSH_Nomina']]},",
      "{scene:'MOMENTO',src:[['UCSH Momento','UCSH_Momento']]},\n {scene:'PROGRAMA',src:[['UCSH Programa','UCSH_Programa']]},\n {scene:'TRASPASO',src:[['UCSH Traspaso','UCSH_Traspaso']]},")
s = R(s, "var need=['UCSH_Inicio','UCSH_Carrera','UCSH_Nomina',", "var need=['UCSH_Inicio','UCSH_Momento','UCSH_Programa','UCSH_Traspaso',")
s = s.replace("Descomprime el kit de UCSH en una carpeta", "Descomprime el kit del Traspaso de Mando en una carpeta").replace("'No hay gráficos de UCSH en esta colección de escenas'", "'No hay gráficos del Traspaso de Mando en esta colección de escenas'")
s = s.replace("'«'+esc(nm)+'»: no es de UCSH, no se tocó'", "'«'+esc(nm)+'»: no es de este kit, no se tocó'")
s = prefix(s)
s = s.replace('RECT_', 'RECT_')
left = re.findall(r'.{30}(?:Titulaci|titulad|[Cc]arrera|NOMINA|Nomina|UCSH(?! ·| Stinger HTML\b)).{30}', re.sub(r'base64,[A-Za-z0-9+/=]+', '', s))
print('control, restos:', len(left)); [print('   ', x) for x in left]
open(os.path.join(ROOT, 'CONTROL_EN_VIVO.html'), 'w').write(fuente_kit.aplicar(s))

# ------------------------------------------------------------------ PANEL MIDI
m = rd('PANEL_MIDI.html')
m = logo_swap(colors(channel(m)), 400)
m = prefix(m)
m = R(m, "['lt_cur','👤 Lower third del titulado actual']", "['lt_cur','👤 Lower third de quien interviene']")
m = R(m, "['tgl_tema','Mostrar/ocultar carrera en pantalla']", "['tgl_tema','Mostrar/ocultar momento en pantalla']")
m = R(m, "['reel','▶ Resumen del titulado']", "['reel','▶ Resumen del momento']")
m = R(m, "['INICIO','ESTUDIO','CARRERA','NOMINA','PAUSA','REPLAY','FINAL',", "['INICIO','ESTUDIO','MOMENTO','PROGRAMA','TRASPASO','PAUSA','REPLAY','FINAL',")
m = m.replace("Titulado anterior'", "Momento anterior'").replace("'Titulado siguiente ▶'", "'Momento siguiente ▶'")
m = m.replace("tgl_tema:'CARRERA'", "tgl_tema:'MOMENTO'")
left = re.findall(r'.{40}(?:Titulaci|titulad|[Cc]arrera|NOMINA|ucsh).{40}', re.sub(r'base64,[A-Za-z0-9+/=]+', '', m))
print('midi, restos:', len(left)); [print('   ', x) for x in left]
open(os.path.join(ROOT, 'PANEL_MIDI.html'), 'w').write(fuente_kit.aplicar(m))
