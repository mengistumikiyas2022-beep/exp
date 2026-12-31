"""GitHub side: push the Wan kernel to Kaggle with the jobs, wait, download the clips."""
import json, os, subprocess, sys, time, shutil
user = os.environ["KAGGLE_USERNAME"]
jobs = json.load(open("kids/pixar/kaggle/jobs.json"))
d = "/tmp/kernel"; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
src = open("kids/pixar/kaggle/wan_kernel.py").read().replace("__JOBS__", json.dumps(jobs))
open(f"{d}/wan_kernel.py", "w").write(src)
slug = f"{user}/chombe-wan"
json.dump({"id": slug, "title": "chombe-wan", "code_file": "wan_kernel.py", "language": "python",
           "kernel_type": "script", "is_private": True, "enable_gpu": True, "enable_internet": True,
           "machine_shape": "NvidiaTeslaT4", "dataset_sources": [f"{user}/chombe-zimage", f"{user}/chombe-wan5b"], "competition_sources": [],
           "kernel_sources": []}, open(f"{d}/kernel-metadata.json", "w"))
if not os.environ.get("FETCH_ONLY"):
    subprocess.run(["kaggle", "kernels", "push", "-p", d], check=True)
t0 = time.time()
while True:
    time.sleep(60)
    s = subprocess.run(["kaggle", "kernels", "status", slug], capture_output=True, text=True).stdout
    print(int(time.time() - t0), s.strip(), flush=True)
    if any(w in s.lower() for w in ("complete", "error", "cancel")): break
    if time.time() - t0 > float(os.environ.get("WAIT_H", "5.5")) * 3600: sys.exit("timed out waiting")
out = "kids/samples/newlook/" + time.strftime("%Y%m%d-%H%M"); os.makedirs(out, exist_ok=True)
subprocess.run(["kaggle", "kernels", "output", slug, "-p", "/tmp/kout", "--force"], check=False)
for root, _, files in os.walk("/tmp/kout"):
    for f in files:
        if f.endswith((".mp4", ".json", ".log", ".png")): shutil.copy(os.path.join(root, f), out)
print(os.listdir(out))
