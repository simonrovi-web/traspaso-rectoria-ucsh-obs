"""Tipografía única del kit. Todo el texto usa la familia FAMILIA.
Provisoria: Figtree (Google Fonts, licencia OFL), parecida a Frequenz, la fuente de marca de la UCSH.
Para cambiar a Frequenz: copia sus archivos (.woff2/.otf/.ttf) en fuente/frequenz/ con el grosor en el nombre
(Regular, Medium, SemiBold, Bold) y vuelve a correr los scripts: ARCHIVOS los toma de ahí si existen."""
import base64, os, re, glob
H = os.path.dirname(os.path.abspath(__file__))
FAMILIA = 'UCSH Sans'
FIG = os.path.join(H, 'node_modules/@fontsource/figtree/files/figtree-latin-%d-normal.woff2')
def _archivos():
    fq = sorted(glob.glob(os.path.join(H, 'frequenz', '*.*')))
    if fq:
        W = [('thin', 100), ('extralight', 200), ('light', 300), ('regular', 400), ('book', 400), ('medium', 500), ('semibold', 600), ('demibold', 600), ('bold', 700), ('extrabold', 800), ('black', 900), ('heavy', 900)]
        out = {}
        for f in fq:
            n = os.path.basename(f).lower().replace('-', '').replace('_', '')
            if 'italic' in n: continue
            w = max([x for x in W if x[0] in n], key=lambda x: len(x[0]), default=('regular', 400))[1]
            out[w] = f
        return 'Frequenz', out
    return 'Figtree', {w: FIG % w for w in (400, 500, 600, 700, 800)}
ORIGEN, ARCHIVOS = _archivos()
FMT = {'.woff2': 'woff2', '.woff': 'woff', '.otf': 'opentype', '.ttf': 'truetype'}
def css():
    return ''.join('@font-face{font-family:"%s";font-weight:%d;font-display:block;src:url(data:font/%s;base64,%s) format("%s")}' % (
        FAMILIA, w, os.path.splitext(p)[1][1:], base64.b64encode(open(p, 'rb').read()).decode(), FMT[os.path.splitext(p)[1].lower()]) for w, p in sorted(ARCHIVOS.items()))
def aplicar(s):
    """Quita las @font-face que traiga el HTML y deja todo el texto en FAMILIA."""
    s = re.sub(r'@font-face\{[^}]*\}', '', s)
    s = s.replace('<style>', '<style>' + css(), 1)
    for a in ['"Cormorant Garamond"', '&quot;Cormorant Garamond&quot;', '"Ubuntu"', '"Ubuntu Sans"']:
        s = s.replace(a, '"%s"' % FAMILIA if '&quot;' not in a else '&quot;%s&quot;' % FAMILIA)
    s = s.replace('/1 Ubuntu,sans-serif', '/1 &quot;%s&quot;,sans-serif' % FAMILIA)
    s = re.sub(r'(font-family:\s*"%s")\s*,\s*(serif|Georgia, serif)' % FAMILIA, r'\1,sans-serif', s)
    s = s.replace('"%s", Georgia, serif' % FAMILIA, '"%s", system-ui, sans-serif' % FAMILIA).replace('"%s",serif' % FAMILIA, '"%s",sans-serif' % FAMILIA)
    s = re.sub(r'ui-monospace[^;}"\']*?monospace', '"%s",sans-serif' % FAMILIA, s)
    return s
