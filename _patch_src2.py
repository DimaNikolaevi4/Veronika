import os, glob

src_path = 'E:/github/Veronika/_tmp_yv1_charts4.py'
src = open(src_path, encoding='utf-8').read()
lines = src.split('\n')
cands = [f for f in sorted(glob.glob('E:/github/Veronika/*')) if os.path.isfile(f) and f.lower().endswith('.xls') and '2012' in f]
idx = None
for i, l in enumerate(lines):
    if l.startswith('SRC = os.path.join'):
        idx = i
        break
lines[idx] = 'SRC = ' + repr(cands[0])
src = '\n'.join(lines)
open(src_path, 'w', encoding='utf-8').write(src)
print('patched line', idx + 1, 'to', 'SRC = ' + repr(cands[0]))
