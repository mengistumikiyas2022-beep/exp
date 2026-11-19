"""Pull a 2017 E.C. EUEE paper (stems, options, key) into series/<id>.json  (internal only; never cite publicly).

    python tools/scrape_kehulum.py natural-science/2017/physics-400 2017_physics
"""
import html, json, re, sys, time, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://kehulum.com/entrance-exam/"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (study-notes)"})
    return urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")


def text(frag):
    frag = re.sub(r"<img[^>]*src=\"([^\"]+)\"[^>]*>", r" [IMG:\1] ", frag)
    frag = re.sub(r"<br\s*/?>|</p>", "\n", frag)
    s = html.unescape(re.sub(r"<[^>]+>", "", frag))
    return re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n", s)).strip()


def parse(page):
    out = []
    for blk in page.split('class="exam-items-list-wrapper')[1:]:
        m = re.search(r"Question\s+(\d+)</h3>", blk)
        if not m:
            continue
        n = int(m.group(1))
        stem = re.search(r"<div class='isQuesion[^']*'>(.*?)</div>\s*</div>", blk, re.S)
        opts = {}
        for L, body in re.findall(r'class="cho-item[^"]*" ans="([A-F])">(.*?)</label>', blk, re.S):
            p = re.search(r"<p\s+class='cho-inner[^']*'>(.*?)</p>", body, re.S)
            inner = re.sub(r"<span class='choice-letter-lables[^']*'>[A-F]</span>", "", p.group(1) if p else body, count=1)
            opts[L] = text(inner)
        key = re.search(r"Correct Answer is \(([A-F])\)", blk) or re.search(r'class="cho-item rAns-\d+" ans="([A-F])"', blk)
        exp = re.search(r"answer-discuss-left[^>]*>.*?</div>(.*?)<div class=\"(?:exam-items|ads)", blk, re.S)
        stem_t = text(stem.group(1)) if stem else ""
        out.append(dict(n=n, stem=stem_t, options=opts, key=key.group(1) if key else None,
                        images=re.findall(r"\[IMG:([^\]]+)\]", stem_t + " ".join(opts.values())),
                        verbatim=True, status="todo"))
    return out


def main():
    path, sid = sys.argv[1], sys.argv[2]
    first = get(BASE + path)
    hdr = text(first[first.find("EDUCATIONAL ASSESSMENT"):first.find('class="exam-items-list-wrapper')])
    pages = sorted({int(x) for x in re.findall(re.escape(path.replace("%20", " ")) + r"/(\d+)\"", first)} | {1})
    qs = {q["n"]: q for q in parse(first)}
    for p in pages[1:]:
        time.sleep(1.0)
        for q in parse(get(f"{BASE}{path}/{p}")):
            qs.setdefault(q["n"], q)
    items = re.search(r"NUMBER OF ITEMS:\s*(\d+)", text(first))
    man = dict(series=f"EUEE 2017 E.C. — {path.split('/')[-1].rsplit('-',1)[0].replace('-', ' ').title()}",
               series_id=sid, stream=path.split("/")[0], header=hdr,
               source=dict(name="kehulum.com (third-party archive; internal only — never cite publicly)", url=BASE + path,
                           retrieved=time.strftime("%Y-%m-%d")),
               n_items=int(items.group(1)) if items else None,
               questions=[qs[k] for k in sorted(qs)])
    man["missing"] = [i for i in range(1, (man["n_items"] or 0) + 1) if i not in qs]
    (ROOT / "series" / f"{sid}.json").write_text(json.dumps(man, ensure_ascii=False, indent=2))
    nokey = [q["n"] for q in man["questions"] if not q["key"]]
    img = [q["n"] for q in man["questions"] if q["images"]]
    print(f"{sid}: {len(qs)}/{man['n_items']} questions, pages {pages}, missing {man['missing']}, no key {nokey}, with images {img}")


if __name__ == "__main__":
    main()
