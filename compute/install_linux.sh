#!/usr/bin/env bash
# Installs OpenFOAM or the graphics-card test on Ubuntu, for ARM or Intel/AMD processors.
#   bash compute/install_linux.sh openfoam     adds the OpenFOAM package source, then installs about 0.5 GB. Asks first. Needs sudo.
#   bash compute/install_linux.sh gpu          makes a private Python folder in output/compute/. No sudo.
#   bash compute/install_linux.sh remove       shows how to undo both
# It does not change the graphics driver, CUDA, the power mode or any running program.
set -euo pipefail
cd "$(dirname "$0")/.."
[ "$(uname -s)" = Linux ] || { echo "This script is for Linux. See compute/README.md, step 3."; exit 1; }
. /etc/os-release; code="${UBUNTU_CODENAME:-${VERSION_CODENAME:-}}"
case "$code" in jammy|noble) v=2606;; focal) v=2206;; *) v="";; esac
free=$(df -Pk . | awk 'NR==2 {print int($4/1048576)}')

case "${1:-}" in
openfoam)
  [ -n "$v" ] || { echo "No tested packages for $PRETTY_NAME. Use the container: compute/README.md, step 3."; exit 1; }
  [ "$free" -ge 8 ] || { echo "Only $free GB of disk is free. Keep at least 8 GB before installing."; exit 1; }
  tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
  wget -q -O "$tmp/add-repo.sh" https://dl.openfoam.com/add-debian-repo.sh
  echo "This will use sudo to:"
  echo "  1. run OpenFOAM's own script, which adds its package source and signing key (saved for you to read: $tmp/add-repo.sh)"
  echo "  2. install openfoam$v and openfoam$v-tutorials, with the packages they need"
  read -r -p "Continue? [y/N] " a; [ "$a" = y ] || { echo "Nothing was changed."; exit 0; }
  sudo bash "$tmp/add-repo.sh"
  sudo apt-get install -y "openfoam$v" "openfoam$v-tutorials"
  echo; "openfoam$v" -c 'echo "OpenFOAM $WM_PROJECT_VERSION is ready"; command -v interFoam snappyHexMesh mpirun'
  echo "Next: python3 compute/flow.py run dam-break";;
gpu)
  command -v uv >/dev/null || { echo "This step needs uv, a small Python installer: https://docs.astral.sh/uv/getting-started/installation/"; exit 1; }
  [ "$free" -ge 7 ] || { echo "Only $free GB of disk is free. Keep at least 7 GB."; exit 1; }
  # Chooses the build from the driver and the system library. JetPack 5 has CUDA 11 and glibc 2.31, so it gets Warp 1.8.1.
  # To choose by hand, put WARP_CUDA=11, 12 or 13 in front of the command.
  libc=$(getconf GNU_LIBC_VERSION | sed 's/.*2\.//'); cuda=$(python3 -c 'import sys; sys.path.insert(0, "compute"); import check_computer; print(check_computer.driver_cuda().split(".")[0])')
  [ -n "$cuda" ] || echo "Warning: no working CUDA card was found. Installing the CUDA 12 build anyway."
  if [ "${cuda:-12}" -lt 12 ] || { [ "$(uname -m)" = aarch64 ] && [ "$libc" -lt 34 ]; }; then pick=11; elif [ "${cuda:-12}" -ge 13 ]; then pick=13; else pick=12; fi
  w=1.20.1; py=3.12; np="numpy>=2,<3"; if [ "${WARP_CUDA:-$pick}" = 11 ]; then w=1.8.1; py=3.11; np="numpy>=1.26,<2"; fi
  base=https://github.com/NVIDIA/warp/releases/download/v$w
  case "$(uname -m)-${WARP_CUDA:-$pick}" in
    aarch64-11) f="warp_lang-1.8.1+cu11-py3-none-manylinux2014_aarch64.whl"; s=44825a886595210cf79ea176954dff8005b200e63272d275fccfe533e7ec492b;;
    x86_64-11)  f="warp_lang-1.8.1+cu11-py3-none-manylinux2014_x86_64.whl"; s=e7140ce4466b82bd8e0f915ba7f8b73a79ae62d398bed5eb58574d29ea6f2988;;
    aarch64-12) f="warp_lang-1.20.1+cu12-py3-none-manylinux_2_34_aarch64.whl"; s=d8efee4cc6a5716a4c08a61000e4139bb1aec5a63610db3a38b51f0449be96e8;;
    aarch64-13) f="warp_lang-1.20.1-py3-none-manylinux_2_34_aarch64.whl"; s=4bd7497f08bed7325592193a65bb5b8d07c522f3750adc3abbe8afa9326d82dd;;
    x86_64-12)  f="warp_lang-1.20.1+cu12-py3-none-manylinux_2_28_x86_64.whl"; s=14042fd2f40010f0a1a2cc4d1e5458b27612861a23585127ea34c826b822014f;;
    x86_64-13)  f="warp_lang-1.20.1-py3-none-manylinux_2_28_x86_64.whl"; s=6b04a0f2bdba5a6ec3dac2339a5ed3b54ee5339daf14713d9a56ca667c2b0d72;;
    *) echo "No tested version for this processor and CUDA version."; exit 1;;
  esac
  mkdir -p output/compute; d=output/compute; wget -q --show-progress -O "$d/$f" "$base/$f"
  echo "$s  $d/$f" | sha256sum -c -
  uv venv -q --python $py "$d/gpu-env"
  uv pip install -q --python "$d/gpu-env/bin/python" "$d/$f" "$np"; rm "$d/$f"
  echo "Next: $d/gpu-env/bin/python compute/gpu_speed.py --require-cuda";;
remove)
  echo "Graphics test:  rm -r output/compute/gpu-env"
  echo "OpenFOAM:       sudo apt-get remove 'openfoam${v:-2606}*' && sudo rm /etc/apt/sources.list.d/openfoam.list /etc/apt/trusted.gpg.d/openfoam.gpg";;
*) sed -n '2,6p' "$0" | sed 's/^# //';;
esac
