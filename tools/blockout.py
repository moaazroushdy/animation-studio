#!/usr/bin/env python3
"""blockout.py: يولّد صور التحكم (block-out) من ملف JSON بسيط: عمق، حواف، هيكل وضعية، ولوحة تخطيط ملونة.

الفكرة نفسها بتاعة خطوة "3D previz" في الـ pipeline: نثبّت الشخصية والوضعية والكاميرا والإضاءة
والمجسّمات البسيطة قبل التوليد. الأداة دي **مش محرك 3D**. هي بتحط مجسّمات ثنائية الأبعاد
بعمق (z) بالـ painter's algorithm، فتطلع صور تحكم تقريبية. الإخراج مناسب كمدخل
لـ ControlNet (depth/canny/pose) أو كصورة مرجع، بس مفيش 3D حقيقي ولا عدسة حقيقية ولا ظلال حقيقية.

    python3 tools/blockout.py shot.blockout.json --out out_dir
يطلع: layout.png depth.png edges.png pose.png

الشكل:
{"canvas":[1280,720],"horizon":0.62,
 "light":{"key":"upper-left warm","angle_deg":135},
 "camera":{"focal_mm":35,"height_m":0.6,"tilt_deg":0},
 "set":[{"id":"hill","type":"ellipse","cx":0.5,"cy":1.0,"rx":0.8,"ry":0.35,"z":0.8,"color":"#9BD18B"}, ...],
 "characters":[{"id":"nono","z":0.4,"head_r":0.075,"color":"#C9A27A",
    "joints":{"head":[x,y],"neck":..,"hip":..,"l_elbow":..,"l_hand":..,"r_elbow":..,"r_hand":..,"l_knee":..,"l_foot":..,"r_knee":..,"r_foot":..}}]}
كل الإحداثيات من ٠ لـ ١ (النسبة من عرض/ارتفاع الصورة). z: ٠ = قريب من الكاميرا، ١ = بعيد.
"""
import json, sys, argparse, pathlib
from PIL import Image, ImageDraw, ImageFilter

BONES = [("head", "neck"), ("neck", "hip"), ("neck", "l_elbow"), ("l_elbow", "l_hand"), ("neck", "r_elbow"), ("r_elbow", "r_hand"),
         ("hip", "l_knee"), ("l_knee", "l_foot"), ("hip", "r_knee"), ("r_knee", "r_foot")]
COLORS = ["#ff0000", "#ff5500", "#ffaa00", "#ffff00", "#aaff00", "#55ff00", "#00ff55", "#00ffaa", "#00aaff", "#5500ff"]


def px(p, W, H):
    return (p[0] * W, p[1] * H)


def draw_set(d, el, W, H, fill, outline=None):
    if el['type'] == 'ellipse':
        cx, cy, rx, ry = el['cx'] * W, el['cy'] * H, el['rx'] * W, el['ry'] * H
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill, outline=outline, width=3)
    elif el['type'] == 'rect':
        x0, y0, x1, y1 = el['x0'] * W, el['y0'] * H, el['x1'] * W, el['y1'] * H
        d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=3)
    elif el['type'] == 'poly':
        d.polygon([px(p, W, H) for p in el['pts']], fill=fill, outline=outline)
    else:
        raise ValueError('type مش معروف: ' + el['type'])


def limb_w(ch, W):
    return max(6, int(ch.get('head_r', 0.07) * W * 0.55))


def draw_char(d, ch, W, H, fill, outline=None, body=True):
    J = {k: px(v, W, H) for k, v in ch['joints'].items()}
    w = limb_w(ch, W)
    if body:
        passes = [(outline, 6), (fill, 0)] if outline else [(fill, 0)]
        for col, grow in passes:
            for a, b in BONES[1:]:
                if a in J and b in J:
                    ww = (w if a != 'neck' or b != 'hip' else int(w * 2.2)) + grow
                    d.line([J[a], J[b]], fill=col, width=ww)
                    for p in (J[a], J[b]):
                        d.ellipse([p[0] - ww / 2, p[1] - ww / 2, p[0] + ww / 2, p[1] + ww / 2], fill=col)
        r = ch.get('head_r', 0.07) * W
        hx, hy = J['head']
        d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=fill, outline=outline, width=3)


def render(spec, outdir):
    W, H = spec['canvas']
    out = pathlib.Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    items = [('set', e, e.get('z', 0.9)) for e in spec.get('set', [])] + [('char', c, c.get('z', 0.4)) for c in spec.get('characters', [])]
    items.sort(key=lambda t: -t[2])   # الأبعد الأول
    # depth
    depth = Image.new('L', (W, H), 0)
    dd = ImageDraw.Draw(depth)
    hz = int(spec.get('horizon', 0.6) * H)
    for y in range(hz, H):  # الأرضية: قريب = ساطع
        v = int(40 + 215 * (y - hz) / max(1, H - hz))
        dd.line([(0, y), (W, y)], fill=v)
    for kind, e, z in items:
        g = int(255 * (1 - z))
        (draw_set if kind == 'set' else draw_char)(dd, e, W, H, g)
    depth = depth.filter(ImageFilter.GaussianBlur(1.2))
    depth.save(out / 'depth.png')
    # edges
    edges = Image.new('L', (W, H), 255)
    ed = ImageDraw.Draw(edges)
    ed.line([(0, hz), (W, hz)], fill=0, width=2)
    for kind, e, z in items:
        (draw_set if kind == 'set' else draw_char)(ed, e, W, H, 255, 0)
    edges.save(out / 'edges.png')
    # pose
    pose = Image.new('RGB', (W, H), 'black')
    pd = ImageDraw.Draw(pose)
    for ch in spec.get('characters', []):
        J = {k: px(v, W, H) for k, v in ch['joints'].items()}
        for (a, b), c in zip(BONES, COLORS):
            if a in J and b in J:
                pd.line([J[a], J[b]], fill=c, width=6)
        for p in J.values():
            pd.ellipse([p[0] - 6, p[1] - 6, p[0] + 6, p[1] + 6], fill='white')
    pose.save(out / 'pose.png')
    # layout (للعين)
    lay = Image.new('RGB', (W, H), '#EAF6FF')
    ld = ImageDraw.Draw(lay)
    ld.rectangle([0, hz, W, H], fill='#D9EBC7')
    for kind, e, z in items:
        col = e.get('color', '#CCCCCC')
        (draw_set if kind == 'set' else draw_char)(ld, e, W, H, col, '#333333')
        lab = e.get('id', '')
        c = (e['cx'] * W, e['cy'] * H) if kind == 'set' and e['type'] == 'ellipse' else px(e['joints']['neck'], W, H) if kind == 'char' else (10, 10)
        ld.text((c[0] - 20, c[1]), lab, fill='#111111')
    L = spec.get('light', {})
    ld.text((12, H - 22), f"key: {L.get('key','-')}  camera: {spec.get('camera',{}).get('focal_mm','-')}mm", fill='#333333')
    lay.save(out / 'layout.png')
    return [str(out / n) for n in ('layout.png', 'depth.png', 'edges.png', 'pose.png')]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('spec')
    ap.add_argument('--out', default='blockout_out')
    a = ap.parse_args()
    spec = json.load(open(a.spec, encoding='utf-8'))
    for p in render(spec, a.out):
        print('saved', p)


if __name__ == '__main__':
    sys.exit(main())
