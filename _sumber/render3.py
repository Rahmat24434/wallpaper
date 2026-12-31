"""bl/bin/python render3.py <adegan> <skala|LxT> <keluar.png> [spp]  adegan = berkas.fungsi"""
import sys, os, time, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'adegan'))
import bl3, bpy
b, f = sys.argv[1].split('.'); q = sys.argv[2]; W, H = map(int, q.split('x')) if 'x' in q else (int(2160 * float(q)), int(4800 * float(q)))
t = time.time(); k = getattr(importlib.import_module(b), f)() or {}
if len(sys.argv) > 4: k['spp'] = int(sys.argv[4])
t1 = time.time(); bl3.render(sys.argv[3], W, H, **k); print(f'SELESAI {sys.argv[1]} {W}x{H} susun {t1 - t:.1f}s render {time.time() - t1:.1f}s')
