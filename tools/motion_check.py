#!/usr/bin/env python3
"""motion_check.py: يفحص الملف الناتج (mp4) عشان يمسك الصور الثابتة.

بيقرا الفيديو بـ ffmpeg (رمادي، ١٦٠×٩٠، ١٠ إطار/ثانية) ويقيس الفرق بين كل إطارين.
لو معاه spec بيفحص كل لقطة لوحدها، ولو لأ بيفحص الفيديو كله.

    python3 tools/motion_check.py film.mp4 [--spec spec.json]

حدود مهمة (بصراحة):
- بيمسك الإطارات المجمّدة وشبه المجمّدة. مش بيعرف يفرّق حركة شخصية من حركة كاميرا
  على صورة ثابتة. ده بيتمسك من الـ spec (animation_gate) ومن الـ motion strip بالعين.
- الأرقام في rules/animation_rules.json (file) قواعد تشغيل مبدئية.
الخروج: 0 عدّى، 1 اترفض، 2 مدخل غلط.
"""
import json, sys, subprocess, argparse, pathlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
W, H = 160, 90


def frames(path, fps):
    cmd = ['ffmpeg', '-v', 'error', '-i', path, '-vf', f'fps={fps},scale={W}:{H},format=gray', '-f', 'rawvideo', '-']
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    n = len(raw) // (W * H)
    return np.frombuffer(raw[:n * W * H], dtype=np.uint8).reshape(n, H, W).astype(np.float32)


def pair_diffs(fr):
    return np.abs(fr[1:] - fr[:-1]).mean(axis=(1, 2))   # متوسط الفرق ٠-٢٥٥ لكل زوج


def analyse(path, spec=None):
    R = json.load(open(ROOT / 'rules/animation_rules.json', encoding='utf-8'))['file']
    fps = R['analysis_fps']
    fr = frames(path, fps)
    if len(fr) < 3:
        raise SystemExit('الفيديو قصير أوي')
    d = pair_diffs(fr)
    thr = R['frozen_pair_diff']
    out = {'frames_analysed': int(len(fr)), 'fps': fps, 'segments': []}
    if spec:
        sfps = spec.get('fps', 30)
        segs = [(s['id'], s['frames'][0] / sfps, s['frames'][1] / sfps) for s in spec['shots']]
    else:
        segs = [('all', 0, len(fr) / fps)]
    errs = []
    for sid, t0, t1 in segs:
        i0, i1 = int(t0 * fps), min(int(t1 * fps), len(d))
        seg = d[i0:i1]
        if len(seg) == 0:
            continue
        frozen = float((seg < thr).mean())
        rec = {'id': sid, 'start_s': round(t0, 2), 'end_s': round(t1, 2), 'mean_diff': round(float(seg.mean()), 3), 'frozen_ratio': round(frozen, 2)}
        out['segments'].append(rec)
        if frozen > R['max_shot_frozen_ratio']:
            errs.append(f"{sid}: {frozen:.0%} من الإطارات متجمّدة (الحد {R['max_shot_frozen_ratio']:.0%}). صورة ثابتة.")
    return out, errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('video')
    ap.add_argument('--spec')
    a = ap.parse_args()
    try:
        spec = json.load(open(a.spec, encoding='utf-8')) if a.spec else None
        out, errs = analyse(a.video, spec)
    except (subprocess.CalledProcessError, FileNotFoundError, json.JSONDecodeError) as e:
        print('مدخل غلط:', repr(e))
        return 2
    for r in out['segments']:
        print(f"  {r['id']:>4} {r['start_s']:>6.2f}-{r['end_s']:<6.2f}s  فرق={r['mean_diff']:<7} مجمّد={r['frozen_ratio']:.0%}")
    if errs:
        print(f'REFUSED: {len(errs)} خطأ')
        for e in errs:
            print('  ✗', e)
        return 1
    print('PASSED: مفيش لقطة متجمّدة. (ده مش إثبات إن الحركة حقيقية: اتفرج على الـ motion strip.)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
