from bl3 import *
R0 = np.random.default_rng
def intan():
    """Butiran intan Martapura berserakan di atas kaca hitam."""
    mulai(kuat=1.0, studio=['#000004', '#0a1030', '#ffffff', '#101a3a', '#cfe4ff'], layar=['#04050c', '#0a0e20', '#04050c']); r = R0(8); m = bahan('#ffffff', kasar=0, kaca=1, ior=2.2)
    def rb():
        V, F = [], []; ad = lambda R, z, n, o: [V.append((R * math.cos(i / n * TAU + o), R * math.sin(i / n * TAU + o), z)) or len(V) - 1 for i in range(n)]; T = ad(.56, .34, 8, PI / 8); C = ad(.80, .19, 8, 0); G = ad(1, .02, 16, 0); g = ad(1, -.02, 16, 0); L = ad(.24, -.66, 8, PI / 8); V.append((0, 0, -.86)); k = len(V) - 1; F.append(tuple(T))
        for i in range(8): j = (i + 1) % 8; F.append((T[i - 1], C[i], T[i])); F.append((T[i], C[i], G[2 * i], )) if 0 else None; F.append((C[i], G[2 * i], G[2 * i + 1])); F.append((C[i], G[(2 * i - 1) % 16], G[2 * i])); F.append((T[i], C[i], G[2 * i + 1], C[j])); F.append((g[2 * i], L[i], g[2 * i + 1])); F.append((g[2 * i + 1], L[i], g[(2 * i + 2) % 16])); F.append((g[2 * i], L[i - 1], k, L[i]))
        for i in range(16): j = (i + 1) % 16; F.append((G[i], g[i], g[j], G[j]))
        return jaring(V, F, m, False)
    a = rb(); a.location = (0, 0, -99); B = []
    for x, y, s in ((-.35, -.3, 1.25), (1.35, .9, .85), (-1.75, 1.5, .7), (1.05, -1.75, .62), (-1.45, -1.9, .5), (.35, 2.3, .62), (2.0, 2.9, .75), (-.85, 3.6, .8), (-2.2, 4.2, .6), (.9, 4.9, .7), (-.2, -3.0, .36), (1.8, -.45, .34), (-2.0, .1, .3)): salin(a, (x, y, -2.05 + .62 * s), s, (r.uniform(.5, .75) * r.choice([-1, 1]), r.uniform(-.4, .4), r.random() * 6))
    for _ in range(60): x, y, s = r.uniform(-3, 3), r.uniform(-4, 9), r.uniform(.07, .17); salin(a, (x, y, -2.05 + .5 * s), s, (r.uniform(-1, 1), r.uniform(-1, 1), r.random() * 6))
    kotak((0, 0, -2.1), (60, 80, .1), bahan('#0a1230', kasar=.3, kilau=.8)); [lampu((3.2 * math.cos(b), 3.2 * math.sin(b) - .5, 5), (0, 0, -1.5), .5, 420, c) for b, c in zip(np.linspace(0, TAU, 7, endpoint=False), ['#ffffff', '#9fd0ff', '#ffd9a8', '#ffffff', '#ff9fd8', '#a8fff0', '#ffffff'])]; kamera((0, -10.5, 6.8), (0, .55, -1.25), 56, fokus=12.2, bukaan=1.4); return dict(spp=72, tembus=16, kaustik=True, pajanan=.35)
def embun():
    """Butiran embun membesarkan warna di permukaan bergradasi."""
    mulai('#cfe8ff', .55, atas='#ffffff'); r = R0(2); n = 60; x = np.linspace(-4, 4, n)[:, None]; y = np.linspace(-7, 7, 100)[None]; W = ['#0f4bd8', '#6a35ff', '#ff3f9a', '#ff7a3d', '#ffd23d']; t = np.clip(.5 + .42 * (y / 5.6) + .16 * np.sin(x * .9 + y * .35) + .05 * x, 0, 1); C = np.array([tangga(W, float(q)) for q in np.broadcast_to(t, (n, 100)).ravel()]); muka(np.stack([x * np.ones_like(y), y * np.ones_like(x), 0 * x * y], -1), bahan(kasar=.4, lapis=.3, atribut='warna'), warna=C); w = bahan('#ffffff', kasar=0, kaca=1, ior=1.33); B = np.zeros((0, 3)); u = np.linspace(0, 1, 26)
    bs = [muka(np.stack([(np.sin(u * a) / math.sin(a))[:, None] * np.cos(np.linspace(0, TAU, 72, endpoint=False)), (np.sin(u * a) / math.sin(a))[:, None] * np.sin(np.linspace(0, TAU, 72, endpoint=False)), ((np.cos(u * a) - math.cos(a)) / math.sin(a))[:, None] * np.ones(72)], -1), w, False, True) for a in (1.15, 1.3, 1.45)]
    for o in bs: o.location = (0, 0, -50)
    for s in np.r_[r.uniform(.42, .85, 13), r.uniform(.2, .4, 60), r.uniform(.07, .19, 420), r.uniform(.022, .06, 1500)]:
        for _ in range(12):
            p = np.array([r.uniform(-2.9, 2.9), r.uniform(-5.9, 5.9)])
            if len(B) == 0 or (np.hypot(*(B[:, :2] - p).T) > (B[:, 2] + s) * 1.07).all(): B = np.vstack([B, [*p, s]]); e = r.uniform(.94, 1.06); salin(bs[int(r.integers(3))], (*p, .004), (s * e, s / e, s), (0, 0, r.random() * 6)); break
    lampu((-4, 6, 6), (0, 0, 0), 1.6, 620, '#ffffff'); lampu((5, -5, 6), (0, 0, 0), 4, 260, '#ffe4f4'); kamera((0, 0, 20), (0, 0, 0), orto=9.4); return dict(spp=56, tembus=8, kaustik=True, pajanan=.1)
def pinus():
    """Hutan pinus berlapis kabut, bulan besar di belakangnya."""
    F = ['#0e2a35', '#2f6470', '#8fb8b4', '#c9dccf', '#6f9fa8', '#244a5c']; mulai('#9fc4c8', .8, atas='#dff0e6', layar=F); r = R0(7); O = []; m = kabut(bahan('#0f2f33', kasar=1, kilau=.1), F, 10, 46, .985, .8)
    for v in range(3):
        V, L = [], []; H = 0
        for k in range(15):
            z0 = .35 + k * .30; R = (1.12 - k * .072) * (1 + .08 * r.normal()); n = 17; q = np.linspace(0, TAU, n, endpoint=False) + r.random(); b = len(V); V += [(R * math.cos(a) * (1 if i % 2 else .52) * r.uniform(.85, 1.12), R * math.sin(a) * (1 if i % 2 else .52) * r.uniform(.85, 1.12), z0 - .20 * (i % 2) - r.random() * .10) for i, a in enumerate(q)] + [(0, 0, z0 + .52)]; L += [(b + i, b + (i + 1) % n, b + n) for i in range(n)]
        o = jaring(V, L, m, False); o.location = (0, 0, -99); O.append(o)
    for y, n, z in ((-3.5, 5, -7.6), (1, 9, -6.6), (6, 14, -5.8), (12, 20, -5.0), (19, 26, -4.2), (28, 34, -3.2)):
        for i in range(n): w = 3.0 + (y + 6) * .34; x = (i + .5) / n * 2 * w - w + r.uniform(-.4, .4); (salin(O[int(r.integers(3))], (x, y + r.uniform(-1.4, 1.4), z + .5 * math.sin(x * .7 + y) + r.uniform(-.4, .3)), np.array([1, 1, r.uniform(1.0, 1.35)]) * r.uniform(.85, 1.3), (0, 0, r.random() * 6)) if not (y < 0 and abs(x) < 1.1) else None)
    bola((-.6, 90, 14.5), 5.6, nyala('#f6fff2', 1.0), 96)
    lampu((-6, -8, 7), (0, 2, -3), 5, 500, '#d6f2ee'); kamera((0, -15, -.6), (0, 3, .4), 42); return dict(spp=28, pajanan=.05)
def gunung():
    """Gunung bersudut dengan puncak salju yang terpantul di danau."""
    F = ['#f7a98f', '#ffd0ae', '#f2b7b2', '#9aa3dc', '#5a78c9']; mulai('#a9b4ee', .8, atas='#ffd8bf', layar=['#f7a98f', '#ffc9a4', '#ffd7b8', '#e9b3bf', '#93a0dd', '#4d6cc2']); r = R0(6); from scipy.spatial import Delaunay
    def gn(y0, w, h, n, b, W, dk, jh, pk): q = np.c_[r.uniform(-w, w, n), r.uniform(-w * .55, w * .55, n)]; q = np.vstack([q, [(a, b2) for a in np.linspace(-w, w, 24) for b2 in (-w * .55, w * .55)]]); e = np.clip(1 - np.abs(q[:, 1]) / (w * .55), 0, 1); z = np.zeros(len(q)); [z.__iadd__(0) for _ in ()]; z = np.max([p[2] * np.exp(-(np.abs(q[:, 0] - p[0]) / p[1]) ** 1.15 - (np.abs(q[:, 1] - p[3]) / (p[1] * .9)) ** 1.3) for p in pk], 0) * h; z = z * (1 + .38 * derau2(q[:, 0] * .8 + b, q[:, 1] * .8, b, 4)) * e ** .4 - .2; T = Delaunay(q).simplices; V = np.c_[q[:, 0], q[:, 1] + y0, z]; V3 = V[T].reshape(-1, 3); zc = V[T].mean(1)[:, 2]; nr = np.cross(V[T][:, 1] - V[T][:, 0], V[T][:, 2] - V[T][:, 0]); sl = np.abs(nr[:, 2]) / np.linalg.norm(nr, axis=1); C = np.array([hx('#ffffff') if (zz > h * .50 + .5 * math.sin(i) * .4 and s > .28) else tangga(W, min(1, zz / h * 1.3) ) for i, (zz, s) in enumerate(zip(zc, sl))]); jaring(V3 + (0, 0, -3.0), np.arange(len(V3)).reshape(-1, 3), kabut(bahan(kasar=.9, kilau=.2, atribut='warna'), F, dk, jh, .9), False, warna=np.repeat(C, 3, 0))
    gn(16, 13, 6.2, 900, 3, ['#2f4a4f', '#4d5a78', '#6f6a92'], 24, 110, ((-.6, 3.1, 1.0, 0), (4.2, 2.6, .72, 1), (-5.0, 2.8, .66, 1.4), (8.5, 3, .55, 0))); gn(34, 26, 7.6, 900, 9, ['#4d5a78', '#6f6a92'], 24, 90, ((-7, 4, .9, 0), (3, 5, .78, 0), (13, 4, 1, 0), (-16, 5, .8, 0)))
    pn = kabut(bahan('#1f3d3f', kasar=1), F, 24, 110, .9); n = 120; O = [tabung((0, 0, -99), .30 - .07 * k, .42, pn, 7, 0, (0, 0, k), .02) for k in range(3)]
    for _ in range(330): x = r.uniform(-9, 9); y = 8.6 + abs(x) * .05 + r.random() ** 1.6 * 3.2; s = r.uniform(.6, 1.25); [salin(o, (x, y, -2.75 + (.2 + .27 * k) * s), s, (0, 0, r.random() * 6)) for k, o in enumerate(O)]
    kotak((0, 9.7, -3.02), (60, 3.4, .5), kabut(bahan('#3a5a4a', kasar=1), F, 24, 110, .9)); kotak((0, 0, -3.0), (120, 140, .06), timbul(bahan('#24406e', kasar=.03, kilau=.9), .7, .035, 2, regang=(1, 3, 1))); bola((3.4, 100, 21), 3.6, nyala('#fff3df', 2.2), 64); matahari((-.72, .32, -.36), 3.6, '#ffc39a', 1.5); kamera((0, -15, .7), (0, 10, .55), 44); return dict(spp=32, pajanan=.1)
def topografi():
    """Peta kontur dari lapisan kertas krem yang ditumpuk."""
    from skimage.measure import find_contours; from shapely.geometry import Polygon, box; from shapely.ops import unary_union
    mulai('#fff4e6', .75, atas='#ffffff'); nx, ny = 240, 460; x = np.linspace(-3, 3, nx); y = np.linspace(-6, 6, ny); X, Y = np.meshgrid(x, y, indexing='ij'); h = derau2(X * .34 + 4, Y * .30 + 2, 13, 3) + .32 * np.exp(-((X - .5) ** 2 + (Y - 1.2) ** 2) / 2.2); h = (h - h.min()) / (h.max() - h.min()); n = 17; W = ['#e2c9a8', '#efdcc0', '#f8ecd8', '#fff7ea', '#ffffff']; H = np.pad(h, 1, constant_values=-1); kt = kotak((0, 0, -.1), (8, 14, .1), bahan('#d3b48c', kasar=.9))
    for k in range(1, n):
        P = [Polygon(np.c_[(c[:, 0] - 1) / (nx - 1) * 6 - 3, (c[:, 1] - 1) / (ny - 1) * 12 - 6]) for c in find_contours(H, k / n) if len(c) > 12]; P.sort(key=lambda q: -q.area); G = None
        for p in P: p = p.buffer(0); G = p if G is None else G.symmetric_difference(p)
        if G is None: continue
        G = G.buffer(-.012).buffer(.024).buffer(-.012).simplify(.002); w = '#e2683c' if k == n - 2 else '#2f6f73' if k == 3 else None
        for g in ([G] if G.geom_type == 'Polygon' else G.geoms):
            if g.area > .03: lempeng(np.array(g.exterior.coords)[:-1], .07, bahan(w or tangga(W, k / n), kasar=.85, kilau=.2), .006, [np.array(i.coords)[:-1][::-1] for i in g.interiors], p=(0, 0, k * .115))
    lampu((-6, 6, 8), (0, 0, 0), 1.6, 1500, '#fff1da'); lampu((6, -6, 8), (0, 0, 0), 6, 160, '#e4ecff'); kamera((0, 0, 24), (0, 0, 0), orto=10.6); return dict(spp=28, pajanan=-.1)
def kubus():
    """Ratusan kubus yang naik turun membentuk gelombang."""
    mulai('#1a1446', .55, atas='#5a4ad0', layar=['#0c0a26', '#0c0a26']); r = R0(5); W = ['#1b1464', '#3a22a8', '#7a35e0', '#e24fc0', '#ff8a6b', '#ffd98a']; M = [bahan(tangga(W, i / 23), kasar=.32, lapis=.5, kasar_lapis=.12) for i in range(24)]; d = .62; b = [kotak((0, 0, -99), (d * .93, d * .93, 5), M[i], .05, 3) for i in range(24)]
    for i in range(-11, 12):
        for j in range(-16, 17): x, y = i * d, j * d; h = .85 * math.sin(x * .62 + y * .34) + .6 * math.sin(y * .55 - x * .28 + 1.4) + .22 * r.normal(); k = int(np.clip((h + 1.7) / 3.4, 0, .999) * 24); salin(b[k], (x, y, h - 2.5), 1)
    lampu((-6, 5, 7), (0, 0, 0), 2.2, 1500, '#ffe0d0'); lampu((7, -3, 4), (0, 0, 0), 3, 620, '#6f8bff'); lampu((0, -9, 6), (0, -2, 0), 3, 380, '#ff7ac0'); kamera((6.4, -6.4, 9.6), (0, 0, -.2), orto=9.6); return dict(spp=32, pajanan=.25)
def koi():
    """Kolam koi dari atas dengan daun teratai dan riak air."""
    mulai('#8fc4c9', .7, atas='#eafcff'); r = R0(9); kotak((0, 0, -2.6), (14, 20, .2), timbul(bahan('#0c3f46', kasar=1), 1.4, .8, 5)); PL = [['#ffffff', '#ff5a24', '#ffffff'], ['#ff7a1f', '#ffb347', '#ff5a14'], ['#ffffff', '#1c1c22', '#ff4a24'], ['#ffd873', '#fff2c4', '#ffb52e'], ['#fff6ee', '#e8391f', '#fff6ee']]
    def ikan(x, y, z, s, a, b, w, sd):
        n, q = 420, 160; t = np.linspace(0, 1, n); R = np.sqrt(np.clip(t / .07, 0, 1)) ** .9 * .30 * np.sin(PI * np.clip(t * .93 + .055, 0, 1) ** .62) ** .85 * (1 - .45 * t) + .015; an = b * np.sin(t * 3.6 + sd) * t; cx = np.cumsum(np.cos(an)) / n * 2.4; cy = np.cumsum(np.sin(an)) / n * 2.4; nx, ny = -np.sin(an), np.cos(an); v = np.linspace(0, TAU, q, endpoint=False); P = np.stack([cx[:, None] + nx[:, None] * R[:, None] * np.cos(v), cy[:, None] + ny[:, None] * R[:, None] * np.cos(v), R[:, None] * .8 * np.sin(v)], -1); g = derau2(t[:, None] * 5.5 + sd * 3, np.cos(v)[None] * 1.1 + 5, 31 + sd, 3); W = PL[w]; sm = lambda e: np.clip(e / .05 + .5, 0, 1)[..., None]; C = np.array(hx(W[0])) * (1 - sm(g - .12)) + np.array(hx(W[1])) * sm(g - .12); C = C * (1 - sm(-.42 - g)) + np.array(hx(W[2])) * sm(-.42 - g); o = muka(P, bahan(kasar=.35, lapis=.5, sss=.1, atribut='warna'), False, True, warna=C.reshape(-1, 4)); O = [o]; fm = bahan(W[0] if w != 1 else '#ffc26b', kasar=.5, alfa=.78, sss=.2)
        for i, L, u0, sg in ((112, .62, .9, 1), (112, .62, .9, -1), (243, .34, .75, 1), (243, .34, .75, -1)): u = np.linspace(0, 1, 14)[:, None]; k = np.linspace(-1, 1, 11)[None]; e = an[i] + sg * (2.15 + k * .42 * u); O.append(muka(np.stack([cx[i] + nx[i] * sg * R[i] * .7 + np.cos(e) * u * L * (1 - .25 * k * k), cy[i] + ny[i] * sg * R[i] * .7 + np.sin(e) * u * L * (1 - .25 * k * k), -.03 - .12 * u * np.ones_like(k) + .015 * np.cos(k * 14)], -1), fm))
        u = np.linspace(0, 1, 20)[:, None]; k = np.linspace(-1, 1, 25)[None]; e = an[-1] + k * .55 * u ** .5 + .25 * np.sin(u * 3 + sd); L = 1.0 * (.62 + .38 * np.abs(k) ** 1.3); O.append(muka(np.stack([cx[-1] - .05 + np.cos(e) * u * L, cy[-1] + np.sin(e) * u * L, .04 * np.sin(k * 9) * u], -1), fm)); [O.append(bola((cx[34] + nx[34] * sg * .155, cy[34] + ny[34] * sg * .155, .10), .026, bahan('#111114', kasar=.1), 12)) for sg in (-1, 1)]; E = Matrix.Translation((x, y, z)) @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Scale(s, 4)
        pindah(O, E)
    for q in ((1.1, -3.6, -1.3, 1.15, 2.1, .9, 0, 0), (-1.9, .3, -1.5, 1.2, .55, -.8, 2, 1), (1.55, 1.7, -1.25, 1.05, 3.6, .8, 1, 2), (-.6, 3.1, -1.6, 1.0, -.5, .9, 4, 3), (-1.2, -2.9, -1.7, .85, 1.2, -.9, 3, 4), (2.0, -.6, -1.8, .7, 1.9, .7, 0, 5)): ikan(*q)
    dn = bahan('#2f8f5a', kasar=.4, lapis=.3, sss=.1)
    for x, y, s, g in ((-1.75, 4.6, .95, .5), (-.55, 5.35, .62, 2), (1.9, 4.35, .8, 4), (1.95, -4.9, 1.05, 1.1), (.75, -5.4, .6, 3), (-2.2, -4.7, .75, 5), (-2.35, 1.9, .5, 2.6), (2.35, .55, .42, .3)): q = np.linspace(.13, TAU - .13, 80); G = np.r_[[(0.04, 0)], np.c_[np.cos(q), np.sin(q)]]; o = daun(G, .07, m=dn, bentuk=lambda a, b: (a, b, .05 * (a * a + b * b) ** 2 + .012 * np.sin(np.arctan2(b, a) * 11) * np.hypot(a, b))); o.location = (x, y, .06); o.scale = (s,) * 3; o.rotation_euler = (0, 0, g)
    import importlib; K = importlib.import_module('a4').kelopak; mk = bahan(kasar=.45, sss=.3, atribut='warna')
    for x, y, s in ((-1.55, 4.55, .8), (1.85, -4.8, .9)): [K(n, L * s, l * s, a, mk, ['#fff3f6', '#ffb3cf', '#ff5f9a'], (x, y, .14), .5, g) for n, L, l, a, g in ((8, .52, .14, .25, 0), (7, .46, .13, .7, .3), (5, .34, .1, 1.1, .1))]
    n = 420; x = np.linspace(-3.4, 3.4, n)[:, None]; y = np.linspace(-6.2, 6.2, 760)[None]; z = .010 * derau2(x * 1.6, y * 1.6, 3, 3); [z.__iadd__(.016 * np.sin(np.hypot(x - a, y - b) * 11) * np.exp(-np.hypot(x - a, y - b) * k)) for a, b, k in ((1.2, -1.9, 1.0), (-1.1, 1.75, 1.1), (.4, 4.0, 1.3))]; o = muka(np.stack([x * np.ones_like(y), y * np.ones_like(x), z], -1), bahan('#bff0ee', kasar=0, kaca=1, ior=1.18, kilau=.5)); o.visible_shadow = False
    matahari((.45, -.35, -1), 3.6, '#fff3dc', 2); lampu((-5, 6, 8), (0, 0, 0), 3, 260, '#ffffff'); kamera((0, 0, 20), (0, 0, 0), orto=10.4); return dict(spp=40, tembus=8, pajanan=.25)
