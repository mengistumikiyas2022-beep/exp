"""GitHub side: push the CPU-only probe kernel, wait, save probe.json. Uses no GPU hours."""
import json, os, subprocess, sys, time, shutil
user = os.environ["KAGGLE_USERNAME"]; slug = f"{user}/chombe-probe"
d = "/tmp/probe"; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
shutil.copy("kids/pixar/kaggle/probe_kernel.py", d)
json.dump({"id": slug, "title": "chombe-probe", "code_file": "probe_kernel.py", "language": "python",
           "kernel_type": "script", "is_private": True, "enable_gpu": False, "enable_internet": False,
           "dataset_sources": [f"{user}/chombe-zimage", f"{user}/chombe-wan5b"], "competition_sources": [],
           "kernel_sources": []}, open(f"{d}/kernel-metadata.json", "w"))
subprocess.run(["kaggle", "kernels", "push", "-p", d], check=True)
t0 = time.time()
while True:
    time.sleep(60)
    s = subprocess.run(["kaggle", "kernels", "status", slug], capture_output=True, text=True).stdout
    print(int(time.time() - t0), s.strip(), flush=True)
    if any(w in s.lower() for w in ("complete", "error", "cancel")): break
    if time.time() - t0 > 5.5 * 3600: sys.exit("timed out waiting")
out = "kids/samples/probe/" + time.strftime("%Y%m%d-%H%M"); os.makedirs(out, exist_ok=True)
subprocess.run(["kaggle", "kernels", "output", slug, "-p", "/tmp/pout", "--force"], check=False)
for root, _, files in os.walk("/tmp/pout"):
    for f in files:
        if f.endswith((".json", ".txt", ".log")): shutil.copy(os.path.join(root, f), out)
print(os.listdir(out))
