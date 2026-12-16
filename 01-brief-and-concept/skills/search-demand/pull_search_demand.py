#!/usr/bin/env python3
"""pull_search_demand.py - pull search-demand evidence for a film decision.

Three modes, one file of evidence:

  pull   ask YouTube autocomplete, Google autocomplete and Google Trends for
         Egypt what people type around a set of Arabic seeds, and write a dated
         JSON file. Every request records its own outcome, so a blocked read is
         never mistaken for "nobody searches this".
  rank   read a pull file and print the ranking table the brief stage chooses a
         topic from, and the shortlist the edit stage chooses a title phrase from.
  check  prove that a proposed title leads with a phrase that is actually in the
         pull, and print the evidence behind it.

Standard library only. No API key, no account, no third-party site.

  python3 pull_search_demand.py pull --seed "العميل مش مهتم" --seed "اقناع العميل" \
      --out search-demand/2026-12-16-eg.json
  python3 pull_search_demand.py rank --pull search-demand/2026-12-16-eg.json --top 25
  python3 pull_search_demand.py check --pull search-demand/2026-12-16-eg.json \
      --title "العميل بيقول هات رقمك؟ الرد اللي بيقفل البيعة"

Exit codes: 0 fine, 1 a check failed, 2 the pull could not run at all.

Evidence marks used across this studio: [مصدر] measured or read from a source
with a date, [ممارسة] practitioner consensus, [فرضية] hypothesis. This script
produces [مصدر] rows only: a phrase was returned by a named endpoint at a named
time, or the read failed and says so.
"""

import argparse
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")
CAIRO = timezone(timedelta(hours=2))

# Outcome vocabulary, borrowed from the studio's read-discipline rule: only
# "no-results" establishes that the thing was not there.
OK = "ok"
NO_RESULTS = "no-results"
UNREACHABLE = "unreachable"
TIMEOUT = "timeout"
RATE_LIMITED = "rate-limited"
LAYOUT_CHANGED = "layout-changed"

# Arabic letters, for the optional alphabet sweep.
AR_LETTERS = "ابتثجحخدذرزسشصضطظعغفقكلمنهوي"

TREND_RE = re.compile(r"<item>(.*?)</item>", re.S)
TITLE_RE = re.compile(r"<title>(.*?)</title>", re.S)
TRAFFIC_RE = re.compile(r"<ht:approx_traffic>(.*?)</ht:approx_traffic>", re.S)


# ---------------------------------------------------------------- normalisation

def norm(text):
    """Fold a phrase to what two Arabic strings share when a person means the same thing.

    Strips diacritics and tatweel, unifies alef/yeh/teh-marbuta forms, drops
    punctuation, collapses spaces. Used for matching only, never for display.
    """
    if not text:
        return ""
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"[\u064B-\u0652\u0670\u0640]", "", text)   # harakat, tatweel
    text = re.sub(r"[أإآٱ]", "ا", text)
    text = text.replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي")
    text = text.translate({0x0660 + i: 0x30 + i for i in range(10)})
    text = text.translate({0x06F0 + i: 0x30 + i for i in range(10)})
    text = re.sub(r"[^\w\s]", " ", text, flags=re.UNICODE)
    return " ".join(text.split()).lower()


# -------------------------------------------------------------------- fetching

def http_get(url, timeout=20):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept-Language": "ar,en;q=0.8",
        "Accept": "*/*",
    })
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", "replace")


def _classify(exc):
    if isinstance(exc, urllib.error.HTTPError):
        if exc.code in (429, 403, 503):
            return RATE_LIMITED, "HTTP %s" % exc.code
        return UNREACHABLE, "HTTP %s" % exc.code
    if isinstance(exc, TimeoutError) or "timed out" in str(exc).lower():
        return TIMEOUT, str(exc)[:200]
    return UNREACHABLE, "%s: %s" % (type(exc).__name__, str(exc)[:200])


def yt_suggest(query, hl, gl, timeout=20):
    """YouTube autocomplete. Returns (status, terms, detail)."""
    url = "https://suggestqueries.google.com/complete/search?" + urllib.parse.urlencode(
        {"client": "youtube", "ds": "yt", "hl": hl, "gl": gl, "q": query})
    try:
        raw = http_get(url, timeout)
    except Exception as exc:                                   # noqa: BLE001
        status, detail = _classify(exc)
        return status, [], detail
    i, j = raw.find("("), raw.rfind(")")
    if i < 0 or j < i:
        return LAYOUT_CHANGED, [], "no JSONP wrapper: %s" % raw[:120]
    try:
        data = json.loads(raw[i + 1:j])
        terms = [row[0] for row in data[1] if row and row[0]]
    except Exception as exc:                                   # noqa: BLE001
        return LAYOUT_CHANGED, [], "unparseable body: %s" % str(exc)[:120]
    return (OK, terms, "") if terms else (NO_RESULTS, [], "")


def google_suggest(query, hl, gl, timeout=20):
    """Google web autocomplete. Returns (status, terms, detail)."""
    url = "https://suggestqueries.google.com/complete/search?" + urllib.parse.urlencode(
        {"client": "firefox", "hl": hl, "gl": gl, "q": query})
    try:
        raw = http_get(url, timeout)
    except Exception as exc:                                   # noqa: BLE001
        status, detail = _classify(exc)
        return status, [], detail
    try:
        data = json.loads(raw)
        terms = [t for t in data[1] if t]
    except Exception as exc:                                   # noqa: BLE001
        return LAYOUT_CHANGED, [], "unparseable body: %s" % str(exc)[:120]
    return (OK, terms, "") if terms else (NO_RESULTS, [], "")


def trends_daily(geo, hl="ar", timeout=25):
    """Google Trends daily searches for one country. Returns (status, rows, detail)."""
    url = "https://trends.google.com/trending/rss?" + urllib.parse.urlencode({"geo": geo, "hl": hl})
    try:
        xml = http_get(url, timeout)
    except Exception as exc:                                   # noqa: BLE001
        status, detail = _classify(exc)
        return status, [], detail
    rows = []
    for block in TREND_RE.findall(xml):
        t = TITLE_RE.search(block)
        if not t:
            continue
        traffic = TRAFFIC_RE.search(block)
        rows.append({"term": t.group(1).strip(),
                     "approx_traffic": traffic.group(1).strip() if traffic else ""})
    if not rows:
        return LAYOUT_CHANGED, [], "RSS parsed but no <item><title> found"
    return OK, rows, ""


# ------------------------------------------------------------------------ pull

def cmd_pull(args):
    pulled_at = datetime.now(CAIRO).isoformat(timespec="seconds")
    seeds = args.seed or []
    if args.seed_file:
        with open(args.seed_file, encoding="utf-8") as fh:
            seeds += [ln.strip() for ln in fh if ln.strip() and not ln.startswith("#")]
    seeds = [s for s in dict.fromkeys(seeds) if s]
    if not seeds:
        sys.stderr.write("no seeds: pass --seed or --seed-file\n")
        return 2

    queries = []
    for seed in seeds:
        queries.append(seed)
        if args.expand == "letters":
            queries += ["%s %s" % (seed, ch) for ch in AR_LETTERS]
    if args.max_requests and len(queries) * 2 > args.max_requests:
        sys.stderr.write("refusing: %d requests would exceed --max-requests %d\n"
                         % (len(queries) * 2, args.max_requests))
        return 2

    failures, outcomes = [], {}
    index = {}

    def record(term, source, query, position):
        key = norm(term)
        if not key:
            return
        row = index.get(key)
        if row is None:
            row = index[key] = {"term": term, "norm": key, "hits": 0,
                                "best_position": position, "sources": [], "seeds": []}
        row["hits"] += 1
        row["best_position"] = min(row["best_position"], position)
        if source not in row["sources"]:
            row["sources"].append(source)
        if query not in row["seeds"]:
            row["seeds"].append(query)

    def run(name, fn, query, source_name):
        status, terms, detail = fn(query, args.hl, args.geo)
        outcomes.setdefault(name, {})
        outcomes[name][status] = outcomes[name].get(status, 0) + 1
        if status != OK:
            failures.append({"source": name, "query": query, "status": status, "detail": detail})
            return
        for pos, term in enumerate(terms, start=1):
            record(term, source_name, query, pos)

    for query in queries:
        run("youtube_autocomplete", yt_suggest, query, "youtube")
        run("google_autocomplete", google_suggest, query, "google")
        time.sleep(args.sleep)

    t_status, t_rows, t_detail = (OK, [], "")
    if not args.no_trends:
        t_status, t_rows, t_detail = trends_daily(args.geo, args.hl)
        if t_status != OK:
            failures.append({"source": "google_trends_eg", "query": args.geo,
                             "status": t_status, "detail": t_detail})

    trend_terms = [r["term"] for r in t_rows]
    trend_norm = {norm(t) for t in trend_terms}
    for row in index.values():
        row["in_trends"] = any(row["norm"] in t or t in row["norm"]
                               for t in trend_norm if t)

    suggestions = sorted(index.values(),
                         key=lambda r: (-r["hits"], r["best_position"], r["term"]))
    for row in suggestions:
        row["demand_score"] = row["hits"] * 2 + (11 - min(row["best_position"], 10)) \
            + (3 if row.get("in_trends") else 0)

    doc = {
        "schema": "search-demand pull v1",
        "pulled_at": pulled_at,
        "geo": args.geo,
        "hl": args.hl,
        "seeds": seeds,
        "queries": queries,
        "sources": {
            "youtube_autocomplete": "https://suggestqueries.google.com/complete/search?client=youtube&ds=yt",
            "google_autocomplete": "https://suggestqueries.google.com/complete/search?client=firefox",
            "google_trends_eg": "https://trends.google.com/trending/rss?geo=%s" % args.geo,
        },
        "outcomes": outcomes,
        "trends_status": t_status,
        "trends": t_rows,
        "suggestions": suggestions,
        "failures": failures,
        "notes": [
            "demand_score is an ordering heuristic, not a search volume. No free source "
            "publishes Arabic/Egypt search volume; this file does not invent one.",
            "A phrase present here was typed often enough to be completed by autocomplete. "
            "That is a fact about typing, not a measurement of how many people typed it.",
            "Only status 'no-results' means the source answered and had nothing. Any other "
            "failure status means the read did not complete and establishes nothing.",
        ],
    }

    out = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, ensure_ascii=False, indent=1)
        fh.write("\n")

    ok_reads = sum(v.get(OK, 0) for v in outcomes.values())
    print("wrote %s" % out)
    print("pulled_at %s | %d seeds | %d queries | %d completed reads | %d failed"
          % (pulled_at, len(seeds), len(queries), ok_reads, len(failures)))
    print("terms %d | trends %s (%d rows)"
          % (len(suggestions), t_status, len(t_rows)))
    if failures:
        print("failures (do not read these as absence):")
        for f in failures[:10]:
            print("  %-22s %-14s %s" % (f["source"], f["status"], f["query"][:40]))
    return 0


# ------------------------------------------------------------------------ rank

def cmd_rank(args):
    with open(args.pull, encoding="utf-8") as fh:
        doc = json.load(fh)
    rows = doc.get("suggestions", [])
    if args.seed:
        wanted = {norm(s) for s in args.seed}
        rows = [r for r in rows if {norm(s) for s in r.get("seeds", [])} & wanted]
    if args.trends_only:
        rows = [r for r in rows if r.get("in_trends")]
    rows = sorted(rows, key=lambda r: -r.get("demand_score", 0))[: args.top]

    print("pull %s | pulled_at %s | geo %s | hl %s"
          % (args.pull, doc.get("pulled_at"), doc.get("geo"), doc.get("hl")))
    print()
    print("| # | phrase | hits | best pos | in EG trends today | score |")
    print("|---|---|---|---|---|---|")
    for i, r in enumerate(rows, start=1):
        print("| %d | %s | %d | %d | %s | %d |"
              % (i, r["term"].replace("|", "/"), r["hits"], r["best_position"],
                 "yes" if r.get("in_trends") else "", r.get("demand_score", 0)))
    print()
    print("Two questions are answered from this table, not one:")
    print("  Q1 topic  - which of these can this episode deliver, and is it in the lane?")
    print("  Q2 title  - which phrase leads the title, in the viewer's own words?")
    print("Score orders the list. It does not rank the film: a phrase the film cannot")
    print("pay off is the wrong choice however high it scores.")
    stale = args.max_age_days
    try:
        age = (datetime.now(CAIRO)
               - datetime.fromisoformat(doc["pulled_at"])).days
        if age > stale:
            print()
            print("STALE: pulled %d days ago (limit %d). Pull again before choosing." % (age, stale))
    except Exception:                                          # noqa: BLE001
        print()
        print("WARNING: no readable pulled_at in this file. A list without a date is a guess.")
    return 0


# ----------------------------------------------------------------------- check

def cmd_check(args):
    with open(args.pull, encoding="utf-8") as fh:
        doc = json.load(fh)
    lead = args.title
    for sep in ("؟", "?", "|", ":", "-", "—"):
        if sep in lead:
            lead = lead.split(sep)[0]
    lead_n = norm(lead)
    best, exact = None, None
    for row in doc.get("suggestions", []):
        if not row["norm"]:
            continue
        if row["norm"] == lead_n:
            exact = row
            break
        if row["norm"] in lead_n or lead_n in row["norm"]:
            if best is None or len(row["norm"]) > len(best["norm"]):
                best = row
    best = exact or best
    print("pull      %s" % args.pull)
    print("pulled_at %s" % doc.get("pulled_at"))
    print("title     %s" % args.title)
    print("leading   %s" % lead.strip())
    if best is None:
        print()
        print("FAIL: no pulled phrase matches the leading words of this title.")
        print("      The phrase is a guess. Either pull again with a seed in these words,")
        print("      or change the title to lead with a phrase that is in the pull.")
        return 1
    print("matched   %s" % best["term"])
    print("evidence  hits %d | best position %d | sources %s | in EG trends today: %s"
          % (best["hits"], best["best_position"], ",".join(best["sources"]),
             "yes" if best.get("in_trends") else "no"))
    print()
    print("PASS: the title leads with a phrase this pull measured.")
    print("Still to check by hand: the film delivers what the phrase promises.")
    return 0


# ------------------------------------------------------------------------- cli

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="mode", required=True)

    p = sub.add_parser("pull", help="pull autocomplete and trends evidence into a dated file")
    p.add_argument("--seed", action="append", help="a seed phrase, repeatable")
    p.add_argument("--seed-file", help="file of seed phrases, one per line, # for comments")
    p.add_argument("--geo", default="EG")
    p.add_argument("--hl", default="ar")
    p.add_argument("--out", required=True)
    p.add_argument("--expand", choices=["none", "letters"], default="none",
                   help="letters adds a sweep of every Arabic letter after each seed "
                        "(28 extra queries per seed; be gentle)")
    p.add_argument("--sleep", type=float, default=0.3, help="seconds between requests")
    p.add_argument("--max-requests", type=int, default=400)
    p.add_argument("--no-trends", action="store_true")
    p.set_defaults(func=cmd_pull)

    r = sub.add_parser("rank", help="print the ranking table from a pull file")
    r.add_argument("--pull", required=True)
    r.add_argument("--top", type=int, default=25)
    r.add_argument("--seed", action="append", help="only rows produced by these seeds")
    r.add_argument("--trends-only", action="store_true")
    r.add_argument("--max-age-days", type=int, default=7)
    r.set_defaults(func=cmd_rank)

    c = sub.add_parser("check", help="prove a title leads with a pulled phrase")
    c.add_argument("--pull", required=True)
    c.add_argument("--title", required=True)
    c.set_defaults(func=cmd_check)

    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
