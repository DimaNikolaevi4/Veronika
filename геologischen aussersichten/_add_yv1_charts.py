import os, re, sys
import xlrd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator, FuncFormatter

sys.stdout.reconfigure(encoding='utf-8')
base = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(base, 'Эксплуатационная карточка нефтяной скважины за январь 2012 г - декабрь 2025 г по предприятию.xls')
TMP = os.path.join(os.environ.get('TEMP', base), 'lab4_charts')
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
        x, y = r[kx], r[ky]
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


# ---------------- данные ЮВ1 ----------------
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
TMP = os.path.join(os.environ.get('TEMP', base), 'lab4_charts')
os.makedirs(TMP, exist_ok=True)

max_temp = max(YV1, key=lambda r: r['temp'])
temp_2025 = YV1[-1]['temp']

files = {}

# ---------------- ЮВ1, рисунок 1: КИН от прокачки ----------------
fig, ax = new_ax()
draw(ax, YV1, 'prok', 'kin')
label_points(ax, YV1, 'prok', 'kin', 3, {2012: (0, 11), 2013: (0, 11), 2014: (0, 11), 2015: (0, 11),
                                      2016: (0, 11), 2017: (-13, 8), 2018: (-13, 8), 2019: (0, 11),
                                      2020: (0, -13), 2021: (0, 11), 2022: (0, -13), 2023: (0, 11),
                                      2024: (0, -13), 2025: (-11, 12)})
callout(ax, 'После 2017 г. прирост КИН\nна единицу прокачки: 0,27 → 0,19',
        (0.30, 0.145), (0.02, 0.23))
ax.set_xlim(0, 0.9)
ax.set_ylim(0, 0.30)
ax.xaxis.set_major_locator(MultipleLocator(0.1))
ax.yaxis.set_major_locator(MultipleLocator(0.05))
ax.set_xlabel('Прокачка, д.ед.', fontsize=11)
ax.set_ylabel('КИН, д.ед.', fontsize=11)
fig.tight_layout()
fn = os.path.join(TMP, 'f_yv1_1.png')
fig.savefig(fn, bbox_inches='tight', facecolor='white')
plt.close(fig)
files['f_yv1_1'] = fn

# ---------------- ЮВ1, рисунок 2: темп отбора ----------------
fig, ax = new_ax()
segs = []
for a, b2 in zip(YV1, YV1[1:]):
    col = GREEN if b2['temp'] > a['temp'] else RED
    sg, = ax.plot([a['otb'], b2['otb']], [a['temp'], b2['temp']], '-', color=col, lw=1.7, zorder=3)
    segs.append(sg)
ax.plot([r['otb'] for r in YV1], [r['temp'] for r in YV1], 'o', color=RED, ms=4.2, zorder=4)
label_offs = {}
for r in YV1:
    if r['otb'] is None:
        continue
    label_offs[r['y']] = (-4, -13) if (r['y'] % 2 == 0) else (0, 11)
label_points(ax, YV1, 'otb', 'temp', 1, label_offs)
callout(ax, 'Максимум темпа %s %%% (год %d)' % (('%.1f' % max_temp['temp']).replace('.', ','), max_temp['y']),
        (max_temp['otb'], max_temp['temp']), (2, max_temp['temp'] + 1.2))
callout(ax, 'К 2025 г. темп снизился до %s %%' % ('%.1f' % temp_2025).replace('.', ','),
        (YV1[-1]['otb'], temp_2025), (26, temp_2025 + 0.8))
ax.set_xlim(0, 70)
ax.set_ylim(0, 18)
ax.xaxis.set_major_locator(MultipleLocator(10))
ax.yaxis.set_major_locator(MultipleLocator(2))
ax.set_xlabel('Отбор от НИЗ, %', fontsize=11)
ax.set_ylabel('Темп отбора от ТИЗ, %', fontsize=11)
fig.tight_layout()
fn = os.path.join(TMP, 'f_yv1_2.png')
fig.savefig(fn, bbox_inches='tight', facecolor='white')
plt.close(fig)
files['f_yv1_2'] = fn

# ---------------- ЮВ1, рисунок 3: КИН от обводнённости ----------------
fig, ax = new_ax()
ln = draw(ax, YV1, 'obv', 'kin')
label_points(ax, YV1, 'obv', 'kin', 3, {2012: (0, 11), 2013: (0, 11), 2014: (0, 11), 2015: (0, 11),
                                    2016: (0, 11), 2017: (-13, 8), 2018: (-13, 8), 2019: (0, 11),
                                    2020: (0, -13), 2021: (0, 11), 2022: (0, -13), 2023: (0, 11,
                                                                    2024: (0, -13), 2025: (-11, 12)})
callout(ax, 'После 2018 г. обводнённость выросла до %s %%,\nКИН — до %s' % (
    ('%.1f' % YV1[-1]['obv']).replace('.', ','), ('%.3f' % YV1[-1]['kin']).replace('.', ',')),
        (84.7, 0.183), (40, 0.05))
ax.set_xlim(0, 100)
ax.set_ylim(0, 0.30)
ax.xaxis.set_major_locator(MultipleLocator(10))
ax.yaxis.set_major_locator(MultipleLocator(0.05))
ax.set_xlabel('Обводнённость, %', fontsize=11)
ax.set_ylabel('КИН, д.ед.', fontsize=11)
fig.tight_layout()
fn = os.path.join(TMP, 'f_yv1_3.png')
fig.savefig(fn, bbox_inches='tight', facecolor='white')
plt.close(fig)
files['f_yv1_3'] = fn

# ---------------- ЮВ1, рисунок 5: накопленная добыча ----------------
fig, ax = new_ax()
ln = draw(ax, YV1, 'cl', 'cn')
label_points(ax, YV1, 'cl', 'cn', 1, {2012: (0, 11), 2013: (-13, 4), 2014: (-15, 5), 2015: (-17, -2),
                                   2016: (-17, 5), 2017: (-17, 5), 2018: (-17, 5), 2019: (-17, 5),
                                    2020: (0, 12), 2021: (0, 12), 2022: (0, 12), 2023: (0, 12,
                                                                         2024: (-17, -10), 2025: (-19, 11)})
callout(ax, 'После 2017 г. 1 т жидкости даёт %s т нефти\n(в 2012–2017 гг. — %s т)' % (
    ('%.2f' % (YV1[-1]['cn'] - YV1[-2]['cn']) / (YV1[-1]['cl'] - YV1[-2]['cl'])).replace('.', ','),
     ('%.2f' % (YV1[-2]['cn'] - YV1[0]['cn']) / (YV1[-2]['cl'] - YV1[0]['cl'])).replace('.', ',')),
        (294.8, 209.7), (250, 100))
ax.set_xlim(0, 1100)
ax.set_ylim(0, 350)
ax.xaxis.set_major_locator(MultipleLocator(100))
ax.yaxis.set_major_locator(MultipleLocator(50))
ax.set_xlabel('Накопленная добыча жидкости, тыс. т', fontsize=11)
ax.set_ylabel('Накопленная добыча нефти, тыс. т', fontsize=11)
fig.tight_layout()
fn = os.path.join(TMP, 'f_yv1_5.png')
fig.savefig(fn, bbox_inches='tight', facecolor='white')
plt.close(fig)
files['f_yv1_5'] = fn

for k, v in files.items():
    print(k, v)
