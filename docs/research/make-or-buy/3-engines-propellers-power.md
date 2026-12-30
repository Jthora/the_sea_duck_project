# Engines, propellers and power: what to design ourselves

*Research report. Started 2026-12-29 20:54 CST, finished 2026-12-29 21:02 CST. Prepared by an AI agent, not checked by a person.*

> **Corrected by the [skeptic](8-skeptic.md):** a newer active patent, [US 11,536,196](https://patents.google.com/patent/US11536196B2/en), covers an inlet that bends and splits in two. Use one undivided duct. A small inlet loss costs no cargo with PT6A-65B engines, or if the propeller factor is about 0.82. At 2.60 m and 875 kW the propeller needs a factor of about 0.69, and NASA's method gives 0.69 to 0.82.

## Short answer

**Buy the engine and the propeller. Design everything between them and the wing.** US rules require an approved engine and propeller on an aircraft of our size ([14 CFR 23.2400(b)](https://govinfo.gov/content/pkg/CFR-2020-title14-vol1/pdf/CFR-2020-title14-vol1-part23.pdf)). The air inlet, salt separator, exhaust, cooling, engine mount, firewall and cowls belong to the aircraft designer, and useful older patents on them have expired.

This matters more than it looks. The PT6A power figures we use were measured ["without intake ducting"](https://caa.co.uk/Documents/Download/3939/984aa08e-5352-4da9-824b-309ec7cec37d/2935), and we found no allowance for that in our fuel and climb scripts. On the PT6A-60A, we estimate that each 1% of air pressure lost in the inlet removes about 1.9% of the power. That is worth **about 100 kg of cargo on a 30 °C day**.

A second finding settles a question from [AP-013](../../../analysis/AP-013_card-gains/README.md): **a propeller for the stronger PT6A-65B engine already exists.** MT-Propeller's five-blade MTV-27 is [approved with that engine on the Beech 1900](https://mt-propeller.com/userdata/STC/stc_download/FAASA04459NY.pdf), at 2.60 m across.

## The items

Cargo changes are for 300 nm (nautical miles; 1 nm is 1.85 km). Unless a source is linked, they are our estimates. "Loss avoided" means cargo that a poor design would lose, not a gain over today's figures. **Every patent route needs a patent lawyer's check.**

| Item | Verdict | What we get around | Our open design | Cargo effect | What an authority still needs |
|---|---|---|---|---|---|
| Inlet and salt separator | **Design it now** | Pratt & Whitney Canada's newest separator patent, [active to about 2039](https://patents.google.com/patent/US11066996B2/en) | Scoop under the engine with a movable vane. Air turns up into the engine; heavy spray goes straight out the back | 100 kg of loss avoided per 1% of inlet pressure, hot day, PT6A-60A | Engine maker's inlet limits met; water, ice and salt tests |
| Exhaust stubs | **Design it now** | Retrofit stacks such as [Frakes'](https://www.ainonline.com/aviation-news/2011-05-17/frakes-stacks-solve-soot-problem), sold as approved kits | Swept side stubs with a fairing and end plate | 10 to 30 kg of loss avoided | Back pressure within the engine manual; heat and fire tests |
| Oil and engine-bay cooling | **Design it now** | Up to 6% of cruise power lost in an [uncontrolled cooling duct](https://ntrs.nasa.gov/citations/19760003927) | Oil cooler in the separator's outlet, with an adjustable exit flap | 15 to 40 kg of loss avoided | Hot-day cooling tests |
| Engine mount frame | **Design it now** | A bought mount that fixes our nacelle shape | Welded tube frame sized for strength, stiffness and propeller whirl. Buy the rubber isolators | -10 to +10 kg | Load, fatigue and engine-failure cases; vibration tests |
| Firewall, cowls, nacelle | **Design it now** | A weight taken from a formula and never checked | Item-by-item drawing: titanium firewall, removable cowls, drains | Unknown, perhaps ±50 kg | Fire, lightning and corrosion evidence |
| Wiring and power layout | **Design it now** | Closed harness software and one-supplier power units | Two separate 28 V sides, a published load list, aluminium main cables | +5 to +20 kg | Load analysis, single-failure proof, lightning and radio tests |
| Fuel tanks and pipes | **Design it now** (layout) | Rubber bladders, and the space and weight they take | Sealed wing-box tanks, one per side, with a cross-feed and water drains | Unknown | Separate feeds, lightning, leak and crash evidence |
| Rinse and drain points | **Design it now** | Long rinses that crews skip | Fresh-water connection and drains reachable from a dock | 0 to -5 kg | Engine maker's wash procedure followed |
| Engine health records | **Share the work** | Data services inside a [maintenance plan from $7,500 per engine a year](https://www.afraa.org/pratt-whitney-canada-introduces-pwcsmart-subscription-service-providing-pt6a-engine-maintenance-and-services-with-simple-annual-fee/) (2021) | Open file format and trend program, advice only | 0 to -3 kg | None on the ground. On board, approval even when not required |
| Hydrogen tanks, valves, hybrid drives, large batteries | **Share the work**, later | Closed sizing tools | Extend [HyTank](https://github.com/eytanadler/HyTank), [OpenConcept](https://github.com/mdolab/openconcept) and [foxBMS 2](https://github.com/foxBMS/foxbms-2). Buy tanks and valves | A loss on aircraft one | Special conditions agreed for each project |
| Propeller, hub, pitch control | **Buy it** | Nothing safely | None. Publish the airflow our wing gives it | +8 kg | Vibration survey on our aircraft |
| Engine and fuel control | **Buy it** | Nothing safely | None | 0 | Engine already approved; installation checked |
| Starter-generators, ship's battery | **Buy it** | Nothing useful | Only the tray, vent and drain | 0 | Approved units |
| Water injection for takeoff | **Buy** the stronger engine instead | About 45 kg of water per takeoff, plus its tanks | None | Avoids a loss of over 45 kg | Only an engine approved for it |

## The three best opportunities

### 1. An open inlet that keeps salt spray out

Pratt & Whitney Canada's patents on the PT6-style separator have run out one by one:

- [US 3,329,377](https://patents.google.com/patent/US3329377A/en), filed 1965, shows the scoop, the pivoting vane and an oil cooler in the outlet. It lists dimensions for three test nacelles.
- [US 3,952,972](https://patents.google.com/patent/US3952972), filed 1974, adds an ice shedder and a bypass of about 35% of the air.
- [US 4,972,672](https://patents.google.com/patent/US4972672A/en), filed 1989, controls the bypass at 10 to 40%. It lapsed in 1995.

The active US 11,066,996 claims particular proportions, including a duct that first climbs at 45° or less to a high point with no step in the wall. Building from the 1965 vane layout, without that high point, looks like the way to stay clear of it.

The authority will hold us to the engine maker's limits. The engine's icing approval applies only if the inlet follows the maker's [installation manual](https://caa.co.uk/Documents/Download/3939/984aa08e-5352-4da9-824b-309ec7cec37d/2935) (Note 5), which we do not have.

**First free test.** [NACA RM E50E03](https://ntrs.nasa.gov/citations/19810068632) (1950) gives full coordinates, pressure losses and water intake for four separator inlets. About 8% of the water still got through. Calculate one of them before opening its pressure-loss graphs. *Pass:* pressure loss within 20% and water share within 4 points. The water share is printed here, so only the pressure loss is a blind test. Only then draw ours, aiming to lose under 2% of the pressure and pass under 10% of the spray. That report also warns of severe losses once air in the duct exceeds about half the speed of sound.

### 2. Exhaust and cooling that waste less power

An engine maker's [study for NASA](https://ntrs.nasa.gov/citations/19760003927) put installation losses between 2 to 3% and 16% of cruise power. Plain side stubs lost about 8 points more than a straight pipe, and better side ducts about 5. Uncontrolled cooling air cost 6%, against 2 to 2.5% with a control flap. The authors sold engines with rear exhausts, which suit a straight pipe. The PT6's exhaust leaves near the front, so it cannot reach their best figure. At our 130 knots we assume half their savings.

An expired [Pratt & Whitney Canada patent](https://patents.google.com/patent/US4172572A/en), filed 1978, shows the side stub with a fairing and end plate. It gives no measured gain.

**First free test.** Model the PT6A-60A in [pyCycle](https://github.com/OpenMDAO/pyCycle), then add inlet, exhaust and cooling losses. *Pass:* within 3% of three published power and fuel points before any loss is added. *Then decide:* if a careful design saves under 20 kg of cargo against plain stubs, keep plain stubs.

### 3. An engine mount and nacelle drawn part by part

Nacelles and engine systems weigh about 307 kg in [AP-001](../../../analysis/AP-001_empty-weight/README.md), all from formulas. The mount also has a safety job. If it is too soft, the propeller and engine can wobble in a growing circle, called whirl flutter. The FAA also compares [mount and support flexibility](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-66B_CHG1.pdf) when a propeller moves from one aircraft to another.

Rubber engine mounts are old art, such as Lord's [expired 1945 filing](https://patents.google.com/patent/US2460586). For firewalls, the older rule [23.1191(h)](https://www.govinfo.gov/content/pkg/CFR-2016-title14-vol1/pdf/CFR-2016-title14-vol1-sec23-1191.pdf) accepted 0.41 mm titanium or 0.38 mm stainless steel without a fire test. Titanium weighs 1.8 kg/m² against 3.0. The current rule is written differently, so the FAA must agree to reuse this.

**First free test.** Write a short whirl-flutter script and predict the wind-tunnel results in [NASA TN D-1807](https://ntrs.nasa.gov/citations/19630009775), which lists the model's mass, stiffness and damping. *Pass:* average miss of 10% or less in flutter speed. Then size the mount and weigh each nacelle part. *Change course if* the drawn parts exceed 307 kg by more than 10%.

## What to keep buying, and why

- **Propeller and its pitch control.** A lost blade, or blades that go flat in flight, can destroy the aircraft. The MTV-27 is approved for [954 kW at 1,700 rpm up to 2.70 m](https://www.easa.europa.eu/en/downloads/7839/en), above the PT6A-65B's 875 kW. The 2.60 m version weighs [75.8 kg with spinner and electric de-icing](https://mt-propeller.com/userdata/stcflyer/FL108US.pdf), about 4 kg less than we assumed. It is 0.09 m smaller than our 2.69 m, which costs about 2% of standing thrust (estimate). The old [propeller-matching patent](https://patents.google.com/patent/US4653981A/en) for quieter cabins has expired, so an open version could come later as an add-on.
- **Engine and fuel control.** An open engine controller would need its own engine approval programme.
- **Water injection.** The PT6A-45B was approved with it: 875 kW up to 29 °C, using 267.6 kg of fluid an hour. The PT6A-65B gives the same 875 kW up to 43 °C with no fluid and weighs 23 kg more ([data sheet](https://caa.co.uk/Documents/Download/3939/984aa08e-5352-4da9-824b-309ec7cec37d/2935)). Two engines for five minutes would need 45 kg of water.
- **Starter-generators and battery.** They bolt to approved engine pads and carry fire risk. Our work is the load list and the salt-proof tray.
- **Hydrogen tanks and valves.** Leaks, cold and pressure need qualified laboratories. The [propulsion summary](../propulsion-think-tank/README.md) already keeps them off aircraft one.

Open avionics such as [FIX-Gateway](https://github.com/makerplane/FIX-Gateway) already has names for engine data, but it is for amateur-built aircraft only. The FAA's route for [optional safety equipment](https://www.faa.gov/sites/faa.gov/files/2022-01/Aftermarket%20Safety%20Equipment.pdf) "does not bypass" certification. [WireViz](https://github.com/wireviz/WireViz) draws harnesses and lists parts, and is still changing.

## How we made the estimates

- **Inlet loss:** a simple gas-turbine sum at fixed turbine temperature, with pressure ratios of 8 to 10 and 1,250 to 1,400 K (assumed), gave 1.8 to 2.0% power per 1% of inlet pressure, and 0.8 to 1.0% per 1% of exhaust back pressure. AP-013 gains 111 kg of hot-day cargo from 16 kW per engine. So 1% is about 14 kW, or 98 kg. The PT6A-65B should hide small losses at 30 °C, because it holds full power up to 43 °C.
- **Exhaust and cooling:** half of the study's 3 and 4 points, with a wide margin, times AP-013's 100 kg per 10% of fuel. Our 0.24 m² of drag for cowls and cooling may already hold part of this.
- **Aluminium cables:** at 300 A and a 0.5 V drop, an 8 m copper conductor weighs 5.9 kg and an aluminium one 2.9 kg. Joints need care in salt air.

## What we could not check

- Pratt & Whitney Canada's installation manual: inlet, back-pressure and mount limits. A maintainer would have to ask for it.
- Measured losses on a PT6A nacelle, prices for engines and propellers, and weights of real PT6A mounts and cowls.
- US patent office records. Expiry dates here come from Google Patents. We did not read every separator patent, or search for ones covering our vane with salt water.
- Weights of rubber and sealed fuel tanks. The FAA test report we found refused automated access.
- Current starter-generator weights, because the suppliers' pages would not open.
- Whether the MTV-27 suits our wing, booms and spray. Only a vibration survey on the aircraft can show that.
