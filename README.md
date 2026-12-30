# Kit de transmisión · Traspaso de Mando Rectoría UCSH 2027–2030

Gráficos en vivo para OBS de la **Ceremonia de Traspaso de Mando de Rectoría (Período 2027–2030)** de la Universidad Católica Silva Henríquez. Miércoles 6 de enero de 2027, Sede Central UCSH, Santiago.

Identidad institucional, sobria y académica: azul institucional `#005596` (Pantone 2187 C) de base, dorado `#F5A623` (Pantone 7408 C) en detalles y acentos, texto en blanco puro. Todo el texto va en una sola tipografía: Frequenz, la fuente de marca de la UCSH. Mientras llegan sus archivos se usa **Figtree** (Google Fonts, licencia OFL), parecida. El logo se usa siempre con sus colores originales: sobre los fondos azules va en una placa blanca.

## Contenido

| Archivo / carpeta | Para qué sirve |
|---|---|
| `MATERIAL_RECTORIA.html` | Panel de muestra de todo el material: identidad, pantallas, gráficos en vivo, PiP, transiciones y control. |
| `CONTROL_EN_VIVO.html` | Página de control. Se conecta a OBS y maneja el programa de la ceremonia, el traspaso, lower thirds, momento en pantalla, mensajes, mosca, PiP, pantallas, repeticiones y transiciones. |
| `PANEL_MIDI.html` | Controlar todo desde un controlador MIDI. Ábrelo en el mismo Chrome que el control. |
| `Paneles/` | Gráficos para OBS (prefijo `RECT_`): Inicio, Momento, Programa, Traspaso, Pausa, Final, overlays (lower third, momento en pantalla, mensaje, mosca, repetición), los 5 marcos PiP y los stingers HTML. |
| `Transiciones/` | Telón, Destello, Franjas y Marco en video con transparencia y sonido para la transición Stinger de OBS: 4 s (corte 2000 ms) y **Corta** de 2 s (corte 1000 ms), en 1080p y `720p/`. |
| `Logos/` | Logo UCSH original, sin cambios, y el mismo logo sobre una placa blanca (la que se usa sobre los fondos azules). |
| `fuente/` | Scripts con que se generó el kit. |

## Escenas

| Escena | Qué muestra |
|---|---|
| `INICIO` | "Ceremonia de Traspaso de Mando", Rectoría · Período 2027–2030 y cuenta regresiva. |
| `ESTUDIO` | Tus cámaras con el lower third, el momento en pantalla, el mensaje inferior y la mosca. |
| `MOMENTO` | Presenta el momento del programa que comienza, con quien interviene. |
| `PROGRAMA` | El programa completo de la ceremonia; el momento actual en dorado. |
| `TRASPASO` | Rector saliente → Rector entrante, con sus períodos. |
| `PAUSA`, `REPLAY`, `FINAL` | Pausa con "A continuación", repeticiones y cierre. |
| `PIP_…` | Cinco formatos de picture in picture. |

## El programa de la ceremonia

Cada fila es un **momento: nombre del momento, persona y cargo** (persona y cargo son opcionales, por ejemplo para el Himno Nacional). Trae un programa de ejemplo de 10 momentos; reemplázalo con el oficial en la tarjeta **Programa de la ceremonia → Pegar el programa**:

- Tres columnas copiadas desde Excel (Momento · Persona · Cargo).
- Una línea por momento: `Discurso del Rector entrante | Nombre Apellido | Rector UCSH 2027–2030`
- Solo el nombre del momento, si nadie interviene: `Himno Nacional`

El orden de la lista es el orden de la ceremonia. **SIGUIENTE ▶** pasa al momento que sigue, muestra el lower third de quien interviene y actualiza el momento en pantalla.

## Traspaso de mando

En la tarjeta **Traspaso de mando** escribe el nombre y período de quien entrega y de quien asume (puedes cambiar a *Rectora saliente* / *Rectora entrante*). **Poner TRASPASO al aire** cambia a esa escena; también hay botones para el lower third de cada uno.

## Puesta en marcha (una vez, en el PC de OBS)

1. Descomprime el kit en una carpeta fija, por ejemplo Documentos.
2. En OBS: **Herramientas → Ajustes del servidor WebSocket** → habilitar → copiar la contraseña.
3. Abre `CONTROL_EN_VIVO.html` en Chrome, pega la contraseña y pulsa **CONECTAR**.
4. Pulsa **⚙ Instalar gráficos en OBS**. Se crean las escenas INICIO, ESTUDIO, MOMENTO, PROGRAMA, TRASPASO, PAUSA, REPLAY, FINAL y las cinco PIP_ con sus gráficos (fuentes `RECT …`), y el stinger HTML encima de todo. No se borra nada de lo que ya tengas.
5. En ESTUDIO agrega tus cámaras **debajo** de los gráficos.
6. En **Datos del evento** revisa fecha, **hora de inicio** (viene vacía: complétala para que corra la cuenta regresiva), lugar y hashtag.

Este kit guarda sus datos aparte del kit de Titulación UCSH, así que ambos pueden convivir en el mismo Chrome y en el mismo OBS.

## Durante la ceremonia

- **Teclado**: `1`–`9` ponen la escena en vista previa, `Shift` + número la pasa directo al aire, `P` repite y `M` guarda un momento.
- **PAUSA** muestra el momento que viene; **FINAL** cierra con "Gracias por acompañarnos".

## Picture in picture (PiP)

| Escena | Formato | Ventanas |
|---|---|---|
| `PIP_PRESENTACION` | Presentación + cámara | 1340×754 y 420×236 |
| `PIP_DOS` | Dos cámaras (por ejemplo, rector saliente y entrante) | 885×498 cada una |
| `PIP_TRES` | Tres cámaras | 580×326 cada una |
| `PIP_VERTICAL` | Cámara + video vertical (celular) | 1150×647 y 460×818 |
| `PIP_ESQUINA` | Cámara chica sobre una pantalla completa | 420×236 |

*Instalar gráficos* deja una fuente de color del tamaño exacto en cada ventana: reemplázala por tu cámara o presentación. En la tarjeta **Picture in picture** escribes el título y el nombre y cargo de cada ventana.

## Transiciones

Cuatro diseños: **Telón**, **Destello**, **Franjas** y **Marco**, con el sello "Ceremonia de Traspaso de Mando" y el logo. Para usar los videos crea en OBS transiciones Stinger llamadas **RECT Telon**, **RECT Destello**, **RECT Franjas** o **RECT Marco** (o su versión **Corta**) y pulsa **🎬 Ajustar transiciones** en el control. La versión HTML se elige en la tarjeta **Transiciones HTML**.

## Cambiar a Frequenz

Copia los archivos de Frequenz (.woff2, .otf o .ttf; Regular, Medium, SemiBold y Bold) en `fuente/frequenz/` y vuelve a generar el kit (`build.py`, `rectoria_rebrand.py`, `build_material.py` y las transiciones). `fuente/fuente_kit.py` los toma solos; todo el texto usa la familia `UCSH Sans`.

## Por confirmar antes del evento

- Archivos de la tipografía Frequenz.
- Hora de inicio de la ceremonia.
- Programa oficial y nombres (el programa de ejemplo usa "Nombre Apellido").
- Nombres y períodos del rector saliente y entrante.
