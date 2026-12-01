"""Rewrite the counts of site/book.md from the exercise nodes of the map."""
import glob, re, collections
vols = collections.Counter(); bands = collections.Counter(); total = 0
order = [("00 to 10", 0, 10), ("11 to 20", 11, 20), ("21 to 30", 21, 30), ("31 to 40", 31, 40), ("41 to 45", 41, 45), ("46 to 49", 46, 49), ("50", 50, 50)]
for f in glob.glob("blueprint/nodes/*.yaml"):
    s = open(f).read()
    if not re.search(r"^kind: exercise$", s, re.M):
        continue
    total += 1
    vols[re.search(r'^volume: "?([0-9A-B]+)"?$', s, re.M).group(1)] += 1
    m = re.search(r'^rating: "?[A-Z]*([0-9]{2})"?$', s, re.M)
    if not m:
        bands["not read yet"] += 1
        continue
    r = int(m.group(1))
    bands[next(k for k, lo, hi in order if lo <= r <= hi)] += 1
n = lambda x: f"{x:,}"
p = "site/book.md"; s = open(p).read()
s = re.sub(r"Volumes 1 to 4B have [0-9,]+ exercises", f"Volumes 1 to 4B have {n(total)} exercises", s)
for v in ["1", "2", "3", "4A", "4B"]:
    s = re.sub(rf"^(\| {v} \|[^\n]*\| )[0-9,]+ \|$", lambda m: m.group(1) + n(vols[v]) + " |", s, flags=re.M)
for k, _, _ in order + [("not read yet", 0, 0)]:
    s = re.sub(rf"^\| {k} \| [0-9,]+ \|$", f"| {k} | {n(bands[k])} |", s, flags=re.M)
open(p, "w").write(s)
print(total, dict(vols), dict(bands))
