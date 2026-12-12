#!/usr/bin/env python3
"""kids_gate.py: يفحص مواصفات (spec) فيديو أطفال قبل الرسم.

يفحص أرقام بس. ما بيحكمش على الذوق ولا القيم ولا جودة القصة.
القواعد في rules/kids_rules.json وكلها قواعد تشغيل مبدئية (مش نتائج دراسات).

الاستخدام:
    python3 tools/kids_gate.py examples/worked-scene/scene.spec.json
    python3 tools/kids_gate.py SPEC --rules rules/kids_rules.json
الخروج: 0 = عدّى، 1 = اترفض (فيه خطأ)، 2 = مدخل غلط.
"""
import json, sys, argparse, pathlib


def lum(hexcol):
    h = hexcol.lstrip('#')
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def check(spec, rules):
    errs, notes = [], []
    fps = spec.get('fps', 30)
    band = spec.get('age_band')
    if band not in rules['age_bands']:
        return [f"age_band لازم يكون واحد من {list(rules['age_bands'])}"], notes
    ab = rules['age_bands'][band]
    shots = spec.get('shots', [])
    if not shots:
        return ['مفيش shots'], notes

    # الترتيب والتواصل
    prev_end = 0
    for s in shots:
        a, b = s['frames']
        if a != prev_end:
            errs.append(f"{s['id']}: فجوة أو تداخل، بدأ {a} وكان المفروض {prev_end}")
        if b <= a:
            errs.append(f"{s['id']}: frames غلط")
        prev_end = b
    dur = prev_end / fps
    if not rules['min_duration_s'] <= dur <= rules['max_duration_s']:
        errs.append(f"المدة {dur:.1f}s برا [{rules['min_duration_s']},{rules['max_duration_s']}]")

    # طول اللقطات
    for s in shots:
        d = (s['frames'][1] - s['frames'][0]) / fps
        if d > ab['max_shot_s'] and not s.get('participation'):
            errs.append(f"{s['id']}: اللقطة {d:.1f}s أطول من {ab['max_shot_s']}s للفئة {band}")
        if d < ab['min_shot_s']:
            errs.append(f"{s['id']}: اللقطة {d:.1f}s أقصر من {ab['min_shot_s']}s (الطفل مش هيلحق)")
        elif d > ab['max_shot_s']:
            notes.append(f"{s['id']}: {d:.1f}s لكن معلّمة participation، تمام")

    # الخطاف
    first = shots[0]
    fd = (first['frames'][1] - first['frames'][0]) / fps
    if fd > rules['first_shot_max_s']:
        errs.append(f"أول لقطة {fd:.1f}s أطول من {rules['first_shot_max_s']}s")
    acts = [x for x in first.get('action', [])]
    sounds = [x for x in first.get('sound', [])]
    early = [x['frames'][0] for x in acts] + [x['frame'] for x in sounds]
    lim = int(rules['hook_event_by_s'] * fps)
    if not early or min(early) > lim:
        errs.append(f"مفيش حركة أو صوت قبل ثانية {rules['hook_event_by_s']} في أول لقطة")

    # الصوت لكل لقطة
    for s in shots:
        if not s.get('sound'):
            errs.append(f"{s['id']}: مفيش cue صوتي")

    # لحظة المشاركة
    if ab['needs_participation_beat']:
        p = [s for s in shots if s.get('participation')]
        if not p:
            errs.append("الفئة دي محتاجة لحظة سؤال وسكتة (participation) ومفيش")
        for s in p:
            d = (s['frames'][1] - s['frames'][0]) / fps
            sil = s['participation'].get('silence_s', 0)
            if sil < rules['participation_pause_min_s']:
                errs.append(f"{s['id']}: السكتة {sil}s أقل من {rules['participation_pause_min_s']}s")
            if sil > d:
                errs.append(f"{s['id']}: السكتة أطول من اللقطة")

    # التكرار
    refrains = {}
    for s in shots:
        r = s.get('refrain')
        if r:
            refrains[r] = refrains.get(r, 0) + 1
    if not refrains or max(refrains.values()) < rules['min_refrain_repeats']:
        errs.append(f"مفيش refrain بيتكرر {rules['min_refrain_repeats']} مرات على الأقل")

    # الكلام على الشاشة
    for s in shots:
        for c in s.get('captions', []):
            n = len(c['text'].split())
            if n > ab['max_words_per_caption']:
                errs.append(f"{s['id']}: الكابشن \"{c['text']}\" فيه {n} كلمات، الحد {ab['max_words_per_caption']}")

    # الألوان
    pal = spec.get('palette', {})
    acc = pal.get('accents', [])
    if len(acc) > rules['max_accent_colors']:
        errs.append(f"{len(acc)} ألوان مميزة، الحد {rules['max_accent_colors']}")
    try:
        c = contrast(pal['figure_line'], pal['background'])
        if c < rules['min_figure_bg_contrast']:
            errs.append(f"تباين خط الشخصية مع الخلفية {c:.2f}:1 أقل من {rules['min_figure_bg_contrast']}:1")
        else:
            notes.append(f"تباين الشخصية/الخلفية {c:.2f}:1")
    except KeyError:
        errs.append("palette ناقص: محتاج figure_line وbackground")

    # الوميض
    for s in shots:
        fl = s.get('flashes_per_second', 0)
        if fl > rules['max_flashes_per_second']:
            errs.append(f"{s['id']}: وميض {fl}/ثانية، الحد {rules['max_flashes_per_second']}")

    # خاتمة هادية
    if rules['closing_calm_required']:
        last = shots[-1]
        if not last.get('calm_close'):
            errs.append("آخر لقطة مش معلّمة calm_close")
        g = lambda s: max([x.get('gain', 0) for x in s.get('sound', [])] or [0])
        if g(last) > g(shots[0]):
            errs.append(f"صوت آخر لقطة ({g(last)}) أعلى من أول لقطة ({g(shots[0])})")
    return errs, notes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('spec')
    ap.add_argument('--rules', default=str(pathlib.Path(__file__).resolve().parent.parent / 'rules' / 'kids_rules.json'))
    a = ap.parse_args()
    try:
        spec = json.load(open(a.spec, encoding='utf-8'))
        rules = json.load(open(a.rules, encoding='utf-8'))
    except Exception as e:
        print('مدخل غلط:', e)
        return 2
    errs, notes = check(spec, rules)
    for n in notes:
        print('  ملاحظة:', n)
    if errs:
        print(f"REFUSED: {len(errs)} خطأ")
        for e in errs:
            print('  ✗', e)
        return 1
    print('PASSED: القواعد الرقمية اتحققت. لسه محتاج مراجعة بشرية للقيم والذوق.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
