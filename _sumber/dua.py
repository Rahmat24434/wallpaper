"""Wallpaper 2D (numpy). python3 dua.py <nama> <skala> <keluar.png>"""
import sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter as gf, map_coordinates as mc
S = 1.0; W = H = 0; X = Y = None; PI, TAU = math.pi, math.tau
def hx(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], 'f4') / 255
def ramp(t, L, P=None):
    P = np.linspace(0, 1, len(L)) if P is None else P; q = np.linspace(0, 1, 2048); T = np.stack([np.interp(q, P, [float(hx(c)[k]) ** 2.2 for c in L]) for k in range(3)], -1) ** (1 / 2.2); return T.astype('f4')[(np.clip(t, 0, 1) * 2047).astype('i4')]
def up(a, w=None, h=None): return np.asarray(Image.fromarray(a.astype('f4')).resize((w or W, h or H), Image.BICUBIC))
def fbm(nx, ny, o=5, b=1, k=.5):
    r = np.random.default_rng(b); t = np.zeros((H, W), 'f4'); a = 1; s = 0
    for i in range(o): t += a * up(r.random((min(int(ny * 2 ** i) + 3, H), min(int(nx * 2 ** i) + 3, W)))); s += a; a *= k
    t /= s; return np.clip((t - .5) * 2.6 + .5, 0, 1)
def acak(P, nx, ny, o=5, b=1, k=.5):  # derau di koordinat yang dibengkokkan
    f = fbm(nx, ny, o, b, k); return mc(f, [np.clip(P[1], 0, 1) * (H - 1), np.clip(P[0], 0, 1) * (W - 1)], order=1, mode='reflect')
def cam(a, b, m): m = m[..., None] if getattr(m, 'ndim', 0) == 2 else m; return a * (1 - m) + b * m
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def raut(gambar, h0=0, h1=1, q=2):
    """Topeng halus dari gambar(D, w, tinggi) yang digambar q kali lebih besar."""
    y0, y1 = int(h0 * H), int(h1 * H); I = Image.new('L', (W * q, (y1 - y0) * q)); gambar(ImageDraw.Draw(I), W * q, H * q, y0 * q); M = np.zeros((H, W), 'f4'); M[y0:y1] = np.asarray(I.resize((W, y1 - y0), Image.LANCZOS), 'f4') / 255; return M
def bintang(img, n, b=1, atas=1.0, k=1.0):
    r = np.random.default_rng(b); L = np.zeros((H, W, 3), 'f4')
    for _ in range(n):
        x, y = r.integers(2, W - 3), int(r.random() ** 1.2 * atas * (H - 4)) + 2; s = r.random() ** 6; c = np.array([[1, 1, 1], [.75, .86, 1], [1, .88, .72]][int(r.integers(3))]); q = max(1, int((1 + 3.4 * s) * S)); L[max(0, y - q):y + q + 1, max(0, x - q):x + q + 1] += c * (.25 + .75 * s) * k * np.clip(1.25 - np.hypot(*np.mgrid[-q:q + 1, -q:q + 1]) / q, 0, 1)[..., None][:L[max(0, y - q):y + q + 1].shape[0], :L[:, max(0, x - q):x + q + 1].shape[1]]
    return img + L + .5 * np.stack([gf(L[..., c], 5 * S) for c in range(3)], -1) * 3
def butir(img, k=.012, b=5): return img + np.random.default_rng(b).normal(0, k, (H, W, 1)).astype('f4')
# ---------- warna mengalir ----------
def aura(L, T, bk=.5, gr=.013, b=1):
    n1, n2 = fbm(1.3, 1.6, 2, b), fbm(1.2, 1.8, 2, b + 7); x, y = X + bk * (n1 - .5), Y + bk * .5 * (n2 - .5); A = np.zeros((H, W, 3), 'f4'); w = np.zeros((H, W, 1), 'f4')
    for c, (a, d, r) in zip(L, T): g = np.exp(-(((x - a) ** 2 + ((y - d) * 2.2) ** 2) / r ** 2))[..., None] + 1e-5; A += g * hx(c) ** 2.2; w += g
    return butir((A / w) ** (1 / 2.2), gr)
def aura_senja(): return aura(['#ffe0a8', '#ff9d5c', '#ff5a6e', '#a8327e', '#3a1a5e', '#ffc27a'], [(.2, .05, .6), (.9, .22, .5), (.25, .42, .6), (.85, .62, .5), (.2, .95, .7), (.6, .3, .3)])
def aura_laut(): return aura(['#e6fff4', '#7fe6d4', '#1fa5c4', '#0f5aa8', '#0a1f55', '#3fd0b8'], [(.8, .02, .5), (.15, .2, .55), (.85, .42, .55), (.2, .62, .6), (.7, .98, .7), (.5, .3, .3)], b=4)
def aura_ungu(): return aura(['#ffd9ec', '#ff9fd0', '#b07aff', '#5f5cff', '#1c1a5e', '#8fd0ff'], [(.1, .04, .5), (.9, .2, .5), (.2, .4, .55), (.9, .6, .55), (.3, .98, .7), (.95, .9, .35)], b=9)
def aura_hijau(): return aura(['#f6ffd6', '#c9f07a', '#5fcf6a', '#12805a', '#07352f', '#ffe98a'], [(.85, .03, .5), (.15, .2, .5), (.8, .42, .55), (.2, .64, .55), (.75, .97, .7), (.55, .25, .3)], b=13)
def fajar_gelap():
    n = fbm(1.2, 2, 3, 3); d = np.hypot((X - .5) * .9, (Y - 1.12) * 2.0 + .10 * (n - .5)); t = np.clip(1.25 - d * 1.35, 0, 1) ** 1.6; return butir(ramp(t, ['#000000', '#05040f', '#241052', '#a0246e', '#ff6a3d', '#ffd27a', '#fff4da'], [0, .08, .25, .5, .72, .88, 1]), .008)
def kaca_garis():
    n = 15; f = X * n; q = f - np.floor(f) - .5; x = (np.floor(f) + .5) / n + q * -.55 / n * 5.5; y = Y; d = lambda a, b, r: np.exp(-(((x - a) ** 2 + ((y - b) * 2.22) ** 2) / r ** 2) ** 1.6)[..., None]; I = np.broadcast_to(hx('#12122e'), (H, W, 3)).copy()
    for c, a, b, r in (('#5b3df5', .25, .22, .55), ('#ff4f8b', .75, .42, .50), ('#ff9d3d', .30, .64, .46), ('#2fc4e0', .85, .84, .5)): I = cam(I, hx(c), d(a, b, r))
    sh = np.abs(q) * 2; I = I * (1.06 - .42 * sh ** 3)[..., None] + (np.exp(-((q + .30) / .045) ** 2) * .12)[..., None]; return butir(I, .012)
# ---------- langit ----------
def nebula():
    a, b = fbm(2, 4, 5, 3), fbm(2, 4, 5, 8); P = (X + .22 * (a - .5), Y + .10 * (b - .5)); n = acak(P, 2.4, 5, 7, 5, .55); m = acak(P, 3, 6, 7, 11, .55); g = np.exp(-((X - .5 + .35 * (Y - .5)) / .42) ** 2); I = ramp(np.clip(n * g * .95 - .16, 0, 1), ['#05040f', '#1c1048', '#5a1f86', '#d0407f', '#ff9d6b', '#ffe8c0']); I = I + ramp(np.clip(m * 1.15 - .60, 0, 1), ['#000000', '#06305e', '#1f9ac0', '#7fd8e0']) * .6; k = ss(.52, .8, acak(P, 5, 10, 6, 21)) * .8 * g; I = I * (1 - k[..., None] * .85); return bintang(I, 2600, 2)
def aurora():
    I = ramp(Y / .72, ['#02040f', '#06123a', '#0b2f4a', '#12505a'])[:]; I = bintang(I, 1300, 4, .6); n = fbm(3, 1.2, 4, 6)
    for k, (y0, a, c1, c2, h, sd) in enumerate(((.36, .10, '#3dffa0', '#2f6bff', .26, 2), (.44, .07, '#7affc0', '#a04dff', .20, 5), (.30, .08, '#2fe0c0', '#ff5fb0', .22, 9))):
        r = np.random.default_rng(sd); x = X[0] * 6; c = y0 + a * (np.sin(x * .8 + r.random() * 6) + .5 * np.sin(x * 1.9 + r.random() * 6)) * .8; v = up(r.random((1, 260)), W, 1)[0] * .6 + up(r.random((1, 60)), W, 1)[0] * .6; d = (c[None] - Y) / (h * (.55 + .6 * v[None])); g = np.where(d > 0, np.exp(-d * 2.3), np.exp(-(d / .06) ** 2)) * (.35 + .8 * v[None]) * np.clip(np.sin(X * PI) * .6 + .5, 0, 1); I = I + (ramp(np.clip(d * .9, 0, 1), [c1, c1, c2]) * g[..., None]) * .85
    hz = .665
    def gn(b, a, y, ox): r = np.random.default_rng(b); x = np.linspace(0, 1, W); t = sum(np.interp(x, np.linspace(0, 1, 3 * 2 ** k + 2), r.random(3 * 2 ** k + 2)) * .5 ** k for k in range(8)); return y - a * (t - t.min()) / (t.max() - t.min())
    for b, a, y, c in ((3, .10, hz, '#0a2438'), (8, .055, hz, '#04101c')): m = ss(-1.5 / H, 1.5 / H, Y - gn(b, a, y, 0)[None]) * (Y < hz + .002); I = cam(I, hx(c), m)
    h0 = int(hz * H); n = H - h0; rr = fbm(3, 90, 3, 9); yy = np.clip(h0 - (np.arange(n)[:, None] * .95 + (rr[h0:] - .5) * 60 * S * (np.arange(n)[:, None] / n + .1)), 0, h0 - 1).astype(int); I[h0:] = I[yy, np.arange(W)[None]] * (.72 - .5 * np.linspace(0, 1, n)[:, None, None]) + hx('#04121c') * .3; return butir(I, .006)
def bima_sakti():
    a = fbm(2, 4, 5, 3); u = (X - .52) * math.cos(.42) + (Y - .4) * 2.22 * math.sin(.42) * -1; v = u + .10 * (a - .5); g = np.exp(-(v / .20) ** 2); n = acak((X + .1 * a, Y), 4, 9, 7, 5, .6); d = ss(.45, .75, acak((X + .08 * a, Y), 5, 11, 7, 15, .6)) * np.exp(-((v + .02) / .09) ** 2); I = ramp(Y, ['#04061a', '#0a1230', '#1c2450', '#4a3a6a', '#c9785a'], [0, .3, .55, .72, .86]); I = I + ramp(np.clip(g * (.25 + .9 * n), 0, 1), ['#000000', '#2a2a5e', '#8a6a9a', '#f0c8b0', '#fff4e4']) * .8; I = I * (1 - .8 * d[..., None]); I = bintang(I, 5200, 3, .8); x = X[0]
    r = np.random.default_rng(4); h = .815 - .03 * np.sin(x * 3 + 1) - .012 * np.sin(x * 9); m = ss(-1.5 / H, 1.5 / H, Y - h[None]); 
    def ph(D, w, hh, y0):
        for tx, s in ((.70, 1.0), (.17, .42)):
            by = (np.interp(tx, x, h) + .01) * hh - y0; q = lambda a, b: (tx * w + a * s * w, by + b * s * w); D.polygon([q(-.018, 0), q(.018, 0), q(.010, -.36), q(-.008, -.36)], fill=255)
            for _ in range(26):
                a = r.uniform(-2.7, -.44); L = r.uniform(.16, .34); p = q(0, -.30 - .04 * r.random()); e = q(math.cos(a) * L, -.32 + math.sin(a) * L * .62); D.line([p, e], fill=255, width=max(1, int(.006 * s * w)))
                for _ in range(46): z = .045 * s * w * r.random() ** .5; b = r.random() * TAU; o = .10 * s * w * r.random() ** .5; c = r.random() * TAU; D.ellipse((e[0] + o * math.cos(c) - z * .3, e[1] + o * .6 * math.sin(c) - z * .22, e[0] + o * math.cos(c) + z * .3, e[1] + o * .6 * math.sin(c) + z * .22), fill=255)
    m = np.maximum(m, raut(ph, .5, .9)); return butir(cam(I, hx('#05060f'), m), .006)
def lubang_hitam():
    x, y = (X - .5) * 2.0, (Y - .47) * 2.0 * H / W; c, s = math.cos(-.32), math.sin(-.32); x, y = x * c - y * s, x * s + y * c; r = np.hypot(x, y); I = np.zeros((H, W, 3), 'f4'); L = lambda t: ramp(np.clip(t, 0, 1), ['#000000', '#3a0c06', '#c4400f', '#ff9d3d', '#ffe6b0', '#ffffff']); n = lambda R, a: .72 + .28 * np.sin(R * 46 + 3 * np.sin(a * 2 + R * 5)) * np.sin(R * 19 + a)
    e = np.hypot(x, y / .16); a = np.arctan2(y / .16, x); D = np.exp(-((e - .92) / .30) ** 2) * (e > .52) * n(e, a) * (1 + .62 * np.clip(-x / (e + .01), -1, 1)); rs = np.hypot(x, y * .97 + .02); hl = np.exp(-((rs - .47) / .075) ** 2) * n(rs * 2, np.arctan2(y, x)) * (1 - .35 * (y > 0)) * (1 - .45 * x / (r + .1)); ph = np.exp(-((r - .365) / .010) ** 2) * .9; T = hl * .85 + ph; T = np.where(r < .35, 0, T); T = np.maximum(T, D * np.where((y < 0) & (r < .36), 0, 1)); I = L(T); gl = sum(gf(T, q * S) * k for q, k in ((30, .5), (110, .45), (300, .5))); I = I + ramp(np.clip(gl, 0, 1), ['#000000', '#7a2408', '#ff8a3d', '#ffd9a0']) * .55 * (r > .34)[..., None]; B = bintang(np.zeros((H, W, 3), 'f4'), 1500, 7); return I + B * np.clip((r - .7) / .3, 0, 1)[..., None]
def gerhana():
    x, y = (X - .5) * 2, (Y - .40) * 2 * H / W; r = np.hypot(x, y); a = np.arctan2(y, x); q = sum(np.sin(a * f + p) * k for f, p, k in ((2, .4, .5), (3, 1, .3), (7, 2, .22), (17, 4, .14), (41, 1, .08), (90, 3, .05))); R = .52; d = np.clip(r - R, 0, 9); T = np.exp(-d / (.13 + .06 * q)) * .85 + np.exp(-d / .022) * .8; T = np.where(r < R, 0, T) * ss(R - .003, R + .003, r); I = ramp(np.clip(T * .72, 0, 1), ['#000000', '#0b1230', '#5a6fb0', '#dfe8ff', '#ffffff']); p = np.exp(-((a + .75) / .10) ** 2) * np.exp(-((r - R) / .02) ** 2); g = np.exp(-(np.hypot(x - R * .735, y + R * .68) / .06) ** 2) + .35 * np.exp(-np.hypot(x - R * .735, y + R * .68) / .16); I = I + g[..., None] * hx('#fff3e0') * (r > R - .02)[..., None] + p[..., None] * hx('#ff6a5a') * .4; return bintang(I, 420, 9) * np.where(r < R - .004, 0, 1)[..., None]
# ---------- alam 2D ----------
def lekuk(b, n, kasar=.5, o=7): r = np.random.default_rng(b); x = np.linspace(0, 1, W); t = np.zeros(W); a = 1; [(t.__iadd__(a * np.interp(x, np.linspace(0, 1, n * 2 ** k + 2), r.random(n * 2 ** k + 2)))) for k in range(0)]; 
def bukit(b, n, o=6, k=.5):
    r = np.random.default_rng(b); x = np.linspace(0, 1, W); t = np.zeros(W); a = 1; s = 0
    for i in range(o): m = n * 2 ** i + 2; p = r.random(m); u = x * (m - 1); j = np.minimum(u.astype(int), m - 2); f = u - j; f = f * f * (3 - 2 * f); t += a * (p[j] * (1 - f) + p[j + 1] * f); s += a; a *= k
    return (t - t.min()) / (t.max() - t.min())
def nyiur(D, x, y, L, a, r, w):
    P = [(x, y)]; b = a
    for i in range(26): b += .016 * (1 if a > -PI / 2 else -1) * -1; P.append((P[-1][0] + math.cos(b) * L / 26, P[-1][1] + math.sin(b) * L / 26))
    for i in range(26): z = w * (1.15 - .6 * i / 26); D.line([P[i], P[i + 1]], fill=255, width=max(2, int(z))); D.ellipse((P[i][0] - z / 2, P[i][1] - z / 2, P[i][0] + z / 2, P[i][1] + z / 2), fill=255)
    tx, ty = P[-1]; [D.ellipse((tx + q - w * .8, ty + w * .4 - w * .8, tx + q + w * .8, ty + w * .4 + w * .8), fill=255) for q in (-w, 0, w * .9)]
    for k in range(9):
        e = -PI / 2 + (k - 4) * .52 + r.uniform(-.1, .1); l = L * r.uniform(.40, .52); px, py, q = tx, ty, e; N = 54
        for i in range(N):
            t = i / N; q += (.030 if math.cos(e) >= 0 else -.030) * (.3 + .75 * t); nx, ny = px + math.cos(q) * l / N, py + math.sin(q) * l / N; D.line([(px, py), (nx, ny)], fill=255, width=max(2, int(w * .22 * (1 - t) + 2))); m = l * .19 * math.sin(PI * min(1, t * .9 + .1)) ** .7
            for sg in (-1, 1): c = q + sg * (1.15 - .35 * t); ex, ey = nx + math.cos(c) * m, ny + math.sin(c) * m + m * .22; z = l * .0085; D.polygon([(nx - z, ny), (nx + z, ny), (ex, ey)], fill=255)
            px, py = nx, ny
def pantai():
    hz = .60; sx, sy = .60, .50; I = ramp(Y / hz, ['#1b1f5e', '#5a3a8f', '#d0588a', '#ff8f6b', '#ffcf8a']); d = np.hypot(X - sx, (Y - sy) * H / W); I = I + np.exp(-(d / .42) ** 2)[..., None] * hx('#ff9d5c') * .30; c = ss(.52, .8, fbm(2.4, 26, 5, 6)) * np.exp(-((Y - .40) / .12) ** 2); I = cam(I, hx('#ffb0a0'), c * .55); I = cam(I, hx('#fff0c8'), ss(.128 + 2 / W, .128 - 2 / W, d)); x = X[0]; m = ss(-1.5 / H, 1.5 / H, Y - (hz - .035 * bukit(6, 3) * ss(.55, 0, x))[None]); I = cam(I, hx('#8f4a80'), m * .9); h0 = int(hz * H); n = H - h0; v = np.linspace(0, 1, n)[:, None]; rp = up(np.random.default_rng(5).random((90, 14)), W, n) - .5; per = 1 / (v + .06); w = np.sin(per * 26 + rp * 9) * .5 + np.sin(per * 61 + X[:n] * 5 + rp * 14) * .5; yy = np.clip(h0 - 2 - (v * n * .9 + w * 26 * S * (v + .15)), 0, h0 - 1).astype(int); A = I[yy, np.arange(W)[None]] * (.96 - .35 * v[..., None]); g = np.exp(-((X[:n] - sx) / (.10 + .16 * v)) ** 2) * ss(.15, .9, w); A = A + g[..., None] * hx('#ffd28a') * .55; I[h0:] = A; f = .865 + .018 * np.sin(x * 5 + 1) + .05 * x; bs = np.exp(-np.abs(Y - f[None] + .004 * (fbm(9, 60, 3, 4) - .5) * 4) / .0045); ps = ss(-.004, .004, Y - f[None]); I = cam(I, ramp((Y - .86) / .14, ['#a05a6a', '#5a2f52', '#2a1838']), ps); I = I + bs[..., None] * hx('#ffe0c8') * .55; r = np.random.default_rng(3)
    M = raut(lambda D, w, h, y: (nyiur(D, .05 * w, .93 * h, .95 * w, -1.18, r, .030 * w), nyiur(D, .16 * w, .92 * h, .66 * w, -1.02, r, .022 * w))); return butir(cam(I, ramp(Y, ['#2a1440', '#1a0c2a']), M), .007)
def kota_senja():
    hz = .70; I = ramp(Y / hz, ['#12164a', '#3f2f86', '#a8458f', '#ff7a6b', '#ffc27a']); d = np.hypot(X - .32, (Y - .52) * H / W); I = cam(I, hx('#fff0cf'), ss(.15 + 2 / W, .15 - 2 / W, d)); I = I + np.exp(-(d / .4) ** 2)[..., None] * hx('#ff9d6b') * .3; r = np.random.default_rng(8); LT = np.zeros((H, W, 3), 'f4')
    for k, (c, hh, wd) in enumerate((('#d0607f', .13, .05), ('#8f3f80', .20, .07), ('#4a2368', .25, .09), ('#1b1040', .20, .12))):
        B = []; x = -.03
        while x < 1.03: w = r.uniform(.5, 1.2) * wd; B.append((x, x + w * .95, hz - hh * r.uniform(.35, 1), int(r.integers(5)))); x += w
        def g(D, w, h, y0):
            for a, b, t, j in B:
                D.rectangle((a * w, t * h - y0, b * w, h), fill=255); m = (a + b) / 2 * w; q = (b - a) * w
                if j == 0: D.polygon([(a * w, t * h - y0), (b * w, t * h - y0), (m, t * h - y0 - q * .6)], fill=255)
                if j == 1: D.rectangle((m - q * .22, t * h - y0 - q * .35, m + q * .22, t * h), fill=255); D.line((m, t * h - y0, m, t * h - y0 - q * 1.3), fill=255, width=max(2, int(q * .04)))
                if j == 2: D.pieslice((a * w, t * h - y0 - q * .5, b * w, t * h - y0 + q * .5), 180, 360, fill=255)
        M = raut(g, .3, .75) * (Y < hz); LT *= (1 - M[..., None]); I = cam(I, cam(hx(c), hx('#ffb08a'), (1 - k / 3) * .35 * np.ones(1)), M)
        if k >= 2:
            for a, b, t, j in B:
                n = max(2, int((b - a) / .012)); yy = t + .012
                while yy < hz - .006:
                    for i in range(n):
                        if r.random() < .42: xa = a + (i + .28) * (b - a) / n; s = (slice(int(yy * H), int((yy + .0042) * H)), slice(max(0, int(xa * W)), max(0, int((xa + (b - a) / n * .5) * W)))); LT[s] = hx(['#ffd98a', '#ffb36b', '#fff0cf'][int(r.integers(3))]) * r.uniform(.5, 1)
                    yy += .0092
            LT *= (1 - 0 * M[..., None]) if k == 3 else 1
    I = np.maximum(I, LT) + np.stack([gf(LT[..., c], 9 * S) for c in range(3)], -1) * .8; h0 = int(hz * H); n = H - h0; v = np.linspace(0, 1, n)[:, None]; rp = up(r.random((130, 9)), W, n) - .5; yy = np.clip(h0 - 1 - (v * n * .98 + rp * 70 * S * (v + .12)), 0, h0 - 1).astype(int); xx = np.clip(np.arange(W)[None] + (rp * 26 * S * (1 + v * 2)), 0, W - 1).astype(int); I[h0:] = I[yy, xx] * (.80 - .42 * v[..., None]) + hx('#1b1040') * .12; return butir(I, .006)
def enggang():
    I = ramp(Y, ['#ff8a4d', '#ffab5c', '#ffd08a', '#ffe6bd', '#e8a878']); d = np.hypot(X - .5, (Y - .36) * H / W); I = cam(I, ramp((Y - .2) / .32, ['#ff5a3d', '#ff8a4d', '#ffc27a']), ss(.40 + 2 / W, .40 - 2 / W, d)); r = np.random.default_rng(6)
    for k, (y, a, c, tr) in enumerate(((.60, .07, '#e08a6a', 0), (.67, .06, '#a8586a', 1), (.75, .05, '#5f3060', 1), (.85, .05, '#2a1840', 1))):
        t = y - a * bukit(9 + k * 4, 2 + k); q = .010 + .012 * k; hj = raut(lambda D, w, h, y0: [D.ellipse(((i - q * z) * w, (t[min(W - 1, int(max(0, i) * W))]) * h - y0 - q * z * w * 1.0, (i + q * z) * w, (t[min(W - 1, int(max(0, i) * W))]) * h - y0 + q * z * w * 2), fill=255) for i in np.arange(0, 1, q * .5) for z in (r.uniform(.6, 2.2),)], .45, .95) if tr else 0; m = np.maximum(ss(-1.5 / H, 1.5 / H, Y - t[None]), hj); I = cam(I, hx(c), m); mist = np.exp(-((Y - y - .05) / .03) ** 2) * .35 * (1 - k * .2); I = cam(I, hx('#ffcf9d'), mist * m)
    def br(D, w, h, y0, cx=.50, cy=.375, s=.62):
        P = lambda L: [((cx + a * s) * w, cy * h - y0 + b * s * w) for a, b in L]; f = lambda L: D.polygon(P(L), fill=255); f([(-.30, .03), (-.12, -.055), (.10, -.07), (.24, -.05), (.34, -.075), (.42, -.06), (.44, -.02), (.40, .02), (.28, .04), (.10, .075), (-.12, .075)]); f([(.40, -.055), (.52, -.045), (.63, .0), (.69, .06), (.58, .025), (.42, .015)]); f([(.37, -.07), (.40, -.125), (.50, -.135), (.57, -.10), (.545, -.085), (.47, -.075), (.45, -.045)]); f([(-.28, .0), (-.72, .02), (-.78, .06), (-.72, .10), (-.30, .075)])
        for sg, bx, L, up_ in ((1, .06, .62, -1), (1, -.04, .50, -1)):
            N = 11
            for i in range(N): t = i / (N - 1); a = -2.05 + t * 1.05 if bx > 0 else -2.55 + t * .8; l = L * (.72 + .28 * math.sin(PI * (.25 + t * .6))); ex, ey = bx + math.cos(a) * l - .05, math.sin(a) * l; nx, ny = -math.sin(a) * .030, math.cos(a) * .030; f([(bx - .14 + t * .30, -.02), (bx - .04 + t * .24, -.02), (ex + nx, ey + ny), (ex + nx * .2 + math.cos(a) * .02, ey + ny * .2 + math.sin(a) * .02), (ex - nx, ey - ny)])
    M = raut(br, .1, .6); I = cam(I, hx('#1f1030'), M); w1 = ss(.0, 1, M) * np.exp(-((X - (.5 - .75 * .62 * 0 - .43)) / .035) ** 2) * (np.abs(Y - .378) < .03) ; I = cam(I, hx('#fff0dc'), w1); bl = raut(lambda D, w, h, y0: D.polygon([((.5 + a * .62) * w, .375 * h - y0 + b * .62 * w) for a, b in [(.40, -.055), (.52, -.045), (.63, .0), (.69, .06), (.58, .025), (.42, .015)]] , fill=255), .3, .45); I = cam(I, hx('#ffcf5c'), bl); ks = raut(lambda D, w, h, y0: D.polygon([((.5 + a * .62) * w, .375 * h - y0 + b * .62 * w) for a, b in [(.37, -.07), (.40, -.125), (.50, -.135), (.57, -.10), (.545, -.085), (.47, -.075), (.45, -.045)]], fill=255), .3, .45); return butir(cam(I, hx('#e2473f'), ks), .007)
def jendela_hujan():
    r = np.random.default_rng(5); I = ramp(Y, ['#0a1030', '#1a1a4a', '#3a2058', '#140f2c']); w = W // 2; h = H // 2; B = np.zeros((h, w, 3), 'f4'); yy, xx = np.mgrid[:h, :w].astype('f4')
    for _ in range(95): x, y = r.random() * w, (r.normal(.56, .17)) * h; q = r.uniform(.03, .105) * w; c = hx(['#ffb347', '#ff5a5f', '#ffd98a', '#4dc4ff', '#ff7ac0', '#8affc8', '#ff8a3d'][int(r.integers(7))]); y0, y1, x0, x1 = [int(v) for v in (max(0, y - q - 3), min(h, y + q + 3), max(0, x - q - 3), min(w, x + q + 3))]; d = np.hypot(xx[y0:y1, x0:x1] - x, yy[y0:y1, x0:x1] - y); B[y0:y1, x0:x1] += (ss(q + 1.5, q - 1.5, d) * (.55 + .45 * (d / q) ** 3) * r.uniform(.16, .5))[..., None] * c
    I = I + np.stack([up(gf(B[..., c], 1.5 * S)) for c in range(3)], -1); I = np.clip(I, 0, 1.2); hd = np.zeros((H, W), 'f4'); YY, XX = np.mgrid[:H, :W].astype('f4') if S < .3 else (None, None); T = np.zeros((H, W), 'f4')
    def tetes(x, y, q, e=1.25):
        a, b = max(0, int(y - q * e * 1.3 - 2)), min(H, int(y + q * e * 1.3 + 2)); c, d = max(0, int(x - q * 1.2 - 2)), min(W, int(x + q * 1.2 + 2))
        if a >= b or c >= d: return
        gy, gx = np.mgrid[a:b, c:d].astype('f4'); z = np.clip(1 - ((gx - x) / q) ** 2 - ((gy - y) / (q * e * np.where(gy < y, 1.25, .95))) ** 2, 0, 1) ** .5 * q; hd[a:b, c:d] = np.maximum(hd[a:b, c:d], z)
    for _ in range(3000): tetes(r.random() * W, r.random() * H, r.uniform(2.5, 9) * S * 1.6, r.uniform(1, 1.2))
    for _ in range(430): tetes(r.random() * W, r.random() * H, r.uniform(12, 34) * S, r.uniform(1.05, 1.35))
    for _ in range(26):
        x = r.random() * W; y = r.random() * H * .8; L = r.uniform(.10, .38) * H; q = r.uniform(24, 44) * S; n = int(L / (14 * S)); f = r.random() * 6
        for i in range(n): t = i / n; xs = x + 16 * S * math.sin(t * 9 + f) * t; (tetes(xs, y + L * t, q * (.20 + .20 * t) * r.uniform(.6, 1.3), 1.4) if r.random() < .72 else None)
        tetes(x + 16 * S * math.sin(9 + f), y + L, q, 1.35)
    hs = gf(hd, 1.0 * S); gy, gx = np.gradient(hs); m = ss(.5 * S, 2.5 * S, hs); k = 95 * S; yi = np.clip(np.arange(H)[:, None] - gy * k * 2.2, 0, H - 1); xi = np.clip(np.arange(W)[None] - gx * k * 2.2, 0, W - 1); Q = np.stack([mc(I[..., c], [yi, xi], order=1) for c in range(3)], -1); lt = np.clip(-gy * .55 - gx * .35, 0, 1) ** 2; Q = Q * (1.15 - .45 * np.clip(np.hypot(gx, gy) / 1.8, 0, 1))[..., None] + np.clip(lt - .22, 0, 1)[..., None] * .9; I = np.stack([gf(I[..., c], 7 * S) for c in range(3)], -1) * .82 + .03; return butir(cam(I, Q, m), .006)
def paus():
    I = ramp(Y, ['#050a26', '#0c1a4a', '#1f3a86', '#4a5fb8', '#8f8fd8']); n = fbm(2, 5, 6, 4); I = I + ramp(ss(.35, 1.1, n), ['#000000', '#3a2f86', '#c08be0']) * .55; I = bintang(I, 1700, 3); r = np.random.default_rng(2)
    A = [(-.92, .03), (-.80, -.12), (-.55, -.20), (-.20, -.215), (.15, -.16), (.42, -.08), (.62, -.045), (.78, -.13), (.93, -.24), (1.00, -.22), (.93, -.09), (.86, .0), (.95, .10), (.97, .17), (.88, .15), (.74, .055), (.60, .055), (.38, .11), (.10, .19), (-.25, .235), (-.60, .20), (-.84, .13)]
    from scipy.interpolate import splprep, splev; f, _ = splprep(np.array(A + A[:1]).T, s=0, per=True); V = np.stack(splev(np.linspace(0, 1, 500), f), -1); s, cx, cy, ro = .43, .50, .44, -.42; R = lambda P: [((cx * 1 + (a * math.cos(ro) - b * math.sin(ro)) * s), (a * math.sin(ro) + b * math.cos(ro)) * s) for a, b in P]; dr = lambda P: (lambda D, w, h, y0: D.polygon([(x * w, cy * h - y0 + y * w) for x, y in R(P)], fill=255)); M = raut(dr(V), .2, .7); g, _ = splprep(np.array([(-.42, .16), (-.30, .32), (-.10, .46), (.06, .50), (.02, .36), (-.12, .20), (-.42, .16)]).T, s=0, per=True); F = raut(dr(np.stack(splev(np.linspace(0, 1, 200), g), -1)), .2, .7); u = ((X - cx) * math.cos(ro) + (Y - cy) * H / W * math.sin(ro)) / s; v = (-(X - cx) * math.sin(ro) + (Y - cy) * H / W * math.cos(ro)) / s; C = ramp(np.clip((v + .22) / .46, 0, 1), ['#2a4aa8', '#16296e', '#0e1a4a', '#7a9ae8']); al = ss(.05, .09, v) * ss(.62, .2, u) * (.5 + .5 * np.sin(v * 230 - u * 9)); C = cam(C, hx('#c9dcff'), al * .65); st = bintang(np.zeros((H, W, 3), 'f4'), 6500, 8, 1, 1.1) * np.clip(1 - (v + .1) * 4, 0, 1)[..., None]; C = C + st + ramp(np.clip(fbm(4, 9, 5, 12) * 1.4 - .6, 0, 1), ['#000000', '#5a3fc0', '#ff9fd8']) * .55 * np.clip(1 - (v + .05) * 5, 0, 1)[..., None]; gl = gf(np.maximum(M, F), 34 * S); I = I + gl[..., None] * hx('#6f8bff') * .45 * (1 - M[..., None]); I = cam(I, C, M); I = cam(I, ramp(np.clip((v - .1) * 2.2, 0, 1), ['#1f3a8f', '#5f86e0']) + st * .5, F); e = np.hypot(u + .66, v - .035); I = cam(I, hx('#050a20'), ss(.020, .014, e) * M); I = cam(I, hx('#ffffff'), ss(.007, .004, np.hypot(u + .665, v - .030)))
    for k in range(5): c = ss(.45, .75, fbm(2.2, 7, 6, 20 + k)) * np.exp(-((Y - (.80 + k * .05)) / .035) ** 2); I = cam(I, hx(['#8f8fd8', '#b0a0e8', '#d0b0f0', '#f0c0e8', '#ffd0e0'][k]), c * .75)
    return butir(I, .005)
# ---------- tekstur ----------
def tinta():
    a, b = fbm(1.5, 3, 4, 3), fbm(1.5, 3, 4, 8); P = (X + .55 * (a - .5), Y + .26 * (b - .5)); c, d = acak(P, 2, 4, 5, 5), acak(P, 2, 4, 5, 12); Q = (P[0] + .42 * (c - .5), P[1] + .2 * (d - .5)); n = acak(Q, 2, 4, 6, 15); I = ramp(n, ['#fff7ec', '#ffd9b8', '#ff9d7a', '#d94f7a', '#6a2f8f', '#1c2a6e', '#0a1238']); e = np.exp(-(np.abs(((n * 7) % 1) - .5) / .05) ** 2) * .16; return butir(I + e[..., None], .010)
def marmer():
    a, b = fbm(1.6, 3.2, 5, 3), fbm(1.6, 3.2, 5, 8); P = (X + .30 * (a - .5), Y + .16 * (b - .5)); n = acak(P, 2, 4, 6, 5); I = ramp(n, ['#f8f5f0', '#ece7e2', '#d3ced0', '#a8a6ae', '#efeae6']); v = np.zeros((H, W), 'f4')
    for k, (f, sd, w) in enumerate(((1.6, 31, .010), (2.6, 41, .006), (4.5, 51, .004))): m = acak(P, f, f * 2.2, 5, sd, .55); v = np.maximum(v, np.exp(-(np.abs(m - .5) / w) ** 1.2) * ss(.35, .6, fbm(2, 4, 3, sd + 3)))
    g = fbm(60, 130, 3, 9); I = I * (1 - .25 * gf(v, 8 * S))[..., None]; return butir(cam(I, ramp(.25 + .75 * g, ['#8a5a1f', '#d9a441', '#ffe6a0', '#fff8dc']), np.clip(v * 1.3, 0, 1)), .006)
def akik():
    a, b = fbm(2, 4, 5, 4), fbm(1.6, 3, 4, 9); d = np.hypot((X - .42) * 1.0 + .22 * (a - .5), (Y - .52) * 1.55 + .20 * (b - .5)); t = d * 1.5 + .05 * fbm(6, 13, 4, 7); r = np.random.default_rng(3); q = np.linspace(0, 1, 1024); K = np.interp(q, np.linspace(0, 1, 84), r.random(84)); L = ramp(np.clip(q * .9 + (K - .5) * .34, 0, 1), ['#fff6ea', '#ffc9a0', '#f0705a', '#a8284f', '#3f1f5e', '#123a6e', '#1fa0a8', '#0b2f4a']); I = L[(np.clip(t, 0, 1) * 1023).astype(int)]; e = np.exp(-((t - .085) / .008) ** 2); kr = ss(.085, .07, t); g = fbm(26, 58, 4, 5); I = cam(I, ramp(g, ['#fff0f0', '#ffd0dc', '#ffffff', '#e8a8c8']), kr); I = I + e[..., None] * .4; ln = np.abs(((t * 38) % 1) - .5); return butir(I * (1 - .10 * np.exp(-(ln / .06) ** 2))[..., None], .007)
def garis_angin():
    r = np.random.default_rng(6); q = 1.5 if S > .5 else 2; w, h = int(W * q), int(H * q); I = Image.new('RGB', (w, h), (13, 27, 42)); D = ImageDraw.Draw(I); L = ['#ffd166', '#ff7a5c', '#ef476f', '#06d6a0', '#4dc4ff', '#f4f1de', '#8a7bff']; f = lambda x, y: 1.1 * math.sin(x * 2.4 + y * 1.1 + .4) + .8 * math.cos(y * 2.9 - x * 1.6) + .5
    for i in range(1500):
        x, y = r.random() * 1.2 - .1, r.random() * 2.4 - .1; c = L[int((x * .6 + y * .8 + r.normal() * .18) * 3.2) % 7]; P = []; k = r.uniform(1.2, 4.2) * S * q * 1.6
        for _ in range(int(r.uniform(50, 170))): a = f(x, y); P.append((x * w, y * w)); x += math.cos(a) * .006; y += math.sin(a) * .006
        D.line(P, fill=c, width=max(1, int(k)), joint='curve')
        for e in (P[0], P[-1]): D.ellipse((e[0] - k / 2, e[1] - k / 2, e[0] + k / 2, e[1] + k / 2), fill=c)
    return butir(np.asarray(I.resize((W, H), Image.LANCZOS), 'f4') / 255, .006)
# ---------- grafis ----------
def retro():
    hz = .60; I = ramp(Y / hz, ['#0a0426', '#2a0a5e', '#8a1f8f', '#ff4f9a']); I = bintang(I, 700, 4, .45); d = np.hypot(X - .5, (Y - .46) * H / W); t = (Y - .46) * H / W; g = ((t + .34) * 13) % 1; pt = (t > -.02) & (g < np.clip((t + .06) * 1.55, 0, .8)); m = ss(.34 + 2 / W, .34 - 2 / W, d) * (1 - pt); I = I + np.exp(-(d / .42) ** 2.0)[..., None] * hx('#ff4fb0') * .35; I = cam(I, ramp((t + .34) / .68, ['#fff07a', '#ffb03d', '#ff4f7a', '#d62fa0']), m * (Y < hz)); x = X[0]
    for b, a, c, l in ((4, .055, '#3a1470', '#8a4dff'), (9, .035, '#1a0840', '#4dd0ff')): k = hz - a * bukit(b, 7, 3, .4) * (.35 + 1.3 * np.abs(x - .5)); q = Y - k[None]; I = cam(I, hx(c), ss(-1 / H, 1 / H, q) * (Y < hz)); I = I + (np.exp(-(q * H / (2.2 * S * 2)) ** 2) * (Y < hz))[..., None] * hx(l)
    v = np.clip((Y - hz) / (1 - hz), 1e-4, 1); z = 1 / v; gx = np.abs((((X - .5) * z * 1.15 * .9 * 2.2) % .2) - .1); gx = .1 - gx; wd = .0022 * z * .9 * 2; gz = np.abs(((z * 1.7 + .2) % 1) - .5); gz = .5 - gz; wz = .007 * z ** 1.5; L = np.clip(np.exp(-(gx / wd) ** 2) + np.exp(-(gz / wz) ** 2), 0, 1.2) * ss(0, .05, v); F = ramp(v, ['#5a1080', '#1a0640', '#0a0326']); F = F + L[..., None] * ramp(v, ['#ff7ad8', '#ff4fd0', '#4dd8ff']); F = F + gf(L, 14 * S)[..., None] * hx('#ff4fd0') * .5; I = np.where((Y >= hz)[..., None], F, I); return butir(I + np.exp(-np.abs(Y - hz) / .004)[..., None] * hx('#ff9fe0') * .7, .006)
def garis70():
    I = np.broadcast_to(hx('#f4e4c1'), (H, W, 3)).copy(); A = H / W; x, y = X, Y * A; L = ['#7a2e1f', '#c4502a', '#e8863a', '#f2b84b', '#4f8f86']; w = .060; e = 1.2 / W; r0 = .30; cx, cy = .5, 1.02
    d = np.hypot(x - cx, y - cy); dl = np.where(y > cy, np.abs(x - cx) , d); base = np.where((y > cy), np.abs(x - cx), d)
    for k, c in enumerate(L): R = r0 + (4 - k) * w; m = ss(R + e, R - e, base) * ss(R - w * .86 - e, R - w * .86 + e, base); I = cam(I, hx(c), m)
    m = ss(.215 + e, .215 - e, d); I = cam(I, hx('#e8863a'), m); g = fbm(300, 660, 2, 5); return butir(I * (.975 + .05 * g)[..., None], .014)
def bauhaus():
    r = np.random.default_rng(14); n = 5; I = np.zeros((H, W, 3), 'f4'); A = H / W; c = 1 / n; m = int(math.ceil(A / c)); L = ['#f2e8d5', '#e2483a', '#1f4e8c', '#f2b134', '#1b1b2a', '#3f9c8f', '#f5a6a0']; e = 1.2 / W * n; yo = Y * A; last = -1
    for i in range(n):
        for j in range(m):
            sx = slice(int(i * c * W), int((i + 1) * c * W) + 1); sy = slice(int(j * c * W), min(H, int((j + 1) * c * W) + 1)); u = X[sy, sx] / c - i; v = yo[sy, sx] / c - j
            if u.size == 0: continue
            a, b, d = r.choice(7, 3, replace=False); k = int(r.integers(9)); q = int(r.integers(4)); u, v = [(u, v), (v, 1 - u), (1 - u, 1 - v), (1 - v, u)][q]; h = np.hypot; T = np.broadcast_to(hx(L[a]), u.shape + (3,)).copy(); f = lambda z: ss(e, -e, z)
            if k == 0: T = cam(T, hx(L[b]), f(h(u, v) - 1)); T = cam(T, hx(L[d]), f(h(u, v) - .5))
            elif k == 1: T = cam(T, hx(L[b]), f(h(u - .5, v - .5) - .42)); T = cam(T, hx(L[d]), f(h(u - .5, v - .5) - .20))
            elif k == 2: T = cam(T, hx(L[b]), f((u - v) * .7))
            elif k == 3: T = cam(T, hx(L[b]), f(np.maximum(h(u - .5, v) - .5, 0) + (h(u - .5, v) > .5) * 1)); T = cam(T, hx(L[d]), f(h(u - .5, v - 1) - .5))
            elif k == 4: T = cam(T, hx(L[b]), f(np.abs(((v * 4) % 1) - .5) - .25))
            elif k == 5: [None]; T = cam(T, hx(L[b]), f(h(u, v) - 1)); T = cam(T, hx(L[a]), f(h(u, v) - .75)); T = cam(T, hx(L[d]), f(h(u, v) - .5)); T = cam(T, hx(L[a]), f(h(u, v) - .25))
            elif k == 6: T = cam(T, hx(L[b]), f(h(((u * 3) % 1) - .5, ((v * 3) % 1) - .5) - .30))
            elif k == 7: T = cam(T, hx(L[b]), f(np.maximum(h(u, v) - 1, 1 - h(u - 1, v - 1)) * -1 if False else np.maximum(h(u, v) - 1, h(u - 1, v - 1) - 1)))
            else: T = cam(T, hx(L[b]), f(np.abs(u - .5) + np.abs(v - .5) - .5)); T = cam(T, hx(L[d]), f(np.abs(u - .5) + np.abs(v - .5) - .24))
            I[sy, sx] = T
    return butir(I * (.975 + .05 * fbm(260, 570, 2, 5))[..., None], .012)
def kain(I, b=3): t = fbm(3, 6, 5, b); u = .5 + .5 * np.sin(X * W / (2.6 * S * 2)) * np.sin(Y * H / (2.6 * S * 2)); return butir(I * (.90 + .16 * t)[..., None] * (.975 + .04 * u)[..., None], .010)
def lebur(d, w, b): return ss(w * 1.0, -w * .4, d + w * 1.6 * (fbm(60, 130, 4, b) - .5))  # tepi celupan yang merembes
def sasir_ombak():
    A = H / W; y = Y * A; n = fbm(5, 11, 4, 4); I = ramp(np.clip(Y + .12 * (n - .5), 0, 1), ['#3b0f5e', '#8a1f8f', '#e0357f', '#ff7a3d', '#ffc13d']); p = .26
    for k in range(-1, 12): c = (k + .5) * p; w = c + .055 * np.sin(X * TAU * 2.5 + k * PI) ; [I.__setitem__(slice(None), cam(I, hx('#fff4e0'), lebur(np.abs(y - w - o) - t, .0075, 20 + k) * .95)) for o, t in ((-.030, .010), (0, .004), (.030, .010))]; q = ((X * 2.5 + .25 + (k % 2) * .5) % 1) - .5; I = cam(I, hx('#fff4e0'), lebur(np.hypot(q / 2.5, y - c - .13) - .022, .007, 40 + k) * .95); I = cam(I, hx('#7a1f6e'), lebur(np.hypot(q / 2.5, y - c - .13) - .010, .006, 60 + k))
    return kain(I)
def sasir_haruan():
    A = H / W; y = Y * A; n = fbm(5, 11, 4, 9); L = ['#0f4f4a', '#0a7a6a', '#d9b33d', '#0f4f4a', '#12405e']; p = .30; I = np.zeros((H, W, 3), 'f4')
    for k in range(9): I = cam(I, hx(L[k % 5]), ss(-.004, .004, y - k * p + .012 * (n - .5) * 4)) if k else np.broadcast_to(hx(L[0]), (H, W, 3)).copy()
    for k in range(9):
        z = np.abs(((X * 9 + (k % 2) * .5) % 1) - .5) * 2; I = cam(I, hx('#fff6e4'), lebur(np.abs(y - k * p - .048 * (z - .5)) - .0075, .006, 20 + k)); I = cam(I, hx('#fff6e4'), lebur(np.abs(y - k * p - .040 - .048 * (z - .5)) - .003, .005, 30 + k) * .8); u = ((X * 4.5 + (k % 2) * .5) % 1) - .5; d = np.abs(u) / 4.5 * 1.3 + np.abs(y - k * p - .165); I = cam(I, hx('#fff6e4'), lebur(np.abs(d - .062) - .0055, .005, 50 + k)); I = cam(I, hx('#ffcf5c'), lebur(d - .024, .006, 70 + k))
    return kain(I, 6)
def sasir_kambang():
    A = H / W; y = Y * A; n = fbm(4, 9, 4, 2); I = ramp(np.clip(.5 + .9 * (X - .5) + .3 * (Y - .5) + .25 * (n - .5), 0, 1), ['#0b2a6e', '#1f4fc0', '#5a35c4', '#b02f9a']); p = .335; r = np.random.default_rng(3)
    for j in range(9):
        for i in range(-1, 4):
            cx, cy = (i + (j % 2) * .5) * p, j * p * .86; sx = slice(max(0, int((cx - .2) * W)), max(0, min(W, int((cx + .2) * W)))); sy = slice(max(0, int((cy - .2) * W)), max(0, min(H, int((cy + .2) * W)))); u, v = X[sy, sx] - cx, y[sy, sx] - cy
            if u.size == 0: continue
            R, a = np.hypot(u, v), np.arctan2(v, u) + r.uniform(-.1, .1); nz = NB[sy, sx]; f = .088 + .032 * np.cos(a * 6); lb = lambda d, w: ss(w, -w * .4, d + w * 1.8 * (nz - .5)); T = I[sy, sx]; T = cam(T, hx('#fff3ea'), lb(np.abs(R - f) - .0065, .006)); T = cam(T, hx('#ff9fc8'), lb(np.abs(R - f * .62) - .004, .005) * .95); T = cam(T, hx('#ffd257'), lb(R - .020, .006)); k = np.abs(((a / TAU * 24) % 1) - .5); T = cam(T, hx('#fff3ea'), lb(np.hypot((k - 0) * R * .26 * 0 + (k) * .036, R - .142) - .0055, .004)); I[sy, sx] = T
    return kain(I, 8)
def tegel():
    A = H / W; y = Y * A; n = 4; c = 1 / n; u = np.abs(((X / c) % 1) - .5); v = np.abs(((y / c) % 1) - .5); e = 1.3 / W * n; f = lambda d: ss(e, -e, d); C = {k: hx(v2) for k, v2 in dict(k='#f3e6cf', m='#b23a34', h='#1f5a56', t='#23303f', o='#e0a03f').items()}; ck = ((np.floor(X / c) + np.floor(y / c)) % 2)[..., None]; I = np.broadcast_to(C['k'], (H, W, 3)).copy(); R, a = np.hypot(u, v), np.arctan2(v, u); rc = np.hypot(.5 - u, .5 - v); I = cam(I, C['h'], f(rc - .30)); I = cam(I, C['k'], f(rc - .255)); I = cam(I, C['m'], f(rc - .21)); I = cam(I, C['o'], f(rc - .10)); I = cam(I, C['t'], f(rc - .05)); p = .33 * np.abs(np.cos(2 * a)) ** .55 + .02; I = cam(I, C['t'], f(R - p - .028)); I = cam(I, C['m'], f(R - p)); I = cam(I, C['k'], f(R - p * .62)); d2 = .235 * np.abs(np.sin(2 * a)) ** .8; I = cam(I, C['h'], f(R - d2)); I = cam(I, C['o'], f(R - .07)); I = cam(I, C['k'], f(R - .032)); g = np.minimum(.5 - u, .5 - v); I = I * (1 - .30 * np.exp(-(g / (.0045)) ** 2))[..., None]; r = np.random.default_rng(4); sh = r.random((40, 9))[(np.floor(y / c).astype(int)) % 40, (np.floor(X / c).astype(int)) % 9]; I = I * (.93 + .10 * sh + .06 * (fbm(40, 90, 4, 7) - .5))[..., None]; return butir(I, .010)
def parang():
    A = H / W; y = Y * A; a = math.radians(45); u = (X * math.cos(a) + y * math.sin(a)); v = (-X * math.sin(a) + y * math.cos(a)); p = .27; k = np.floor(v / p); t = (v / p) % 1; s = u / .155 + k * .5; w = s + .33 * np.sin((t - .5) * PI * 1.25) * 1.5; q = (w % 1); e = 1.4 / W / .155; f = lambda d, z=1: ss(e * z, -e * z, d); I = ramp(np.clip(Y, 0, 1), ['#1a0b2e', '#2a1038', '#120a24']).copy(); G = ramp((u * .32 + .1) % 1, ['#ff5a7a', '#ff9d5c', '#ffd27a', '#ff9d5c', '#ff5a7a']); b = (t > .10) & (t < .90); m = f(np.abs(q - .5) - .34 * np.maximum(np.sin(np.clip((t - .10) / .80, 0, 1) * PI), 0) ** .45) * b; n = f(np.abs(q - .5) - .22 * np.maximum(np.sin(np.clip((t - .16) / .68, 0, 1) * PI), 0) ** .5) * (t > .16) * (t < .84); I = cam(I, G, m); I = cam(I, hx('#1f0f36'), n); hd = f(np.hypot((q - .5) * .155 / .155, (t - .30) * p / .155) - .085); I = cam(I, hx('#ffe6b0'), hd * m); l = f(np.abs(q - .5 - .02) - .028) * (t > .42) * (t < .76); I = cam(I, G, l); ml = np.abs((((u / .075) % 1) - .5)) * .075 + np.abs(((t + .5) % 1) - .5) * p; I = cam(I, hx('#ffd98a'), ss(1.6 / W, -1.6 / W, ml - .020)); return butir(I + gf(m - n, 26 * S)[..., None] * hx('#ff6a7a') * .16, .007)
def kembang_api():
    I = ramp(Y, ['#03040f', '#0a1030', '#1c1a4e', '#4a2a62', '#7a3f5e']); r = np.random.default_rng(12); q = 2; F = Image.new('RGB', (W, H)); D = ImageDraw.Draw(F); A = np.zeros((H, W, 3), 'f4')
    for x, y, R, c1, c2, n in ((.50, .27, .44, '#ffe0a0', '#ff8a3d', 130), (.17, .13, .27, '#a8f0ff', '#3f8bff', 90), (.86, .12, .25, '#ffc0e0', '#ff3d8f', 90), (.14, .43, .24, '#d8ffb0', '#3fe08a', 80), (.86, .44, .26, '#e8c8ff', '#8a4dff', 80), (.48, .055, .15, '#fff4d0', '#ffc13d', 60)):
        F = Image.new('L', (W, H)); T = Image.new('F', (W, H)); D = ImageDraw.Draw(F)
        for i in range(n):
            a = r.random() * TAU; u = r.uniform(-1, 1); l = R * W * math.sqrt(1 - u * u * .9) * r.uniform(.86, 1.06); P = []
            for k in range(41): t = k / 40; d = l * (1 - (1 - t) ** 2.1); P.append((x * W + math.cos(a) * d, y * H + math.sin(a) * d + .11 * R * W * t * t))
            for k in range(6, 40): t = k / 40; D.line([P[k], P[k + 1]], fill=int(235 * t ** 1.5), width=max(1, int((1 + 3.4 * t) * S)))
            e = P[-1]; z = r.uniform(3, 6.5) * S; D.ellipse((e[0] - z, e[1] - z, e[0] + z, e[1] + z), fill=255)
        m = np.asarray(F, 'f4') / 255; d = np.hypot(X - x, (Y - y) * H / W) / R; g = m * 1.1 + gf(m, 8 * S) * 1.6 + gf(m, 40 * S) * 1.5; A += g[..., None] * ramp(d, [c1, c1, c2]); A += (np.exp(-(d / .9) ** 2) * .10)[..., None] * hx(c2)
    I = I + A; hz = .78; r = np.random.default_rng(4); t = np.full(W, hz); x = 0
    while x < W: w = int(r.uniform(.03, .09) * W); t[x:x + w] = hz - r.uniform(.015, .10) * (1 - .5 * abs(x / W - .5)); x += w
    M = ((Y > t[None]) & (Y < hz)).astype('f4'); gx, gy = (X * 62) % 1, (Y * 230) % 1; c = r.random((400, 80))[(Y * 230).astype(int) % 400, (X * 62).astype(int) % 80]; wn = M * (gx > .3) * (gx < .75) * (gy > .3) * (gy < .75) * (c > .60) * (Y > t[None] + .006); I = cam(I, hx('#0c0a20'), M); I = I + (wn * (.4 + c * .6))[..., None] * hx('#ffcf8a'); h0 = int(hz * H); n = H - h0; v = np.linspace(0, 1, n)[:, None]; rp = up(r.random((150, 8)), W, n) - .5; yy = np.clip(h0 - 1 - (v * n * 2.6 + rp * 120 * S * (v + .1)), 0, h0 - 1).astype(int); xx = np.clip(np.arange(W)[None] + rp * 40 * S, 0, W - 1).astype(int); B = np.stack([gf(I[:h0, :, k], (5 * S, 2 * S)) for k in range(3)], -1); I[h0:] = B[yy, xx] * (.72 - .3 * v[..., None]) + hx('#0a0a24') * .3; return butir(I, .006)
def meteor():
    I = ramp(Y, ['#050a22', '#0f1f4e', '#2f4a8f', '#7a7ac0', '#ffb0a0'], [0, .3, .52, .66, .80]); I = bintang(I, 1500, 11, .7); L = np.zeros((H, W), 'f4'); F = Image.new('L', (W, H)); D = ImageDraw.Draw(F); a = math.radians(122)
    for x, y, l, w in ((.86, .10, .62, 6), (.42, .04, .36, 4), (1.02, .30, .40, 4), (.60, .30, .26, 3), (.24, .20, .22, 3)):
        for k in range(120): t = k / 120; p = lambda z: (x * W + math.cos(a) * z * l * W, y * H + math.sin(a) * z * l * W); D.line([p(t), p(t + .01)], fill=int(255 * t ** 1.7), width=max(1, int(w * S * (.3 + t))))
        e = p(1); z = w * .8 * S; D.ellipse((e[0] - z, e[1] - z, e[0] + z, e[1] + z), fill=255)
    m = np.asarray(F, 'f4') / 255; I = I + (m + gf(m, 9 * S) * 2.2 + gf(m, 40 * S) * 2)[..., None] * hx('#dbe8ff')
    for k, (y, h, c) in enumerate(((.74, .13, '#5a66a8'), (.80, .10, '#33407f'), (.87, .09, '#182354'), (.95, .07, '#090f2c'))):
        t = y - h * bukit(5 + k * 3, 3 + k, 8, .52); q = Y - t[None]; I = cam(I, cam(hx(c)[None, None], hx('#ffb0a0')[None, None], (np.clip(q / .10, 0, 1) * (.40 - .12 * k))), ss(-1.5 / H, 1.5 / H, q))
        if k == 0: s = np.clip(bukit(5, 3, 8, .52) - .62, 0, 1); I = cam(I, hx('#dfe4ff'), ((q > 0) & (q < (s * .10 + .012 * np.sin(X * 90) * (s > .02))[...])).astype('f4') * .75)
    r = np.random.default_rng(2); t = .95 - .07 * bukit(14, 6, 8, .52)
    def pn(D, w, h, y0):
        for _ in range(60):
            x = r.random(); s = r.uniform(.02, .055); b = t[int(x * (W - 1))] * h - y0 + .004 * h
            for k in range(6): z = s * w * (.36 - .05 * k); yy = b - s * w * (.15 + k * .34); D.polygon([(x * w - z, yy), (x * w + z, yy), (x * w, yy - s * w * .62)], fill=255)
            D.rectangle((x * w - s * w * .04, b - s * w * .3, x * w + s * w * .04, b + s * w * .3), fill=255)
    return butir(cam(I, hx('#090f2c'), raut(pn, .8, 1)), .006)
def subuh(): return None
if __name__ == '__main__':
    n, S = sys.argv[1], float(sys.argv[2]); W, H = int(2160 * S), int(4800 * S); Y, X = np.meshgrid(np.linspace(0, 1, H, dtype='f4'), np.linspace(0, 1, W, dtype='f4'), indexing='ij')
    if n == 'sasir_kambang': NB = fbm(60, 130, 4, 77)
    I = globals()[n](); Image.fromarray((np.clip(I, 0, 1) * 255 + .5).astype('u1')).save(sys.argv[3]); print(n, W, H)
