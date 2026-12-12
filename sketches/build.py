#!/usr/bin/env python3
"""build.py: يولّد من بيانات الاسكتشات العشرة: NN-slug/episode.spec.json و sketch.md و INDEX.md.
شغّله من جذر الريبو:  python3 sketches/build.py
وبعدها كل spec لازم يعدّي: story_check و animation_gate (build.py نفسه بيشغّلهم)."""
import json, sys, pathlib, importlib
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(ROOT / 'tools'))
import data_a, data_b, data_c   # noqa
import animation_gate, story_check

PRESET = {"kid": (8, 125, "طفل/طفلة صغيرة مرحة"), "girl": (5, 110, "بنت مرحة"), "boy": (2, 130, "ولد نشيط"), "teen": (-1, 100, "ولد/بنت أكبر هادي"),
          "mama": (-5, 80, "أم دافية"), "papa": (-7, 85, "أب هادي"), "elder": (-3, 76, "جدة/جد دافي")}
FPS = 30
LIGHT = {"01": "شروق ذهبي ناعم من الشمال", "02": "شمس بعد الظهر دافية", "03": "ضوء غابة دافي بشعاع ذهبي", "04": "ضوء بيت دافي وشباك مطر", "05": "ضوء سماوي ناعم وقوس قزح",
         "06": "ضوء مطبخ أصفر دافي", "07": "شمس حديقة تميل للمغرب", "08": "ضوء ورشة ذهبي من الشباك", "09": "شعاع شمس علّية ذهبي", "10": "ضوء قمر أزرق دافي ونجمة صفراء ناعمة"}


def build(sk):
    cast = {}
    for cid, name, desc, vp in sk['cast']:
        v = dict(vp) if isinstance(vp, dict) else dict(zip(('pitch_st', 'rate_wpm', 'timbre'), PRESET[vp]))
        cast[cid] = dict(id=cid, name=name, desc=desc, voice=v)
    pal = sk['palette']
    shots, f = [], 0
    for i, s in enumerate(sk['shots'], 1):
        n = int(round(s['d'] * FPS)); a, b = f, f + n; f = b
        mot, bodyidx = [], None
        for j, (typ, what) in enumerate(s['mots']):
            if typ == 'idle':
                fr = [a, b]
            elif bodyidx is None:
                fr = [a, b]; bodyidx = j
            else:
                fr = [a + int(n * 0.25), b]
            mot.append(dict(target=(sk['cast'][0][0]), type=typ, what=what, frames=fr, keys=3))
        mot.append(dict(target="camera", type="camera", what="دفع بطيء ناعم للأمام" if i not in (1, len(sk['shots'])) else "ثبات مع تنفّس خفيف", frames=[a, b], keys=2))
        gain_first, gain_last = 0.5, 0.25
        snd = [dict(frame=a + 2, cue=s['snd'], gain=gain_last if s['fl'].get('calm') else gain_first)]
        for l in s['voice'][:1]:
            pass
        sh = dict(id=f"s{i}", frames=[a, b], why=("خطاف" if s['fl'].get('hook') else "منعطف عاطفي" if s['fl'].get('turn') else "سؤال وسكتة" if s['fl'].get('participation') else "هبوط هادي" if s['fl'].get('calm') else "تقدّم القصة"),
                  on_screen=s['on'], motion=mot,
                  voice=[dict(id=f"s{i}v{k}", speaker=spk, text=t, emotion=emo, energy=en) for k, (spk, t, emo, en) in enumerate(s['voice'], 1)],
                  captions=[dict(frames=[a + 6, b - 3], text=s['cap'])] if s['cap'] else [],
                  sound=snd, camera=dict(lens_mm=35 if i % 2 else 50, dof="shallow"),
                  light=LIGHT[sk['id']],
                  visual_prompt=f"Pixar-style 3D animated frame. {s['on']} Warm cinematic key light ({LIGHT[sk['id']]}), shallow depth of field, rounded appealing characters, big expressive eyes, saturated but soft palette {pal['acc']}. Keep character identity exactly from the character sheet. No text.",
                  refs=["character_sheet", "blockout"])
        fl = s['fl']
        if fl.get('hook'): sh['hook'] = True
        if fl.get('turn'): sh['turn'] = True; sh['consequence'] = fl['consequence']
        if fl.get('participation'):
            sh['participation'] = fl['participation']; sh['sound'].append(dict(frame=a + 20, cue="bed-duck", gain=0.1))
        if fl.get('refrain'): sh['refrain'] = sk['refrain']
        if fl.get('calm'): sh['calm_close'] = True
        sh['flashes_per_second'] = 0
        shots.append(sh)
    ids = [s['id'] for s in shots]
    turn = next(s['id'] for s in shots if s.get('turn'))
    spec = dict(film=f"ep{sk['id']}_{sk['slug']}", title_ar=sk['title'], age_band=sk['band'], age_note=sk['note'], fps=FPS, canvas=[1920, 1080],
                look=dict(style="Pixar-like target (إخراج مستهدف، مش 3D حقيقي: شوف README)", lighting=LIGHT[sk['id']] + "؛ إضاءة مفتاح دافية، فيل ناعم", depth_of_field="shallow",
                          shape_language="أشكال مدوّرة جذابة، عيون كبيرة معبّرة، سيلويت واضح",
                          palette=dict(background=pal['bg'], character_main=pal['main'], accents=pal['acc'])),
                characters=list(cast.values()),
                voice_cast=[dict(id=c['id'], role='character', **c['voice']) for c in cast.values()],
                story=dict(one_line=f"{sk['cast'][0][1]}: عايز {sk['want']}، بس {sk['flaw']}. الحل: {sk['spine']['until']}.", spine=sk['spine'], want=sk['want'], flaw=sk['flaw'], stakes=sk['stakes'],
                           virtue=sk['virtue'], moral_shown=dict(shot=turn, how=sk['moral']), emotional_turn_shot=turn, calm_landing_shot=ids[-1], hook_shot=ids[0]),
                verses=[], credits=[], shots=shots)
    return spec


def md(sk, spec):
    v = sk['virtue']; sp = sk['spine']
    L = [f"# {sk['id']}. {sk['title']}", "",
         f"**السن:** {sk['band']} سنين ({sk['note']}) | **المدة:** {spec['shots'][-1]['frames'][1]/FPS:.1f} ثانية | **الفضيلة:** {v['name']}", "",
         "## الفضيلة كوسط بين طرفين", "", f"- **الوسط:** {v['mean']}", f"- **طرف الإفراط:** {v['excess']}", f"- **طرف التفريط:** {v['deficiency']}", "",
         "## الحكاية في ٦ جمل (كان يا ما كان)", "", f"1. كان يا ما كان، {sp['once']}.", f"2. كل يوم، {sp['every_day']}.", f"3. وفي يوم، {sp['one_day']}.", f"4. وبسبب كده، {sp['b1']}.", f"5. وبسبب كده، {sp['b2']}.", f"6. لحد ما، {sp['until']}.", "",
         "## العناصر", "", f"- **الخطاف (أول ثواني):** {sk['hook']}", f"- **المنعطف العاطفي:** {sk['turn']}", f"- **الهبوط الهادي:** {sk['landing']}", f"- **الأخلاق المتشافة (مش متقالة):** {sk['moral']}", f"- **الرغبة:** {sk['want']} | **العيب:** {sk['flaw']} | **الخطر:** {sk['stakes']}", "",
         "## الشخصيات", ""]
    for c in spec['characters']:
        L.append(f"- **{c['name']}** ({c['id']}): {c['desc']}. صوت: نغمة {c['voice']['pitch_st']:+d} نصف نغمة، {c['voice']['rate_wpm']} كلمة/دقيقة، {c['voice']['timbre']}.")
    L += ["", "## اللقطات", "", "| لقطة | وقت | الإيقاع | على الشاشة | الكلام |", "|---|---|---|---|---|"]
    for s in spec['shots']:
        sp_ = ' / '.join(f"{l['speaker']}: «{l['text']}» ({l['emotion']}·{l['energy']})" for l in s['voice'])
        L.append(f"| {s['id']} | {s['frames'][0]/FPS:.1f}-{s['frames'][1]/FPS:.1f}s | {s['why']} | {s['on_screen']} | {sp_} |")
    L += ["", "## الإخراج المستهدف (Pixar-like)", "",
          "الشكل المستهدف: إضاءة سينمائية دافية، ألوان مشبعة ناعمة، شخصيات مدوّرة جذابة، وجوه معبّرة، عمق ميدان ضحل. **الصور المولّدة بتقرّب من الشكل ده، مش أنيميشن 3D حقيقي.** شوف `README.md` و `05-design/`.", "",
          "## الفحص", "", "```bash", f"python3 tools/story_check.py sketches/{sk['id']}-{sk['slug']}/episode.spec.json", f"python3 tools/animation_gate.py sketches/{sk['id']}-{sk['slug']}/episode.spec.json", "```", "",
          "الاتنين لازم يعدّوا قبل ما القصة تتوافق عليها (G1) وقبل الـ animatic (G3)."]
    return '\n'.join(L) + '\n'


def main():
    sks = sorted(data_a.SK, key=lambda s: s['id'])
    assert len(sks) == 10, len(sks)
    bad = 0
    rows = []
    for sk in sks:
        spec = build(sk)
        d = HERE / f"{sk['id']}-{sk['slug']}"
        d.mkdir(exist_ok=True)
        (d / 'episode.spec.json').write_text(json.dumps(spec, ensure_ascii=False, indent=2), encoding='utf-8')
        (d / 'sketch.md').write_text(md(sk, spec), encoding='utf-8')
        e1, _ = animation_gate.gate(spec)
        e2 = story_check.check(spec, json.load(open(ROOT / 'rules/story_rules.json', encoding='utf-8')))
        status = 'OK' if not (e1 or e2) else 'FAIL'
        if e1 or e2:
            bad += 1
            print(sk['id'], 'FAIL'); [print('   ', e) for e in e1 + e2]
        rows.append((sk, spec, status))
    idx = ["# عشر اسكتشات للأطفال", "", "كل اسكتش حكاية كاملة (٢٥-٣٥ ثانية) بفضيلة معرّفة كوسط بين طرفين، وبـ spec جاهز بالإطارات والحركة والأصوات. كلهم عدّوا `story_check` و `animation_gate`.", "",
           "| # | العنوان | السن | الفضيلة (الوسط بين) | المدة | الحالة |", "|---|---|---|---|---|---|"]
    for sk, spec, status in rows:
        v = sk['virtue']
        idx.append(f"| {sk['id']} | [{sk['title']}]({sk['id']}-{sk['slug']}/sketch.md) | {sk['band']} | {v['name']}: بين «{v['excess'].split(':')[0]}» و«{v['deficiency'].split(':')[0]}» | {spec['shots'][-1]['frames'][1]/FPS:.0f}ث | {status} |")
    (HERE / 'INDEX.md').write_text('\n'.join(idx) + '\n', encoding='utf-8')
    print('done', 'with failures' if bad else 'all pass', bad)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
