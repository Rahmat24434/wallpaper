from bl3 import *
R0 = np.random.default_rng
def kelopak(n, L, l, ang, m, W, p=(0, 0, 0), lengkung=.6, geser=0, cekung=.35, lancip=.8):
    """n kelopak mengelilingi pusat; ang = kemiringan dari mendatar (radian)."""
    u = np.linspace(0, 1, 26)[:, None]; v = np.linspace(-1, 1, 17)[None]; w = l * np.sin(PI * np.clip(u, 0, 1) ** lancip) ** .75 * (1 - .15 * u) + .02; x = w * v; a = ang + lengkung * (u - .35); r = np.cumsum(np.cos(a) * L / 25, 0); z = np.cumsum(np.sin(a) * L / 25, 0) + cekung * (v * v) * w * .9; C = np.array([[tangga(W, float(q)) for _ in range(17)] for q in u[:, 0]])
    for i in range(n): b = i / n * TAU + geser; X = r * np.cos(b) - x * np.sin(b); Y = r * np.sin(b) + x * np.cos(b); o = muka(np.stack([X + p[0], Y + p[1], z * np.ones_like(v) + p[2]], -1), m, warna=C.reshape(-1, 4)); tebal(o, .012 * L)
def teratai():
    """Teratai merah muda di kolam gelap, malam dengan kunang-kunang."""
    mulai('#0a1a33', .5, atas='#2a4a86', layar=['#050d1c', '#0a1d38']); r = R0(6); m = bahan(kasar=.45, sss=.35, skala=.3, jari=(1, .35, .4), atribut='warna', kilau=.3); W = ['#fff0e6', '#ffd0dd', '#ff86b0', '#f0407f']; z = -2.2
    for n, L, l, a, g in ((9, 1.9, .46, .10, 0), (9, 1.8, .46, .42, .35), (8, 1.62, .44, .78, .1), (7, 1.35, .38, 1.12, .5), (5, 1.0, .3, 1.38, .2)): kelopak(n, L, l, a, m, W, (0, 0, z), .55, g)
    tabung((0, 0, z + .42), .2, .3, bahan('#ffd24d', kasar=.5), 32, .03, r2=.3)
    for i in range(46): b = r.random() * TAU; q = .3 + r.random() * .22; pipa([(.2 * math.cos(b), .2 * math.sin(b), z + .25), (q * math.cos(b), q * math.sin(b), z + .62 + r.random() * .2)], .012, bahan('#ffb52e', pancar=.6), 6)
    dn = bahan('#1d6b4a', kasar=.35, lapis=.4, sss=.1)
    for x, y, s, g in ((-1.9, .9, 1.35, .5), (2.1, 1.8, 1.6, 2.2), (-.6, -2.4, 1.15, 4.4), (1.9, -1.7, 1.0, 5.4), (-2.7, 3.8, 1.5, 1), (.7, 4.4, 1.7, 3.4), (-2.4, -3.0, .8, 2.6), (3.2, 5.6, 1.4, .3)):
        q = np.linspace(.13, TAU - .13, 80); G = np.r_[[(0.04, 0)], np.c_[np.cos(q), np.sin(q)] * (1 + .02 * np.sin(q * 9))[:, None]]; o = daun(G, .07, m=dn, bentuk=lambda a, b: (a, b, .06 * (a * a + b * b) ** 2 + .012 * np.sin(np.arctan2(b, a) * 11) * np.hypot(a, b))); o.location = (x, y, z - .28); o.scale = (s,) * 3; o.rotation_euler = (0, 0, g)
    a = timbul(bahan('#04101f', kasar=.04, kilau=.8), 1.3, .10, 2); kotak((0, 10, z - .36), (40, 50, .04), a)
    for i in range(60): bola((r.uniform(-3.4, 3.4), r.uniform(-4, 9), z + r.uniform(.2, 6.6)), r.choice([.009, .013, .02]), nyala('#ffd98a', 26), 12)
    lampu((-4, -3, 5), (0, 0, z), 2.5, 420, '#ffd6e6'); lampu((4, 5, 5), (0, 0, z), 4, 520, '#6fa0ff').visible_glossy = False; lampu((0, 0, z + .7), (0, 0, z + 3), .5, 18, '#ffcf7a'); kamera((0, -11.5, 6.2), (0, .1, -1.0), 58, fokus=12.6, bukaan=.9); return dict(spp=48, pajanan=.35)
def jamur():
    """Jamur bercahaya di lantai hutan yang gelap."""
    F = ['#04131a', '#07303a', '#0b4a52', '#06222e']; mulai('#0a3340', .3, atas='#0f5560', layar=F); r = R0(9); T = [('#29f0d0', '#0b8f9e'), ('#7af7ff', '#2a7bff'), ('#c08bff', '#5a35d6'), ('#ffb36b', '#e0508a')]
    def jm(x, y, z, s, w, mir=0):
        a, b = T[w]; u = np.linspace(0, 1, 34); R = np.r_[np.sin(u * PI / 2) ** .9, np.linspace(1, .1, 12)]; Z = np.r_[.72 * np.cos(u * PI / 2) ** .85, -.05 + .10 * np.linspace(0, 1, 12) ** .5]; q = np.linspace(0, TAU, 72, endpoint=False); P = np.stack([R[:, None] * np.cos(q), R[:, None] * np.sin(q), Z[:, None] * np.ones(72)], -1) * s; C = np.array([[tangga(['#ffffff', a, b], min(1, i / 33)) if i < 34 else tangga([a, '#ffffff'], (i - 34) / 11) for _ in range(72)] for i in range(46)]); o = muka(P, bahan(kasar=.35, sss=.3, skala=.3, pancar=1.15, atribut='warna'), False, True, warna=C.reshape(-1, 4)); H = 1.7 * s; o.location = (x + mir * H * .5, y, z + H); o.rotation_euler = (0, mir * .4, r.random() * 6); t = np.linspace(0, 1, 16); pipa(np.c_[x + mir * H * .5 * t ** 1.6, np.full(16, y), z - .2 + (H + .2) * t], s * (.17 - .05 * t), gradien(bahan(kasar=.5, sss=.3, pancar=.32), [b, a, '#ffffff'], dari=0, ke=1, ruang='Generated', pancar=True), 20); lampu((x + mir * H * .5, y, z + H - .1 * s), (x, y, z - 3), s * 1.5, 60 * s * s, a)
        for k in range(9): e = r.random() * TAU; t = r.uniform(.25, .85); bola((x + mir * H * .5 + s * math.sin(t * PI / 2) * math.cos(e), y + s * math.sin(t * PI / 2) * math.sin(e), z + H + .72 * s * math.cos(t * PI / 2) ** .85), s * r.uniform(.05, .11), nyala('#ffffff', 1.6), 14, (1, 1, .6))
    for q in ((-.35, 0, -4.4, 1.15, 0, .12), (1.35, .9, -4.6, .8, 1, -.1), (-1.75, 1.2, -4.5, .72, 2, .1), (.75, -1.5, -4.75, .42, 3, .2), (-1.05, -1.5, -4.75, .36, 1, -.2), (2.3, 2.6, -4.3, .6, 2, .1), (-2.7, 3, -4.1, .85, 0, .1), (.3, 4.4, -3.9, .95, 1, 0)): jm(*q)
    n = 260; x = np.linspace(-7, 7, n)[:, None]; y = np.linspace(-5, 14, n)[None]; tn = kabut(timbul(bahan('#0d3a2c', kasar=.95), 7, 1.0, 6), F, 12, 34, .95); muka(np.stack([x * np.ones_like(y), y * np.ones_like(x), -4.75 + .35 * derau2(x * .7, y * .7, 3, 4) + .02 * (y + 4)], -1), tn); g = kabut(bahan('#0f4a38', kasar=.8), F, 12, 34, .95)
    for _ in range(900): a, b = r.uniform(-4.5, 4.5), r.uniform(-4, 9); h = r.uniform(.15, .62); c = r.uniform(-.3, .3); t = np.linspace(0, 1, 6); pipa(np.c_[a + c * t * t, np.full(6, b), -4.75 + h * t], .013 * (1 - .85 * t), g, 5)
    bt = kabut(timbul(bahan('#0a2a30', kasar=1), 5, .8, 5), F, 10, 26, .97)
    for a, b, s in ((-3.3, 7, .6), (3.0, 8.5, .75), (-1.2, 13, .6), (1.4, 16, .7), (-4.6, 12, .8), (4.8, 13, .7)): pipa([(a, b, -6), (a + .2, b, 0), (a - .1, b, 5), (a + .15, b, 11)], [s * 1.3, s, s * .9, s * .85], bt, 24)
    for i in range(90): bola((r.uniform(-3.4, 3.4), r.uniform(-3, 9), r.uniform(-4, 5.4)), r.choice([.009, .015, .024]), nyala(['#8ffcff', '#ffe3a0', '#c9a6ff'][i % 3], 20), 12)
    kamera((0, -13, -1.7), (0, 0, -1.6), 46, fokus=13, bukaan=1.0); return dict(spp=40, pajanan=.15)
def ubur():
    """Ubur-ubur bercahaya melayang di laut gelap."""
    mulai('#020814', .2, layar=['#020510', '#04132e', '#020510']); r = R0(4)
    def ub(x, y, z, s, a, b, k, mir):
        u = np.linspace(0, 1, 60)[:, None]; q = np.linspace(0, TAU, 160, endpoint=False)[None]; g = 1 + .05 * np.cos(q * 8) * u ** 2; R = np.sin(u * PI * .62) ** .8 * g; Z = .95 * np.cos(u * PI * .62) - .06 * np.cos(q * 16) * u ** 6; E = Matrix.Rotation(mir, 4, 'Y'); O = []
        for f, kk, pk in ((1.0, k, 2.2), (.8, k * .7, 1.4)): O.append(muka(np.stack([R * np.cos(q), R * np.sin(q), Z * np.ones_like(q)], -1) * f, aura(a, b, kk, pk, .05), False, True))
        for i in range(4): e = i / 4 * TAU + .4; O.append(torus((.27 * math.cos(e), .27 * math.sin(e), .42), .17, .035, aura('#ffffff', b, k * 1.6, .8, .2), 60, 14))
        for i in range(26):
            e = i / 26 * TAU; t = np.linspace(0, 1, 70); L = r.uniform(2.2, 4.4); f = r.uniform(3, 6); h = r.random() * 6; O.append(pipa(np.c_[(.93 - .35 * t) * np.cos(e) + .10 * np.sin(t * f * 2 + h) * t, (.93 - .35 * t) * np.sin(e) + .1 * np.cos(t * f * 2 + h) * t, -.32 - L * t], .011 * (1 - .8 * t), aura(b, '#ffffff', k * .8, .5, .25), 7))
        for i in range(5):
            e = i / 5 * TAU; t = np.linspace(0, 1, 90)[:, None]; v = np.linspace(-1, 1, 9)[None]; L = 2.6 + .5 * r.random(); h = r.random() * 6; w = .17 * (1 - .75 * t) * (1 + .35 * np.sin(t * 34 + h)); cx = .22 * math.cos(e) + .13 * np.sin(t * 7 + h); cy = .22 * math.sin(e) + .13 * np.cos(t * 6 + h); O.append(muka(np.stack([cx + w * v * np.cos(t * 5 + e), cy + w * v * np.sin(t * 5 + e), .2 - L * t + .05 * np.sin(v * 5 + t * 40)], -1), aura(a, '#ffffff', k * .55, .9, .12)))
        pindah(O, Matrix.Translation((x, y, z)) @ E @ Matrix.Scale(s, 4))
    ub(.05, 0, 1.0, 1.55, '#4d5bff', '#ff8be0', 1.5, .16); ub(-1.75, 5, 4.3, .8, '#1f7bff', '#7ff3ff', .85, -.25); ub(2.4, 7, -2.2, .85, '#6b35ff', '#b58bff', .7, .3); ub(-2.6, 8, -4.2, .7, '#0f6bd6', '#6be0ff', .5, -.1)
    for i in range(170): y = r.uniform(-4, 12); bola((r.uniform(-4, 4), y, r.uniform(-6.5, 7)), r.choice([.008, .013, .022]), nyala('#9fe8ff', r.uniform(1.5, 8)), 10)
    kamera((0, -15, 0), (0, 0, 0), 50, fokus=15, bukaan=1.2); return dict(spp=48, tembus=4)
def monstera():
    """Daun monstera dan palem bertumpuk, disinari dari samping."""
    from shapely.geometry import Polygon, Point, LineString; from shapely import affinity; from shapely.ops import unary_union
    mulai('#0c2a22', .55, atas='#7fd6b0', layar=['#06201a', '#0b2f26']); r = R0(7)
    t = np.linspace(0, TAU, 240, endpoint=False); G = np.c_[.98 * np.sin(t) * (1 - .10 * np.cos(t)) , -1.15 * np.cos(t) * (1 + .1 * np.cos(t)) + .34 * np.exp(-((np.abs(((t + PI) % TAU) - PI)) / .5) ** 2)]; P = Polygon(G).buffer(0); S = []
    for sd in (-1, 1):
        for k, (y, a, l) in enumerate(((-.62, -.55, 1.0), (-.22, -.22, 1.05), (.18, .12, 1.1), (.55, .5, 1.0))): S.append(affinity.rotate(affinity.scale(Point(sd * .78, y + .05 * k).buffer(1, 24), .58, .085), math.degrees(a) * sd, origin=(sd * .2, y)))
        for y, a in ((-.42, -.4), (-.02, 0), (.36, .3)): S.append(affinity.rotate(affinity.scale(Point(sd * .30, y).buffer(1, 16), .13, .042), math.degrees(a) * sd + 12 * sd))
    M = P.difference(unary_union(S)).buffer(-.012).buffer(.012); M = M if M.geom_type == 'Polygon' else max(M.geoms, key=lambda q: q.area); ex = np.array(M.exterior.coords)[:-1]; lb = [np.array(q.coords)[:-1] for q in M.interiors]
    def md(p, s, rot, w1, w2):
        def b(x, y): return x, y, .22 * (1 - np.exp(-np.abs(x) * 3.2)) * .8 - .30 * (x * x) - .22 * (y + .2) ** 2 + .016 * np.sin(np.abs(x) * 0 + (y - np.abs(x) * .45) * 34)
        o = daun(ex, .035, lb, b, bahan(kasar=.48, lapis=.12, kasar_lapis=.3, sss=.15, skala=.2, atribut='warna'), warna=lambda x, y: np.array([campur(w1, w2, float(np.clip(.5 + .5 * b_ - .9 * np.exp(-abs(a_) * 26), 0, 1))) for a_, b_ in zip(x, y)])); tebal(o, .012); o.location = p; o.scale = (s,) * 3; o.rotation_euler = rot; q = pipa(np.c_[np.zeros(20), np.linspace(-1.1, 1.0, 20), .02 - .22 * (np.linspace(-1.1, 1.0, 20) + .2) ** 2], np.linspace(.028, .006, 20), bahan('#a8d98a', kasar=.5), 10); q.location, q.scale, q.rotation_euler = o.location, o.scale, o.rotation_euler
    def palem(p, s, rot, w):
        m = bahan(w, kasar=.4, lapis=.25); a = np.linspace(0, 1, 34); O = [pipa(np.c_[np.zeros(34), a * 3.2, .5 * a - .75 * a * a], .035 * (1 - .8 * a), m, 8)]
        for i in range(3, 34):
            for sd in (-1, 1):
                L = 1.15 * math.sin(PI * min(1, a[i] * .9 + .1)) ** .7; u = np.linspace(0, 1, 10)[:, None]; v = np.linspace(-1, 1, 3)[None]; c = 1.0 - .5 * a[i]; O.append(muka(np.stack([sd * (u * L * math.sin(c) + v * .034 * np.sin(PI * u ** .7) * math.cos(c)), a[i] * 3.2 + u * L * math.cos(c) - v * .034 * np.sin(PI * u ** .7) * math.sin(c), .5 * a[i] - .75 * a[i] ** 2 - .35 * u * u * L - np.abs(v) * .02], -1), m))
        from mathutils import Euler; E = Matrix.Translation(p) @ Euler(rot).to_matrix().to_4x4() @ Matrix.Scale(s, 4)
        pindah(O, E)
    palem((-2.6, -4.5, -1.2), 1.7, (0, 0, -.45), '#1f7a55'); palem((2.8, 5.4, -1.3), 1.6, (0, 0, 2.7), '#17664a'); palem((-3, 3.0, -1.7), 1.7, (0, 0, -1.1), '#12523f'); palem((3.0, -2.5, -1.6), 1.7, (0, 0, .9), '#135a44')
    md((.95, 2.85, .2), 1.75, (.15, -.2, 2.75), '#0c4a34', '#3fae6a'); md((-1.35, .35, .65), 1.85, (-.1, .22, 1.0), '#0f5a3b', '#58c97a'); md((1.35, -1.55, .95), 1.7, (.1, -.25, -.75), '#0b4632', '#35a064'); md((-.75, -4.1, 1.3), 1.95, (-.15, .1, .45), '#136546', '#74d98a'); md((-1.65, 4.9, -.2), 1.35, (0, .2, 2.2), '#0a3d2d', '#2b8f5c')
    lampu((-6, 5, 5), (0, 0, 0), 2, 1250, '#fff3cf'); lampu((5, -5, 4), (0, -1, 0), 3, 420, '#7fffd0'); kamera((0, 0, 22), (0, 0, 0), orto=10.6); return dict(spp=36, pajanan=.2)
def kaktus():
    """Tiga kaktus kecil dalam pot di atas rak, cahaya siang yang lembut."""
    mulai('#ffd3bd', .9, atas='#fff7ee', layar=['#ffb79c', '#ffd8c2', '#ffeadd']); r = R0(3); kotak((0, 0, -4.35), (14, 5, .35), bahan('#fff3e8', kasar=.6), .06); kotak((0, 2.6, 0), (30, .1, 30), bahan('#ffc4aa', kasar=.95))
    def tb(x, y, z, R, H, n, w, m0=.16):
        u = np.linspace(0, 1, 70); pr = np.where(u < .15, .8 + .2 * np.sin(u / .15 * PI / 2), 1) * np.where(u > .7, np.sqrt(np.clip(1 - ((u - .7) / .3) ** 2.2, 0, 1)), 1); q = np.linspace(0, TAU, 288, endpoint=False); g = 1 - m0 * np.abs(np.sin(q * n / 2)) ** .8 * 0 + m0 * (np.abs(np.cos(q * n / 2)) ** .7 - .6); P = np.stack([pr[:, None] * R * g * np.cos(q), pr[:, None] * R * g * np.sin(q), (u * H)[:, None] * np.ones(288)], -1); C = np.array([tangga(w, .5 + .5 * abs(math.cos(a * n / 2)) - .15) for a in q]); o = muka(P, bahan(kasar=.5, sss=.15, skala=.2, atribut='warna'), False, True, warna=np.tile(C, (70, 1))); o.location = (x, y, z); d = bahan('#fff8e6', kasar=.6)
        for k in range(n):
            a = k * TAU / n * 1.0
            for j in np.linspace(.1, .95, int(H * 5)):
                rr = float(np.interp(j, u, pr)) * R * (1 + m0 * .4); c = np.array([x + rr * math.cos(a), y + rr * math.sin(a), z + j * H])
                for e in range(4): b = c + np.array([math.cos(a + r.uniform(-.9, .9)), math.sin(a + r.uniform(-.9, .9)), r.uniform(-.6, .9)]) * R * .2; pipa([c, b], [.006, .002], d, 4)
    def pot(x, y, z, R, H, w): u = np.array([0, .02, .78, .78, .98, 1, 1, .8]); q = np.array([.68, .72, .9, 1.02, 1.04, 1.02, .92, .88]); a = np.linspace(0, TAU, 96, endpoint=False); o = muka(np.stack([q[:, None] * R * np.cos(a), q[:, None] * R * np.sin(a), (u * H)[:, None] * np.ones(96)], -1), bahan(w, kasar=.55, lapis=.1), False, True); tajam(o); o.location = (x, y, z); tabung((x, y, z + H * .86), R * .9, .05, bahan('#7a5238', kasar=1), 48)
    zz = -4.17; H = ['#1f7a5a', '#43b07f', '#8fe0a8']; pot(-.05, 0, zz, .82, 1.15, '#e2603f'); tb(-.05, 0, zz + .95, .62, 3.5, 11, H); pot(-1.55, .15, zz, .62, .82, '#fff4e6'); tb(-1.55, .15, zz + .68, .62, 1.05, 14, ['#2b8a72', '#57c49a', '#c5f0c8']); pot(1.45, .1, zz, .66, .95, '#2f6f8f'); tb(1.45, .1, zz + .78, .42, 2.0, 9, H)
    for s, a, h, L in ((1, .0, 1.6, .85), (-1, 0, 2.15, .7)): t = np.linspace(0, 1, 30); C = np.c_[-.05 + s * (.5 + .55 * np.sin(np.clip(t * 1.6, 0, 1) * PI / 2)), np.zeros(30), zz + .95 + h + np.maximum(0, t - .32) * L * 1.9]; pipa(C, .24 * np.where(t > .85, np.sqrt(np.clip(1 - ((t - .85) / .15) ** 2, 0.02, 1)), 1), bahan('#3aa676', kasar=.5, sss=.15), 24)
    kelopak(9, .34, .09, .5, bahan(kasar=.5, sss=.2, atribut='warna'), ['#ffe27a', '#ff6fa0', '#ff4f8a'], (-.05, 0, zz + 4.42), .4); kelopak(8, .24, .07, .6, bahan(kasar=.5, atribut='warna'), ['#fff', '#fff'] and ['#fff2b0', '#ffb14d'], (-1.55, .15, zz + 1.74), .4)
    matahari((.62, .55, -.62), 3.4, '#ffe9cf', 4); lampu((-5, -7, 5), (0, 0, -2), 5, 260, '#fff6ee'); kamera((0, -15, -.6), (0, 0, -.95), 58); return dict(spp=32, pajanan=-.05)
def sabit():
    """Bulan sabit dan bintang empuk menggantung di antara awan."""
    mulai('#2b2a72', .75, atas='#ffc9d9', layar=['#ff9fb0', '#a06ad0', '#3b3a94', '#23245f']); r = R0(8); from shapely.geometry import Point
    G = Point(0, 0).buffer(1.55, 96).difference(Point(.78, .32).buffer(1.28, 96)); G = G.buffer(-.2, 48).buffer(.2, 48); lempeng(np.array(G.exterior.coords)[:-1], .62, bahan('#ffd257', kasar=.28, lapis=.6, sss=.15, skala=.3), .19, p=(-.1, 0, .9), putar=(PI / 2, 0, 0), seg=10)
    def bt(x, y, z, s, w): a = np.arange(10) / 10 * TAU + PI / 2; q = np.where(np.arange(10) % 2 == 0, 1, .56); from shapely.geometry import Polygon; P = Polygon(np.c_[q * np.cos(a), q * np.sin(a)]).buffer(-.16).buffer(.2, 16); lempeng(np.array(P.exterior.coords)[:-1] * s, .42 * s, bahan(w, kasar=.25, lapis=.7, sss=.1), .17 * s, p=(x, y, z), putar=(PI / 2, 0, r.uniform(-.2, .2)), seg=8); pipa([(x, y, z + s * .9), (x, y, 9)], .008, bahan('#ffe9b0', kasar=.4, logam=.6), 6)
    for q in ((1.25, .2, 2.2, .42, '#ffe08a'), (-1.45, .5, 3.4, .32, '#ff9fc0'), (.55, 1, 4.1, .24, '#8fe3ff'), (1.55, -.2, .25, .26, '#ffb0d0'), (-1.6, .3, -.6, .24, '#ffe9b5')): bt(*q)
    m = bahan('#fff4fb', kasar=.85, sss=.4, skala=.8, jari=(1, .7, .8), kilau=.2)
    def aw(x, y, z, s): B = [(a, r.uniform(-.2, .3), b, c) for a, b, c in ((0, .25, .85), (-.95, 0, .66), (.95, .02, .68), (-1.75, -.18, .46), (1.75, -.16, .48), (.45, .6, .52), (-.5, .52, .5), (1.3, .36, .4), (-1.35, .3, .4), (0, .95, .34), (.9, .62, .34), (-.95, .6, .3))]; f = lambda X, Y, Z: -np.log(sum(np.exp(-13 * (np.sqrt((X - a) ** 2 + (Y - b) ** 2 + (Z - c) ** 2) - d)) for a, b, c, d in B)) / 13 + 6 * np.clip(-.42 - Z, 0, None) ** 1.5; o = sdf(f, (-2.6, -1.3, -1), (2.6, 1.3, 1.6), 130, m); o.location = (x, y, z); o.scale = (s,) * 3
    aw(-1.1, -1.0, -2.6, 1.0); aw(1.55, .4, -1.7, .85); aw(.5, -2.2, -4.3, 1.35); aw(-2.0, 1.6, -4.4, 1.3); aw(2.4, 2.4, -3.8, 1.2); aw(-1.9, 2.6, 1.5, .5); aw(1.9, 3.0, 3.2, .45)
    lampu((-5, -7, 6), (0, 0, 0), 3.5, 760, '#fff0dc'); lampu((5, -5, -3), (0, 0, -2), 4, 330, '#ff8fc7'); lampu((3, 5, 4), (0, 0, 0), 4, 420, '#8fb0ff'); kamera((0, -16, .2), (0, 0, .1), 58); return dict(spp=36, pajanan=.05)
def hati():
    """Balon hati mengilap berwarna-warni melayang ke atas."""
    mulai(kuat=1.0, studio=['#ffd9e4', '#fff6f2', '#ffb3c8', '#ffffff', '#ffc9a8'], layar=['#ff8fa8', '#ffc0cb', '#ffe9ea']); f = lambda X, Y, Z: (X * X + 2.0 * Y * Y + Z * Z - 1) ** 3 - X * X * Z ** 3 - .06 * Y * Y * Z ** 3; h = sdf(f, (-1.4, -.9, -1.25), (1.4, .9, 1.45), 170, bahan('#ff2f5e'), isi=0.0); h.location = (0, 0, -99); W = ['#ff2450', '#ff5c86', '#ffb0c4', '#ff7a4d', '#d9143f', '#ffd257', '#ffffff']; M = [bahan(c, kasar=.13, logam=.35, lapis=.8, kasar_lapis=.03) for c in W]
    for x, y, z, s, k, a in ((-.55, 0, .9, 1.12, 0, .15), (1.35, .9, 2.3, .82, 1, -.2), (-1.45, 1.5, 3.3, .7, 3, .25), (.85, -.7, -.65, .72, 2, -.1), (-1.6, -.2, -1.1, .62, 1, .3), (.45, 1.9, 4.6, .62, 4, -.12), (1.9, 1.4, -.2, .6, 5, .2), (-.2, .9, -2.4, .55, 6, .1), (1.5, -.1, -2.6, .5, 0, -.3), (-1.9, 2.2, 1.6, .5, 6, -.2), (-1.3, .4, -3.6, .42, 4, .2), (.55, .5, -4.4, .34, 1, 0)): salin(h, (x, y, z), s, (.05, a, a * 1.6), M[k]); t = np.linspace(0, 1, 40); pipa(np.c_[x - .9 * s * math.sin(a) + .08 * np.sin(t * 7 + x) * t, np.full(40, y), z - .98 * s - 2.6 * t], .007, bahan('#fff0ea', kasar=.4), 6)
    lampu((-4, -7, 6), (0, 0, 1), 2.6, 480); lampu((5, -4, 0), (0, 0, 0), 3, 200, '#ffd0a8'); kamera((0, -16, .3), (0, 0, .2), 58); return dict(spp=36, pajanan=0)
