"""Generate branded lesson header images for The Legacy Blueprint.
Usage: python3 gen.py <course.json> <fonts_dir> <out_dir> [lesson_id ...]"""
import json, sys, os, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1280, 720
GOLD = (201, 162, 39); IVORY = (250, 247, 239); MUTED = (190, 182, 160)
HERE = os.path.dirname(os.path.abspath(__file__))
ICON = os.path.join(HERE, '..', 'official', 'icon-transparent.png')

course, fdir, out = sys.argv[1], sys.argv[2], sys.argv[3]
only = set(sys.argv[4:])
F = lambda name, size: ImageFont.truetype(os.path.join(fdir, name), size)
PF = 'playfair-display-latin-600-normal.woff'
MS6 = 'montserrat-latin-600-normal.woff'; MS4 = 'montserrat-latin-400-normal.woff'

def step_label(t):
    t = t.replace('→', 'to')
    m = re.match(r'STEP (\d) — (\w+)', t)
    if m: return f'STEP {m.group(1)}  ·  {m.group(2)}'
    if t.startswith('START HERE'): return 'START HERE'
    if t.startswith('OPTIONAL'): return 'OPTIONAL SPECIALIZATION  ·  EEC TO EEP'
    return t.split(' — ')[0].upper()

def sub_label(top, sub):
    if sub: return sub
    parts = top.split(' — ', 1)
    if len(parts) == 2:
        rest = parts[1]
        rest = re.sub(r'^\w+:\s*', '', rest) if top.startswith('STEP') else rest
        return rest.replace('→', 'to')
    return ''

def background():
    bg = Image.new('RGB', (W, H), (8, 8, 8))
    glow = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(glow)
    d.ellipse((W*0.48, -H*0.25, W*1.25, H*1.15), fill=70)
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    warm = Image.new('RGB', (W, H), (60, 46, 10))
    bg = Image.composite(warm, bg, glow)
    icon = Image.open(ICON).convert('RGBA').resize((560, 560), Image.LANCZOS)
    a = icon.split()[3].point(lambda v: int(v * 0.92))
    icon.putalpha(a)
    bg.paste(icon, (W - 560 - 50, (H - 560) // 2), icon)
    return bg

def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def card(bg, label, sub, title, path):
    im = bg.copy(); d = ImageDraw.Draw(im)
    x, maxw = 80, 560
    d.text((x, 150), label, font=F(MS6, 24), fill=GOLD, spacing=4)
    y = 192
    if sub:
        for ln in wrap(d, sub, F(MS4, 24), maxw)[:2]:
            d.text((x, y), ln, font=F(MS4, 24), fill=MUTED); y += 34
    y += 18
    d.rectangle((x, y, x + 72, y + 3), fill=GOLD); y += 36
    for size in (64, 58, 52, 46, 40):
        f = F(PF, size); lines = wrap(d, title, f, maxw)
        if len(lines) <= 3: break
    for ln in lines:
        d.text((x, y), ln, font=f, fill=IVORY); y += int(size * 1.22)
    d.text((x, H - 90), 'LEGACY WORK', font=F(MS6, 20), fill=GOLD)
    d.text((x + d.textlength('LEGACY WORK', font=F(MS6, 20)) + 16, H - 90),
           '·  The Legacy Blueprint', font=F(MS4, 20), fill=MUTED)
    im.save(path, 'JPEG', quality=88, optimize=True)

data = json.load(open(course))
bg = background(); os.makedirs(out, exist_ok=True); n = 0
manifest = []
def walk(mods, top=None):
    global n
    for m in mods:
        t = top or m
        for l in m.get('lessons', []):
            n += 1
            if only and str(l['id']) not in only: continue
            name = f"lw-lesson-{n:02d}-{l['id']}.jpg"
            card(bg, step_label(t['title']), sub_label(t['title'], m['title'] if top else None),
                 l['title'], os.path.join(out, name))
            manifest.append({'n': n, 'lesson_id': l['id'], 'title': l['title'], 'file': name})
        if not only:
            name = f"lw-module-{m['id']}.jpg"
            card(bg, step_label(t['title']), '' if top is None else 'Module overview',
                 (m['title'].split(' — ',1)[1].replace('→','to') if (top is None and ' — ' in m['title']) else m['title']),
                 os.path.join(out, name))
            manifest.append({'module_id': m['id'], 'title': m['title'], 'file': name})
        walk(m.get('submodules', []), t)
walk(data['modules'])
json.dump(manifest, open(os.path.join(out, 'manifest.json'), 'w'), indent=1)
print(n, 'lessons,', len(manifest), 'images')
