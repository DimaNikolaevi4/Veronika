import os, glob, ast

base = 'E:/github/Veronika/'
cands = []
for d in sorted(os.listdir(base)):
    pd = os.path.join(base, d)
    if not os.path.isdir(pd):
        continue
    for f in sorted(os.listdir(pd)):
        p = os.path.join(pd, f)
        if os.path.isfile(p) and f.lower().endswith('.xls') and '2012' in f:
            cands.append(p)
print('CANDS', cands)
src_path = 'E:/github/Veronika/_tmp_yv1_charts4.py'
src = open(src_path, encoding='utf-8').read()
lines = src.split('\n')
lines[9] = 'SRC = ' + repr(cands[0])
src = '\n'.join(lines)
open(src_path, 'w', encoding='utf-8').write(src)
ast.parse(src)
print('patched OK, SRC =', 'SRC = ' + repr(cands[0]))
