import os, glob, ast

p = 'E:/github/Veronika/_tmp_yv1_charts7.py'
src = open(p, encoding='utf-8').read()
lines = src.split('\n')
cands = [f for f in glob.glob('E:/github/Veronika/**', recursive=True) if os.path.isfile(f) and f.lower().endswith('.xls') and '2012' in f]
idx = 9
lines[idx] = 'SRC = ' + repr(cands[0])
src = '\n'.join(lines)
open(p, 'w', encoding='utf-8').write(src)
ast.parse(src)
print('patched OK')
import runpy
runpy.run_path('E:/github/Veronika/_tmp_yv1_charts7.py', run_name='__main__')
print('generated')
import os
print(sorted(os.listdir('E:/github/Veronika/lab4_chartsF')))
