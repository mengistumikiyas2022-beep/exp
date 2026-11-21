#!/usr/bin/env python3
"""After publishing an episode's upload kit: record its URL and rebuild the catalogue page in one step.
  python tools/record_kit.py 2017_physics_q05_block_collision https://claude.ai/artifact/XXXX
Then republish out/catalog/index.html (same file path)."""
import json, os, subprocess, sys
ep, url = os.path.basename(sys.argv[1].rstrip("/")), sys.argv[2]
assert url.startswith("https://claude.ai/artifact/"), url
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
p = os.path.join(root, "series", "kit_urls.json")
d = json.load(open(p)); d[ep] = url
json.dump(d, open(p, "w"), indent=1, ensure_ascii=False)
print(f"recorded {ep} → {url} ({len(d)} kits)")
subprocess.run([sys.executable, os.path.join(root, "tools", "make_catalog.py")], check=True)
