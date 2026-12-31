from bl3 import *
R0 = np.random.default_rng
def kota():
    """Jalan kota malam yang basah di antara gedung berjendela menyala."""
    F = ['#2a1558', '#6a2a86', '#ff5f8f', '#5a2f8f', '#1b1248']; mulai('#2a2a72', .5, atas='#ff6fa0', layar=['#1a0f3a', '#3a1c66', '#ff6b8f', '#7a3a9c', '#2a1a62', '#120c34']); r = R0(11); K = lambda m: kabut(m, ['#3a1c66', '#a03f86', '#ff6b8f', '#8a3f98', '#2a1a62'], 18, 120, .88, 1.1)
    for s in (-1, 1):
        y = -10
        while y < 110:
            w = r.uniform(3.4, 6.5); h = r.uniform(7, 21) * (1 + .004 * y); d = 6; x = s * (3.6 + d / 2 + r.uniform(0, .7)); W = [('#ffd58a', '#ffb36b', '#fff0cf'), ('#8fd9ff', '#6fa8ff', '#e6f6ff'), ('#ff8fc4', '#ffcf8a', '#b48bff')][int(r.integers(3))]; m = K(jendela(bahan(['#171a3a', '#1f1b45', '#241a3f', '#141c3c'][int(r.integers(4))], kasar=.35, kilau=.6), r.uniform(.42, .62), r.uniform(.6, .85), W, r.uniform(.32, .62), 3.4, (r.uniform(.5, .8), r.uniform(.45, .65)))); kotak((x, y + w / 2, h / 2 - 5.2), (d, w - .16, h), m)
            if r.random() > .45: kotak((x + r.uniform(-1.5, 1.5), y + w / 2, h - 5.2 + .5), (r.uniform(.8, 2), r.uniform(.8, 2), 1), K(bahan('#1a1838')))
            if r.random() > .5: c = ['#ff3d7f', '#29e0ff', '#ffcf3d', '#8a5cff', '#3dffb0'][int(r.integers(5))]; zz = r.uniform(-2.2, 2.5); kotak((s * 3.42, y + w * r.uniform(.2, .8), zz), (.7, .1, r.uniform(1.0, 2.6)), K(nyala(c, 7)), .04)
            y += w
    a = timbul(bahan('#0c0c1e', kasar=.11, kilau=.9), .9, .16, 5); kotak((0, 45, -5.25), (30, 140, .1), a)
    for i in range(26): yy = -7 + i * 4.6; kotak((0, yy, -5.19), (.12, 1.9, .012), K(bahan('#e8e2ff', kasar=.4, pancar=.5)))
    for i in range(18): yy = 4 + i * 5.5 + r.uniform(-1, 1); s = -1 if i % 2 else 1; [bola((s * 1.7 + q * .42, yy, -4.75), .09, K(nyala('#ff2f3f' if s < 0 else '#fff3d6', 26)), 12) for q in (-1, 1)]; kotak((s * 1.7, yy + (.9 if s < 0 else 1.1), -4.7), (1.25, 2.1, .6), K(bahan('#15152c', kasar=.2, lapis=1)), .16); kotak((s * 1.7, yy + 1.2, -4.3), (.95, 1.1, .42), K(bahan('#0d0d1e', kasar=.1)), .16)
    for i in range(12): yy = 1 + i * 8; [(pipa([(s * 3.0, yy, -5.2), (s * 3.0, yy, -2.1), (s * 2.2, yy, -1.8)], .035, K(bahan('#1a1a34')), 8), bola((s * 2.2, yy, -1.86), .1, K(nyala('#ffe2ad', 24)), 12)) for s in (-1, 1)]
    for i in range(520): y = r.uniform(-7, 24); x, z = r.uniform(-4, 4), r.uniform(-5, 9); pipa([(x, y, z), (x - .02, y, z - r.uniform(.12, .3))], .0035, bahan('#cfe0ff', kasar=.5, alfa=.5, pancar=.5), 4)
    lampu((0, -9, 6), (0, 6, -3), 5, 420, '#8a7bff'); kamera((0, -15, -2.6), (0, 20, .9), 40); return dict(spp=44, pajanan=.25)
def lorong_neon():
    """Bingkai neon membulat berderet ke dalam di atas lantai mengilap."""
    mulai('#050512', .15, layar=['#04040c', '#04040c']); W = ['#ff2f7d', '#ff7a3d', '#ffd23d', '#3dffb0', '#2fc9ff', '#6a5cff', '#d64dff']; q = np.linspace(0, TAU, 260, endpoint=False); e = .30; C = np.c_[np.sign(np.cos(q)) * np.abs(np.cos(q)) ** e, np.sign(np.sin(q)) * np.abs(np.sin(q)) ** e]
    for i in range(22): y = i * 2.1; t = i / 21; P = np.c_[C[:, 0] * 1.75, np.full(260, y), C[:, 1] * 3.7 + .55]; pipa(P, .034, nyala(tangga(W, (i * .155) % 1.0), 3.2), 12, True); P2 = P.copy(); P2[:, 0] *= 1.045; P2[:, 2] = (P2[:, 2] - .55) * 1.025 + .55; P2[:, 1] += .05; pipa(P2, .06, bahan('#0c0d1c', kasar=.3, logam=.8), 8, True)
    kotak((0, 22, -3.22), (30, 70, .1), timbul(bahan('#07070f', kasar=.09, kilau=1), .8, .07, 3)); [kotak((s * 3.1, 22, 0), (.1, 70, 12), bahan('#090914', kasar=.28, kilau=.8)) for s in (-1, 1)]; bola((0, 47, .55), 1.5, nyala('#fff4e0', 9), 48); lampu((0, 44, .55), (0, 0, .55), 3, 900, '#ffd9c0'); kamera((0, -7.6, .1), (0, 20, .42), 40); return dict(spp=48, pantul=7, pajanan=.15)
def jalan():
    """Jejak lampu kendaraan di jalan pegunungan yang berkelok pada malam hari."""
    F = ['#0c1430', '#1c2a58', '#4a3f86', '#20285c', '#0a1030']; mulai('#5a78d6', .9, atas='#3a4fa8', layar=['#0c1430', '#2a2f6b', '#5a4a92', '#2a2f6b', '#0b1134']); r = R0(4); n = 380; x = np.linspace(-1, 1, n)[:, None]; t = np.linspace(0, 1, 520)[None]; y = -9 + 95 * t ** 1.5; X = x * (6.5 + (y + 10) * .5); jx = lambda y: 3.0 * np.sin(y * .30 + .5) * (1 - np.exp(-(y + 12) * .12)) * np.clip(1.15 - y * .012, .3, 1) + .7 * np.sin(y * .11); hz = lambda y: .15 * (y + 9) - 5.4 + .55 * np.sin(y * .16)
    h = derau2(X * .13 + 3, y * .12, 5, 5); D = np.abs(X - jx(y)); s = np.clip((D - .9) / 2.6, 0, 1); s = s * s * (3 - 2 * s); Z = hz(y) + s * (1.2 + 2.3 * h + .55 * np.abs(X - jx(y)) ** .8) ; tn = kabut(timbul(bahan('#1c2f3a', kasar=1), 3, .7, 5), F, 18, 88, .93); muka(np.stack([X, y * np.ones_like(x), Z], -1), tn)
    Y = np.linspace(-10, 84, 900); cx = jx(Y); cz = hz(Y); dx = np.gradient(cx, Y); N = np.c_[np.ones_like(dx), -dx]; N /= np.linalg.norm(N, axis=1)[:, None]; B = lambda o, up: np.c_[cx + N[:, 0] * o, Y + N[:, 1] * o, cz + up]; v = np.array([-.78, .78]); muka(np.stack([B(-.78, .05), B(.78, .05)], 1), kabut(bahan('#14172a', kasar=.35, kilau=.7), F, 18, 88, .93)); [pipa(B(o, .06), .016, kabut(bahan('#d8d8ea', pancar=.4), F, 18, 88, .93), 6) for o in (-.72, .72)]
    for k in range(17): o = .16 + .5 * r.random(); a = .16 + .42 * r.random(); pipa(B(o, a), r.uniform(.006, .017), kabut(nyala(['#ff2a2a', '#ff5a2a', '#ff1f4a'][k % 3], r.uniform(1.6, 4)), F, 40, 110, .8), 6); pipa(B(-o, a), r.uniform(.006, .017), kabut(nyala(['#fff1d0', '#ffd98a', '#ffffff'][k % 3], r.uniform(4, 12)), F, 40, 110, .8), 6)
    from mathutils import Euler; pn = kabut(bahan('#12302f', kasar=.95), F, 16, 80, .94); bt = kabut(bahan('#2a1f26'), F, 16, 80, .94); O = []
    for k in range(4): O.append(tabung((0, 0, -99), .42 - .09 * k, .55, pn, 9, 0, (0, 0, k), .03))
    c = 0
    while c < 720:
        yy = -8 + 80 * r.random() ** 1.35; xx = r.uniform(-1, 1) * (6.5 + (yy + 10) * .5); d = abs(xx - jx(yy))
        if d < 1.6: continue
        hh = float(derau2(np.array(xx * .13 + 3), np.array(yy * .12), 5, 5)); s = min(1, (d - .9) / 2.6); s = s * s * (3 - 2 * s); z = hz(yy) + s * (1.2 + 2.3 * hh + .55 * d ** .8); q = r.uniform(.8, 1.7); [salin(o, (xx, yy, z + (.42 + k * .36) * q), (q, q, q), (0, 0, r.random() * 6)) for k, o in enumerate(O)]; c += 1
    bola((9, 140, 36), 4.2, nyala('#fff3dc', 1.6), 64); bintang(520, 6, 300, kuat=2.6, kerucut=.6, ke=(0, 1, .42)); matahari((-.5, -.35, -.5), 2.2, '#a9bcff', 3); kamera((0, -17, 5.2), (0, 14, .4), 42); return dict(spp=40, pajanan=.3)
def girih():
    """Kisi bintang geometri Islam dengan cahaya hangat dari baliknya."""
    from shapely.geometry import LineString, Polygon, box; from shapely.ops import unary_union, polygonize
    mulai('#0b2a33', .6, atas='#134a52', layar=['#ffb45e', '#ffb45e']); s = 1.62; L = []
    for i in range(-3, 4):  # kisi segi delapan dan persegi (4.8.8) + bintang dari sudut kontak
        for j in range(-5, 6):
            c = np.array([i * s, j * s]); a = np.arange(8) * PI / 4 + PI / 8; R = s / 2 / math.cos(PI / 8); V = c + R * np.c_[np.cos(a), np.sin(a)]; P = [V]; k = R * math.sqrt(2) * .0 + (V[0, 0] - V[1, 0]); q = c + np.array([s / 2, s / 2]); e = np.linalg.norm(V[1] - V[0]); b = np.arange(4) * PI / 2; P.append(q + e / math.sqrt(2) * np.c_[np.cos(b), np.sin(b)])
            for U in P:
                n = len(U); M = (U + np.roll(U, -1, 0)) / 2; o = U.mean(0); th = math.radians(67.5) if n == 8 else math.radians(67.5)
                for m in range(n):
                    for sg in (-1, 1):
                        A = M[m]; d = np.roll(U, -1, 0)[m] - U[m]; d = d / np.linalg.norm(d) * sg; nm = (o - A) / np.linalg.norm(o - A); r1 = d * math.cos(th) + nm * math.sin(th); m2 = (m + sg) % n; A2 = M[m2]; d2 = np.roll(U, -1, 0)[m2] - U[m2]; d2 = -d2 / np.linalg.norm(d2) * sg; nm2 = (o - A2) / np.linalg.norm(o - A2); r2 = d2 * math.cos(th) + nm2 * math.sin(th); T = np.array([r1, -r2]).T
                        if abs(np.linalg.det(T)) < 1e-6: continue
                        t = np.linalg.solve(T, A2 - A)[0]; L.append(LineString([A, A + r1 * t]))
    G = unary_union(L).buffer(.052, cap_style=2, join_style=2).intersection(box(-3.4, -6.2, 3.4, 6.2)); G = [G] if G.geom_type == 'Polygon' else list(G.geoms); m = bahan('#c98a3a', kasar=.34, logam=.85); m2 = bahan('#0f3b44', kasar=.5, lapis=.2)
    for g in G:
        lb = [np.array(h.coords)[:-1][::-1] for h in g.interiors if Polygon(h).area > .002]; ex = np.array(g.exterior.coords)[:-1]; lempeng(ex, .16, m2, .012, lb, putar=(PI / 2, 0, 0)); 
        g2 = g.buffer(-.030); g2 = [g2] if g2.geom_type == 'Polygon' else list(g2.geoms)
        for h2 in g2: lempeng(np.array(h2.exterior.coords)[:-1], .05, m, .008, [np.array(h.coords)[:-1][::-1] for h in h2.interiors if Polygon(h).area > .002], p=(0, -.10, 0), putar=(PI / 2, 0, 0))
    n = 90; x = np.linspace(-5, 5, n)[:, None]; z = np.linspace(-8, 8, 160)[None]; d = np.hypot(x * .9, z - .6) / 6.4; C = np.array([tangga(['#fff3cf', '#ffc46b', '#e8743c', '#5a2350'], float(min(1, q))) for q in d.ravel()]); mm = bahan('#000000', kasar=1, kilau=0, pancar=1.5, atribut='warna'); [mm.node_tree.links.remove(l) for l in list(mm.node_tree.links) if l.to_socket.name == 'Base Color']; muka(np.stack([x * np.ones_like(z), np.full((n, 160), 2.6), z * np.ones_like(x)], -1), mm, warna=C)
    lampu((-4, -7, 6), (0, 0, 1), 2.4, 640, '#fff0d8'); lampu((5, -6, -4), (0, 0, -2), 4, 200, '#6fd6e0'); kamera((1.5, -17, 1.0), (0, 0, .05), 58); return dict(spp=40, pajanan=.05)
def lentera():
    """Lentera kaca berwarna menggantung, nuansa malam Ramadan."""
    mulai('#1a1246', .45, atas='#3a1f6e', layar=['#120b36', '#2c1a66', '#4a2a86', '#170f42']); r = R0(5); em = bahan('#e8b04f', kasar=.22, logam=1)
    def lt(x, y, z, s, W, n=6):
        a = np.linspace(0, TAU, n, endpoint=False) + PI / n; P = [(.16, 1.42), (.30, 1.22), (.66, .92), (.74, .84), (.74, .74), (.60, -.62), (.70, -.72), (.70, -.82), (.38, -1.0), (.12, -1.16)]; ring = lambda R, h: np.c_[x + s * R * np.cos(a), y + s * R * np.sin(a), np.full(n, z + s * h)]
        for (R1, h1), (R2, h2) in zip(P[:4], P[1:4]): muka(np.stack([ring(R1, h1), ring(R2, h2)], 0), em, False, True, halus=False)
        for (R1, h1), (R2, h2) in zip(P[5:9], P[6:10]): muka(np.stack([ring(R1, h1), ring(R2, h2)], 0), em, False, True, halus=False)
        muka(np.stack([ring(.74, .84), ring(.74, .74)], 0), em, False, True, halus=False); A, B = ring(.72, .74), ring(.60, -.62)
        for i in range(n):
            j = (i + 1) % n; g = bahan(W[i % len(W)], kasar=.3, kaca=.55, pancar=1.5, alfa=.96); u = np.linspace(0, 1, 2)[:, None, None]; Q = np.array([[A[i], A[j]], [B[i], B[j]]]); muka(Q, g, halus=False); pipa([A[i], B[i]], .03 * s, em, 8); c = (A[i] + A[j] + B[i] + B[j]) / 4; ux = (A[j] - A[i]) / np.linalg.norm(A[j] - A[i]); uz = np.array([0, 0, 1.]); nr = np.cross(ux, uz); q = np.linspace(0, TAU, 17); f = np.where(np.arange(17) % 2 == 0, .27, .13) * s; pipa(np.array([c + nr * .02 * s + ux * math.cos(t) * k + uz * math.sin(t) * k * 1.3 for t, k in zip(q[:-1], f)]), .014 * s, em, 6, True); [pipa([A[i] * (1 - k) + B[i] * k, A[j] * (1 - k) + B[j] * k], .014 * s, em, 6) for k in (.16, .84)]
        torus((x, y, z + 1.52 * s), .13 * s, .025 * s, em, 40, 10, (PI / 2, 0, 0)); pipa([(x, y, z + 1.64 * s), (x, y, 9)], .011, em, 6); bola((x, y, z - .05 * s), .2 * s, nyala('#ffe0a0', 14), 24, (1, 1, 1.5)); lampu((x, y, z - .1 * s), (x, y - 3, z - 1), .4 * s, 45 * s * s, W[0]); bola((x, y, z - 1.24 * s), .07 * s, em, 20)
    lt(-.75, 0, .75, 1.12, ['#ff5a6e', '#ffb03d', '#ff7a4d']); lt(1.35, .8, 2.35, .72, ['#2fd0c8', '#6fffe0', '#2f9bff']); lt(1.25, -.4, -1.75, .78, ['#a86bff', '#ff7ad0', '#7a5cff']); lt(-1.55, 1.6, 3.9, .5, ['#ffd257', '#ff9d3d']); lt(-1.6, 1.0, -2.9, .52, ['#3da5ff', '#7fe0ff'])
    for i in range(70): y = r.uniform(7, 16); bola((r.uniform(-6, 6), y, r.uniform(-8, 8)), r.uniform(.03, .08), nyala(['#ffcf7a', '#ff9d6b', '#c08bff', '#7fd6ff'][i % 4], r.uniform(4, 14)), 12)
    lampu((-4, -7, 5), (0, 0, 0), 3, 160, '#ffd9b0'); lampu((4, -5, -3), (0, 0, 0), 4, 90, '#8f7bff'); kamera((0, -13, .1), (0, 0, .35), 50, fokus=12.8, bukaan=.7); return dict(spp=56, tembus=10, pajanan=.2)
def purun():
    """Anyaman purun dari dekat dengan pola wajik berwarna."""
    mulai('#cdb79a', .5, atas='#fff4e2'); r = R0(3); s = .30; N, M = 21, 40; W = {'a': '#e2c48d', 'm': '#a8283a', 'h': '#1f5a4a', 'u': '#5a2a6e'}; am = .055
    def ov(i, j): c = (i + j) % 4; q = abs(((j + 2) % 24) - 12); d = abs(((i + 0) % 20) - 10); f = 1 if (q + d) % 12 < 6 else -1; return ((i * f + j) % 4) < 2
    def m0(c, ax): m = timbul(bahan(c, kasar=.62, kilau=.35), 5, .35, 4, regang=((1, 14, 14) if ax == 0 else (14, 1, 14))); return m
    BX = {k: m0(c, 0) for k, c in W.items()}; BY = {k: m0(c, 1) for k, c in W.items()}; wj = lambda j: 'm' if j % 12 in (5, 6) else 'h' if j % 12 in (0,) else 'a'; wi = lambda i: 'u' if i % 10 in (0,) else 'm' if i % 10 in (4, 5) else 'a'; v = np.linspace(-1, 1, 7)[None]
    for j in range(-M // 2, M // 2):  # bilah mendatar
        K = 6; xs = np.arange((N) * K) / K - N / 2; zz = np.array([am if ov(int(math.floor(x + N / 2)), j + M) else -am for x in xs]); z = np.convolve(np.pad(zz, 4, mode='edge'), np.hanning(9) / np.hanning(9).sum(), 'valid')[:, None]; P = np.stack([(xs * s)[:, None] * np.ones_like(v), (j * s + v * s * .47) * np.ones((len(xs), 1)), z + .02 * (1 - v ** 2)], -1); tebal(muka(P, BX[wj(j + M)]), .02)
    for i in range(N):
        K = 6; ys = np.arange(M * K) / K - M / 2; zz = np.array([-am if ov(i, int(math.floor(y + M / 2)) - M // 2 + M) else am for y in ys]); z = np.convolve(np.pad(zz, 4, mode='edge'), np.hanning(9) / np.hanning(9).sum(), 'valid')[:, None]; P = np.stack([((i - N / 2 + .5) * s + v * s * .47) * np.ones((len(ys), 1)), (ys * s - s * .5)[:, None] * np.ones_like(v), z + .02 * (1 - v ** 2)], -1); tebal(muka(P, BY[wi(i)]), .02)
    lampu((-6, 5, 3.6), (0, 0, 0), 1.6, 760, '#fff0d2'); lampu((5, -6, 5), (0, 0, 0), 5, 150, '#cfe0ff'); kamera((0, 0, 20), (0, 0, 0), orto=10.4, miring=0); return dict(spp=32, pajanan=.15)
def kawung():
    """Motif kawung timbul berwarna emas di atas biru tua."""
    mulai(kuat=.9, studio=['#0a1430', '#24407a', '#ffcf8a', '#fff4dc', '#3a5a9c']); s = 1.72; kotak((0, 0, -.12), (12, 16, .2), bahan('#0b1f4d', kasar=.6)); em = bahan('#f0b850', kasar=.22, logam=1); m2 = bahan('#16408c', kasar=.35, lapis=.6); t = np.linspace(0, TAU, 96, endpoint=False); E = lambda a, b: np.c_[a * np.cos(t), b * np.sin(t) * (1 - .10 * np.cos(t))]
    for i in range(-3, 4):
        for j in range(-5, 6):
            for k in range(4): a = PI / 4 + k * PI / 2; c = np.array([i * s, j * s]) + .365 * s * np.array([math.cos(a), math.sin(a)]); lempeng(E(.335 * s, .185 * s), .10, em, .03, (E(.292 * s, .142 * s)[::-1],), p=(*c, .05), putar=(0, 0, a)); lempeng(E(.285 * s, .135 * s), .09, m2, .04, p=(*c, .02), putar=(0, 0, a)); lempeng(E(.17 * s, .020 * s), .05, em, .02, p=(*c, .08), putar=(0, 0, a))
            bola((i * s, j * s, .04), .045 * s, em, 32); c = (i * s + s / 2, j * s, 0); [bola((c[0] + .055 * s * math.cos(q), c[1] + .055 * s * math.sin(q), .02), .026 * s, em, 24) for q in np.arange(4) * PI / 2 + PI / 4]
    lampu((-5, 6, 4.4), (0, 0, 0), 1.7, 700, '#fff0d0'); lampu((5, -5, 5), (0, 0, 0), 4, 260, '#8fb8ff'); kamera((0, 0, 20), (0, 0, 0), orto=9.6); return dict(spp=36, pajanan=.15)
