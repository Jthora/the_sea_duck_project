"""AP-022: the 17-tonne design with the later findings of AP-023 (weight) and AP-024 (wing, spray strips, water limit).

    source tools/setup/activate.sh
    python analysis/AP-022_generator-2/latest.py       about 10 seconds; writes results/latest.json

generate2.py stays as it was, because AP-023 and AP-024 quote its numbers.
"""
import json, pathlib, sys
sys.dont_write_bytecode = True
import generate2 as A
ROOT = A.ROOT; RUN, ASPECT = 17000, 12
W = json.load(open(ROOT / "analysis/AP-023_part-by-part-weight/results/span_35.2.json"))
k = A.TR.LV.k23(RUN); EXTRA = dict(kg=25 * k + A.TR.OXYGEN + 21 + 10, skin_m2=.15 * k - .014, water=14400 / RUN)      # AP-024: strips 21 kg and 0.014 m2; 10 kg of hull frames for 0.1 t more on water


def case(name, empty=None):
    """empty: the aircraft before the strips and frames, in kg. None = the generator's own."""
    A.WHATIF["more_kg"] = 0.; r = A.one(RUN, A.named("CT7-9C"), ASPECT, True, **EXTRA)
    if empty: A.WHATIF["more_kg"] = (empty + 31 - r["empty_kg"]) / RUN; r = A.one(RUN, A.named("CT7-9C"), ASPECT, True, **EXTRA)
    A.WHATIF["more_kg"] = 0.; return dict(name=name, empty_kg=r["empty_kg"], takeoff_kg=r["climb_limited_kg"], cargo=A.cargo(r["trips"]), fails=r["fails"], leaves_water_to_spare_kg=r["checks"]["leaves island water within limit, kg"][0], go_around_pct=r["checks"]["25.1001 go-around soon after takeoff, %"][0])


if __name__ == "__main__":
    A.ready(); L = [W["range_kg"][0], W["likely_kg"], W["range_kg"][1]]      # AP-023, 35.2 m wing: low, likely, high
    rows = [case("Planning weight, from AP-022"), case("Most likely, AP-023", L[1]), case("Most likely plus 5% growth", L[1] + 528), case("Light end, AP-023", L[0]), case("Heavy end, AP-023", L[2])]
    for r in rows: print(r)
    (A.HERE / "results/latest.json").write_text(json.dumps(dict(status="estimate, not approved for any use", order=["strict", "expected", "bad day"], rows=rows), indent=1, default=float) + "\n")
