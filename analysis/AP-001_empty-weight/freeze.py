"""Records or checks the fingerprint of method version 1.  python3 freeze.py [--write]"""
import datetime, hashlib, json, pathlib, sys
from weights_v1 import HERE, ROOT, calibrate
FILES = [HERE / "weights_v1.py", HERE / "inputs/calibration.json", ROOT / "data/group-weights.csv"]
OUT = HERE / "results/frozen_v1.json"
now = {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in FILES}
if "--write" in sys.argv:
    f, s = calibrate()
    OUT.write_text(json.dumps({"frozen_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"), "sha256": now,
        "factors": f, "scatter": s, "rules_set_before_the_test": [
            "Compare with published empty weight. Miss = (predicted - published) / maximum takeoff weight.",
            "Test aircraft: IAI Arava 201, Twin Otter on wheels at 5,670 kg, Seastar CD2 as certified and new version.",
            "Arava: freight body, no passenger seats. Twin Otter: 19 seats. Seastar: 12 seats, hull factor from the PBY-5A, no saving for composites.",
            "No growth allowance, because these aircraft are finished.", "Target: within 3 points on each. No change to version 1 afterwards."],
        "prior_exposure": "Not perfectly blind. The AI author may remember published weights of all three aircraft. Before freezing it had seen the Seastar's empty weight in tools/sizing (3,800 kg at 5,100 kg), and the Twin Otter 300's equipment (1,780 lb) and landing-gear (606 lb) lines in GASP. These were not used to set any factor."}, indent=1))
    print("frozen")
else:
    ok = json.loads(OUT.read_text())["sha256"] == now
    print("fingerprint matches" if ok else "FILES CHANGED SINCE FREEZING"); sys.exit(not ok)
