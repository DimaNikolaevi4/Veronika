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
for a, b2 in zip(YV1, YV1[1:]):
    col = GREEN if b2['temp'] > a['temp'] else RED
    sg, = ax.plot([a['otb'], b2['otb']], [a['temp'], b2['temp']], '-', color=col, lw=1.7, zorder=3)
segs = [sg]
ax.plot([r['otb'] for r in YV1], [r['temp'] for r in YV1], 'o', color=RED, ms=4.2, zorder=4)
label_points(ax, YV1, 'otb', 'temp', 1, {2013: (-4, -13), 2014: (-4, -13), 2015: (0, 11), 2016: (-6, 8),
                                       2017: (0, 11), 2018: (0, -13), 2019: (0, -13), 2020: (0, -13),
                                       2021: (0, -13), 2022: (0, -13), 2023: (0, -13), 2024: (0, -13,
                                                                                                2015: (0, 11)},
        })
callout(ax, 'Максимум темпа 11,7 % (2019 г.)', (46.2, 11.7), (2, 12.6))
callout(ax, 'К 2025 г. темп снизился до 3,5 %', (63.0, 3.5), (26, 4.4))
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
callout(ax, 'После 2018 г. обводнённость выросла до 84,7 %,\nКИН — до 0,183',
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
callout(ax, 'После 2017 г. 1 т жидкости даёт 0,19 т нефти\n(в 2012–2017 гг. — 0,27 т)',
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
