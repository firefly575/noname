import math, random, tkinter as tk
from tkinter import font as tf
txt = "111"
n = 30
w, h = 176, 40
mg = 28
def col(hu, sa, li):
    sa /= 100.0
    li /= 100.0
    c = (1 - abs(2 * li - 1)) * sa
    x = c * (1 - abs((hu / 60.0) % 2 - 1))
    m = li - c / 2
    if hu < 60:
        r, g, b = c, x, 0
    elif hu < 120:
        r, g, b = x, c, 0
    elif hu < 180:
        r, g, b = 0, c, x
    elif hu < 240:
        r, g, b = 0, x, c
    elif hu < 300:
        r, g, b = x, 0, c
    else:
        r, g, b = c, 0, x
    return "#%02X%02X%02X" % tuple(int(round((v + m) * 255)) for v in (r, g, b))
def heart(st=2400):
    pts = []
    for i in range(st + 1):
        t = 2 * math.pi * i / st
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((x, y))
    return pts
def even(pts, cnt):
    ls = [0.0]
    for i in range(1, len(pts)):
        ls.append(ls[-1] + math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]))
    tot = ls[-1]
    out = []
    for k in range(cnt):
        tar = tot * k / cnt
        lo, hi = 0, len(ls) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if ls[mid] < tar:
                lo = mid + 1
            else:
                hi = mid
        i = max(1, lo)
        seg = ls[i] - ls[i - 1]
        f = (tar - ls[i - 1]) / seg if seg else 0.0
        out.append((
            pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f,
            pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f,
        ))
    return out
def fonts(root, cnt):
    fam = set(tf.families(root))
    name = "SimSun" if "SimSun" in fam else ("宋体" if "宋体" in fam else "SimSun")
    combos = [
        (name, s, wt, sl)
        for s in range(9, 17)
        for wt in ("normal", "bold")
        for sl in ("roman", "italic")
    ]
    random.shuffle(combos)
    return combos[:cnt]
def main():
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()

    curve = heart()
    mnx = min(p[0] for p in curve)
    mxx = max(p[0] for p in curve)
    mny = min(p[1] for p in curve)
    mxy = max(p[1] for p in curve)
    sx, sy = mxx - mnx, mxy - mny
    sc = max(min((sw - 2 * mg - w) / sx, (sh - 2 * mg - h) / sy), 6.0)
    mx, my = (mnx + mxx) / 2, (mny + mxy) / 2
    cx, cy = sw / 2, sh / 2
    pts = even(curve, n)
    fns = fonts(root, n)
    wins = []
    def quit(e=None):
        try:
            root.destroy()
        except tk.TclError:
            pass

    for i, (hx, hy) in enumerate(pts):
        px = int(cx + (hx - mx) * sc - w / 2)
        py = int(cy - (hy - my) * sc - h / 2)
        hu = (i * 137.508 + random.uniform(-8, 8)) % 360
        fg = col(hu, random.randint(72, 95), random.randint(24, 40))
        bg = col(hu, random.randint(28, 52), random.randint(92, 97))

        win = tk.Toplevel(root, bg=bg)
        win.overrideredirect(True)
        win.attributes("-topmost", True)
        win.geometry("%dx%d+%d+%d" % (w, h, px, py))
        win.withdraw()

        lab = tk.Label(win, text=txt, font=fns[i], fg=fg, bg=bg, padx=4, pady=2)
        lab.pack(expand=True, fill="both")
        for wd in (win, lab):
            wd.bind("<Escape>", quit)
            wd.bind("<F10>", quit)
            wd.bind("<Button-3>", quit)
        wins.append(win)

    root.bind_all("<Escape>", quit)
    root.bind_all("<F10>", quit)

    # n久了现在终于花出来了
    for i, win in enumerate(wins):
        root.after(300 + i * 55, lambda q=win: q.deiconify())

    root.mainloop()


if __name__ == "__main__":
    main()
