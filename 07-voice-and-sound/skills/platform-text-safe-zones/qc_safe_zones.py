#!/usr/bin/env python3
"""Validate text boxes against platform safe zones (1080x1920).
Usage: qc_safe_zones.py boxes.json [--platform master|tiktok|youtube|meta]
boxes.json: [{"name":"caption","x":140,"y":990,"w":620,"h":250}, ...]
Exit 1 if any box enters a covered zone."""
import json, sys
ZONES = {  # top,bottom,left,right,right_low,low_y
 "master": (288,672,120,192,300,840), "tiktok": (240,660,120,120,300,840),
 "youtube": (288,672,48,192,None,840), "meta": (269,672,65,65,227,1152)}
def check(box, z):
    top,bottom,left,right,rl,ly = z; x,y,w,h = box["x"],box["y"],box["w"],box["h"]
    errs=[]
    if y < top: errs.append(f"top {y}<{top}")
    if y+h > 1920-bottom: errs.append(f"bottom {y+h}>{1920-bottom}")
    if x < left: errs.append(f"left {x}<{left}")
    if x+w > 1080-right: errs.append(f"right {x+w}>{1080-right}")
    if rl and y+h > ly and x+w > 1080-rl: errs.append(f"right-rail {x+w}>{1080-rl} below y{ly}")
    return errs
if __name__ == "__main__":
    plat = sys.argv[sys.argv.index("--platform")+1] if "--platform" in sys.argv else "master"
    boxes = json.load(open(sys.argv[1])); bad=0
    for b in boxes:
        e = check(b, ZONES[plat])
        print(("FAIL " if e else "OK   ")+b["name"]+(": "+"; ".join(e) if e else ""))
        bad += bool(e)
    sys.exit(1 if bad else 0)
