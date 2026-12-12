#!/usr/bin/env python3
"""ayah_audio.py: يجيب صوت آية بالظبط بصوت الشيخ مشاري راشد العفاسي ويتأكد منه.

    python3 tools/ayah_audio.py 5:11 --out assets/verses

بيعمل:
  1) يطلب https://api.alquran.cloud/v1/ayah/<سورة>:<آية>/ar.alafasy ويقرا data.audio ورقم الآية.
  2) يطلب نص الآية من نسخة quran-uthmani (بالتشكيل، من نفس الـ API).
  3) ينزّل الملف من مصدرين: cdn.islamic.network و everyayah.com (Alafasy_128kbps/SSSAAA.mp3).
  4) يتأكد: كود HTTP، mp3 حقيقي (ffprobe)، المدة متقاربة بين المصدرين، وبصمة md5 للملف
     مطابقة لقايمة everyayah الرسمية (000_checksum.md5).
  5) يحفظ SSSAAA.mp3 و SSSAAA.json (النص، المصدر، المدة، sha256، الاعتماد).
الخروج: 0 تمام، 1 فشل تحقق، 2 مدخل غلط.
مفيش مكتبات برا الـ stdlib. محتاج ffprobe.
"""
import json, sys, argparse, hashlib, pathlib, subprocess, urllib.request, urllib.error, datetime, re

API = "https://api.alquran.cloud/v1/ayah/{s}:{a}/{ed}"
EVERY = "https://everyayah.com/data/Alafasy_128kbps/{s:03d}{a:03d}.mp3"
SUMS = "https://everyayah.com/data/Alafasy_128kbps/000_checksum.md5"
CREDIT_AR = "تلاوة الشيخ مشاري بن راشد العفاسي"
CREDIT_EN = "Recitation: Sheikh Mishary Rashid Alafasy"
UA = {"User-Agent": "animation-studio-ayah-audio/1.0"}


def get(url, binary=False, retries=2):
    last = None
    for _ in range(retries + 1):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                data = r.read()
                return data if binary else data.decode('utf-8')
        except (urllib.error.URLError, TimeoutError) as e:
            last = e
    raise RuntimeError(f"فشل الطلب {url}: {last}")


def probe(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_name,sample_rate,channels', '-of', 'json', str(path)], capture_output=True)
    if out.returncode:
        raise RuntimeError('ffprobe رفض الملف: ' + out.stderr.decode()[:200])
    j = json.loads(out.stdout)
    st = j['streams'][0]
    return dict(duration_s=round(float(j['format']['duration']), 3), codec=st['codec_name'], sample_rate=int(st['sample_rate']), channels=st['channels'])


def fetch_ayah(surah, ayah, out):
    errs = []
    j = json.loads(get(API.format(s=surah, a=ayah, ed='ar.alafasy')))
    if j.get('code') != 200:
        raise RuntimeError(f"الـ API رد {j.get('code')}: {j.get('data')}")
    d = j['data']
    if d['surah']['number'] != surah or d['numberInSurah'] != ayah:
        errs.append('رقم السورة/الآية في الرد مش زي المطلوب')
    if d['edition']['identifier'] != 'ar.alafasy':
        errs.append('الإصدار مش ar.alafasy')
    cdn_url = d['audio']
    t = json.loads(get(API.format(s=surah, a=ayah, ed='quran-uthmani')))['data']
    text = t['text']
    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    stem = f"{surah:03d}{ayah:03d}"
    ev_url = EVERY.format(s=surah, a=ayah)
    ev = get(ev_url, binary=True)
    cdn = get(cdn_url, binary=True)
    (out / f"{stem}.mp3").write_bytes(ev)
    (out / f"{stem}.cdn.mp3").write_bytes(cdn)
    p_ev, p_cdn = probe(out / f"{stem}.mp3"), probe(out / f"{stem}.cdn.mp3")
    for n, p in (('everyayah', p_ev), ('cdn', p_cdn)):
        if p['codec'] != 'mp3':
            errs.append(f"{n}: الكودك {p['codec']} مش mp3")
        if p['duration_s'] < 1.0:
            errs.append(f"{n}: المدة {p['duration_s']}s قصيرة جداً")
    if abs(p_ev['duration_s'] - p_cdn['duration_s']) > 0.5:
        errs.append(f"المدة مختلفة بين المصدرين: {p_ev['duration_s']} و{p_cdn['duration_s']}")
    md5 = hashlib.md5(ev).hexdigest()
    sums = get(SUMS)
    m = re.search(r'^([0-9a-f]{32}) \*' + stem + r'\.mp3$', sums, re.M)
    md5_ok = bool(m and m.group(1) == md5)
    if not m:
        errs.append('الملف مش موجود في قايمة everyayah checksum')
    elif not md5_ok:
        errs.append(f"بصمة md5 مش مطابقة لقايمة everyayah ({md5} مقابل {m.group(1)})")
    (out / f"{stem}.cdn.mp3").unlink()   # نسخة التحقق بس
    meta = dict(ref=f"{surah}:{ayah}", surah=surah, ayah=ayah, global_ayah_number=d['number'], surah_name_en=d['surah']['englishName'],
                text=text, text_edition='quran-uthmani', audio_edition='ar.alafasy', reciter_ar='مشاري بن راشد العفاسي', reciter_en='Mishary Rashid Alafasy',
                credit_ar=CREDIT_AR, credit_en=CREDIT_EN, file=f"{stem}.mp3", duration_s=p_ev['duration_s'], sha256=hashlib.sha256(ev).hexdigest(), md5=md5,
                md5_matches_everyayah_list=md5_ok, sources=dict(api=API.format(s=surah, a=ayah, ed='ar.alafasy'), cdn=cdn_url, everyayah=ev_url, checksum_list=SUMS),
                cdn_duration_s=p_cdn['duration_s'], fetched_at=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
                terms='https://alquran.cloud/terms-and-conditions')
    (out / f"{stem}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding='utf-8')
    return meta, errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ref', help='سورة:آية مثل 5:11')
    ap.add_argument('--out', default='assets/verses')
    a = ap.parse_args()
    m = re.fullmatch(r'(\d{1,3}):(\d{1,3})', a.ref)
    if not m or not (1 <= int(m.group(1)) <= 114):
        print('مدخل غلط: استخدم السورة:الآية مثل 5:11')
        return 2
    try:
        meta, errs = fetch_ayah(int(m.group(1)), int(m.group(2)), a.out)
    except (RuntimeError, KeyError, json.JSONDecodeError) as e:
        print('فشل:', e)
        return 1
    print(json.dumps({k: meta[k] for k in ('ref', 'file', 'duration_s', 'cdn_duration_s', 'md5_matches_everyayah_list', 'credit_ar')}, ensure_ascii=False, indent=2))
    if errs:
        print(f'REFUSED: {len(errs)} خطأ')
        for e in errs:
            print('  ✗', e)
        return 1
    print('PASSED: الملف اتنزّل وشغّال، المدة متطابقة بين المصدرين، والبصمة مطابقة لقايمة everyayah. استخدم الملف زي ما هو.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
