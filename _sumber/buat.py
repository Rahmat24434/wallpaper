"""python buat.py <keluaran> <ke> <dari> [id,id,...]  membuat bagian wallpaper ke-n (3D memakai bpy)."""
import sys, os, subprocess as sp, time, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
import daftar
O, ke, dari = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); pilih = set(sys.argv[4].split(',')) if len(sys.argv) > 4 and sys.argv[4] not in ('', 'semua') else None; SK = float(os.environ.get('SK', 1)); W, H = int(2160 * SK), int(4800 * SK)
L = [d for d in daftar.D if not pilih or d['id'] in pilih]; L.sort(key=lambda d: '.' not in d['sumber']); L = L[ke::dari]; gagal = []
for x in ('4k', 'sedang', 'kecil', 'hp'): os.makedirs(f'{O}/{x}', exist_ok=True)
for d in L:
    t = time.time(); m = f'/tmp/w_{d["id"]}.png'; s = d['sumber']
    c = ['python', 'render3.py', s, str(SK), m] + ([os.environ['SPP']] if 'SPP' in os.environ else []) if '.' in s else ['python', 'subuh.py', str(SK), m] if s == 'subuh' else ['python', 'dua.py', s, str(SK), m]; c[0] = sys.executable
    r = sp.run(c, capture_output=True, text=True)
    if not os.path.exists(m): print('GAGAL', d['id'], (r.stdout + r.stderr)[-900:], flush=True); gagal.append(d['id']); continue
    I = np.asarray(Image.open(m).convert('RGB'), 'f4') / 255; k = d['kilau']
    if k:  # pendar halus di sekitar bagian yang terang
        q = 4; J = np.asarray(Image.fromarray((I * 255).astype('u1')).resize((W // q, H // q), Image.BOX), 'f4') / 255; l = J.max(-1, keepdims=True); J = J * np.clip((l - .72) / .28, 0, 1); G = sum(np.stack([gf(J[..., i], W / q * f) for i in range(3)], -1) * a for f, a in ((.006, .55), (.02, .45), (.06, .5))); G = np.stack([np.asarray(Image.fromarray(G[..., i]).resize((W, H), Image.BICUBIC)) for i in range(3)], -1) * k; I = 1 - (1 - I) * (1 - np.clip(G, 0, 1))
    if '.' in s: I = I + np.random.default_rng(3).normal(0, .004, (H, W, 1)).astype('f4')
    P = Image.fromarray((np.clip(I, 0, 1) * 255 + .5).astype('u1'))
    for q in (94, 92, 90, 87, 84, 80):
        P.save(f'{O}/4k/{d["id"]}.jpg', quality=q, subsampling=0 if q > 85 else 2, optimize=True, progressive=True); b = os.path.getsize(f'{O}/4k/{d["id"]}.jpg')
        if b < 2.6e6: break
    for n, w, q2 in (('hp', 1440, 80), ('sedang', 720, 78), ('kecil', 324, 74)): P.resize((w, w * 20 // 9), Image.LANCZOS).save(f'{O}/{n}/{d["id"]}.webp', quality=q2, method=6)
    os.remove(m); print(f'{d["id"]} mutu {q} {b // 1024} KB {time.time() - t:.0f} dtk', flush=True)
print('gagal:', gagal)
