"""Encode a voxel terrain into Roblox's Terrain.SmoothGrid binary format."""
import struct
def encode(chunks):
    """chunks: {(cx,cy,cz): (mat[32,32,32] , occ[32,32,32])} arrays indexed [y][z][x]; occ 0..255"""
    out = bytearray(b'\x01\x05'); prev = (0, 0, 0)
    for key in sorted(chunks):
        d = [struct.pack('>i', a - b) for a, b in zip(key, prev)]; prev = key
        for i in range(4):
            for k in range(3): out.append(d[k][i])
        mat, occ = chunks[key]; m = mat.reshape(-1); o = occ.reshape(-1); n = len(m); i = 0
        import numpy as np
        comb = m.astype('int32') * 256 + o
        cut = np.flatnonzero(np.diff(comb)) + 1
        starts = [0, *cut.tolist()]; ends = [*cut.tolist(), n]
        for s, e in zip(starts, ends):
            mm = int(m[s]); oo = int(o[s])
            while s < e:
                c = min(256, e - s); s += c
                f = mm; ex = b''
                if mm != 0 and oo != 255: f |= 64; ex += bytes([oo])
                if c > 1: f |= 128; ex += bytes([c - 1])
                out.append(f); out += ex
    return bytes(out)
