#!/usr/bin/env python3
"""story_check.py: بوابة القصة (G1) على الـ spec. بتسأل: القصة جاهزة تتوافق عليها؟

بتفحص إن القصة فيها: جملة فكرة، هيكل 'كان يا ما كان' (once/every_day/one_day/because x2/until)،
رغبة وعيب وخطر، فضيلة معرّفة كوسط بين طرفين (متميّزين)، وإن الأخلاق **متشافة** مش متقالة:
 - فيه لقطة منعطف (turn) متعلّم عليها consequence (نتيجة بيحس بيها الطفل)،
 - ما فيش سطر كلام فيه كلمات وعظ،
 - ما فيش كلمات تخويف في الوصف أو الكلام،
 - الخطاف أول لقطة، والهبوط الهادي آخر لقطة (calm_close).
    python3 tools/story_check.py spec.json
الخروج: 0 عدّى، 1 اترفض، 2 مدخل غلط. ده فحص هيكل وكلمات. حكم القيمة والذوق بيرجع لمراجعة بشرية (G1 review).
"""
import json, sys, argparse, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent


def check(spec, R):
    errs = []
    st = spec.get('story')
    if not st:
        return ['مفيش story block في الـ spec']
    for f in R['required_story_fields']:
        if not st.get(f):
            errs.append(f"story.{f} ناقص")
    sp = st.get('spine', {})
    for f in R['spine_fields']:
        if not sp.get(f):
            errs.append(f"story.spine.{f} ناقص")
    v = st.get('virtue', {})
    for f in R['virtue_fields']:
        if not v.get(f):
            errs.append(f"story.virtue.{f} ناقص")
    if v.get('excess') and v.get('deficiency') and v['excess'].strip() == v['deficiency'].strip():
        errs.append("طرفي الفضيلة (الإفراط والتفريط) لازم يكونوا مختلفين")
    if v.get('mean') and v['mean'] in (v.get('excess'), v.get('deficiency')):
        errs.append("الوسط لازم يختلف عن الطرفين")
    shots = {s['id']: s for s in spec['shots']}
    ids = [s['id'] for s in spec['shots']]
    if st.get('hook_shot') != ids[0]:
        errs.append("الخطاف لازم يكون أول لقطة")
    if st.get('calm_landing_shot') != ids[-1] or not spec['shots'][-1].get('calm_close'):
        errs.append("الهبوط الهادي لازم يكون آخر لقطة ومعلّم calm_close")
    t = st.get('emotional_turn_shot')
    if t not in shots:
        errs.append("emotional_turn_shot مش لقطة موجودة")
    elif not shots[t].get('turn'):
        errs.append(f"{t}: مش معلّمة turn")
    mv = st.get('moral_shown', {})
    ms = mv.get('shot')
    if ms not in shots:
        errs.append("moral_shown.shot مش لقطة موجودة")
    elif not shots[ms].get('consequence'):
        errs.append(f"{ms}: مفيش consequence: الأخلاق لازم تتشاف كنتيجة بيحس بيها الطفل")
    if not mv.get('how'):
        errs.append("moral_shown.how ناقص: اكتب النتيجة اللي الطفل بيحس بيها")
    for s in spec['shots']:
        for l in s.get('voice', []):
            for w in R['preaching_words']:
                if w in l['text']:
                    errs.append(f"{s['id']}: سطر فيه وعظ ('{w}'). الأخلاق بتتشاف مش بتتقال")
        txt = ' '.join([s.get('on_screen', '')] + [l['text'] for l in s.get('voice', [])] + [m.get('what', '') for m in s.get('motion', [])])
        toks = set(re.findall(r'[\u0621-\u064A]+', txt))   # مطابقة كلمة كاملة عشان 'دم' ما تطابقش 'قدام'
        for w in R['scary_words']:
            if (w in toks) if ' ' not in w else (w in txt):
                errs.append(f"{s['id']}: كلمة تخويف '{w}'")
    return errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('spec')
    a = ap.parse_args()
    try:
        spec = json.load(open(a.spec, encoding='utf-8'))
        R = json.load(open(ROOT / 'rules/story_rules.json', encoding='utf-8'))
        errs = check(spec, R)
    except Exception as e:
        print('مدخل غلط:', repr(e))
        return 2
    if errs:
        print(f'REFUSED: {len(errs)} خطأ')
        for e in errs:
            print('  ✗', e)
        return 1
    print('PASSED: هيكل القصة والأخلاق المتشافة سليمين. لسه محتاج مراجعة بشرية (G1 review).')
    return 0


if __name__ == '__main__':
    sys.exit(main())
