from bl3 import *
R0 = np.random.default_rng
# ---------- bangun kecil (diorama) ----------
def pohon_bulat(p, s, m, mb, r):
    tabung((p[0], p[1], p[2] + .22 * s), .05 * s, .5 * s, mb, 12)
    for _ in range(4): bola((p[0] + r.uniform(-.2, .2) * s, p[1] + r.uniform(-.2, .2) * s, p[2] + (.62 + r.uniform(0, .38)) * s), r.uniform(.24, .36) * s, m, 32)
def cemara(p, s, m, mb):
    tabung((p[0], p[1], p[2] + .12 * s), .05 * s, .3 * s, mb, 10)
    for k in range(3): tabung((p[0], p[1], p[2] + (.42 + k * .27) * s), (.34 - .08 * k) * s, .42 * s, m, 9, 0, (0, 0, k), .02 * s)
def balon():
    """Balon udara di atas lautan awan saat matahari terbit."""
    mulai('#8fb2e8', .9, atas='#ffd7b8', layar=['#ffb99a', '#ffd9b5', '#9fc1ea', '#4d7fc4']); W = [('#e8453c', '#fff1dc', '#f5a13a'), ('#1f6f8b', '#ffe2a8', '#f2705b'), ('#7a3fa0', '#ffd0e0', '#ffb347'), ('#f2b134', '#fff6e3', '#d1495b'), ('#2a9d8f', '#f4f1de', '#e76f51')]
    def udara(x, y, z, s, w, pt):
        u = np.linspace(0, 1, 60); pr = np.sin(PI * u ** .78) ** .8 * (1 - .12 * u); n = 192; q = np.linspace(0, TAU, n, endpoint=False); g = 16; zz = 1.25 * np.cos(PI * u * .93); rr = np.maximum(pr, .16 * (u > .9)) * 1.0; rr[-1] = .15; B = 1 + .035 * np.abs(np.sin(q * g / 2)); P = np.stack([rr[:, None] * np.cos(q) * B, rr[:, None] * np.sin(q) * B, zz[:, None] * np.ones(n)], -1) * s; C = np.zeros((60, n, 4))
        for j in range(n):
            k = int((j / n) * g) % len(w) if pt == 0 else 0
            for i in range(60): C[i, j] = hx(w[k] if pt == 0 else w[int(u[i] * 7) % 3] if pt == 1 else w[(int((j / n) * g) + int(u[i] * 6)) % 3])
        o = muka(P, bahan(kasar=.5, sss=.2, skala=.4, atribut='warna'), False, True, warna=C.reshape(-1, 4)); o.location = (x, y, z); o.rotation_euler = (0, .04, x); kotak((x, y, z - 1.86 * s), (.32 * s, .32 * s, .26 * s), bahan('#8a5a34', kasar=.8), .04 * s)
        for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1)): pipa([(x + a * .14 * s, y + b * .14 * s, z - 1.74 * s), (x + a * .12 * s, y + b * .12 * s, z - 1.2 * s)], .008 * s, bahan('#4a3626'), 6)
    udara(-.55, 0, 1.1, 1.25, W[0], 0); udara(1.75, 5, 3.4, .95, W[1], 2); udara(-2.2, 9, 4.6, .85, W[3], 1); udara(2.6, 13, .9, .9, W[2], 0); udara(-3.4, 16, 1.6, .9, W[4], 1); udara(.8, 22, 6.2, .8, W[3], 0)
    r = R0(4); m = timbul(bahan('#ffffff', kasar=1, kilau=0, pancar=.16, warna_pancar='#ffc9c0'), 2.2, .5, 5); kabut(m, ['#ffc2a6', '#ffd2b4', '#ffe2c6'], 16, 58, .9)
    for k in range(150):
        y = r.uniform(-5, 48); x = r.uniform(-1, 1) * (3.4 + y * .26); s = r.uniform(.8, 1.7) * (1 + y * .03); z = -5.6 + r.uniform(-.4, .3) + y * .02
        for _ in range(9): a = r.random() * TAU; q = r.random() ** .5; bola((x + math.cos(a) * q * s * 1.5, y + math.sin(a) * q * s, z + (1 - q) * s * .75 + r.uniform(0, .2)), s * r.uniform(.34, .66), m, 32)
    matahari((-.75, .45, -.42), 4.2, '#ffd9ae', 3); lampu((6, -8, 6), (0, 0, 0), 6, 300, '#bcd4ff'); kamera((0, -15, .6), (0, 0, .35), 48); return dict(spp=32, rupa='AgX - Punchy', pajanan=.05)
def stupa():
    """Deretan stupa berlubang di puncak candi saat fajar berkabut."""
    F = ['#ff9f6b', '#ffc48c', '#f7b3a0', '#7f86c6', '#38427f']; mulai('#5a5f9e', .75, atas='#ffb58a', layar=F); m = kabut(timbul(bahan('#6d5a55', kasar=.92, kilau=.2), 14, .35, 6), F, 13, 52, .95); m2 = kabut(timbul(bahan('#564843', kasar=.95, kilau=.2), 9, .4, 6), F, 13, 52, .95)
    def st(x, y, z, s):
        u = np.linspace(0, 1, 26); R = 1.0 * np.sqrt(np.clip(1 - u ** 3.1, 0, 1)) + 1e-3; n = 40; V = np.stack([R[:, None] * np.cos(np.linspace(0, TAU, n, endpoint=False)), R[:, None] * np.sin(np.linspace(0, TAU, n, endpoint=False)), (u * 1.5)[:, None] * np.ones(n)], -1); K = kisi(26, n, False, True); i = np.arange(len(K)) // n; j = np.arange(len(K)) % n; L = []
        for a, (ii, jj) in enumerate(zip(i, j)):
            b, c = divmod(ii - 2, 4); q = (jj + (b % 2) * 2) % 4
            if 0 <= b < 4 and c in (1, 2) and q in (1, 2): continue
            L.append(tuple(K[a]))
        o = jaring(V.reshape(-1, 3) * s, L, m, True); tebal(o, .13 * s, -1); o.location = (x, y, z + .34 * s); kotak((x, y, z + 1.98 * s), (.42 * s, .42 * s, .26 * s), m, .02 * s); tabung((x, y, z + 2.36 * s), .15 * s, .55 * s, m, 20, 0, (0, 0, 0), .06 * s)
        for k, (rr, h) in enumerate(((1.36, .14), (1.22, .12), (1.1, .12))): tabung((x, y, z + .06 * s + k * .12 * s), rr * s, h * s, m, 48, .02 * s)
    for k, (R, z, n) in enumerate(((9.5, -4.2, 19), (15.5, -3.4, 30))):
        tabung((0, 9 + 6 * k, z - .5), R + 1.7, 1.0, m2, 96, .03)
        for a in range(n): q = a / n * TAU + .08; st(R * math.sin(q), 9 + 6 * k - R * math.cos(q), z, 1.0)
    st(0, 24, -2.4, 3.4); st(-1.15, -3.4, -5.35, 1.3); tabung((0, -3, -5.75), 6, .8, m2, 96, .03); P = bahan('#000000', pancar=6, warna_pancar='#fff0cf'); bola((3.1, 60, 5.6), 3.0, P, 64)
    matahari((-.05, -.96, -.22), 3.2, '#ffb47a', 3); lampu((-9, -8, 9), (0, 2, -3), 6, 2300, '#aab6ff'); lampu((8, -7, 3), (0, 0, -3), 4, 1500, '#ffb48a'); kamera((0, -17, 1.2), (0, 3, .3), 46); return dict(spp=32, rupa='AgX - Punchy', pajanan=.2)
def gumuk():
    """Gumuk pasir berpunggung tajam, bayangan sore yang panjang."""
    F = ['#e8965a', '#ffc999', '#f3a58f', '#6f7fc0', '#2f4487']; mulai('#6b7fc2', .7, atas='#ffcaa0', layar=F); n = 1000; x = np.linspace(-1, 1, n)[:, None]; t = np.linspace(0, 1, 1500)[None]; y = -7 + 75 * t ** 1.7; X = x * (5 + (y + 9) * .5); q = .55 * np.sin(X * .16 + .9 + .6 * np.sin(y * .09)) + .35 * np.sin(y * .13 - X * .07 + 2) + .15 * np.sin(X * .41 + y * .2); a = X * .15 - y * .17 + q * 1.1; h = np.abs((a % 1) - .62) ; c = a % 1; A, B = (c / .62) ** 1.3, ((1 - c) / .38) ** 1.12; H = -np.log(np.exp(-26 * A) + np.exp(-26 * B)) / 26; Z = H * (1.7 + .7 * np.sin(X * .11 + y * .07 + 1)) * (.5 + .5 * np.tanh((y + 8) * .3)) + q * 1.7 + y * .03
    m = bahan('#e59a5c', kasar=.9, kilau=.15); timbul(m, 5, .16, 2, regang=(1, 7, 1)); kabut(m, F, 22, 90, .92, 1.2); muka(np.stack([X, y * np.ones_like(x), Z - 5.0], -1), m); bola((-3.4, 120, 21), 2.3, bahan('#000000', pancar=5, warna_pancar='#fff2d4'), 48)
    matahari((.82, .34, -.36), 4.0, '#ffcf9c', 1.2); kamera((0, -16, 1.4), (0, 6, .2), 50); return dict(spp=32, rupa='AgX - Punchy', pajanan=.1)
def laut():
    """Laut senja dengan ombak kecil yang memantulkan matahari."""
    F = ['#152a55', '#ff8a5c', '#ffc27a', '#d97a9a', '#4a3f86', '#1c2456']; mulai('#ffffff', 1.0, layar=['#ff9a5c', '#ff9a5c', '#ffb469', '#ff8a72', '#a04f8f', '#432f78', '#171c4a']); s = bpy.context.scene; w = s.world.node_tree
    g = w.nodes.new('ShaderNodeTexCoord'); sp = w.nodes.new('ShaderNodeSeparateXYZ'); r = w.nodes.new('ShaderNodeValToRGB'); w.links.new(g.outputs['Generated'], sp.inputs[0]); w.links.new(sp.outputs[2], r.inputs[0]); E = r.color_ramp.elements
    for _ in range(3): E.new(.5)
    for i, (p, c) in enumerate(((0, '#ffb06a'), (.1, '#ff8468'), (.25, '#b0568f'), (.5, '#4b357c'), (1, '#141a45'))): E[i].position = p; E[i].color = hx(c)
    b = [n for n in w.nodes if n.type == 'BACKGROUND'][0]; w.links.new(r.outputs[0], b.inputs[0])
    me = bpy.data.meshes.new('l'); o = bpy.data.objects.new('l', me); s.collection.objects.link(o); q = o.modifiers.new('o', 'OCEAN'); q.geometry_mode = 'GENERATE'; q.repeat_x = 5; q.repeat_y = 9; q.resolution = 13; q.viewport_resolution = 13; q.spatial_size = 26; q.size = .8; q.wave_scale = .75; q.choppiness = 1.1; q.wind_velocity = 7; q.wave_scale_min = .01; q.random_seed = 7; q.time = 3; m = kabut(bahan('#1a2c5c', kasar=.08, ior=1.33, kilau=.6), '#ff9a62', 60, 420, .9); me.materials.append(m); o.location = (-45, -10, -3.1)
    bola((0, 600, 62), 30, bahan('#000000', pancar=9, warna_pancar='#ffd79a'), 96); matahari((0, -.98, -.13), 1.6, '#ff9a5c', 3); kamera((0, -16, .9), (0, 60, 5.5), 34); return dict(spp=48, rupa='AgX - Punchy', pajanan=.1)
def teras():
    """Sawah terasering bertingkat, airnya memantulkan langit pagi."""
    F = ['#bcd9b0', '#e9efc6', '#fbe6bd', '#a9cbe0', '#6f9fce']; mulai('#a9c9e8', .9, atas='#fff0cf', layar=F); n = 1200; k = 1400; x = np.linspace(-1, 1, n)[:, None]; t = np.linspace(0, 1, k)[None]; y = -8 + 62 * t ** 1.45; X = x * (5.5 + (y + 10) * .42); h = 5.2 * derau2(X * .06 + 2, y * .05, 5, 3) + .10 * y + 1.3 * np.abs(X) ** .9 * .42; S = .55; a = h / S; f = a - np.floor(a); Z = (np.floor(a) + np.clip((f - .86) / .14, 0, 1) ** .8) * S; Z = Z + .1 * np.exp(-((f - .84) / .03) ** 2); air = (f < .8) & (np.floor(a) % 3 == 0); C = np.zeros((n, k, 4)); C[..., 3] = 1
    pal = np.array([hx(c)[:3] for c in ('#3f7d2c', '#6aa539', '#9cc447', '#c8cf56')]); w = (np.floor(a).astype(int) * 7 % 4); C[..., :3] = pal[w]; C[f > .8] = hx('#5a4a2a'); C[..., :3] *= (.86 + .3 * derau2(X * 7, y * 7, 9, 4))[..., None].clip(.5, 1.3)
    P = np.stack([X, y * np.ones_like(x), Z - 5.6], -1); m = kabut(bahan(kasar=.9, kilau=.2, atribut='warna'), F, 22, 74, .9); muka(P, m, warna=C.reshape(-1, 4)); Q = P.copy(); Q[..., 2] = np.where(air, (np.floor(a)) * S - 5.6 + .02, P[..., 2] - .4); muka(Q, kabut(bahan('#6d8a86', kasar=.03, kilau=.8), F, 22, 74, .9))
    r = R0(3); hj = kabut(bahan('#2f6b2f', kasar=.8), F, 22, 74, .9); kb = kabut(bahan('#6b4a2c', kasar=.9), F, 22, 74, .9)
    for _ in range(46):
        i, j = int(r.integers(60, n - 60)), int(r.integers(210, k - 60))
        if air[i, j] or abs(P[i, j, 0]) < 1.1 and P[i, j, 1] < 12: continue
        c = P[i, j]; s = r.uniform(.8, 1.5); pipa([(c[0], c[1], c[2]), (c[0] + .1 * s, c[1], c[2] + .9 * s), (c[0] + .3 * s, c[1], c[2] + 1.7 * s)], .035 * s, kb, 8)
        for q in range(9): b = q / 9 * TAU + r.random(); u = np.linspace(0, 1, 9)[:, None]; v = np.linspace(-1, 1, 3)[None]; L = np.stack([c[0] + .3 * s + (u * math.cos(b) - v * .07 * np.sin(PI * u) * math.sin(b)) * s * .85, c[1] + (u * math.sin(b) + v * .07 * np.sin(PI * u) * math.cos(b)) * s * .85, c[2] + 1.7 * s + (.42 * u - .95 * u ** 2.2) * s * np.ones_like(v)], -1); muka(L, hj)
    matahari((.7, .35, -.5), 4.4, '#ffe2ad', 2); kamera((0, -17, 4.6), (0, 8, -1.2), 44); return dict(spp=32, rupa='AgX - Punchy', pajanan=.15)
def teh():
    """Kebun teh: semak bulat berbaris mengikuti lekuk bukit."""
    F = ['#cfe3b4', '#f3efc4', '#ffe3b8', '#a8cfe2', '#74a9d6']; mulai('#b5d3ea', .9, atas='#fff1d6', layar=F); r = R0(5); f = lambda X, y: 2.9 * derau2(X * .055 + 4, y * .05 + 1, 8, 2) + .085 * y + .02 * X * X * .4
    x = np.linspace(-1, 1, 200)[:, None]; t = np.linspace(0, 1, 260)[None]; y = -10 + 80 * t ** 1.4; X = x * (7 + (y + 10) * .48); g = kabut(bahan('#5d6b34', kasar=1), F, 20, 80, .92); muka(np.stack([X, y * np.ones_like(x), f(X, y) - 5.2], -1), g); M = [kabut(timbul(bahan(c, kasar=.85, kilau=.25), 9, .9, 4), F, 20, 80, .92) for c in ('#3f7a2a', '#4f8d2f', '#6aa338')]; B = [bola((0, 0, -99), 1, M[k], 24) for k in range(3)]; a = -9.0
    while a < 62:
        L = 5.5 + (a + 10) * .46; s = .42; b = -L
        while b < L:
            X1 = b + r.uniform(-.05, .05); Y1 = a + 1.5 * math.sin(b * .22 + a * .06) + .8 * math.sin(b * .5)
            if abs(((b + 60 + .8 * math.sin(a * .3)) % 6.5) - 3.2) > .32: salin(B[int(r.integers(3))], (X1, Y1, float(f(np.array(X1), np.array(Y1))) - 5.05), (s * 1.12, s, s * r.uniform(.72, .9)), (0, 0, r.random() * 6))
            b += .62
        a += 1.02
    for px, py, s in ((-2.6, 13, 2.3), (4.8, 24, 2.8), (-9, 34, 3), (1.6, 40, 2.6)): z = float(f(np.array(px), np.array(py))) - 5.3; pohon_bulat((px, py, z), s, kabut(bahan('#2f6430', kasar=.9), F, 20, 80, .92), kabut(bahan('#5b4028'), F, 20, 80, .92), r)
    matahari((.72, .2, -.46), 4.6, '#ffe4b5', 2); kamera((0, -17, 4.2), (0, 8, -.9), 44); return dict(spp=28, rupa='AgX - Punchy', pajanan=.1)
def mendung():
    """Mega mendung: awan berlapis biru yang ditumpuk seperti relief kertas."""
    mulai('#0d1f4d', .55, atas='#8fc3ff', layar=['#0a1a44', '#0f2b66']); W = ['#fff6e6', '#d8ecff', '#a7d1fb', '#6fa9ec', '#3d7bd1', '#2456a8', '#163a7d', '#0f2759']
    from shapely.geometry import Point; from shapely.ops import unary_union
    def awan(x, y, z, s, bal=1, emas=False):
        A = [(0, 0, 1.0), (1.15, -.16, .82), (2.15, -.36, .6), (-1.05, -.2, .78), (-1.95, -.42, .52), (.5, .52, .74), (-.4, .48, .7), (2.85, -.5, .36), (-2.55, -.54, .3)]; U = unary_union([Point(a * bal, b).buffer(c, 48) for a, b, c in A]).buffer(.12).buffer(-.12)
        for k in range(7):
            G = U.buffer(-(k * .125)); G = [G] if G.geom_type == 'Polygon' else list(G.geoms); c = W[6 - k] if not emas else ['#7a1f2b', '#a8323a', '#d2574a', '#ee8a5c', '#ffb87a', '#ffdca8', '#fff6e6'][k]
            for g in G:
                if g.is_empty or g.area < .01: continue
                q = np.array(g.exterior.coords)[:-1]; lempeng(q * s, .09, bahan(c, kasar=.6, kilau=.3), .02, p=(x, y, z + k * .085))
    for x, y, z, s, b, e in ((-1.25, 4.7, 0, .8, 1, 0), (1.9, 3.1, .35, .92, -1, 0), (-1.55, 1.5, .1, .98, 1, 0), (1.35, -.15, .7, 1.02, -1, 1), (-1.5, -1.95, .45, 1.0, 1, 0), (1.75, -3.45, .15, 1.0, -1, 0), (-1.0, -5.05, .8, 1.05, 1, 0), (2.5, 5.75, .05, .7, 1, 0)): awan(x, y, z, s, b, e)
    lampu((-5, 6, 9), (0, 0, 0), 2, 1300, '#fff2dc'); lampu((5, -6, 7), (0, 0, 0), 6, 240, '#9fc4ff'); kamera((0, 0, 24), (0, 0, 0), orto=10.8); return dict(spp=28, rupa='AgX - Medium High Contrast', pajanan=.2)
def lorong():
    """Lorong lengkung masjid yang berulang menuju cahaya."""
    F = ['#ffe1ae', '#ffd08a']; mulai('#4a68c0', .8, atas='#2a3f86', layar=['#ffcf8a', '#fff1d0', '#ffcf8a']); r = R0(1)
    def busur(w, h, n=60):  # lengkung runcing
        t = np.linspace(0, 1, n); xx = w * np.cos(t * PI / 2) ** .92; zz = h + (w * 1.35) * np.sin(t * PI / 2) ** .8; return np.r_[[(w, -6)], np.c_[xx, zz], np.c_[-xx[::-1], zz[::-1]], [(-w, -6)]]
    m = timbul(bahan('#2b477f', kasar=.6), 6, .06, 4); m2 = bahan('#f0c67a', kasar=.35, logam=.6); L = bahan('#22365f', kasar=.18, kilau=.6)
    for k in range(12):
        y = k * 2.6; K = [(-7, -6), (7, -6), (7, 9), (-7, 9)]; lempeng(K, .55, m, .02, (busur(1.55, .6)[::-1],), p=(0, y, 0), putar=(PI / 2, 0, 0)); B = busur(1.62, .62); pipa(np.c_[B[:, 0], np.full(len(B), y - .3), B[:, 1]], .035, m2, 10); B = busur(1.9, .75); pipa(np.c_[B[:, 0], np.full(len(B), y - .3), B[:, 1]], .018, m2, 8)
        if k % 2 == 0 and k: z = 1.5; bola((0, y + 1.3, z), .16, bahan('#000000', pancar=14, warna_pancar='#ffc77a'), 24, (1, 1, 1.25)); pipa([(0, y + 1.3, z), (0, y + 1.3, 5)], .008, m2, 6); lampu((0, y + 1.3, z - .3), (0, y + 1.3, -6), .5, 60, '#ffb765')
    kotak((0, 14, -4.1), (14, 44, .1), L); muka(np.array([[(-9, 33, -9), (9, 33, -9)], [(-9, 33, 12), (9, 33, 12)]], float), nyala('#ffe6b8', 1.0)); lampu((0, 32.5, 1), (0, 0, -1), (7, 9), 5200, '#ffd89a', tampak=False); lampu((0, -5, 6), (0, 3, 0), 5, 260, '#7f9cff'); kamera((0, -8.6, -.9), (0, 14, -.55), 40); return dict(spp=48, rupa='AgX - Punchy', pajanan=.25)
