"""Existing TPS layouts as read from screenshots / documentation.
Key names are QWERTY keys; a trailing S means the Shift layer."""
def L(d):
    out={}
    for u,c in d.items():
        out[u]=(c[0],1) if c.endswith('S') and len(c)>1 else (c,0)
    return out
TPS=L({'ㄅ':'1','ㄉ':'2','˪':'3','ˋ':'4','˫':'5','ˊ':'6','˙':'7','ㄚ':'8','ㄞ':'9','ㄢ':'0','N':'-','ㄆ':'q','ㄊ':'w','ㄍ':'e','ㄐ':'r','ㆣ':'t','ㄗ':'y','ㄧ':'u','ㆦ':'i','ㆤ':'o','ㄣ':'p','ㄇ':'a','ㄋ':'s','ㄎ':'d','ㄑ':'f','ㄫ':'g','ㄘ':'h','ㄨ':'j','ㄜ':'k','ㄠ':'l','ㄤ':';','ㆠ':'z','ㄌ':'x','ㄏ':'c','ㄒ':'v','ㆡ':'b','ㆢ':'b','ㄙ':'n','ㆬ':'m','ㆰ':',','ㆱ':',','ㆲ':'.','ㆭ':'/','ㄥ':'/','ㆴ':'1','ㆵ':'2','ㆻ':'e','ㆷ':'c'})
TKW=L({'ㄅ':'1','ㆠ':'1S','ㄉ':'2','˪':'3','ˇ':'3S','ˋ':'4','˫':'5','ˊ':'6','ˆ':'6S','˙':'7','ㄚ':'8','ㆩ':'8S','ㄞ':'9','ㆮ':'9S','ㄢ':'0','ㆰ':'0S','ㆲ':'-','ㆱ':'-S','ㄆ':'q','ㄊ':'w','ㄍ':'e','ㆣ':'eS','ㄐ':'r','ㆢ':'rS','ㆴ':'t','ㄗ':'y','ㆡ':'yS','ㄧ':'u','ㆪ':'uS','ㆤ':'o','ㆥ':'oS','ㄣ':'p','ㆬ':'pS','ㄇ':'a','ㄋ':'s','ㄎ':'d','ㄫ':'dS','ㄑ':'f','ㆵ':'g','ㄘ':'h','ㄨ':'j','ㆫ':'jS','ㄜ':'k','ㄠ':'l','ㆯ':'lS','ㄤ':';','ㆷ':'z','ㄌ':'x','ㄏ':'c','ㄒ':'v','ㆻ':'b','ㄙ':'n','ㆦ':'.','ㆧ':'.S','ㄥ':'/','ㆭ':'/S'})
# Wu Shou-Li Taiwanese Zhuyin IME, Taiwanese-dedicated keyboard (Academia Sinica, 2012)
WSL=L({"ㄅ": "1", "ㆠ": "1S", "˪": "3", "ˋ": "2", "ˊ": "5", "˫": "7", "˙": "8", "ˆ": "9", "ㄫ": "-", "ㆭ": "-S", "ㄆ": "q", "ㄊ": "w", "ㄍ": "e", "ㆣ": "eS", "ㄐ": "r", "ㆢ": "rS", "ㄚ": "t", "ㆩ": "tS", "ㄗ": "y", "ㆡ": "yS", "ㄧ": "u", "ㆪ": "uS", "ㆦ": "i", "ㆧ": "iS", "ㆰ": "o", "ㄣ": "p", "ㄇ": "a", "ㆬ": "aS", "ㄋ": "s", "ㄎ": "d", "ㄑ": "f", "ㄞ": "g", "ㆮ": "gS", "ㄘ": "h", "ㄨ": "j", "ㆫ": "jS", "ㄜ": "k", "ㄠ": "l", "ㆯ": "lS", "ㄤ": ";", "ㄉ": "z", "ㄌ": "x", "ㄏ": "c", "ㄒ": "v", "ㄢ": "b", "ㄙ": "n", "ㆲ": "m", "ㆤ": ",", "ㆥ": ",S", "ㆱ": ".", "ㄥ": "/", "ㆴ": "1", "ㆵ": "z", "ㆻ": "e", "ㆷ": "c"})
# Wu Shou-Li Taiwanese Zhuyin IME, Mandarin-extended keyboard (Academia Sinica, 2012b).
# Keeps 36 of the 37 Mandarin Zhuyin keys; Taiwanese tones on F1-F9; desktop only.
WSL_HUA=L({'ㄅ':'1','ㆠ':'1S','ㄆ':'q','ㄇ':'a','ㆬ':'aS','ㄉ':'2','ㄊ':'w','ㄋ':'s','ㄌ':'x','ㄍ':'e','ㆣ':'eS','ㄎ':'d','ㄏ':'c',
 'ㄐ':'r','ㆢ':'rS','ㄑ':'f','ㄒ':'v','ㄗ':'y','ㆡ':'yS','ㄘ':'h','ㄙ':'n','ㄧ':'u','ㆪ':'uS','ㄨ':'j','ㆫ':'jS',
 'ㄚ':'8','ㆩ':'8S','ㆦ':'=','ㆧ':'=S','ㄜ':'k','ㆤ':',','ㆥ':',S','ㄞ':'9','ㆮ':'9S','ㄠ':'l','ㆯ':'lS',
 'ㆰ':'[','ㆱ':']','ㄢ':'0','ㄣ':'p','ㄤ':';','ㆲ':"'",'ㄥ':'/','ㄫ':'\\','ㆭ':'\\S',
 'ㆴ':'1','ㆵ':'2','ㆻ':'e','ㆷ':'c',
 'ˋ':'F2','˪':'F3','ˊ':'F5','ˇ':'F6','˫':'F7','˙':'F8','ˆ':'F9'})
# Android: synthetic cells A<r><c>; rows of keys 1.1 wide span 11 widths, so the screen centre is 5.5
AND_CENTER=5.5
AND_ROWS=[['ㆠ','ˋ','˪','ㆣ','ˊ','ˇ','˫','˙','ㆪ','ㆩ'],['ㄅ','ㄉ','ㄍ','ㄏ','ㄧ','ㄚ','ㄞ','ㄤ','ㆫ','ㆧ'],['ㄆ','ㄊ','ㄎ','ㄗ','ㄨ','ㄛ','ㄠ','ㆲ','ㆥ','ㆮ'],['ㄇ','ㄋ','ㄫ','ㄘ','ㄜ','ㆦ','ㄢ','ㆰ','；'],['ㄌ','ㆡ','ㄙ','？','ㆤ']]
AND_LONG={'ㆴ':'ㄅ','ㆵ':'ㄉ','ㆻ':'ㄍ','ㆷ':'ㄏ','ㄐ':'ㄗ','ㆯ':'ㆮ','ㆬ':'ㄇ','ㄣ':'ㄋ','ㆭ':'ㄫ','ㄥ':'ㄫ','ㄑ':'ㄘ','ㆱ':'ㆰ','ㆢ':'ㆡ','ㄒ':'ㄙ'}
def android():
    pos={};lay={}
    xs4=[1.75,2.65,3.55,4.45,5.35]
    for r,row in enumerate(AND_ROWS):
        for c,u in enumerate(row):
            cid=f'A{r}{c}'
            x=(c+0.5)*1.1 if r<3 else ((c+0.5)*1.0 if r==3 else xs4[c])
            pos[cid]=(x,r*1.3);lay[u]=(cid,0)
    for u,b in AND_LONG.items():
        lay[u]=(lay[b][0],1)
    pos['SP']=(6.7,4*1.3)
    return lay,pos
# Taigi Keyboard's TPS auto-correct (docs/phonetics/tps-auto-correct-rules.md in the app's repository;
# mobile since v3.4.6/3.4.7, desktop TPS since v3.7.0): after a vowel ㄅㄉㄍㄏ become ㆴㆵㆻㆷ and
# ㄇㄋㄫ become ㆬㄣㆭ (ㄥ after ㄧ); before ㄧ/ㆪ, ㄗㄘㄙㆡ become ㄐㄑㄒㆢ.
TK_AUTO={'ㆴ':'ㄅ','ㆵ':'ㄉ','ㆻ':'ㄍ','ㆷ':'ㄏ','ㄐ':'ㄗ','ㄑ':'ㄘ','ㄒ':'ㄙ','ㆢ':'ㆡ','ㆬ':'ㄇ','ㄣ':'ㄋ','ㆭ':'ㄫ','ㄥ':'ㄫ'}
def tk_auto(lay):
    """The user types the base letter whenever the dedicated one sits on a higher layer (Shift or long press)."""
    lay=dict(lay)
    for u,b in TK_AUTO.items():
        if b in lay and (u not in lay or lay[b][1] < lay[u][1]): lay[u]=lay[b]
    return lay
