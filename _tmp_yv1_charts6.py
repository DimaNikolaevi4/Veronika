import os, re, sys, glob
import xlrd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator, FuncFormatter

sys.stdout.reconfigure(encoding='utf-8')
base = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(base, 'Эксплуатационная карточка нефтяной скважины за январь 2012 г - декабрь 2025 г по предприятию.xls')
TMP = os.path.join(os.environ.get('TEMP', base), 'lab4_charts4')
os.makedirs(TMP, exist_ok=True)

RED = '#c00000'
GREEN = '#2e7d32'
LABEL = '#7f0000'
BLUE = '#1f4e79'
BOX = dict(boxstyle='round,pad=0.35', fc='white', ec=BLUE, lw=0.9)


def ru(v, pos=None):
    return ('%g' % v).replace('.', ',')


def new_ax():
    fig, ax = plt.subplots(figsize=(11.0, 6.6), dpi=200)
    ax.grid(True, linestyle='-', linewidth=0.5, color='#d9d9d9')
    ax.set_axisbelow(True)
    for sp in ('top', 'right'):
        ax.spines[sp].set_visible(False)
    ax.xaxis.set_major_formatter(FuncFormatter(ru))
    ax.yaxis.set_major_formatter(FuncFormatter(ru))
    ax.tick_params(labelsize=9)
    return fig, ax


def draw(ax, rows, kx, ky):
    line, = ax.plot([r[kx] for r in rows], [r[ky] for r in rows], '-', color=RED, lw=1.7,
                    marker='o', markersize=4.2, markerfacecolor=RED, markeredgecolor=RED, zorder=3)
    return line


def label_points(ax, rows, kx, ky, nd, offs):
    for r in rows:
        x = r[kx]
        y = r[ky]
        if x is None or y is None:
            continue
        val = ('%.*f' % (nd, y)).replace('.', ',')
        dx, dy = offs.get(r['y'], (0, 10))
        ax.annotate(val, xy=(x, y), xytext=(dx, dy), textcoords='offset points',
                    fontsize=6.3, color=LABEL, ha='center', va='center', zorder=6)


def callout(ax, text, xy, xytext, size=7.3):
    ax.annotate(text, xy=xy, xytext=xytext, textcoords='data', fontsize=size,
                ha='left', va='center', bbox=BOX,
                arrowprops=dict(arrowstyle='->', color=BLUE, lw=0.9), zorder=7)


b = xlrd.open_workbook(SRC)
s = b.sheet_by_index(0)
obj = None
raw = {}
for r in range(s.nrows):
    row = [str(s.cell_value(r, c)).strip() for c in range(s.ncols)]
    if 'ОБЪЕКТ :' in row:
        i = row.index('ОБЪЕКТ :')
        obj = row[i + 1]
    m = re.match(r'^(\d{2})\.(\d{4})$', row[0])
    if not m or obj is None:
        continue
    y = int(m.group(2))

    def f(c):
        try:
            return float(s.cell_value(r, c))
        except Exception:
            return 0.0

    a = raw.setdefault(obj, {}).setdefault(y, [0.0, 0.0, 0.0])
    a[0] += f(16) / 1000.0
    a[1] += f(19) / 1000.0
    a[2] += f(30) / 1000.0


def calc(o, ngz, niz):
    out = []
    cn = cl = 0.0
    for y in sorted(raw[o]):
        qn, qw, ql = raw[o][y]
        obv = qw / ql * 100 if ql else None
        tiz = niz - cn
        temp = qn / tiz * 100 if tiz > 0 else 0.0
        cn += qn
        cl += ql
        out.append(dict(y=y, qn=qn, ql=ql, obv=obv, cn=cn, cl=cl,
                        kin=cn / ngz, otb=cn / niz * 100, temp=temp, prok=cl / ngz))
    return out


YV1 = calc('ЮВ1', 6668.0, 1938.0)
TMP = os.path.join(os.environ.get('TEMP', base), 'lab4_charts4')
os.makedirs(TMP, exist_ok=True)
max_temp = max(YV1, key=lambda r: r['temp'])
temp_2025 = YV1[-1]['temp']
files = {}

print('DEBUG YV1 last:', YV1[-1])
print('DEBUG YV1 max temp:', max_temp)
