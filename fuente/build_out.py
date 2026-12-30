os.makedirs('out', exist_ok=True)
for f in os.listdir('out'):
    if f.startswith('RECT_'): os.remove('out/' + f)
for k, v in P.items():
    open('out/%s.html' % k, 'w').write(v)
print(list(P))
