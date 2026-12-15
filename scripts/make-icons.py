"""Generates extension icons (run: python scripts/make-icons.py)."""
from PIL import Image, ImageDraw
import os
BG, LIME = (16, 18, 17, 255), (212, 247, 140, 255)
def draw(size, ss=8):
    s = size * ss
    img = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * 0.22), fill=BG)
    c = s / 2
    ring_r, ring_w = s * 0.32, s * (0.085 if size >= 32 else 0.11)
    d.ellipse([c - ring_r, c - ring_r, c + ring_r, c + ring_r], outline=LIME, width=int(ring_w))
    # play triangle (watch) in the centre
    t = s * 0.15
    d.polygon([(c - t * 0.55, c - t), (c - t * 0.55, c + t), (c + t * 1.05, c)], fill=LIME)
    return img.resize((size, size), Image.LANCZOS)
out = os.path.join(os.path.dirname(__file__), '..', 'Content Watcher', 'icons')
for n in (16, 32, 48, 128):
    draw(n).save(os.path.join(out, f'icon{n}.png'))
draw(512).save(os.path.join(os.path.dirname(__file__), '..', 'store', 'icon-512.png'))
