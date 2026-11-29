"""Draw the first symbol page (desktop ` then key; phone ?123 key then key) for A-P, B-P, C-P,
and all three in one figure (symbols_all). The second page is left to input-method developers.
Usage: python figures_symbol_page.py [en|zh]"""
import json, sys, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
from config import ROOT
plt.rcParams['font.family'] = ['Noto Sans CJK TC', 'DejaVu Sans']
from model import ROWS
from config import OUT
from symbol_page import page
LANG = sys.argv[1] if len(sys.argv) > 1 else 'en'
T = {'en': dict(nas='nas', names={'A-P': 'Layout A', 'B-P': 'Layout B', 'C-P': 'Layout C'},
                title='First symbol page ({}; desktop ` → key; phone ?123 → key)',
                note='Purple: TPS symbol;  green: full-width punctuation;  black: digit;  small grey: main-layer symbol;  blank: spare'),
     'zh': dict(nas='鼻', names={'A-P': '方案甲', 'B-P': '方案乙', 'C-P': '方案丙'},
                title='第一符號頁（{}；電腦 ‵ → 鍵；手機 ?123 → 鍵）',
                note='紫＝方音符號；綠＝全形標點；黑＝數字；灰色小字＝主層符號；空白＝可再放其他符號')}[LANG]

def _glyph(name):
    import numpy as np
    a = plt.imread(ROOT / 'assets' / 'glyphs' / f'{name}.png')
    g = a[..., :3].mean(axis=2) if a.ndim == 3 else a
    alpha = a[..., 3] * (1 - g) if a.ndim == 3 and a.shape[2] == 4 else 1 - g
    rgba = np.zeros(g.shape + (4,)); rgba[..., :3] = (0x4a / 255, 0x2f / 255, 0x8f / 255); rgba[..., 3] = alpha
    return rgba
GLYPH = {n: _glyph(n) for n in ('dd', 'eer')}

def key(ax, x, y, fc):
    ax.add_patch(FancyBboxPatch((x + .05, y + .05), .9, .9, boxstyle='round,pad=0.0,rounding_size=0.12', fc=fc, ec='#888', lw=.8))

def draw_on(ax, lay, title, name=None):
    tps, punct, spare, _ = page(lay, name)
    inv = {c: u for u, c in lay.items()}
    ax.set_xlim(-0.1, 11.3); ax.set_ylim(0.9, 5.2); ax.axis('off')
    offs = [0, 0.5, 0.75, 1.25]
    for ri, r in enumerate(ROWS):
        for i, c in enumerate(r):
            x = offs[ri] + i; y = 4 - ri
            v, p = tps.get(c), punct.get(c)
            key(ax, x, y, '#efe9fb' if v else '#e3f0e3' if p else '#f7f7f7')
            ax.text(x + .13, y + .82, c.upper(), fontsize=8, color='#777', va='top')
            u = inv.get(c)
            if u: ax.text(x + .87, y + .12, T['nas'] if u == 'N' else u, fontsize=9, color='#999', ha='right', va='bottom')
            if v in GLYPH:   # not in Unicode: draw the glyph image, tinted like the other TPS symbols
                ax.add_artist(AnnotationBbox(OffsetImage(GLYPH[v], zoom=0.11), (x + .5, y + .45), frameon=False))
            elif v: ax.text(x + .5, y + .45, v, fontsize=20, ha='center', va='center', color='#4a2f8f')
            elif p: ax.text(x + .5, y + .45, p, fontsize=18 if len(p) == 1 else 14, ha='center', va='center', color='#1d6b2a')
            elif c.isdigit(): ax.text(x + .5, y + .45, c, fontsize=16, ha='center', va='center', color='#222')
    ax.set_title(title, fontsize=12)

def draw(lay, fn, name):
    fig, ax = plt.subplots(figsize=(11.5, 4.6))
    draw_on(ax, lay, T['title'].format(T['names'][name]), name)
    fig.text(0.5, 0.01, T['note'], fontsize=9, ha='center', color='#555')
    fig.savefig(fn, dpi=160, bbox_inches='tight'); plt.close(fig)

def draw_all(var, fn):
    """The three first symbol pages in one figure, (a) Layout A, (b) Layout B, (c) Layout C."""
    fig, axes = plt.subplots(3, 1, figsize=(11.5, 14.0))
    for ax, m, tag in zip(axes, ('A-P', 'B-P', 'C-P'), 'abc'):
        draw_on(ax, var[m], f"({tag}) " + T['title'].format(T['names'][m]), m)
    fig.text(0.5, 0.005, T['note'], fontsize=10, ha='center', color='#555')
    fig.tight_layout(rect=(0, 0.015, 1, 1))
    fig.savefig(fn, dpi=150, bbox_inches='tight'); plt.close(fig)

if __name__ == '__main__':
    var = json.load(open(OUT / 'prefix_variants.json', encoding='utf-8'))
    for m in ('A-P', 'B-P', 'C-P'):
        draw(var[m], OUT / 'figures' / f"symbols_{m.replace('-', '_')}{'' if LANG == 'en' else '_zh'}.png", m)
    draw_all(var, OUT / 'figures' / f"symbols_all{'' if LANG == 'en' else '_zh'}.png")
