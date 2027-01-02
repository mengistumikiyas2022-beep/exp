"""Download one ModelScope repo with aria2c (16 connections per file, resumes after drops, retries),
flatten it (Kaggle datasets keep no sub-folders) with a manifest, and upload it as a private
Kaggle dataset. Prints timings. Fails loudly if any file is missing or the wrong size."""
import json, os, subprocess, time, shutil, urllib.request
repo, slug, user = os.environ["REPO"], os.environ["SLUG"], os.environ["KAGGLE_USERNAME"]
api = f"https://modelscope.cn/api/v1/models/{repo}/repo/files?Revision=master&Recursive=true"
files = [f for f in json.load(urllib.request.urlopen(api, timeout=120))["Data"]["Files"]
         if f["Type"] == "blob" and not f["Path"].startswith(("assets/", ".")) and not f["Path"].endswith(".md")]
total = sum(f["Size"] for f in files)
print(f"- {repo}: {len(files)} files, {total/1e9:.1f} GB to fetch", flush=True)
dst = "/mnt/w/dl"; os.makedirs(dst, exist_ok=True)
with open("/mnt/w/list.txt", "w") as fh:
    for f in files:
        fh.write(f"https://modelscope.cn/models/{repo}/resolve/master/{f['Path']}\n  out={f['Path']}\n")
t = time.time()
for attempt in range(1, 6):
    r = subprocess.run(["aria2c", "-i", "/mnt/w/list.txt", "-d", dst, "-x16", "-s16", "-k8M", "-j4", "-c",
                        "--max-tries=0", "--retry-wait=5", "--timeout=60", "--connect-timeout=30",
                        "--auto-file-renaming=false", "--allow-overwrite=true", "--file-allocation=none",
                        "--summary-interval=300", "--console-log-level=warn"])
    bad = [f["Path"] for f in files if not os.path.exists(f"{dst}/{f['Path']}")
           or os.path.getsize(f"{dst}/{f['Path']}") != f["Size"]
           or os.path.exists(f"{dst}/{f['Path']}.aria2")]
    print(f"- pass {attempt}: aria2c exit {r.returncode}, {len(bad)} files not finished", flush=True)
    if not bad: break
else:
    raise SystemExit(f"download incomplete: {bad}")
dl = time.time() - t
print(f"- ModelScope download {dl/60:.1f} min ({total/max(dl,1)/1e6:.1f} MB/s)", flush=True)
flat = "/mnt/w/flat"; shutil.rmtree(flat, ignore_errors=True); os.makedirs(flat)
man = {}
for n, f in enumerate(files, 1):
    name = f"{n:03d}_{os.path.basename(f['Path'])}"; man[name] = f["Path"]
    os.rename(f"{dst}/{f['Path']}", f"{flat}/{name}")
json.dump({"repo": repo, "files": man}, open(f"{flat}/manifest.json", "w"), indent=1)
json.dump({"title": slug, "id": f"{user}/{slug}", "licenses": [{"name": "other"}]},
          open(f"{flat}/dataset-metadata.json", "w"))
t = time.time()
r = subprocess.run(["kaggle", "datasets", "create", "-p", flat], capture_output=True, text=True)
out = r.stdout + r.stderr
if r.returncode != 0 or "already" in out.lower():
    r = subprocess.run(["kaggle", "datasets", "version", "-p", flat, "-m", "refresh"], capture_output=True, text=True)
    out += r.stdout + r.stderr
print(out[-1500:])
print(f"- Kaggle upload {(time.time()-t)/60:.1f} min -> {user}/{slug} (private)", flush=True)
if r.returncode != 0: raise SystemExit(1)
