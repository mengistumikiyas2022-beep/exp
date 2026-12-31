"""Download one ModelScope repo, flatten it (Kaggle datasets keep no sub-folders) with a manifest,
and upload it as a private Kaggle dataset. Prints timings."""
import json, os, subprocess, time, shutil
repo, slug, user = os.environ["REPO"], os.environ["SLUG"], os.environ["KAGGLE_USERNAME"]
from modelscope import snapshot_download
t = time.time()
src = snapshot_download(repo, cache_dir="/mnt/w/ms", max_workers=8)
dl = time.time() - t
flat = "/mnt/w/flat"; shutil.rmtree(flat, ignore_errors=True); os.makedirs(flat)
man, size, n = {}, 0, 0
for root, _, files in os.walk(src):
    for f in files:
        p = os.path.join(root, f); rel = os.path.relpath(p, src)
        if rel.startswith(".") or "/." in rel: continue
        n += 1; name = f"{n:03d}_{f}"; man[name] = rel
        size += os.path.getsize(p); os.rename(os.path.realpath(p), os.path.join(flat, name))
json.dump({"repo": repo, "files": man}, open(f"{flat}/manifest.json", "w"), indent=1)
json.dump({"title": slug, "id": f"{user}/{slug}", "licenses": [{"name": "other"}]},
          open(f"{flat}/dataset-metadata.json", "w"))
print(f"- {repo}: {n} files, {size/1e9:.1f} GB, ModelScope download {dl/60:.1f} min ({size/max(dl,1)/1e6:.1f} MB/s)", flush=True)
t = time.time()
r = subprocess.run(["kaggle", "datasets", "create", "-p", flat], capture_output=True, text=True)
out = r.stdout + r.stderr
if r.returncode != 0 or "already" in out.lower():
    r = subprocess.run(["kaggle", "datasets", "version", "-p", flat, "-m", "refresh"], capture_output=True, text=True)
    out += r.stdout + r.stderr
print(out[-1500:])
print(f"- Kaggle upload {(time.time()-t)/60:.1f} min -> {user}/{slug} (private)", flush=True)
if r.returncode != 0: raise SystemExit(1)
