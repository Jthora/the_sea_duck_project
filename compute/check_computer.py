#!/usr/bin/env python3
"""Shows what this computer can run, and which installation route fits it. Changes nothing.

    python3 compute/check_computer.py

Plain Python 3.8 or newer. The answer is also saved in output/compute/, which Git ignores,
because details of your computer are private.
"""
import json, os, pathlib, platform, re, shutil, subprocess, sys, time


def read(p):
    try: return pathlib.Path(p).read_text(errors="replace").replace("\0", "").strip()
    except OSError: return ""


def ask(*cmd):
    try: return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, universal_newlines=True, timeout=20).stdout.strip()
    except (OSError, subprocess.TimeoutExpired): return ""


def main():
    linux = sys.platform == "linux"; f = {}
    f["Computer"] = read("/proc/device-tree/model") or platform.platform(terse=True)
    f["Processor type"] = platform.machine()
    if linux:
        rel = dict(re.findall(r'^(\w+)="?([^"\n]*)', read("/etc/os-release"), re.M)); f["System"] = rel.get("PRETTY_NAME", "")
        code = rel.get("UBUNTU_CODENAME") or rel.get("VERSION_CODENAME", "")
        f["Cores in use"] = len(os.sched_getaffinity(0)); f["Cores present"] = read("/sys/devices/system/cpu/present")
        mem = read("/proc/meminfo"); g = lambda k: round(int(re.search(k + r":\s+(\d+)", mem).group(1)) / 1048576, 1)
        f["Memory, GB"], f["Memory free now, GB"] = g("MemTotal"), g("MemAvailable")
        f["System library (glibc)"] = platform.libc_ver()[1]
        l4t = re.search(r"R(\d+).*?REVISION: ([\d.]+)", read("/etc/nv_tegra_release"))
        if l4t: f["NVIDIA ARM system"] = "L4T %s.%s" % l4t.groups(); f["Power mode"] = " ".join(ask("nvpmodel", "-q").split()) or "run: sudo nvpmodel -q"
        cuda = re.search(r'"version"\s*:\s*"([\d.]+)"', read("/usr/local/cuda/version.json")); f["CUDA"] = cuda.group(1) if cuda else "not found in /usr/local/cuda"
        f["Graphics driver"] = ask("nvidia-smi", "--query-gpu=name,driver_version,memory.total", "--format=csv,noheader") or "nvidia-smi gives no answer"
    else:
        code = ""; f["Cores in use"] = os.cpu_count(); f["Memory, GB"] = round(int(ask("sysctl", "-n", "hw.memsize") or 0) / 2 ** 30, 1)
    f["Load now"] = "%.1f programs waiting or running, on average, over 5 minutes" % os.getloadavg()[1]
    f["Disk free, GB"] = round(shutil.disk_usage(os.path.expanduser("~")).free / 1e9, 1)
    f["Python"] = platform.python_version(); f["uv"] = ask("uv", "--version") or "not found"
    f["Docker"] = ask("docker", "--version") or "not found"
    f["OpenFOAM"] = next((v for v in ("openfoam2606", "openfoam2512", "openfoam2206", "openfoam") if shutil.which(v)), "not found")
    for k, v in f.items(): print("%-24s %s" % (k, v))

    say = []
    arm, glibc = platform.machine() in ("aarch64", "arm64"), tuple(int(x) for x in re.findall(r"\d+", str(f.get("System library (glibc)", "")))[:2])
    if linux:
        if f["OpenFOAM"] != "not found": say.append("OpenFOAM is here already. Go to step 4 of the guide.")
        elif code in ("jammy", "noble"): say.append("OpenFOAM: install the 2606 packages with  bash compute/install_linux.sh openfoam")
        elif code == "focal": say.append("OpenFOAM: Ubuntu 20.04 has only version 2206 for ARM. Use  bash compute/install_linux.sh openfoam  or the newer version in a container.")
        elif f["Docker"] != "not found": say.append("OpenFOAM: no packages known for this system. Use the container: compute/README.md, step 3.")
        else: say.append("OpenFOAM: no packages known for this system, and Docker is missing. See compute/README.md, step 3.")
        if glibc < (2, 34): say.append("Graphics test: this system is too old for the tested version of Warp (it needs glibc 2.34, found in Ubuntu 22.04). Skip step 6. The hull runs do not need it.")
        elif f["CUDA"].startswith("not"): say.append("Graphics test: CUDA was not found. Skip step 6 unless you know the computer has it.")
        else: say.append("Graphics test: bash compute/install_linux.sh gpu")
        cells = min(20, max(0, f["Memory free now, GB"] - 4) / 2)
        say.append("Memory: about %.1f million cells would fit now, at an estimated 2 GB a million, keeping 4 GB free." % cells)
    else: say.append("On a Mac, use the native OpenFOAM app: compute/README.md, step 3.")
    if f["Disk free, GB"] < 15: say.append("Disk: keep 5 GB free. A full-size hull run can use several GB.")
    print("\nWhat to do\n" + "\n".join("- " + s for s in say))
    out = pathlib.Path(__file__).resolve().parent.parent / "output/compute"; out.mkdir(parents=True, exist_ok=True)
    (out / "computer.json").write_text(json.dumps(dict(checked=time.strftime("%Y-%m-%d %H:%M %Z"), found=f, advice=say), indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__": main()
