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
  # The cu12 build is for CUDA 12, which JetPack 6 has. Set WARP_CUDA=13 for a computer with CUDA 13 and driver 580 or newer.
  base=https://github.com/NVIDIA/warp/releases/download/v1.20.1
  case "$(uname -m)-${WARP_CUDA:-12}" in
    aarch64-12) f="warp_lang-1.20.1+cu12-py3-none-manylinux_2_34_aarch64.whl"; s=d8efee4cc6a5716a4c08a61000e4139bb1aec5a63610db3a38b51f0449be96e8;;
    aarch64-13) f="warp_lang-1.20.1-py3-none-manylinux_2_34_aarch64.whl"; s=4bd7497f08bed7325592193a65bb5b8d07c522f3750adc3abbe8afa9326d82dd;;
    x86_64-12)  f="warp_lang-1.20.1+cu12-py3-none-manylinux_2_28_x86_64.whl"; s=14042fd2f40010f0a1a2cc4d1e5458b27612861a23585127ea34c826b822014f;;
    x86_64-13)  f="warp_lang-1.20.1-py3-none-manylinux_2_28_x86_64.whl"; s=6b04a0f2bdba5a6ec3dac2339a5ed3b54ee5339daf14713d9a56ca667c2b0d72;;
    *) echo "No tested version for this processor and CUDA version."; exit 1;;
  esac
  mkdir -p output/compute; d=output/compute; wget -q --show-progress -O "$d/$f" "$base/$f"
  echo "$s  $d/$f" | sha256sum -c -
  uv venv -q --python 3.12 "$d/gpu-env"
  uv pip install -q --python "$d/gpu-env/bin/python" "$d/$f" "numpy>=2,<3"; rm "$d/$f"
  echo "Next: $d/gpu-env/bin/python compute/gpu_speed.py";;
remove)
  echo "Graphics test:  rm -r output/compute/gpu-env"
  echo "OpenFOAM:       sudo apt-get remove 'openfoam${v:-2606}*' && sudo rm /etc/apt/sources.list.d/openfoam.list /etc/apt/trusted.gpg.d/openfoam.gpg";;
*) sed -n '2,6p' "$0" | sed 's/^# //';;
esac
