"""CPU-only Kaggle probe (uses no GPU hours): how fast can a kernel read the two private model
datasets? The Dec 31 GPU test spent ~2.7-2.9 h just loading each model from /kaggle/input."""
import glob, json, os, shutil, time
from concurrent.futures import ThreadPoolExecutor
out = {"cpus": os.cpu_count()}
for p in ("/kaggle/input", "/kaggle/temp", "/kaggle/working", "/tmp"):
    try: u = shutil.disk_usage(p); out[f"free_gb {p}"] = round(u.free / 1e9, 1)
    except Exception as e: out[f"free_gb {p}"] = str(e)
out["ram_gb"] = round(os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 1e9, 1)
os.system("mount | grep -i kaggle > /kaggle/working/mounts.txt")
files = sorted((f for f in glob.glob("/kaggle/input/**/*", recursive=True) if os.path.isfile(f)),
               key=os.path.getsize, reverse=True)
def rd(f, chunk=16 << 20):
    t, n = time.time(), 0
    with open(f, "rb", buffering=0) as fh:
        while True:
            b = fh.read(chunk)
            if not b: break
            n += len(b)
    return f, n, time.time() - t
# one big file alone, then the rest 8 at a time
f, n, s = rd(files[0]); out["single_stream"] = {"file": f, "gb": round(n/1e9, 2), "sec": round(s), "mb_s": round(n/max(s,1e-3)/1e6, 1)}
print(out, flush=True)
t = time.time(); tot = 0; per = []
with ThreadPoolExecutor(8) as ex:
    for f, n, s in ex.map(rd, files[1:]):
        tot += n; per.append({"file": os.path.basename(f), "gb": round(n/1e9, 2), "sec": round(s)})
        print(per[-1], flush=True)
el = time.time() - t
out["parallel_8"] = {"files": len(per), "gb": round(tot/1e9, 1), "sec": round(el), "mb_s": round(tot/max(el,1e-3)/1e6, 1)}
f, n, s = rd(files[0]); out["reread_first"] = {"sec": round(s), "mb_s": round(n/max(s,1e-3)/1e6, 1)}
out["files"] = per
json.dump(out, open("/kaggle/working/probe.json", "w"), indent=1); print(json.dumps(out)[:2000])
