import runpy

src_path = 'E:/github/Veronika/_tmp_yv1_charts4.py'
src = open(src_path, encoding='utf-8').read()
src = src.replace("callout(ax, 'Максимум темпа %s %%% (год %d)'", "callout(ax, 'Максимум темпа %s %% (год %d)'")
open(src_path, 'w', encoding='utf-8').write(src)
import ast
ast.parse(src)
print('OK now')
runpy.run_path('E:/github/Veronika/_tmp_yv1_charts4.py', run_name='__main__')
print('generated')
import os
print(sorted(os.listdir('E:/github/Veronika/lab4_charts4')))
