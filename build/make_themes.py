#!/usr/bin/env python3
# Generates every MeiNote design (openers midshift family) from ONE pink base,
# so the UI layout stays identical and only the colour theme + background flower differ.
# For each theme we:
#   1. swap the Tailwind "pink" colour ramp -> the theme ramp (hex + "R G B" + "R,G,B"),
#   2. drop in that theme's flower (symbol + a denser, more-visible set of drifting spans).
# Pink is the identity swap (keeps its pink UI) but gets warmer tulips + more of them.
import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
BASE = (R/"index_openers_ilovechrissandra.html").read_text(encoding="utf-8")

# ---- Tailwind ramps (index 50,100,200,300,400,500,600,700,800,900,950) ----
RAMPS = {
 "pink":   ["fdf2f8","fce7f3","fbcfe8","f9a8d4","f472b6","ec4899","db2777","be185d","9d174b","831843","500724"],
 "red":    ["fef2f2","fee2e2","fecaca","fca5a5","f87171","ef4444","dc2626","b91c1c","991b1b","7f1d1d","450a0a"],
 "purple": ["faf5ff","f3e8ff","e9d5ff","d8b4fe","c084fc","a855f7","9333ea","7e22ce","6b21a8","581c87","3b0764"],
 "blue":   ["eff6ff","dbeafe","bfdbfe","93c5fd","60a5fa","3b82f6","2563eb","1d4ed8","1e40af","1e3a8a","172554"],
 "amber":  ["fffbeb","fef3c7","fde68a","fcd34d","fbbf24","f59e0b","d97706","b45309","92400e","78350f","451a03"],
 "orange": ["fff7ed","ffedd5","fed7aa","fdba74","fb923c","f97316","ea580c","c2410c","9a3412","7c2d12","431407"],
}
def rgbtuple(h): return (int(h[0:2],16),int(h[2:4],16),int(h[4:6],16))

def swap_ramp(text, target):
    src=RAMPS["pink"]; tgt=RAMPS[target]
    if target=="pink": return text
    # replace longest/most-specific first is irrelevant here (distinct hex), do all 11
    for sh,th in zip(src,tgt):
        sr,tr=rgbtuple(sh),rgbtuple(th)
        # hex (lower + upper), with #
        text=text.replace("#"+sh, "#"+th).replace("#"+sh.upper(), "#"+th)
        # "R G B" space form (tailwind rgb(R G B/alpha))
        text=text.replace(f"{sr[0]} {sr[1]} {sr[2]}", f"{tr[0]} {tr[1]} {tr[2]}")
        # "R,G,B" and "R, G, B" comma forms (rgba())
        text=text.replace(f"{sr[0]},{sr[1]},{sr[2]}", f"{tr[0]},{tr[1]},{tr[2]}")
        text=text.replace(f"{sr[0]}, {sr[1]}, {sr[2]}", f"{tr[0]}, {tr[1]}, {tr[2]}")
    return text

# ---------- flower symbols (id kept as meiTulip so CSS + <use> stay unchanged) ----------
def rose(o,m,d,c):
    return f'''<symbol id="meiTulip" viewBox="0 0 64 72">
    <path d="M32 58 C32 48 32 42 32 33" fill="none" stroke="#5f9e6e" stroke-width="3" stroke-linecap="round"/>
    <path d="M32 48 C24 46 19 40 20 33 C28 35 33 41 32 48 Z" fill="#6fb97e"/>
    <defs><path id="ro" d="M32 33 C16 32 11 17 21 9 C27 4 37 4 43 9 C53 17 48 32 32 33 Z"/><path id="rm" d="M32 30 C21 29 17 18 24 12 C28 8 36 8 40 12 C47 18 43 29 32 30 Z"/><path id="ri" d="M32 27 C24 26 21 19 26 14 C29 11 35 11 38 14 C43 19 40 26 32 27 Z"/></defs>
    <use href="#ro" fill="{o}" transform="rotate(0 32 29)"/><use href="#ro" fill="{o}" transform="rotate(51 32 29)"/><use href="#ro" fill="{o}" transform="rotate(102 32 29)"/><use href="#ro" fill="{o}" transform="rotate(153 32 29)"/><use href="#ro" fill="{o}" transform="rotate(204 32 29)"/><use href="#ro" fill="{o}" transform="rotate(255 32 29)"/><use href="#ro" fill="{o}" transform="rotate(306 32 29)"/>
    <use href="#rm" fill="{m}" transform="rotate(25 32 27)"/><use href="#rm" fill="{m}" transform="rotate(77 32 27)"/><use href="#rm" fill="{m}" transform="rotate(129 32 27)"/><use href="#rm" fill="{m}" transform="rotate(181 32 27)"/><use href="#rm" fill="{m}" transform="rotate(233 32 27)"/><use href="#rm" fill="{m}" transform="rotate(285 32 27)"/><use href="#rm" fill="{m}" transform="rotate(337 32 27)"/>
    <use href="#ri" fill="{d}" transform="rotate(0 32 24)"/><use href="#ri" fill="{d}" transform="rotate(60 32 24)"/><use href="#ri" fill="{d}" transform="rotate(120 32 24)"/><use href="#ri" fill="{d}" transform="rotate(180 32 24)"/><use href="#ri" fill="{d}" transform="rotate(240 32 24)"/><use href="#ri" fill="{d}" transform="rotate(300 32 24)"/>
    <circle cx="32" cy="22" r="5.5" fill="{c}"/>
    <path d="M32 18 C35.5 18 38 20.5 38 24 C38 27.5 34.5 29 31 28 C28.5 27 28 24 29 22" fill="none" stroke="{o}" stroke-width="1.8" stroke-linecap="round" opacity=".55"/>
  </symbol>'''

TULIP = '''<symbol id="meiTulip" viewBox="0 0 64 96">
    <path d="M32 90 C32 74 32 60 32 50" fill="none" stroke="#6fb97e" stroke-width="3.2" stroke-linecap="round"/>
    <path d="M32 74 C20 71 13 61 15 50 C26 53 33 63 32 74 Z" fill="#84c98f"/>
    <path d="M16 46 C13 35 16 25 22 23 C23 15 30 15 32 23 C34 15 41 15 42 23 C48 25 51 35 48 46 C40 53 24 53 16 46 Z" fill="#fb8ba6"/>
    <path d="M32 23 C30 15 24 16 23 24 C22 33 24 42 32 49 C40 42 42 33 41 24 C40 16 34 15 32 23 Z" fill="#f2637f"/>
  </symbol>'''

def _petals(cx,cy,tip,fill,n,off=0):
    p=f'<defs><path id="sp{off}" d="M{cx} {cy} C{cx-3} {cy-8} {cx-3} {tip+6} {cx} {tip} C{cx+3} {tip+6} {cx+3} {cy-8} {cx} {cy} Z"/></defs>'
    u="".join(f'<use href="#sp{off}" fill="{fill}" transform="rotate({int(off+360*i/n)} {cx} {cy})"/>' for i in range(n))
    return p+u
SUNFLOWER = ('<symbol id="meiTulip" viewBox="0 0 64 72">'
    '<path d="M32 58 C32 48 32 42 32 40" fill="none" stroke="#5f9e6e" stroke-width="3" stroke-linecap="round"/>'
    '<path d="M32 50 C24 48 19 42 20 35 C28 37 33 43 32 50 Z" fill="#6fb97e"/>'
    + _petals(32,30,3,"#f6b42a",12,0)
    + '<circle cx="32" cy="30" r="10.5" fill="#8a5a2b"/><circle cx="32" cy="30" r="10.5" fill="none" stroke="#6b4420" stroke-width="2"/>'
    + '</symbol>')

FORGETMENOT = ('<symbol id="meiTulip" viewBox="0 0 64 72">'
    '<defs><path id="fp" d="M0 0 C4 -5 11 -5 11 0 C11 5 4 5 0 0 Z"/></defs>'
    '<g transform="translate(24 20)">'
    + "".join(f'<use href="#fp" fill="#5b8fe0" transform="rotate({a})"/>' for a in (0,72,144,216,288))
    + '<circle r="2.4" fill="#f4d03f"/></g>'
    '<g transform="translate(42 30) scale(.85)">'
    + "".join(f'<use href="#fp" fill="#6f9fe8" transform="rotate({a})"/>' for a in (20,92,164,236,308))
    + '<circle r="2.4" fill="#f4d03f"/></g>'
    '<g transform="translate(30 40) scale(.9)">'
    + "".join(f'<use href="#fp" fill="#4f82d6" transform="rotate({a})"/>' for a in (40,112,184,256,328))
    + '<circle r="2.4" fill="#f4d03f"/></g>'
    '</symbol>')

FLOWERS = {
 "pink":   TULIP,
 "red":    rose("#e2566e","#cc2d49","#b01f3a","#7e1327"),
 "purple": rose("#bd73d8","#9d3fc4","#7e22ce","#581c87"),
 "orange": rose("#f0894a","#e2672a","#c6531d","#9a3d14"),
 "amber":  SUNFLOWER,
 "blue":   FORGETMENOT,
}

# ---------- denser, more-visible span layout (shared by every theme) ----------
SPANS = [
 # left,top,  s,  dx, r,  dur, del, fdur, fdel, op
 (3,62,1.3,30,-9,30,-4,19,-3,0.36),(8,20,0.9,40,7,34,-12,22,-8,0.30),
 (13,82,1.15,-24,5,26,-7,16,-11,0.33),(2,40,0.8,34,-12,32,-18,24,-5,0.28),
 (90,66,1.4,-32,10,31,-9,20,-14,0.37),(94,30,0.95,-28,-6,29,-3,18,-6,0.30),
 (85,84,1.1,26,8,27,-15,17,-9,0.33),(78,12,0.75,34,-10,33,-2,21,-7,0.27),
 (46,88,1.25,-20,4,28,-6,16,-13,0.35),(55,6,0.85,22,-8,34,-9,22,-16,0.29),
 (32,70,1.0,24,6,30,-11,19,-4,0.32),(66,74,1.2,-26,-7,31,-5,20,-12,0.34),
 (20,50,0.7,30,9,32,-14,23,-10,0.26),(72,46,0.9,-22,-5,29,-8,18,-15,0.30),
 (40,30,1.05,18,11,30,-10,17,-6,0.33),(60,58,0.8,-18,-9,33,-13,21,-8,0.28),
 (26,8,1.1,20,5,27,-7,16,-5,0.31),(50,78,0.95,-24,8,30,-16,19,-9,0.32),
]
def spans_html():
    out=[]
    for (l,t,s,dx,r,dur,dl,fd,fdl,op) in SPANS:
        out.append(f'  <span style="left:{l}%;top:{t}%;--s:{s};--dx:{dx}px;--r:{r}deg;--dur:{dur}s;--del:{dl}s;--fdur:{fd}s;--fdel:{fdl}s;--op:{op}"><svg><use href="#meiTulip"/></svg></span>')
    return "\n".join(out)

def flower_block(theme):
    return ('<div class="mei-tulips" aria-hidden="true">\n'
            '  <svg width="0" height="0" style="position:absolute" focusable="false">'+FLOWERS[theme]+'</svg>\n'
            + spans_html() + '\n</div>')

# locate the existing flower container in the base
k=BASE.find('<div class="mei-tulips"')
_last=[m.end() for m in re.finditer(r'#meiTulip"/></svg></span>', BASE) if m.end()>k and m.end()<k+6000]
close=BASE.find('</div>', max(_last))+6
CONTAINER_SPAN=(k,close)

# bump the flower size a touch more for visibility (shared CSS)
def css_bigger(text):
    return text.replace("width:calc(78px*var(--s,1))","width:calc(88px*var(--s,1))")

OUT = {  # theme -> output filename
 "pink":"index_openers_ilovechrissandra.html",
 "red":"index_openers_redrose.html",
 "purple":"index_openers_purplerose.html",
 "orange":"index_openers_orangerose.html",
 "amber":"index_openers_sunflower.html",
 "blue":"index_openers_bluebell.html",
}
for theme,fname in OUT.items():
    t = BASE[:CONTAINER_SPAN[0]] + flower_block(theme) + BASE[CONTAINER_SPAN[1]:]
    t = swap_ramp(t, theme)      # identity for pink
    t = css_bigger(t)
    (R/fname).write_text(t, encoding="utf-8")
    print(f"{theme:7s} -> {fname}  ({len(t)//1024}K)")
print("done")
