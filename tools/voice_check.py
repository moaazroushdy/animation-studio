#!/usr/bin/env python3
"""voice_check.py: يفحص الصوت الناتج عشان يمسك الراوي المسطّح (نغمة واحدة).

بيقيس النغمة الأساسية (F0) بالـ autocorrelation على الأجزاء المنطوقة، وبيقيس:
  - انحراف النغمة (بنصف نغمة) على الصوت كله: لو أقل من الحد = مسطّح.
  - لو معاه lines.json (متكلم + بداية + نهاية): الفرق بين وسيط نغمة كل متكلمين.
    لو كل الشخصيات بنفس النغمة = "صوت واحد".

    python3 tools/voice_check.py voice.wav [--lines lines.json]
lines.json: [{"speaker":"narrator","start_s":0.5,"end_s":3.0}, ...]

حدود: F0 بالـ autocorrelation بتغلط أحياناً (نص أوكتاف). الأرقام قواعد مبدئية
(rules/animation_rules.json, file). ده مقياس مساعد، ما يغنيش عن السمع بالأذن.
الخروج: 0 عدّى، 1 اترفض، 2 مدخل غلط.
"""
import json, sys, subprocess, argparse, pathlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
SR = 16000


def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768


def f0_track(x, fmin=70, fmax=500, frame=0.04, hop=0.02):
    n, h = int(frame * SR), int(hop * SR)
    lo, hi = int(SR / fmax), int(SR / fmin)
    rms_all = np.sqrt((x ** 2).mean()) + 1e-9
    times, f0 = [], []
    for s in range(0, len(x) - n, h):
        seg = x[s:s + n]
        if np.sqrt((seg ** 2).mean()) < 0.25 * rms_all:
            continue
        seg = seg - seg.mean()
        ac = np.correlate(seg, seg, 'full')[n - 1:]
        if ac[0] <= 0:
            continue
        ac = ac / ac[0]
        k = lo + int(np.argmax(ac[lo:hi]))
        if ac[k] < 0.5:
            continue
        times.append(s / SR)
        f0.append(SR / k)
    return np.array(times), np.array(f0)


def semis(f):
    return 12 * np.log2(f / 100.0)


def analyse(path, lines=None):
    R = json.load(open(ROOT / 'rules/animation_rules.json', encoding='utf-8'))['file']
    x = load(path)
    t, f = f0_track(x)
    errs, rep = [], {}
    if len(f) < 20:
        return {'voiced_frames': int(len(f))}, ['مفيش كلام كفاية في الملف لقياس النغمة']
    st = semis(f)
    rep['voiced_frames'] = int(len(f))
    rep['f0_median_hz'] = round(float(np.median(f)), 1)
    rep['f0_std_semitones'] = round(float(st.std()), 2)
    rep['f0_p10_p90_range_semitones'] = round(float(np.percentile(st, 90) - np.percentile(st, 10)), 2)
    if st.std() < R['min_f0_std_semitones']:
        errs.append(f"انحراف النغمة {st.std():.2f} نصف نغمة أقل من {R['min_f0_std_semitones']}: الصوت مسطّح")
    if lines:
        med = {}
        for sp in {l['speaker'] for l in lines}:
            sel = np.zeros(len(t), bool)
            for l in lines:
                if l['speaker'] == sp:
                    sel |= (t >= l['start_s']) & (t <= l['end_s'])
            if sel.sum() >= 10:
                med[sp] = float(np.median(st[sel]))
        rep['speaker_median_semitones'] = {k: round(v, 2) for k, v in med.items()}
        ks = list(med)
        for i in range(len(ks)):
            for j in range(i + 1, len(ks)):
                g = abs(med[ks[i]] - med[ks[j]])
                if g < R['min_speaker_median_gap_semitones']:
                    errs.append(f"{ks[i]} و{ks[j]}: فرق وسيط النغمة {g:.2f} نصف نغمة أقل من {R['min_speaker_median_gap_semitones']}: بيبانوا صوت واحد")
    return rep, errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('audio')
    ap.add_argument('--lines')
    a = ap.parse_args()
    try:
        lines = json.load(open(a.lines, encoding='utf-8')) if a.lines else None
        rep, errs = analyse(a.audio, lines)
    except (subprocess.CalledProcessError, FileNotFoundError, json.JSONDecodeError) as e:
        print('مدخل غلط:', repr(e))
        return 2
    print(json.dumps(rep, ensure_ascii=False, indent=2))
    if errs:
        print(f'REFUSED: {len(errs)} خطأ')
        for e in errs:
            print('  ✗', e)
        return 1
    print('PASSED: فيه تنوّع في النغمة. (اسمع بالأذن كمان.)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
