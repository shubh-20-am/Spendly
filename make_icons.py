#!/usr/bin/env python3
import struct, zlib, base64

def make_png(size, bg=(15,23,42), fg=(56,189,248)):
    w, h = size, size
    def row(y):
        pixels = []
        for x in range(w):
            cx, cy = x - w//2, y - h//2
            r = (w * 0.35)**2
            inner = (w * 0.18)**2
            dist = cx*cx + cy*cy
            if dist <= r and dist >= inner:
                pixels += list(fg) + [255]
            else:
                pixels += list(bg) + [255]
        return bytes([0]) + bytes(pixels)
    raw = b''.join(row(y) for y in range(h))
    def chunk(tag, data):
        c = struct.pack('>I', len(data)) + tag + data
        return c + struct.pack('>I', zlib.crc32(tag+data) & 0xffffffff)
    ihdr = struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)
    idat = zlib.compress(raw)
    return b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr) + chunk(b'IDAT', idat) + chunk(b'IEND', b'')

import os
os.makedirs('icons', exist_ok=True)
with open('icons/icon-192.png','wb') as f: f.write(make_png(192))
with open('icons/icon-512.png','wb') as f: f.write(make_png(512))
print("Icons generated.")
