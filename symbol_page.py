"""First symbol page shared by desktop (` then key) and phone (?123 key then key).

The page uses the same 41-key grid as the main layer:
  * digit row: digits;
  * TPS variants: placed by prefix_panel.panel (merged design);
  * common full-width punctuation fills the remaining keys by the rules below, so each layout
    gets its own page. Rules, in order:
      1. keep the key of the half-width symbol: ，on ,  。on .  ；on ;  ？on /  ——on -
      2. borrow the US Shift legends: ！under 1 (Q); （）under 9 0 (O P); ：beside ; (L)
      3. stack the paired brackets in the centre: 《》 over 「」 over 『』
      4. the rest on the left half: 、 … ～ ‧
      5. 【】, 〈〉 and ＝ take the keys still unused, first the keys left blank by symbols the
         layout keeps on the main layer (pairs on adjacent keys); what does not fit is left to
         the second page
    If a preferred key is taken, the nearest free key (or adjacent free pair) is used.
  * other symbols can go to a second page (on the phone, for example, the page that Google Gboard
    opens with its =\\< key; on the desktop, the second page of the panel), whose design is left to
    input-method developers.
Usage: python symbol_page.py   (prints the pages; figures: python figures_symbol_page.py)"""
import json
from model import ROWS
from prefix_panel import panel, POS, DIGITS
from config import OUT

ITEMS = [  # (symbols, preferred key tuples)
    (('，',), [(',',)]), (('。',), [('.',)]), (('；',), [(';',)]), (('？',), [('/',)]),
    (('——',), [('-',)]),
    (('！',), [('q',)]), (('（', '）'), [('o', 'p')]), (('：',), [('l',)]),
    (('「', '」'), [('g', 'h')]), (('『', '』'), [('b', 'n')]), (('《', '》'), [('t', 'y')]),
    (('、',), [('a',)]), (('…',), [('z',)]), (('～',), [('x',)]), (('‧',), [('c',)]),
]
SPARE_FILL = [('【', '】'), ('〈', '〉'), ('＝',)]
# Author's adjustments (2026-11-29): where no two adjacent keys are free, 〈〉 take two keys of the
# same row one key apart (G and J); in Layout C, ： first moves from J to P to free J.
ADJUST = {'B-P': {'〈': 'g', '〉': 'j'}, 'C-P': {'：': 'p', '〈': 'g', '〉': 'j'}}
# Layout C: eer and ㄛ would take the comma and slash keys, which keep ， and ？ (rule 1); they move to
# the keys that the punctuation would otherwise have taken (M and L).
TPS_ADJUST = {'C-P': {'eer': 'm', 'ㄛ': 'l'}}
SECOND = []  # the second page is left to input-method developers

def _candidates(pref, n, free):
    """Preferred keys first, then free keys (or adjacent free pairs) by distance from them."""
    out = [k for k in pref if all(c in free for c in k)]
    r0, i0 = POS[pref[0][0]]
    seqs = []
    for ri, row in enumerate(ROWS):
        for i in range(len(row) - n + 1):
            k = tuple(row[i:i + n])
            if all(c in free for c in k):
                seqs.append((abs(ri - r0) * 1.5 + abs(i - i0), k))
    return out + [k for _, k in sorted(seqs)]

def blank_keys(lay):
    """Keys vacated by symbols the layout keeps on the main layer (left blank on the page)."""
    from prefix_panel import _panel, EXTRA
    vs = ['ㄫ', 'ㆱ', 'ˇ', 'ˆ'] + EXTRA
    kept = [v for v in vs if v in lay]
    if not kept: return set()
    std = _panel({u: c for u, c in lay.items() if u not in kept}, vs, True, set())
    return {std[v] for v in kept}

def page(lay, name=None):
    pos = dict(panel(lay, ['ㄫ'], True), **TPS_ADJUST.get(name, {}))
    tps = {k: v for v, k in pos.items()}
    assert len(tps) == len(pos), (name, pos)
    blank = blank_keys(lay)
    free = {c for r in ROWS for c in r} - DIGITS - set(tps) - blank
    punct = {}
    for syms, pref in ITEMS:
        k = _candidates(pref, len(syms), free)[0]
        for s, c in zip(syms, k): punct[c] = s; free.discard(c)
    pool, second = free | blank, list(SECOND)
    for syms in SPARE_FILL:
        n = len(syms)
        seqs = [(0 if all(c in blank for c in row[i:i + n]) else 1, ri, i, tuple(row[i:i + n]))
                for ri, row in enumerate(ROWS) for i in range(len(row) - n + 1)
                if all(c in pool for c in row[i:i + n])]
        if not seqs: second = list(syms) + second; continue
        k = min(seqs)[3]
        for s, c in zip(syms, k): punct[c] = s; pool.discard(c)
    for sym, c in ADJUST.get(name, {}).items():
        punct = {k: v for k, v in punct.items() if v != sym}
        assert c not in tps and punct.get(c) in (None, *ADJUST[name]), (name, sym, c)
        punct[c] = sym
        second = [x for x in second if x != sym]
    used = set(tps) | set(punct) | DIGITS
    pool = {c for r in ROWS for c in r} - used
    return tps, punct, sorted(pool, key=lambda c: POS[c]), second

if __name__ == '__main__':
    var = json.load(open(OUT / 'prefix_variants.json', encoding='utf-8'))
    for m in ('A-P', 'B-P', 'C-P'):
        tps, punct, spare, second = page(var[m], m)
        print(m, 'TPS', tps); print('   punct', punct); print('   spare', spare); print('   second page', second)
