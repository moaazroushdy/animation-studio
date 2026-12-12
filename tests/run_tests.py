#!/usr/bin/env python3
"""اختبارات سريعة لكل الأدوات. شغّلها من جذر الريبو:
    python3 tests/run_tests.py
محتاج ffmpeg/ffprobe. اختبارات الآيات محتاجة النت (بتتنزّل آية 5:11 مرة) وبتتخطى لو مفيش نت.
"""
import json, os, subprocess, sys, tempfile, pathlib, shutil
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
PY = sys.executable
ok, fail, skip = 0, 0, 0


def run(args, expect=0, stdin=None):
    r = subprocess.run(args, capture_output=True, text=True, cwd=ROOT, input=stdin)
    return r.returncode, r.stdout + r.stderr


def case(name, cond, out=''):
    global ok, fail
    if cond:
        ok += 1
        print(f'  ok   {name}')
    else:
        fail += 1
        print(f'  FAIL {name}\n{out[-1500:]}')


def make_video(path, dur=6, moving=True):
    src = f"testsrc=size=320x180:rate=30:duration={dur}" if moving else f"color=c=gray:size=320x180:rate=30:duration={dur}"
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', src, '-pix_fmt', 'yuv420p', str(path)], check=True)


def make_tone(path, flat=True, dur=4):
    if flat:
        expr = "sin(2*PI*180*t)"
    else:
        expr = "sin(2*PI*(180+60*sin(2*PI*0.7*t))*t)"
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', f"aevalsrc={expr}:s=44100:d={dur}", '-ac', '1', str(path)], check=True)


def main():
    tmp = pathlib.Path(tempfile.mkdtemp())
    specs = sorted((ROOT / 'sketches').glob('*/episode.spec.json'))
    case('١٠ اسكتشات موجودة', len(specs) == 10, str(len(specs)))
    for s in specs:
        rc1, o1 = run([PY, 'tools/story_check.py', str(s)])
        rc2, o2 = run([PY, 'tools/animation_gate.py', str(s)])
        case(f'{s.parent.name}: story_check', rc1 == 0, o1)
        case(f'{s.parent.name}: animation_gate', rc2 == 0, o2)
    # spec رديء: صورة ثابتة + صوت واحد
    bad = json.loads(specs[0].read_text(encoding='utf-8'))
    bad['shots'][1]['motion'] = [m for m in bad['shots'][1]['motion'] if m['type'] == 'camera']
    rc, o = run([PY, 'tools/animation_gate.py', '/dev/stdin'], stdin=json.dumps(bad, ensure_ascii=False))
    case('animation_gate يرفض لقطة كاميرا بس', rc == 1 and 'كاميرا بس' in o, o)
    bad2 = json.loads(specs[0].read_text(encoding='utf-8'))
    for sh in bad2['shots']:
        for l in sh.get('voice', []):
            l['emotion'] = 'warm'; l['energy'] = 3
    bad2['voice_cast'] = [dict(bad2['voice_cast'][0])]
    rc, o = run([PY, 'tools/animation_gate.py', '/dev/stdin'], stdin=json.dumps(bad2, ensure_ascii=False))
    case('animation_gate يرفض صوت واحد مسطّح', rc == 1 and ('انفعالات' in o or 'أصوات' in o), o)
    # motion_check
    mv, st = tmp / 'move.mp4', tmp / 'still.mp4'
    make_video(mv, moving=True); make_video(st, moving=False)
    rc, o = run([PY, 'tools/motion_check.py', str(mv)])
    case('motion_check: فيديو متحرك يعدّي', rc == 0, o)
    rc, o = run([PY, 'tools/motion_check.py', str(st)])
    case('motion_check: فيديو ساكن يترفض', rc == 1, o)
    # voice_check
    fl, va = tmp / 'flat.wav', tmp / 'var.wav'
    make_tone(fl, flat=True); make_tone(va, flat=False)
    rc, o = run([PY, 'tools/voice_check.py', str(fl)])
    case('voice_check: نغمة مسطّحة تترفض', rc == 1, o)
    rc, o = run([PY, 'tools/voice_check.py', str(va)])
    case('voice_check: نغمة متنوعة تعدّي', rc == 0, o)
    # blockout
    rc, o = run([PY, 'tools/blockout.py', 'examples/blockout/nono-s4.blockout.json', '--out', str(tmp / 'bo')])
    case('blockout: بيولّد ٤ صور', rc == 0 and all((tmp / 'bo' / f'{n}.png').exists() for n in ('layout', 'depth', 'edges', 'pose')), o)
    # kids_gate standalone
    rc, o = run([PY, 'tools/animation_gate.py', str(specs[0])])
    case('animation_gate رسالة نجاح واضحة', 'PASSED' in o, o)
    # آية
    net = True
    try:
        rc, o = run([PY, 'tools/ayah_audio.py', '5:11', '--out', str(tmp / 'v')], expect=0)
        net = rc == 0
    except Exception:
        net = False
    if not net:
        global skip
        skip += 1
        print('  skip اختبارات الآية (مفيش نت أو فشل التنزيل)')
    else:
        case('ayah_audio: 5:11 اتنزّل وبصمته مطابقة', 'PASSED' in o, o)
        meta = json.loads((tmp / 'v' / '005011.json').read_text(encoding='utf-8'))
        amb = tmp / 'amb.wav'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'sine=frequency=220:duration=50', '-ac', '2', '-ar', '44100', str(amb)], check=True)
        rc, o = run([PY, 'tools/mix_verse.py', '--ambience', str(amb), '--verse', str(tmp / 'v' / '005011.mp3'), '--start', '8', '--duck-db', '14', '--out', str(tmp / 'mix.wav')])
        case('mix_verse: بيمكس ويطلّع stem', rc == 0 and (tmp / 'mix.versestem.wav').exists(), o)
        spec = {"fps": 30, "shots": [{"id": "s1", "frames": [0, 240], "voice": [], "sound": []}, {"id": "s2", "frames": [240, 1500], "voice": [], "sound": []}],
                "verses": [{"ref": "5:11", "start_s": 8.0, "caption": {"text": meta['text'], "frames": [240, 1243]}, "duck_db": 14, "role": "recitation"}],
                "credits": ["تلاوة الشيخ مشاري بن راشد العفاسي"]}
        (tmp / 'vspec.json').write_text(json.dumps(spec, ensure_ascii=False), encoding='utf-8')
        rc, o = run([PY, 'tools/verse_gate.py', str(tmp / 'vspec.json'), '--assets', str(tmp / 'v'), '--stem', str(tmp / 'mix.versestem.wav')])
        case('verse_gate: آية سليمة تعدّي', rc == 0, o)
        b = json.loads(json.dumps(spec)); b['credits'] = []; b['verses'][0]['time_stretch'] = True
        (tmp / 'b.json').write_text(json.dumps(b, ensure_ascii=False), encoding='utf-8')
        rc, o = run([PY, 'tools/verse_gate.py', str(tmp / 'b.json'), '--assets', str(tmp / 'v')])
        case('verse_gate: يرفض الاعتماد الناقص والتمطيط', rc == 1 and 'اعتماد' in o and 'تمطيط' in o, o)
    shutil.rmtree(tmp, ignore_errors=True)
    print(f'\n{ok} عدّى، {fail} فشل، {skip} متخطي')
    return 1 if fail else 0


if __name__ == '__main__':
    sys.exit(main())
