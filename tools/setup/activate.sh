# Usage: source tools/setup/activate.sh
# Puts the Sea Duck engineering tools on this terminal's path. Nothing global changes.
export SEA_DUCK_TOOLS="${SEA_DUCK_TOOLS:-$HOME/sea-duck-tools}"
export PATH="$SEA_DUCK_TOOLS/py/bin:$SEA_DUCK_TOOLS/conda/envs/ccx/bin:$PATH"
export MPLBACKEND="${MPLBACKEND:-Agg}"
# Kept low for the baseline computer with 8 GB of memory. Raise it on bigger machines.
export OMP_NUM_THREADS="${OMP_NUM_THREADS:-2}"
ESP_HOME="$SEA_DUCK_TOOLS/esp/ESP130"
if [ -d "$ESP_HOME" ]; then
  export ESP_ARCH=DARWIN_ARM64 ESP_ROOT="$ESP_HOME/EngSketchPad"
  export CASROOT="$ESP_HOME/OpenCASCADE-8.0.1" CASARCH=. CASREV=8.0
  export UDUNITS2_XML_PATH="$ESP_ROOT/src/CAPS/udunits/udunits2.xml"
  export ESP_START="open -a Safari $ESP_ROOT/ESP/ESP-localhost7681.html"
  export PATH="$PATH:$ESP_ROOT/bin"
  # Sketch Pad's own Python is deliberately left off the path: it would clash with ours.
fi
