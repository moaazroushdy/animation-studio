#!/usr/bin/env python3
"""animation_gate.py: بوابة الـ spec لأنيميشن الأطفال (قبل الرسم).

بتمسك الفشلين اللي اترفضوا:
  M) صور ثابتة من غير حركة: كل لقطة لازم فيها حركة شخصية/وجه/أغراض، مش كاميرا بس.
  V) صوت راوي واحد مسطّح: لازم أصوات مختلفة، وانفعالات مختلفة، وطاقة بتتغير.
وبتشغّل قواعد kids_gate (طول اللقطة، الخطاف، السكتة، التكرار، الوميض، الخاتمة).

    python3 tools/animation_gate.py spec.json
الخروج: 0 عدّى، 1 اترفض، 2 مدخل غلط.
هو بيفحص أرقام في الـ spec بس. للملف الناتج: motion_check.py و voice_check.py.
"""
import json, sys, copy, argparse, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kids_gate

ROOT = pathlib.Path(__file__).resolve().parent.parent


def union_len(intervals, lo, hi):
    iv = sorted((max(a, lo), min(b, hi)) for a, b in intervals if min(b, hi) > max(a, lo))
    tot, cur_a, cur_b = 0, None, None
    for a, b in iv:
        if cur_b is None or a > cur_b:
            if cur_b is not None:
                tot += cur_b - cur_a
            cur_a, cur_b = a, b
        else:
            cur_b = max(cur_b, b)
    if cur_b is not None:
        tot += cur_b - cur_a
    return tot


def pitch_gap(a, b):
    return abs(a['pitch_st'] - b['pitch_st'])


def check_motion(spec, R):
    errs = []
    M = R['motion']
    shots = spec['shots']
    total = shots[-1]['frames'][1]
    char_frames = 0
    for s in shots:
        a, b = s['frames']
        mot = s.get('motion', [])
        if not mot:
            errs.append(f"{s['id']}: مفيش motion. صورة ثابتة.")
            continue
        for m in mot:
            if m.get('type') not in M['allowed_types']:
                errs.append(f"{s['id']}: type غلط '{m.get('type')}'")
            if m.get('keys', 0) < M['min_keys_per_motion']:
                errs.append(f"{s['id']}: حركة '{m.get('what','')[:30]}' فيها أقل من {M['min_keys_per_motion']} poses (keys)")
            f0, f1 = m['frames']
            if f0 < a or f1 > b:
                errs.append(f"{s['id']}: حركة بره حدود اللقطة")
        live = [m['frames'] for m in mot if m.get('type') != 'camera']
        if not live:
            errs.append(f"{s['id']}: حركة كاميرا بس. دي صورة ثابتة بتتحرك، مش أنيميشن.")
            continue
        cov = union_len(live, a, b) / (b - a)
        if cov < M['min_shot_motion_coverage']:
            errs.append(f"{s['id']}: حركة الشخصية بتغطي {cov:.0%} من اللقطة، الحد {M['min_shot_motion_coverage']:.0%}")
        ch = [m['frames'] for m in mot if m.get('type') in M['character_motion_types']]
        char_frames += union_len(ch, a, b)
    ratio = char_frames / total
    if ratio < M['min_runtime_character_motion']:
        errs.append(f"حركة حقيقية (جسم/وجه/أغراض) بتغطي {ratio:.0%} من الفيلم، الحد {M['min_runtime_character_motion']:.0%} (الـ idle والكاميرا مش بيتحسبوا)")
    return errs


def check_voice(spec, R):
    errs = []
    V = R['voice']
    cast = {c['id']: c for c in spec.get('voice_cast', [])}
    if len(cast) < V['min_voices']:
        errs.append(f"عدد الأصوات {len(cast)}، المطلوب {V['min_voices']} على الأقل (راوي وشخصية، أو أكتر)")
    ids = list(cast)
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            a, b = cast[ids[i]], cast[ids[j]]
            if pitch_gap(a, b) < V['min_pitch_gap_semitones'] and abs(a['rate_wpm'] - b['rate_wpm']) < V['min_rate_gap_wpm']:
                errs.append(f"الصوتين {ids[i]} و{ids[j]} متشابهين: فرق النغمة {pitch_gap(a,b):.1f} نصف نغمة وفرق السرعة {abs(a['rate_wpm']-b['rate_wpm'])} كلمة/دقيقة")
    lines = [dict(l, _shot=s['id']) for s in spec['shots'] for l in s.get('voice', [])]
    if not lines:
        errs.append("مفيش voice lines")
        return errs
    for l in lines:
        if l['speaker'] not in cast:
            errs.append(f"{l['_shot']}: المتكلم '{l['speaker']}' مش في voice_cast")
        if l.get('emotion') not in V['allowed_emotions']:
            errs.append(f"{l['_shot']}: انفعال '{l.get('emotion')}' مش من {V['allowed_emotions']}")
        if not 1 <= l.get('energy', 0) <= 5:
            errs.append(f"{l['_shot']}: energy لازم من ١ لـ ٥")
    emo = {l.get('emotion') for l in lines}
    if len(emo) < V['min_distinct_emotions']:
        errs.append(f"{len(emo)} انفعالات بس، المطلوب {V['min_distinct_emotions']}: الأداء مسطّح")
    en = [l.get('energy', 0) for l in lines]
    if max(en) - min(en) < V['min_energy_range']:
        errs.append(f"مدى الطاقة {max(en)-min(en)}، المطلوب {V['min_energy_range']} على الأقل: الأداء مسطّح")
    run = 1
    for p, c in zip(lines, lines[1:]):
        same = (p['speaker'], p.get('emotion'), p.get('energy')) == (c['speaker'], c.get('emotion'), c.get('energy'))
        run = run + 1 if same else 1
        if run > V['max_consecutive_same_delivery']:
            errs.append(f"{c['_shot']}: أكتر من {V['max_consecutive_same_delivery']} جمل ورا بعض بنفس المتكلم والانفعال والطاقة")
            break
    narr = [c for c in cast.values() if c.get('role') == 'narrator']
    chars = [c for c in cast.values() if c.get('role') == 'character']
    if narr and chars:
        for n in narr:
            for c in chars:
                if pitch_gap(n, c) < V['min_pitch_gap_semitones'] and abs(n['rate_wpm'] - c['rate_wpm']) < V['min_rate_gap_wpm']:
                    errs.append(f"الراوي {n['id']} والشخصية {c['id']} بنفس الصوت تقريباً")
    return errs


def check_look(spec, R):
    errs = []
    L = R['look']
    look = spec.get('look', {})
    for f in L['required_style_fields']:
        if not look.get(f):
            errs.append(f"look.{f} ناقص")
    pal = look.get('palette', {})
    if len(pal.get('accents', [])) > L['max_accent_colors']:
        errs.append(f"{len(pal['accents'])} ألوان مميزة، الحد {L['max_accent_colors']}")
    try:
        c = kids_gate.contrast(pal['character_main'], pal['background'])
        if c < L['min_character_bg_contrast']:
            errs.append(f"تباين الشخصية مع الخلفية {c:.2f}:1 أقل من {L['min_character_bg_contrast']}:1")
    except KeyError:
        errs.append("look.palette محتاج character_main وbackground")
    return errs


def to_kids_spec(spec):
    k = copy.deepcopy(spec)
    for s in k['shots']:
        s['action'] = [{'frames': m['frames'], 'what': m.get('what', '')} for m in s.get('motion', []) if m.get('type') != 'camera']
    pal = spec.get('look', {}).get('palette', {})
    k['palette'] = {'background': pal.get('background', '#FFFFFF'), 'figure_line': pal.get('character_main', '#000000'), 'accents': pal.get('accents', [])}
    return k


def gate(spec):
    R = json.load(open(ROOT / 'rules/animation_rules.json', encoding='utf-8'))
    K = json.load(open(ROOT / 'rules/kids_rules.json', encoding='utf-8'))
    K['min_figure_bg_contrast'] = R['look']['min_character_bg_contrast']
    errs = check_motion(spec, R) + check_voice(spec, R) + check_look(spec, R)
    ke, notes = kids_gate.check(to_kids_spec(spec), K)
    # kids_gate بيكرر فحص الألوان والتباين، منعًا للتكرار بنشيل رسايله
    ke = [e for e in ke if 'تباين' not in e and 'ألوان مميزة' not in e and 'palette' not in e]
    return errs + ke, notes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('spec')
    a = ap.parse_args()
    try:
        spec = json.load(open(a.spec, encoding='utf-8'))
        errs, notes = gate(spec)
    except Exception as e:
        print('مدخل غلط:', repr(e))
        return 2
    for n in notes:
        print('  ملاحظة:', n)
    if errs:
        print(f'REFUSED: {len(errs)} خطأ')
        for e in errs:
            print('  ✗', e)
        return 1
    print('PASSED: الـ spec عدّى (حركة + أصوات + قواعد الأطفال). لسه محتاج فحص الملف الناتج ومراجعة بشرية.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
