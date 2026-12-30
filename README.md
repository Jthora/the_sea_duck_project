# The Sea Duck Project

![A white and teal twin-engine flying boat with twin tail booms and coral fins banks low over blue water, with green islands behind it.](docs/images/hero.jpg)

*Our first concept shape, rendered from the project's own 3D model. It will change.*

Remember the cargo plane from *TaleSpin*? We want to build one that really flies.

The Sea Duck Project is an open effort to engineer a full-size, twin-engine amphibious cargo aircraft and take it all the way to certification. It should land on water or a runway, open at the back, and carry about a tonne to places without a runway. If the first one works, its tools and test data become the starting point for a family of aircraft.

You can help without being an aerospace engineer. The project needs pilots, artists, programmers, writers, boat builders, students and careful checkers.

**[Try it](#try-it-in-two-minutes)** | **[Meet the aircraft](#meet-the-aircraft)** | **[Pick a job](#pick-a-job)** | **[See the route](#the-route-to-a-real-aircraft)**

## Where the project stands

Updated 29 December 2026.

| Ready to use | Being worked on | Still ahead |
|---|---|---|
| Resizable concept model, with an inside layout | [A slimmer aircraft](#the-slimmer-aircraft), now drawn in 3D | Its wheel bays, joints and inner structure |
| Sizing and range calculator | Better drag and weight estimates | A design that passes every check |
| First weight, floating, stability and takeoff checks | [A hydrogen version](analysis/AP-026_breakthrough-sea-duck/README.md) beside the kerosene one | Scale models, test parts, prototype |
| [A virtual test lab](docs/research/virtual-lab/README.md) that repeats 21 published tests | [Twenty unsolved problems](docs/research/breakthrough-think-tank/frontier.md) that better technology must solve | |
| [566 technology cards](docs/technology-cards.pdf) | Open designs that work around patents | A qualified engineer's review |

**The honest result so far: the first concept is too heavy.** On paper it weighs about 7,220 kg empty and cannot meet its cargo goal. It also floats tail-down. On paper, a [slimmer version](analysis/AP-016_galapagos-benchmark/README.md) carries about 400 kg from Ecuador to the Galápagos if it refuels there, and cannot return without refuelling. [Our own weight limit is the main cause](analysis/AP-017_what-limits-us/README.md), so the main design is now a [larger Sea Duck of 15 to 17 tonnes](analysis/AP-018_aircraft-generator/README.md). It is [drawn in 3D](models/large/README.md), and on paper it could deliver [about 1,000 to 1,900 kg](docs/next-work.md#where-we-stand) on an expected day. A hydrogen version [fits the same airframe](analysis/AP-030_two-versions-one-airframe/README.md). That is very uncertain, because our weight sums are, and at the heavy end it carries nothing. Fixing this is the main job now, and the [full check](analysis/AP-005_closure/README.md) can be run by anyone with the engineering tools.

This is an early concept. No part of it is approved for building or flying.

## Try it in two minutes

The calculator needs only Python 3.9 or newer, which many computers already have.

```bash
git clone https://github.com/Jthora/the_sea_duck_project.git
cd the_sea_duck_project
python3 tools/sizing/sea_duck_sizing.py --cargo 800
```

It looks at 11 real aircraft, then estimates how heavy ours must be to carry your cargo from St. Louis to the Galápagos by three example routes. Some routes won't work, and finding out which is the point. Try `--cargo 300` or `--engine piston` and see what changes.

Want to resize the aircraft itself? The [getting-started guide](docs/getting-started.md) shows how to add the 3D tools. Each job has its own small tool set, so you never need to install everything.

## Meet the aircraft

![Blueprint-style drawing with top, side and front views. The aircraft is 22.9 metres across, 19.9 metres long and 6.1 metres tall. A 1.8 metre person stands beside it for scale.](docs/images/three-view.png)

| | Working value | In other units |
|---|---|---|
| Wingspan | 22.9 m | 75 ft |
| Length | 19.9 m | 65 ft |
| Wing area | 61 m² | 657 sq ft |
| Weight limit at takeoff | 8,618 kg. The next design is 15 to 17 tonnes | 19,000 lb. Next: 33,000 to 37,000 lb |
| Benchmark trip, not met yet | Ecuador to the Galápagos with cargo and back, about 1,200 km each way | About 650 nautical miles each way |
| Cargo for that trip | At least 1,000 kg, with a target of 2,000 kg | 2,200 to 4,400 lb |
| First engines | Two turboprops that are already certified; model not chosen | |

These are planning figures. The biggest problem is empty weight: every extra kilogram of aircraft is a kilogram less of cargo or fuel. The [problem list](docs/problems.md) shows the hard parts, a proposed fix for each, and the test that would settle it.

Every shape in the pictures comes from one [short script](models/concept/concept.py). Change the wingspan and the whole aircraft follows.

## The slimmer aircraft

![The slimmer aircraft on its wheels, seen from the front: a narrow white and teal boat hull, a high wing on struts, two propellers and wing-tip floats.](docs/images/slim-front.jpg)

![The same aircraft from behind. The rear cover is raised above a low cargo deck, and an orange door closes the hold.](docs/images/slim-rear.jpg)

This is where the design is heading. The hull is 2.1 m wide instead of 3.4 m, which should save about a tonne and a lot of drag. On paper it balances, floats with its rear deck above the water, and stays afloat with any two neighbouring spaces flooded. Its weight and drag are still estimates, and nobody outside the project has checked them. [See what works and what doesn't](analysis/AP-011_slim-aircraft/README.md).

## Built in sections

![The same aircraft pulled apart into brightly coloured sections of hull, wing, booms, tail and floats.](docs/images/sections.jpg)

The plan is to print the airframe in sections on many smaller machines, then join them. A damaged section could be replaced, and the joints give inspectors a way in. The cuts in this picture only illustrate the idea. The real ones will follow the loads and the size of the printers.

Aviation-grade printing at this scale is still developing, so each part will be calculated with the material strengths proven today as well as those we hope for later.

## The route to a real aircraft

```mermaid
flowchart LR
    A["Foundation<br/>tools, data, requirements"] --> B["Digital aircraft<br/>balances and floats on paper"]
    B --> C["Scale models<br/>measured in water and air"]
    C --> D["Large uncrewed<br/>test aircraft"]
    D --> E["Full-size<br/>test parts"]
    E --> F["Crewed<br/>prototype"]
    F --> G["Certified<br/>aircraft"]
    style A fill:#E8593B,color:#fff,stroke:#E8593B
    style B fill:#0B5563,color:#fff,stroke:#0B5563
```

We are finishing the foundation (coral) and starting the digital aircraft (teal). Those two stages need only free software and public data. The physical stages wait until someone has the means to build. Each stage has to produce evidence before the next one begins. The [plan](docs/plan.md) lists the next steps and what "done" means for each.

Later aircraft may use hydrogen, methanol, batteries or solar power. The first will use engines that are already certified, so a new airframe and a new power system are never proven at the same time. New power systems get their own uncrewed test aircraft.

## Pick a job

| If you like | You could start with |
|---|---|
| Careful detail | Copy a table of hull measurements from a 1934 scan, so we can catch typing mistakes in ours |
| 3D modelling | Add a cargo hold, a door or a pallet to the concept model |
| Flying or boating | Tell us how loading at a beach really works, and what we have missed |
| Programming | Make the calculator plot weight against cargo |
| Engineering | Predict the empty weight of a real aircraft from its parts, before looking it up |
| Art | Design a paint scheme, or a cutaway showing what is inside |
| Writing | Turn one long research report into a one-page guide |
| Windows or Linux | Test the setup and tell us what breaks |

[CONTRIBUTING.md](CONTRIBUTING.md) explains each job, what you need and how to send it in.

## Find your way around

| Folder | What is inside |
|---|---|
| [docs/](docs/) | Plan, problems, decisions and guides |
| [Technology cards](docs/technology-cards.pdf) | 566 idea cards: what each one does, how good the evidence is, and a cheap first test |
| [docs/research/](docs/research/README.md) | Dated research reports, with a one-line answer from each |
| [requirements/](requirements/) | What the aircraft must do, and which rules apply |
| [models/](models/) | 3D models, including historic hulls rebuilt from published data |
| [analysis/](analysis/) | One repeatable calculation package per question |
| [compute/](compute/) | Optional flow simulations, with step-by-step instructions for a Linux computer |
| [PhysForge](https://github.com/Jthora/PhysForge) | A separate, linked project that works on making those simulations faster. Optional |
| [validation/](validation/) | Published tests that our tools must reproduce before we trust them |
| [data/](data/) | Reference aircraft, and where every outside file came from |
| [tools/](tools/) | The calculator and tool setup |

AI agents should read [CLAUDE.md](CLAUDE.md) first. AI agents wrote the research reports, so check a source before relying on a number. Qualified people must make every decision that safety depends on.

## Patents, licence and names

We file no patents. Every design here is published, dated and detailed enough to build from, so that nobody can patent it later. Anyone may build on the ideas, and the best engineering should win. See [keeping our ideas free](docs/prior-art/README.md).

Code is under GPL-3.0-or-later, designs under CERN-OHL-S v2, and documents and data under CC BY-SA 4.0. All three let you copy, change and sell the work, as long as you share your changes on the same terms. See [LICENSE](LICENSE).

*TaleSpin* and the Sea Duck belong to Disney. This project is not connected with or endorsed by Disney, and our shape and colours are our own work.
