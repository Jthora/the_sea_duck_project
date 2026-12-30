"""V-14: shapes, engines and gross weights of seven flying boats, written down BEFORE their empty weights were opened.

Sources: SAC = US Navy Standard Aircraft Characteristics sheet; W = Wikipedia specification table; 3V = our own measurement from a published
three-view drawing (links in README.md). est = our estimate, set once. SI units; speeds in knots, as the method expects.
Rule for gross weight, fixed beforehand: the normal or design gross weight when a source gives one, otherwise the maximum takeoff weight.
"""
LB, FT = .45359237, .3048
COMMON = dict(cabin_psi=0, nacelle_m=1.4, freight_body=False, gear_in_nacelle=False, hull=True)
RAW = {
 # wheels: amphibian? | engines: how many | group: "main" = 10 to 30 t, "outside" = just beyond it
 "Martin PBM-5A Mariner": dict(group="main", wheels=True, engines=2, mtow_kg=60300 * LB, span_m=118 * FT, wing_area_m2=1408 * FT**2, taper=.40, thickness=.167, braced=False, max_kt=178, body_length_m=24.3, body_width_m=3.05, body_depth_m=4.1,
    htail_area_m2=24, vtail_area_m2=16.3, fuel_capacity_kg=2427 * 6 * LB, engine_dry_kg=1066, engine_kw=1566, blades=4, prop_m=14.67 * FT, crew=9, seats=0, cabin_length_m=15, retracting_floats=False,
    source="SAC September 1950: gross, span, area, 23020 to 23010 sections, 10 ft beam, propeller, speed, built-in tanks (2,427 US gal, print unclear), crew, two 2,100 hp R-2800-34. 3V: depth, tails, taper. est: engine 2,350 lb dry, cabin"),
 "Beriev Be-6": dict(group="main", wheels=False, engines=2, mtow_kg=23456, span_m=33, wing_area_m2=120, taper=.45, thickness=.167, braced=False, max_kt=224, body_length_m=23.5, body_width_m=2.96, body_depth_m=3.6,
    htail_area_m2=18, vtail_area_m2=12.4, fuel_capacity_kg=10670 * .72, engine_dry_kg=1339, engine_kw=1800, blades=4, prop_m=5.05, crew=8, seats=0, cabin_length_m=13, retracting_floats=False,
    source="W: normal gross, span, area, sections 23020 to 23010, speed, crew, engine power and dry weight. Search excerpt: fuel 10,670 L. 3V: hull, tails, taper, propeller. est: cabin, 0.72 kg/L"),
 "Saro Lerwick": dict(group="main", wheels=False, engines=2, mtow_kg=28400 * LB, span_m=80.83 * FT, wing_area_m2=845 * FT**2, taper=.35, thickness=.16, braced=False, max_kt=186, body_length_m=19.39, body_width_m=2.8, body_depth_m=3.5,
    htail_area_m2=15, vtail_area_m2=8, fuel_capacity_kg=1440 * 4.546 * .72, engine_dry_kg=1929 * LB, engine_kw=1356 * .7457, blades=3, prop_m=13.5 * FT, crew=7, seats=0, cabin_length_m=11, retracting_floats=False,
    source="W: normal gross, span, area, length, speed, fuel, propeller, Hercules II dry weight and power. 3V: hull, tails, taper. est: thickness, cabin, crew 7 of 6 to 9"),
 "Douglas DF": dict(group="main", wheels=False, engines=2, mtow_kg=28500 * LB, span_m=95 * FT, wing_area_m2=1295 * FT**2, taper=.40, thickness=.17, braced=False, max_kt=155, body_length_m=20.7, body_width_m=10.25 * FT, body_depth_m=13 * FT,
    fuel_capacity_kg=4350, engine_dry_kg=1184 * LB, engine_kw=1000 * .7457, blades=3, prop_m=3.4, crew=4, seats=32, cabin_length_m=12, retracting_floats=True,
    source="W: gross, span, area, length, hull beam and depth, speed, seats, engine power and dry weight. est: hull 97% of length, taper, thickness, fuel, propeller, cabin, retracting floats (from memory), tail areas by the method's rule"),
 "Dornier Do 24T": dict(group="main", wheels=False, engines=3, mtow_kg=13700, span_m=27, wing_area_m2=108, taper=.45, thickness=.16, braced=True, max_kt=178, body_length_m=22.05, body_width_m=3.2, body_depth_m=2.3,
    htail_area_m2=19, vtail_area_m2=9.8, fuel_capacity_kg=5300 * .72, engine_dry_kg=550, engine_kw=704, blades=3, prop_m=3.5, crew=5, seats=0, cabin_length_m=11, retracting_floats=False,
    source="W: normal gross, span, area, length, speed, fuel, engine power and dry weight. 3V: hull, tails, taper, propeller. est: thickness, cabin. Side sponsons counted as fixed floats. Three engines, so outside the method's two-engine form"),
 "Sikorsky S-43": dict(group="outside", wheels=True, engines=2, mtow_kg=19500 * LB, span_m=86 * FT, wing_area_m2=780.6 * FT**2, taper=.50, thickness=.16, braced=True, max_kt=165, body_length_m=15.3, body_width_m=2.3, body_depth_m=2.6,
    htail_area_m2=12.5, vtail_area_m2=5, fuel_capacity_kg=400 * 6 * LB, engine_dry_kg=1014 * LB, engine_kw=750 * .7457, blades=3, prop_m=3.46, crew=3, seats=11, cabin_length_m=8, retracting_floats=False,
    source="W: gross, span, area, sections 2218 to 2212, speed, fuel, seats, engine power and dry weight. 3V (Sikorsky drawing with dimensions): hull, tails, taper, propeller. est: cabin"),
 "Martin P5M-2S Marlin": dict(group="outside", wheels=False, engines=2, mtow_kg=70000 * LB, span_m=118.19 * FT, wing_area_m2=1406 * FT**2, taper=.45, thickness=.173, braced=False, max_kt=218, body_length_m=27.6, body_width_m=10.83 * FT, body_depth_m=4.4,
    htail_area_m2=23, vtail_area_m2=23, fuel_capacity_kg=2809 * 6 * LB, engine_dry_kg=1600, engine_kw=3450 * .7457, blades=4, prop_m=15 * FT, crew=12, seats=0, cabin_length_m=16, retracting_floats=False,
    source="SAC October 1962: design gross, span, area, sections, beam, fuel, propeller, crew. W: speed, power. 3V: depth, tails, taper. est: engine 3,530 lb dry, cabin"),
}
AIRCRAFT = {n: {**COMMON, "cruise_kt_eas": .85 * a["max_kt"], **a} for n, a in RAW.items()}
