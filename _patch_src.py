import os, re, ast, glob

src_path = 'E:/github/Veronika/_tmp_yv1_charts4.py'
src = open(src_path, encoding='utf-8').read()
lines = src.split('\n')
cands = [f for f in sorted(glob.glob('E:/github/Veronika/*')) if os.path.isfile(f) and f.lower().endswith('.xls') and '2012' in f]
src = src.replace('SRC = os.path.join(base, ' + chr(39) + open(src_path, encoding='utf-8').read().split('\n')[60].split('join(base, ')[1].rstrip(')') + chr(39) + ')', 'SRC = ' + repr(cands[0]))
open(src_path, 'w', encoding='utf-8').write(src)
ast.parse(src)
print('patched OK, SRC =', 'SRC = ' + repr(cands[0]))
