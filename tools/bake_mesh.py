"""Bake a crew figure STL into a small surface mesh for the crew figure (index.html, CREW WIREFRAME block).

usage:  python tools/bake_mesh.py <figure.stl> [out.bin] [triangles]
needs:  numpy, fast-simplification   (pip install numpy fast-simplification)

The figure is drawn from its surface (glow at the outline, scan lines across it), so this keeps a decimated copy
of the whole mesh rather than its edges. Default 24000 triangles: about 200 KB.

what it writes (little endian):
  header  'VM01', u32 nVerts, u32 nTris, f32 lo[3], f32 hi[3]
  verts   u16[nVerts*3] positions (0..65535 across lo..hi)
  tris    u16[nTris*3] vertex indices (nVerts must stay under 65536)
STL axes: z up, figure facing -y. Any units: the page scales it to the figure height. Binary STL only.
"""
import sys
import struct
import os
import numpy as np
import fast_simplification as fs

src = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else 'figure.bin'
TRIS = int(sys.argv[3]) if len(sys.argv) > 3 else 24000

dt = np.dtype([('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')])
d = np.fromfile(src, dtype=dt, offset=84)
v = d['v'].astype(np.float64).reshape(-1, 3)
scale = np.abs(v).max()
q = np.round(v / scale * 1e6).astype(np.int64)   # weld coincident corners
uq, inv = np.unique(q, axis=0, return_inverse=True)
P = (uq / 1e6 * scale).astype(np.float32)
F = inv.reshape(-1).reshape(-1, 3).astype(np.int32)
F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]
print('tris', len(d), 'welded verts', len(P))
pts, fcs = fs.simplify(P, F, target_count=min(TRIS, len(F)), agg=7)
if len(pts) >= 65536:
    sys.exit('too many vertices after simplification (%d): ask for fewer triangles' % len(pts))
lo, hi = pts.min(0), pts.max(0)
qp = np.round((pts - lo) / np.maximum(hi - lo, 1e-9) * 65535).astype(np.uint16)
with open(out, 'wb') as fh:
    fh.write(b'VM01')
    fh.write(struct.pack('<II', len(pts), len(fcs)))
    fh.write(struct.pack('<6f', *lo, *hi))
    fh.write(qp.tobytes())
    fh.write(fcs.astype(np.uint16).tobytes())
print('kept', len(fcs), 'tris', len(pts), 'verts; bbox', lo, hi)
print('wrote', out, os.path.getsize(out), 'bytes')
