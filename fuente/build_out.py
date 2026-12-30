os.makedirs('out', exist_ok=True)
for f in os.listdir('out'):
    if f.startswith('RECT_'): os.remove('out/' + f)
import fuente_kit
for k, v in P.items():
    open('out/%s.html' % k, 'w').write(fuente_kit.aplicar(v))
print(list(P))
