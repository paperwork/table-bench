"""Run a command, report wall time and peak memory of its whole process tree (RSS / working set)."""
import os, subprocess, sys, time
import psutil

label, cmd = sys.argv[1], sys.argv[2:]
start = time.time()
proc = subprocess.Popen(cmd)
root = psutil.Process(proc.pid)
peak = 0
while proc.poll() is None:
    total = 0
    try:
        procs = [root] + root.children(recursive=True)
    except psutil.Error:
        procs = []
    for p in procs:
        try:
            total += p.memory_info().rss
        except psutil.Error:
            pass
    peak = max(peak, total)
    time.sleep(0.1)
line = f"| {label} | {proc.returncode} | {time.time() - start:.1f} s | {peak / 2**30:.2f} GB |"
print("RESULT", line, flush=True)
with open(os.environ.get("RESULTS", "results.md"), "a", encoding="utf-8") as f:
    f.write(line + "\n")
sys.exit(proc.returncode)
