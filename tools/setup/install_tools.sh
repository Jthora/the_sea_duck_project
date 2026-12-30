#!/bin/bash
# Installs the project's engineering tools into ~/sea-duck-tools on an Apple Silicon Mac.
# Needs: Xcode command line tools, uv, python3.13. About 1.3 GB to download, 2.2 GB installed.
# Nothing is installed system-wide. To remove everything, delete the folder.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
T="${SEA_DUCK_TOOLS:-$HOME/sea-duck-tools}"
PY="$(command -v python3.13)"
[ "$(uname -sm)" = "Darwin arm64" ] || { echo "Written for Apple Silicon Macs only."; exit 1; }
mkdir -p "$T"/{bin,downloads,esp,locks,src}

echo "1/5 Python tools"
[ -x "$T/py/bin/python" ] || uv venv --python "$PY" "$T/py"
uv pip install --python "$T/py/bin/python" --require-hashes -r "$HERE/requirements.lock"
# OpenPlaning looks for its data tables with Windows-style names.
OP="$("$T/py/bin/python" -W ignore -c 'import openplaning,os;print(os.path.dirname(openplaning.__file__))')"
(cd "$OP" && for f in tables/*.csv; do ln -sf "$f" "tables\\$(basename "$f")"; done)

echo "2/5 CalculiX"
MM="micromamba-2.10.0-1.tar.bz2"
MM_SHA="9288bb5412a65b1f71ee0651292750fe53c91bd49561707a5d4d164d6afdeb6f"
export MAMBA_ROOT_PREFIX="$T/conda"
if [ ! -x "$T/bin/micromamba" ]; then
  curl -fsSL -o "$T/downloads/$MM" "https://conda.anaconda.org/conda-forge/osx-arm64/$MM"
  echo "$MM_SHA  $T/downloads/$MM" | shasum -a 256 -c -
  tar -xjf "$T/downloads/$MM" -C "$T" bin/micromamba
fi
"$T/bin/micromamba" create -y -q -n ccx --override-channels -c conda-forge calculix=2.24

echo "3/5 PyPK and SDPM (flutter)"
get() { # name, tag, commit
  [ -d "$T/src/$1" ] || git -c advice.detachedHead=false clone -q --depth 1 -b "$2" "https://gitlab.uliege.be/am-dept/$1.git" "$T/src/$1"
  [ "$(git -C "$T/src/$1" rev-parse HEAD)" = "$3" ] || { echo "$1 is not the expected version"; exit 1; }
}
get pypk v1.2.0 7433a72d92db5021f05ade0753769093fbd40301
get sdpm v1.4.0 d119f4aa70484e58b2cd2a748954376fba78957c
uv pip install --python "$T/py/bin/python" "$T/src/pypk"
"$T/bin/micromamba" create -y -q -n build --override-channels -c conda-forge cmake ninja swig "eigen=3.4"
B="$T/conda/envs/build"
PATH="$B/bin:$PATH" CMAKE_BUILD_PARALLEL_LEVEL=4 \
CMAKE_ARGS="-DEIGEN_INCLUDE_DIRS=$B/include/eigen3 -DPython3_EXECUTABLE=$T/py/bin/python -DCMAKE_BUILD_TYPE=Release" \
  uv pip install --python "$T/py/bin/python" "$T/src/sdpm"
# SDPM's installer leaves out the files its own test cases need.
SP="$("$T/py/bin/python" -c 'import sysconfig;print(sysconfig.get_paths()["purelib"])')/sdpm"
cp "$T/src/sdpm/sdpm/testing.py" "$SP/"
cp -R "$T/src/sdpm/sdpm/models" "$T/src/sdpm/sdpm/cases" "$SP/"
rm -rf "$B" "$T/conda/pkgs"      # only needed for building

echo "4/5 Engineering Sketch Pad 1.30 (528 MB)"
if [ ! -d "$T/esp/ESP130" ]; then
  A="$T/downloads/ESP130-macos-arm64.tgz"
  [ -f "$A" ] || curl -fL --retry 3 -o "$A" https://acdl.mit.edu/ESP/PreBuilts/ESP130-macos-arm64.tgz
  # The makers publish no checksum. This one records the copy we tested.
  echo "$(cat "$HERE/esp.sha256")  $A" | shasum -a 256 -c -
  # We skip the package's own setup.command: it adds Desktop shortcuts and changes
  # Python settings. activate.sh sets the paths we need.
  # Leave out its private Python, source code and the largest example (about 1 GB). We do not use them.
  tar -xzf "$A" -C "$T/esp" --exclude '*/Python-3.13.*' --exclude '*/EngSketchPad/data/Slugs' --exclude '*/EngSketchPad/CAPSexamples' \
    --exclude '*/EngSketchPad/src/[!C]*' --exclude '*/EngSketchPad/src/CAPS/[!u]*'
  rm "$A"
fi

echo "5/5 Checking every tool"
source "$HERE/activate.sh"
python "$HERE/check_tools.py"
