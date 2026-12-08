import os, glob, ast

base = 'E:/github/Veronika/'
cands = [f for f in glob.glob(base + '**', recursive=True) if os.path.isfile(f) and f.lower().endswith('.xls') and '2012' in f]
print('CANDS', cands)
src_path = 'E:/github/Veronika/_tmp_yv1_charts4.py'
src = open(src_path, encoding='utf-8').read()
lines = src.split('\n')
lines[9] = 'SRC = ' + repr(cands[0])
src = '\n'.join(lines)
open(src_path, 'w', encoding='utf-8').write(src)
ast.parse(src)
print('patched OK')
