from bl3 import *
R0 = np.random.default_rng
def satin():
    """Kain satin zamrud dari dekat, lipatannya mengalir menyerong."""
    mulai('#0a3a2c', .55, atas='#d8fff0'); n = 760; x = np.linspace(-3.2, 3.2, n)[:, None] * np.ones((1, 1000)); y = np.linspace(-6.2, 6.2, 1000)[None] * np.ones((n, 1)); q = derau2(x * .16 + 3, y * .11, 3, 2); w = derau2(x * .4 + q, y * .13 + 4, 9, 2); d = x * 1.0 + y * .36 + q * 2.1
    a = np.sin(d * 2.9 + w * 1.5); b = np.sin(d * 5.7 + w * 3.2 + 1.3); z = .42 * np.sign(a) * np.abs(a) ** 1.25 + .13 * b * (.6 + .4 * a) + .5 * w; muka(np.stack([x, y, z], -1), bahan('#0c8f68', kasar=.38, logam=.35, beludru=.6, lapis=.12, kasar_lapis=.35))
    lampu((-7, 2, 3.2), (0, 0, 0), (1.2, 9), 900, '#f0fff8'); lampu((7, -3, 3.5), (0, -1, 0), (1.5, 8), 330, '#ffe2a3'); kamera((0, 0, 20), (0, 0, 0), orto=10.6); return dict(spp=40, pajanan=.2)
def emas_hitam():
    """Gelombang kain hitam bertepi cahaya emas."""
    mulai('#050506', .5, atas='#15110a', layar=['#050506', '#0a0a0c']); m = bahan('#0c0c10', kasar=.32, lapis=.5, kasar_lapis=.18, beludru=.3)
    for k in range(9):
        u = np.linspace(-3, 3, 500)[:, None]; v = np.linspace(0, 1, 60)[None]; z0 = 3.7 - k * 1.02; z = z0 + .62 * np.sin(u * .9 + k * .55) + .18 * np.sin(u * 2.2 + k * 1.3) - v * 2.6; y = -k * .5 + .42 * np.sin(u * 1.1 + v * 2.2 + k * .8) * (.25 + v); P = np.stack([u * np.ones_like(v), y, z], -1); muka(P, m); pipa(P[:, 0] + [0, -.012, .004], .0105, bahan('#ffc766', kasar=.25, logam=1, pancar=1.1, warna_pancar='#ffb547'), 10)
    lampu((4, -7, 7), (0, 0, 1), 3, 1500, '#ffcf87'); lampu((-6, -4, -2), (0, 0, -1), 4, 620, '#6a7cff'); kamera((0, -20, .2), (0, 0, .2), orto=10); return dict(spp=40, rupa='AgX - Medium High Contrast', pajanan=.35)
def kolam_bola():
    """Bola-bola lembut bertumpuk di bawah, beberapa melayang."""
    mulai('#ffd9c7', .85, atas='#fff3ea', layar=['#ffb59b', '#ffd6c4', '#fff0e6']); r = R0(12); W = ['#ff7f6b', '#ffb84d', '#ffe3b3', '#7cc6c3', '#3c6e91', '#fff6ee', '#f25f7a']; B = np.zeros((0, 4))
    for i in range(330):
        s = r.choice([.95, .72, .5, .36], p=[.12, .28, .35, .25]) if i < 210 else r.choice([.5, .36, .24]); c = np.c_[r.uniform(-2.7, 2.7, 400), r.uniform(-.9, 1.7, 400)]; z = np.full(400, -5.9 + s)
        if len(B): d2 = ((c[:, None] - B[None, :, :2]) ** 2).sum(-1); g = (s + B[None, :, 3]) ** 2 - d2; z = np.maximum(z, np.where(g > 0, B[None, :, 2] + np.sqrt(np.maximum(g, 0)), -99).max(1))
        k = int(np.argmin(z + .1 * np.abs(c[:, 0]) + .04 * c[:, 1]))
        if z[k] < .6: B = np.vstack([B, [c[k, 0], c[k, 1], z[k], s]])
    M = [bahan(c, kasar=.42, lapis=.15, kasar_lapis=.3, sss=.15, skala=.25) for c in W]; G = bahan('#ffc85c', kasar=.16, logam=1)
    for i, (x, y, z, s) in enumerate(B): bola((x, y, z), s * .985, G if i % 13 == 5 else M[int(r.integers(7))], 64)
    for x, y, z, s, i in ((-1.15, 0, 2.7, .52, 0), (1.25, .4, 1.9, .34, 3), (.55, .2, 3.6, .2, 1), (-.35, .6, 1.75, .18, 4)): bola((x, y, z), s, M[i], 96)
    lampu((-5, -6, 9), (0, 0, -1), 4.5, 950, '#fff1e2'); lampu((6, -3, 2), (0, 0, -2), 4, 180, '#ff9f8a'); kamera((0, -16, 1.4), (0, 0, -.55), 64); return dict(spp=32, rupa='AgX - Medium High Contrast', pajanan=.15)
def rantai():
    """Rantai cincin permen saling mengait dari atas ke bawah."""
    mulai('#3a1a6b', .8, atas='#ff9ecb', layar=['#2b1166', '#6b2fa8', '#ff8fb8']); W = ['#ff5c8a', '#ffb24d', '#fff0dc', '#35c9c1', '#6a5cff']; z = 5.9
    for i in range(12): torus((.34 * math.sin(i * 1.2), .2 * math.cos(i * 1.7), z), .74, .25, bahan(W[i % 5], kasar=.18, lapis=.9, kasar_lapis=.04, sss=.1, skala=.2), putar=(PI / 2, 0, .35 + (i % 2) * PI / 2 + .25 * math.sin(i * 2.1))); z -= .985
    lampu((-4, -7, 5), (0, 0, 0), 3, 620, '#ffffff'); lampu((5, -4, -3), (0, 0, -1), 3, 380, '#ff7fc4'); lampu((0, 6, 2), (0, 0, 0), 4, 420, '#8f7bff'); kamera((0, -16, .2), (0, 0, .2), 58); return dict(spp=40, rupa='AgX - Punchy', pajanan=.2)
def raksa():
    """Logam cair berkilau pelangi yang menggumpal dan menetes ke atas."""
    mulai(kuat=1.25, studio=['#05040f', '#1c0f52', '#6a2bd9', '#ff5a9d', '#ffb36b', '#7fe9ff'], layar=['#0a0718', '#1a1040', '#0a0718']); r = R0(3); B = [(0, 0, -1.2, 1.35), (.9, .1, -.1, .85), (-.85, -.2, -.3, .8), (.2, 0, .95, .72), (-.45, .1, 1.8, .4), (.25, 0, 2.55, .24), (-1.2, 0, -1.75, .6), (1.25, 0, -1.7, .66), (.1, -.2, -2.6, .8), (-.2, 0, -3.5, .42), (.35, 0, -4.2, .24), (1.5, .2, 1.1, .2), (-1.45, .1, 1.15, .17), (.75, 0, 3.4, .13)]
    def f(X, Y, Z):
        X = X + .10 * np.sin(Z * 2.3 + Y * 2); Y = Y + .1 * np.sin(X * 2.6 + Z); t = 0
        for a, b, c, s in B: t = t + np.exp(-((X - a) ** 2 + (Y - b) ** 2 + (Z - c) ** 2) / (s * s) * 1.9 + 1.9)
        return -np.log(t + 1e-9)
    sdf(f, (-2.5, -2, -5), (2.5, 2, 4), 230, bahan('#f4f2ff', kasar=.07, logam=1))
    lampu((-4, -4, 5), (0, 0, 0), 3.2, 480, '#ff8a5c'); lampu((4.5, -3, 1), (0, 0, 0), (1, 6), 420, '#4dd6ff'); lampu((0, 5, 3), (0, 0, 0), 5, 500, '#7a5cff'); kamera((0, -15, 0), (0, 0, -.35), 60); return dict(spp=40, rupa='AgX - Punchy', pajanan=.5)
def menara():
    """Lempeng membulat berputar sedikit demi sedikit menjadi menara terpilin."""
    mulai('#0c2340', .9, atas='#ffd0a6', layar=['#0a1c3b', '#214a7a', '#f7b58c']); W = ['#0f2f66', '#1c57a8', '#3aa0c9', '#8fd6c4', '#ffe2a0', '#ff9d5c', '#f0564a']; n = 64
    q = np.linspace(0, TAU, 128, endpoint=False); L = np.c_[np.sign(np.cos(q)) * np.abs(np.cos(q)) ** .55, np.sign(np.sin(q)) * np.abs(np.sin(q)) ** .55]
    for i in range(n): t = i / (n - 1); s = 2.15 - 1.75 * t ** .85; lempeng(L * s, .1, bahan(tangga(W, t), kasar=.4, lapis=.2, kasar_lapis=.2), .035, p=(.25 * math.sin(t * 3), 0, -4.6 + t * 8.6), putar=(0, 0, t * 4.2))
    lampu((-6, -6, 7), (0, 0, 0), 3.5, 900, '#ffe6cc'); lampu((6, -2, -1), (0, 0, -2), 4, 420, '#7fa8ff'); kamera((0, -14, 6.4), (0, 0, -.7), 52); return dict(spp=32, rupa='AgX - Punchy', pajanan=.25)
def ngarai_kertas():
    """Lapisan kertas berlubang tak beraturan, makin dalam makin terang."""
    mulai('#1c0f3a', .35, atas='#ffb08a'); W = ['#2a1457', '#46207a', '#7a2c8f', '#b83a86', '#ea5a6f', '#ff8a5c', '#ffb86b', '#ffe0a3']; q = np.linspace(0, TAU, 420, endpoint=False); K = [(-3.4, -6.4), (3.4, -6.4), (3.4, 6.4), (-3.4, 6.4)]
    for k, c in enumerate(W):
        s = 1 - k * .108; o = sum(a * np.sin(q * f + p + k * .33) for f, a, p in ((2, .26, .4), (3, .2, 2.1), (5, .1, .8), (7, .055, 3), (11, .028, 1))); a = (2.25 * s) * (1 + o * (.55 + .06 * k)); H = np.c_[a * np.cos(q) * .86 + .12 * k * .4, a * np.sin(q) * 1.95 - .1 * k]
        lempeng(K, .07, bahan(c, kasar=.75, kilau=.25), 0, () if k == len(W) - 1 else (H[::-1],), p=(0, 0, -k * .42))
    lampu((-4, 5, 7), (0, 0, -2), 1.3, 1150, '#fff0dc'); lampu((4, -6, 6), (0, 0, -1), 5, 180, '#ff9fd0'); kamera((0, 0, 24), (0, 0, 0), orto=10.6); return dict(spp=32, rupa='AgX - Punchy', pajanan=.35)
def simpul():
    """Pipa tebal bergradasi yang membentuk simpul."""
    mulai('#ffc9a8', .9, atas='#ffffff', layar=['#ff9a76', '#ffc7a6', '#fff1e0']); t = np.linspace(0, TAU, 700, endpoint=False); C = np.stack([(2 + np.cos(3 * t)) * np.cos(2 * t) * .62, np.sin(3 * t) * .75, (2 + np.cos(3 * t)) * np.sin(2 * t) * 1.0], -1); W = ['#ff3d6e', '#ff7a3d', '#ffd24d', '#26c6a6', '#2b7bff', '#7a4dff', '#ff3d6e']; n = 40; o = pipa(C, .46, bahan(kasar=.22, lapis=1, kasar_lapis=.05, atribut='warna'), n, True, warna=np.repeat(np.array([tangga(W, i / 700) for i in range(700)]), n, 0)); o.location = (0, 0, -.6); o.rotation_euler = (0, .5, .25)
    lampu((-4, -8, 7), (0, 0, 0), 3.5, 800); lampu((6, -4, -2), (0, 0, 0), 4, 220, '#ffd0f0'); kamera((0, -15, 0), (0, 0, -.1), 60); return dict(spp=40, rupa='AgX - Punchy', pajanan=.1)
def senar():
    """Ratusan senar cahaya mengikuti gelombang di ruang gelap."""
    mulai('#020208', .3, layar=['#030308', '#05050f']); W = ['#ff4d6d', '#ff8c42', '#ffd166', '#4dd0e1', '#4d6bff', '#b14dff']; n = 84
    for i in range(n): t = i / (n - 1); u = np.linspace(-3.2, 3.2, 260); y = 3.5 - t * 8; z = -4.1 + t * 5.6 + .55 * np.sin(u * 1.25 + t * 5.2) * (.4 + t) + .22 * np.sin(u * 2.7 - t * 9); pipa(np.stack([u, y * np.ones_like(u), z], -1), .0085 + .006 * t, bahan(tangga(W, t), pancar=2.4 * (.35 + .65 * t), kasar=.5), 8)
    kamera((0, -15, 3.2), (0, 0, -.6), 60, fokus=15.2, bukaan=1.0); return dict(spp=48, tampilan='AgX', rupa='AgX - Punchy', pajanan=.3)
def landak():
    """Bola berduri halus bergradasi, seperti landak laut."""
    mulai('#160a2e', .6, atas='#4a2a9c', layar=['#0d0620', '#2b1260', '#140a30']); W = ['#ff5a8a', '#ff9d5c', '#ffe08a', '#7de0c8', '#5b8cff']; n = 5200; i = np.arange(n) + .5; p = np.arccos(1 - 2 * i / n); a = PI * (1 + 5 ** .5) * i; D = np.stack([np.cos(a) * np.sin(p), np.sin(a) * np.sin(p), np.cos(p)], -1); V, F, Cw = [], [], []; q = np.linspace(0, TAU, 7, endpoint=False)
    for k, d in enumerate(D):
        u = np.cross(d, [0, 0, 1.] if abs(d[2]) < .9 else [1., 0, 0]); u /= np.linalg.norm(u); w = np.cross(d, u); L = 1.72 + .32 * math.sin(d[0] * 4 + d[2] * 5) + .13 * math.sin(d[2] * 11); b = len(V); c = tangga(W, (d[2] * .5 + .5) * .9 + .05 * math.sin(d[0] * 5))
        for j, (rr, s) in enumerate(((.034, 1.0), (.024, L - .05), (.012, L))):
            for x in q: V.append(d * s + (u * math.cos(x) + w * math.sin(x)) * rr); Cw.append(tuple(z * (.25 if j == 0 else 1) for z in c[:3]) + (1,))
        for j in range(2):
            for x in range(7): F.append((b + j * 7 + x, b + j * 7 + (x + 1) % 7, b + j * 7 + 7 + (x + 1) % 7, b + j * 7 + 7 + x))
        F.append(tuple(b + 14 + x for x in range(7)))
    o = jaring(V, F, bahan(kasar=.35, lapis=.3, atribut='warna'), warna=Cw); o.location = (0, 0, -.7); o.scale = (1.08,) * 3; lampu((-4, -6, 6), (0, 0, 0), 3, 900, '#fff0e0'); lampu((5, -2, -3), (0, 0, -1), 3, 500, '#7f6bff'); lampu((0, 6, 3), (0, 0, -1), 4, 500, '#ff6bb0'); kamera((0, -15, .3), (0, 0, -.2), 66); return dict(spp=32, rupa='AgX - Punchy', pajanan=.2)
def kipas():
    """Kipas kertas lipat merah, putih, dan emas menempel di dinding."""
    mulai('#f7e9d8', .7, atas='#ffffff'); m0 = bahan('#f3dfc8', kasar=.9); kotak((0, 0, -.6), (12, 16, .1), m0); W = ['#d7263d', '#fff6ea', '#f2a541', '#b3122b', '#ff6b5c', '#ffe1b0', '#1f3a5f']
    def bulat(x, y, z, R, n, a, b, inti=.26):
        t = np.linspace(0, TAU, 2 * n, endpoint=False); V = [(0, 0, .02)]; r = np.linspace(.1, 1, 3)
        for s in r:
            for i, q in enumerate(t): h = (.5 if i % 2 else -.5) * (.05 + .085 * s) * R * 26 / n; V.append((R * s * math.cos(q), R * s * math.sin(q), h))
        F = [(1 + i, 1 + (i + 1) % (2 * n), 0) for i in range(2 * n)] + [(1 + k * 2 * n + i, 1 + (k + 1) * 2 * n + i, 1 + (k + 1) * 2 * n + (i + 1) % (2 * n), 1 + k * 2 * n + (i + 1) % (2 * n)) for k in range(2) for i in range(2 * n)]; o = jaring(V, F, bahan(a, kasar=.8, kilau=.25), False); o.location = (x, y, z); tebal(o, .012); tabung((x, y, z + .09 * R), R * inti, .05, bahan(b, kasar=.5), 64, .015); torus((x, y, z + .09 * R + .02), R * inti * .72, .018, bahan('#f2a541', kasar=.25, logam=1))
    for q in ((-1.5, 3.6, .1, 1.25, 26, W[0], W[5]), (1.35, 4.35, .32, .85, 22, W[1], W[0]), (1.75, 2.35, .0, 1.05, 26, W[2], W[1]), (-.25, 1.75, .45, .72, 20, W[1], W[2]), (-1.75, .25, .15, 1.0, 24, W[4], W[1]), (1.2, -.35, .35, 1.3, 30, W[3], W[2]), (-.75, -2.0, .5, 1.15, 28, W[2], W[3]), (1.95, -2.75, .1, .95, 24, W[1], W[0]), (-2.05, -3.5, .2, 1.0, 24, W[0], W[5]), (.35, -4.3, .35, 1.25, 30, W[4], W[1]), (2.2, -5.0, .1, .7, 20, W[2], W[0]), (-1.55, -5.35, .5, .72, 20, W[1], W[2]), (.15, 5.45, .1, .8, 22, W[5], W[3]), (-2.4, 5.5, .2, .7, 20, W[1], W[2]), (2.4, 5.9, .1, .75, 20, W[4], W[5])): bulat(*q)
    lampu((-6, 7, 9), (0, 0, 0), 2.2, 1500, '#fff0da'); lampu((6, -5, 8), (0, 0, 0), 6, 260, '#ffd7c2'); kamera((0, 0, 24), (0, 0, 0), orto=11); return dict(spp=32, rupa='AgX - Medium High Contrast', pajanan=.2)
