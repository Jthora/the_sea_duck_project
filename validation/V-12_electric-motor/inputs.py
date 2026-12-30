"""Sizes and materials of the 2010 Toyota Prius drive motor, from ORNL/TM-2010/253 (printed pages 43 to 53). "photo" means read off a picture, about 0.5 mm.
"est" marks our own estimate, because the report does not say. Lengths in metres."""
from field import Steel

# Ordinary motor steel (M-19), magnetising curve recalled from public tables: the report does not name the steel. est
B = [0, .05, .1, .2, .36, .65, .84, .96, 1.06, 1.15, 1.22, 1.28, 1.33, 1.38, 1.44, 1.52, 1.58, 1.63, 1.67, 1.8, 1.9, 2.0, 2.1, 2.3]
H = [0, 22.3, 25.5, 31.4, 37.8, 46.5, 56.2, 68.4, 83.3, 101.6, 124, 151, 184, 250, 335, 500, 742, 1100, 1636, 4000, 8000, 15000, 26000, 175000]
STACKING = .96                                          # est
LENGTH = (.0508 + .050165) / 2                          # stator and rotor stacks differ slightly, so their mean
COLD, SLOPE = 1.36, -.0015                              # magnet strength at 19 C (T) and change per degree, from measured magnet curves, pages 49 to 53
TEMPERATURE = 40                                        # est, C, for the voltage and standstill tests: not stated
R21 = .077                                              # ohm per phase at 21 C


def steel(shift=1.0): return Steel(B, [h * shift for h in H], STACKING)


def motor(temp=TEMPERATURE, **change):
    d = dict(poles=8, slots=48, stator_od=.264, stator_id=.1619, rotor_od=.1604, rotor_id=.106, stack=LENGTH,      # rotor_id: eight large holes start at 53 mm radius (photo)
             slot=dict(opening=.00188, lip=.001, wedge=.001, depth=.0309, width_top=.00276, width_bottom=.00614),    # lip, wedge and widths est: straight teeth 8.1 mm wide, from core mass and winding fill
             magnet=dict(width=.01788, thick=.00716, v_angle=145.6, inner_r=.0630, inner_offset=.0031, Br=(COLD + SLOPE * (temp - 19)) * .0493 / LENGTH, mu_r=1.04),       # position from photo; magnets are 49.3 mm long
             barriers=[[(.01806, .07513), (.0189, .0756), (.0238, .0734), (.0208, .0700), (.02018, .06829)], [(.00098, .06984), (.0031, .0630), (.0012, .0652), (.00085, .0660), (.00085, .0694)]], notch=(10.5, 17.0, .0005),    # photo
             conductors_per_slot=11, parallel=1, phase_of_slot=[("a", 1), ("a", 1), ("c", -1), ("c", -1), ("b", 1), ("b", 1)])
    d.update(change); return d
