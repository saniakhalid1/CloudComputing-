import sys, json, re, io
sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding="utf-8", errors="ignore")
want = sys.argv[1]
load = lambda f: set(open(f, encoding="utf-8", errors="ignore").read().lower().split())
pos, neg, stop = load("positive_words.txt"), load("negative_words.txt"), load("stop_words.txt")
for line in sys.stdin:
    try:
        t = json.loads(line)
    except ValueError:
        continue
    words = [w for w in re.findall(r"[a-z0-9'+-]+", (t.get("social_feed") or "").lower()) if w not in stop]
    p = sum(w in pos for w in words)
    n = sum(w in neg for w in words)
    s = (p - n) / (p + n + 1)
    t["sentiment"] = "positive" if s > 0 else "negative" if s < 0 else "neutral"
    if t["sentiment"] == want:
        print(json.dumps(t))
