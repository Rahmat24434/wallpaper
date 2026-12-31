from bl3 import *
def sutra():
    """Lembaran sutra jingga-ungu yang bergelombang, disusun ke belakang."""
    mulai('#2a1030', .9, atas='#ffb27a', layar=['#ffa070', '#ffb98a', '#ffe4c8']); W = ['#ff7a3d', '#ff5a5f', '#e13a7a', '#a52a8f', '#5f2596', '#2c1a6b', '#150f3d']
    for k in range(7):
        u = np.linspace(-3.2, 3.2, 420)[:, None]; v = np.linspace(0, 1, 90)[None]; z0 = 4.6 - k * 1.55
        z = z0 + .55 * np.sin(u * 1.05 + k * .9) + .22 * np.sin(u * 2.3 - k * 1.7) - v * 3.6; y = -k * .62 + .34 * np.sin(u * 1.5 + v * 2.6 + k) * (.3 + v) + .13 * np.sin(u * 4.1 - v * 4 + k * 2) * v
        P = np.stack([u * np.ones_like(v), y, z], -1); m = bahan(tangga(W, k / 6), kasar=.36, beludru=.5, lapis=.25, kasar_lapis=.25, sss=.12, skala=.3); muka(P, m)
    lampu((-4, -9, 7), (0, 0, 1), 5, 900, '#ffd9b0'); lampu((5, -6, -3), (0, 0, -1), 4, 260, '#8a6bff'); lampu((0, 6, 9), (0, -2, 2), 5, 600, '#ff9a6b')
    kamera((0, -20, .3), (0, 0, .3), orto=10.4); return dict(spp=32, tampilan='AgX', rupa='AgX - Punchy', pajanan=.25)
def kelereng():
    """Kelereng kaca bergaris warna di atas lantai gelap mengilap."""
    s = mulai('#0a0f1d', .5, atas='#25406f'); r = np.random.default_rng(5); W = ['#ff5a3c', '#ffc53d', '#2ed3b7', '#3f8cff', '#c04dff', '#ff4f9a']
    kotak((0, 6, -4.2), (40, 40, .2), bahan('#0b1020', kasar=.16, kilau=.6)); B = [(0, 0, -2.6, 1.6), (-1.75, 1.3, -3.05, 1.15), (1.9, 1.7, -2.9, 1.3), (.35, -1.75, -3.55, .65), (-1.4, -1.5, -3.62, .58), (1.75, -1.2, -3.5, .7), (-.2, 3.3, -2.75, 1.45), (-3.2, 3.5, -3.1, 1.1), (3.4, 3.9, -3.0, 1.2)]
    for i, (x, y, z, q) in enumerate(B):
        bola((x, y, z), q, bahan('#ffffff', kasar=0, kaca=1, ior=1.5), 128); w = W[i % 6]
        for j in range(3):  # pita warna di dalam
            t = np.linspace(-1, 1, 90)[:, None]; v = np.linspace(-1, 1, 14)[None]; a = t * 1.9 + j * TAU / 3; rr = .56 * q * np.sqrt(np.clip(1 - t * t, 0, 1)); P = np.stack([rr * v * np.cos(a), rr * v * np.sin(a), t * .74 * q * np.ones_like(v)], -1); o = muka(P, bahan(W[(i + j) % 6], kasar=.3, pancar=.25), nama='p'); tebal(o, .05 * q); o.location = (x, y, z); o.rotation_euler = (r.random() * 3, r.random() * 3, r.random() * 6)
    lampu((-5, -4, 7), (0, 0, -3), 4, 900, '#fff2df'); lampu((6, 3, 4), (0, 1, -3), 3, 500, '#7fb4ff'); lampu((0, 9, 3), (0, 1, -3), 5, 500, '#ff9ad0')
    kamera((0, -13, 1.6), (0, 0, -.9), 58, fokus=12.6, bukaan=1.1); return dict(spp=64, tembus=14, kaustik=True, rupa='AgX - Punchy', pajanan=.3)
def batu():
    """Pilar segi enam dari atas, seperti batu basal, dengan cahaya senja dari samping."""
    mulai('#1a2440', .7, atas='#7fa0d8'); r = np.random.default_rng(8); m = [bahan(c, kasar=.55) for c in ('#1c2b4a', '#22365d', '#2a4372', '#ff8a4c', '#ffb36b')]; R = .5
    for i in range(-9, 10):
        for j in range(-14, 15):
            x = i * R * 1.76; y = j * R * 1.53 * 1.0 + (i % 2) * 0; x = j * R * 1.5; y = (i + (j % 2) * .5) * R * 1.735; d = math.hypot(x - .6, y + 1.4); h = 1.4 * math.exp(-(d / 2.6) ** 2) + .55 * r.random() + .3 * math.sin(x * 1.3 + y); w = 3 + (r.random() > .5) if d < 1.9 and r.random() > .35 else int(r.random() * 3); tabung((x, y, h / 2 - 1), R * .96, 2 + h, m[w], 6, .035, (0, 0, 0))
    lampu((-7, 6, 5), (0, 0, 0), 2, 1500, '#ffb27a'); lampu((6, -5, 8), (0, 0, 0), 5, 500, '#7fa7ff'); kamera((0, -5, 14), (0, .1, 0), orto=11.2); return dict(spp=32, rupa='AgX - Medium High Contrast', pajanan=.2)
