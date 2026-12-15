#!/usr/bin/env python3
"""Measure a rendered short/ad against the viral-probability-gate timing spec.
Usage: measure_video.py VIDEO [--plan plan.json]
Outputs JSON: duration, fps, resolution, cut times + shot lengths,
visual-change events (frame-diff peaks = state/angle changes), longest
static stretch, audio loudness/silence gaps, spec verdicts with tolerances.
No third-party deps: ffmpeg/ffprobe + stdlib only.
"""
import json, re, subprocess, sys, statistics

SPEC = {  # seconds; (min, max) acceptable, evidence-labelled in SKILL.md
    "first_change_by": 1.0,      # first visual state change <=1.0s (hook reset)
    "change_interval": (0.8, 2.5),   # median visual-change interval
    "max_static_stretch": 3.0,   # no dead stretch longer than this
    "shot_length_median": (0.8, 4.0),
}

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def probe(path):
    r = run(["ffprobe","-v","quiet","-print_format","json","-show_format","-show_streams",path])
    d = json.loads(r.stdout)
    v = next(s for s in d["streams"] if s["codec_type"]=="video")
    a = [s for s in d["streams"] if s["codec_type"]=="audio"]
    fps = eval(v.get("avg_frame_rate","0/1")) if "/" in v.get("avg_frame_rate","") else 0
    return {"duration_s": round(float(d["format"]["duration"]),3),
            "width": v["width"], "height": v["height"], "fps": round(fps,2),
            "has_audio": bool(a)}

def cuts(path, thresh=0.35):
    r = run(["ffmpeg","-i",path,"-filter:v",f"select='gt(scene,{thresh})',showinfo",
             "-f","null","-"])
    times = [round(float(m),3) for m in re.findall(r"pts_time:([0-9.]+)", r.stderr)]
    return sorted(set(times))

def frame_diffs(path, fps_sample=8):
    """Mean abs frame difference at fps_sample via raw gray frames."""
    w,h = 90,100  # upper zone only: caption band excluded so caption flips do not fake visual changes
    r = subprocess.run(["ffmpeg","-v","quiet","-i",path,"-vf",
        f"fps={fps_sample},crop=iw:ih*0.52:0:0,scale={w}:{h},format=gray","-f","rawvideo","-"],
        capture_output=True)
    buf, n = r.stdout, w*h
    frames = [buf[i:i+n] for i in range(0, len(buf)-n+1, n)]
    diffs = []
    for i in range(1,len(frames)):
        a,b = frames[i-1], frames[i]
        diffs.append((round(i/fps_sample,3), sum(abs(x-y) for x,y in zip(a,b))/n))
    return diffs

def change_events(diffs, floor=2.0):
    """Local peaks above floor = visual state/angle changes."""
    ev=[]
    for i,(t,d) in enumerate(diffs):
        prev = diffs[i-1][1] if i else 0
        nxt = diffs[i+1][1] if i+1<len(diffs) else 0
        if d>=floor and d>=prev and d>=nxt:
            if ev and t-ev[-1][0]<0.4:  # merge burst
                if d>ev[-1][1]: ev[-1]=(t,round(d,2))
                continue
            ev.append((t,round(d,2)))
    return ev

def audio(path):
    r = run(["ffmpeg","-i",path,"-af","loudnorm=print_format=json","-f","null","-"])
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S)
    loud = json.loads(m.group(0)) if m else {}
    r2 = run(["ffmpeg","-i",path,"-af","silencedetect=noise=-40dB:d=0.4","-f","null","-"])
    sil = [(round(float(a),2),round(float(b),2)) for a,b in
           re.findall(r"silence_start: ([0-9.]+).*?silence_end: ([0-9.]+)", r2.stderr, re.S)]
    return {"integrated_lufs": loud.get("input_i"), "true_peak_dbtp": loud.get("input_tp"),
            "silence_gaps_s": sil, "longest_silence_s": max([b-a for a,b in sil], default=0)}

def main():
    path = sys.argv[1]
    plan = json.load(open(sys.argv[sys.argv.index("--plan")+1])) if "--plan" in sys.argv else None
    info = probe(path); dur = info["duration_s"]
    ct = cuts(path)
    bounds = [0.0]+[t for t in ct if 0.2<t<dur-0.1]+[dur]
    shots = [round(bounds[i+1]-bounds[i],3) for i in range(len(bounds)-1)]
    ev = change_events(frame_diffs(path))
    ev_t = [t for t,_ in ev]
    intervals = [round(ev_t[i+1]-ev_t[i],3) for i in range(len(ev_t)-1)]
    stretches = [round(b-a,3) for a,b in zip([0.0]+ev_t, ev_t+[dur])]
    out = {**info, "file": path, "cut_times_s": ct, "shot_lengths_s": shots,
           "shot_median_s": round(statistics.median(shots),3) if shots else None,
           "shot_p90_s": round(sorted(shots)[min(len(shots)-1,int(0.9*len(shots)))],3) if shots else None,
           "shot_cv": round(statistics.pstdev(shots)/statistics.mean(shots),3) if len(shots)>1 else None,
           "visual_change_events": [{"t":t,"strength":s} for t,s in ev],
           "change_interval_median_s": round(statistics.median(intervals),3) if intervals else None,
           "change_interval_min_s": min(intervals) if intervals else None,
           "change_interval_max_s": max(intervals) if intervals else None,
           "first_change_s": ev_t[0] if ev_t else None,
           "longest_static_stretch_s": max(stretches) if stretches else dur,
           "audio": audio(path) if info["has_audio"] else None}
    v = {}
    v["first_change_by_1s"] = bool(ev_t and ev_t[0] <= SPEC["first_change_by"])
    lo,hi = SPEC["change_interval"]
    v["change_interval_median_in_0.8_2.5s"] = bool(intervals and lo <= out["change_interval_median_s"] <= hi)
    v["no_static_stretch_over_3s"] = out["longest_static_stretch_s"] <= SPEC["max_static_stretch"]
    lo,hi = SPEC["shot_length_median"]
    v["shot_median_in_0.8_4s"] = bool(shots and lo <= out["shot_median_s"] <= hi)
    v["vertical_9_16"] = abs(info["width"]/info["height"] - 9/16) < 0.02
    out["spec_verdicts"] = v
    out["spec_pass"] = f"{sum(v.values())}/{len(v)}"
    if plan:  # plan: {"change_times_s":[...]} compare planned vs actual +-0.25s
        planned = plan.get("change_times_s",[])
        hit = sum(1 for p in planned if any(abs(p-t)<=0.25 for t in ev_t))
        out["plan_vs_actual"] = {"planned": len(planned), "hit_within_0.25s": hit,
                                 "hit_rate": round(hit/len(planned),3) if planned else None}
    print(json.dumps(out, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
