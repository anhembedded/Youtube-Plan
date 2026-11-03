#!/usr/bin/env python3
"""Search YouTube (public results page) for each query and write the top results as a TSV.

Used by EPIC-002 to measure English-language coverage of history topics. It reads the
public search page with curl (TLS verification stays on) and parses the embedded
ytInitialData. Output columns: query, rank, title, length, channel, views, published, id.
Usage: youtube_search.py QUERIES.txt OUT.tsv [N]
"""
import json, re, subprocess, sys, time, urllib.parse

def fetch(q):
    url = "https://www.youtube.com/results?hl=en&gl=US&search_query=" + urllib.parse.quote_plus(q)
    out = subprocess.run(["curl", "-sS", "-L", "-m", "40", "-A",
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36",
        "-H", "Accept-Language: en-US,en;q=0.9", url], capture_output=True, text=True).stdout
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", out, re.S)
    return json.loads(m.group(1)) if m else None

def videos(data):
    res = []
    def walk(o):
        if isinstance(o, dict):
            if "videoRenderer" in o:
                v = o["videoRenderer"]
                res.append((
                    "".join(r.get("text", "") for r in v.get("title", {}).get("runs", [])),
                    v.get("lengthText", {}).get("simpleText", ""),
                    "".join(r.get("text", "") for r in v.get("ownerText", {}).get("runs", [])),
                    v.get("viewCountText", {}).get("simpleText", ""),
                    v.get("publishedTimeText", {}).get("simpleText", ""),
                    v.get("videoId", "")))
            for x in o.values(): walk(x)
        elif isinstance(o, list):
            for x in o: walk(x)
    walk(data)
    return res

def main():
    qs = [l.strip() for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 20
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        f.write("query\trank\ttitle\tlength\tchannel\tviews\tpublished\tid\n")
        for q in qs:
            d = fetch(q)
            vs = videos(d)[:n] if d else []
            for i, v in enumerate(vs, 1):
                f.write("\t".join([q, str(i)] + [x.replace("\t", " ") for x in v]) + "\n")
            print(q, len(vs), file=sys.stderr)
            time.sleep(1)

if __name__ == "__main__":
    main()
