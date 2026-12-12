#!/usr/bin/env python3
"""mix_verse.py: يحط تلاوة آية على التايم لاين ويخفّض الأمبيانس تحتها، من غير ما يلمس التلاوة.

    python3 tools/mix_verse.py --ambience amb.wav --verse assets/verses/005011.mp3 --start 12.0 \
        --duck-db 14 --out mix.wav
بيطلع:
  mix.wav                  الأمبيانس (متخفّض وقت الآية) + الآية
  mix.versestem.wav        الآية لوحدها على التايم لاين (نفس الصوت بالظبط، متأخرة بـ --start فقط)
القواعد اللي الأداة بتطبّقها:
  - الآية بتتأخر بالـ adelay بس. مفيش atempo ولا asetrate ولا تغيير جين ولا تكرار ولا قص.
  - الأمبيانس بس هو اللي بيتخفّض (نزول ٠.٥ث قبل الآية، رجوع ٠.٨ث بعدها).
  - الخرج wav 44.1kHz ستيريو.
"""
import sys, argparse, subprocess, pathlib


def dur(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(path)], capture_output=True, text=True)
    return float(r.stdout.strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--ambience', required=True)
    ap.add_argument('--verse', required=True)
    ap.add_argument('--start', type=float, required=True, help='ثانية بداية الآية على التايم لاين')
    ap.add_argument('--duck-db', type=float, default=14.0, help='كام dB نخفّض الأمبيانس (الافتراضي ١٤)')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    if a.start < 0 or a.duck_db < 12:
        print('مدخل غلط: start>=0 و duck-db>=12 (قاعدة تشغيل مبدئية)')
        return 2
    vd = dur(a.verse)
    end = a.start + vd
    k = 10 ** (-a.duck_db / 20)
    s0, e1 = a.start - 0.5, end + 0.8
    ms = int(round(a.start * 1000))
    gain = f"1-(1-{k:.5f})*clip(min((t-{s0:.3f})/0.5,({e1:.3f}-t)/0.8),0,1)"
    out = pathlib.Path(a.out)
    stem = out.with_suffix('.versestem.wav')
    base = ['ffmpeg', '-y', '-v', 'error', '-i', a.ambience, '-i', a.verse]
    fv = f"[1:a]aresample=44100,aformat=sample_fmts=s16:channel_layouts=stereo,adelay={ms}|{ms}[v]"
    fa = f"[0:a]aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo,volume='{gain}':eval=frame[amb]"
    r1 = subprocess.run(base + ['-filter_complex', fv + f";[v]apad=whole_dur={max(end, dur(a.ambience)):.3f}[vs]", '-map', '[vs]', '-ar', '44100', '-c:a', 'pcm_s16le', str(stem)], capture_output=True, text=True)
    r2 = subprocess.run(base + ['-filter_complex', fv + ';' + fa + ';[amb][v]amix=inputs=2:duration=longest:normalize=0[m]', '-map', '[m]', '-ar', '44100', '-c:a', 'pcm_s16le', str(out)], capture_output=True, text=True)
    for r in (r1, r2):
        if r.returncode:
            print('ffmpeg فشل:', r.stderr[:400])
            return 1
    print(f'saved {out} (آية {vd:.2f}s من {a.start:.2f} لـ {end:.2f}s، الأمبيانس -{a.duck_db:g}dB) و {stem}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
