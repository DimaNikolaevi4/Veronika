import ast

p = 'E:/github/Veronika/_tmp_yv1_charts7.py'
src = open(p, encoding='utf-8').read()
lines = src.split('\n')
for i, l in enumerate(lines):
    if l.startswith('SRC = os.path.join'):
        lines[i] = "SRC = os.path.join(base, '\u0433\u0435\u043e\u043b\u043e\u0433\u043e\u043b\u0438\u0447\u0435\u0441\u043a\u0438\u0435 \u043e\u0441\u043d\u043e\u0432\u044b \u0440\u0430\u0437\u0440\u0430\u0431\u043e\u0442\u044b', '3-4', '\u042d\u043a\u0441\u043f\u043b\u0443\u0430\u0442\u0430\u0446\u0438\u043e\u043d\u043d\u0430\u044f \u043a\u0430\u0440\u0442\u043e\u0447\u043a\u0430 \u043d\u0435\u0444\u0442\u044f\u043d\u043e\u0439 \u0441\u043a\u0432\u0430\u0436\u0438\u043d\u044c 2012 \u0433 - \u0434\u0435\u043a\u0430\u0431\u0440\u044c 2025 \u0433 \u043f\u043e \u043f\u0440\u0435\u0434\u043f\u0440\u0438\u044f\u0442\u043e\u0435.xls')"
        print('patched SRC at line', i + 1)
        break
src = '\n'.join(lines)
open(p, 'w', encoding='utf-8').write(src)
ast.parse(src)
print('OK')
