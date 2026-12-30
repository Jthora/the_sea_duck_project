# It is 2032 and the project failed. Why?

*Research report. Started 2026-12-29 18:41 CST, finished 2026-12-29 18:44 CST. Later corrections are in [decisions](../../decisions.md).*

This is an imagined failure, written so that we can prevent it. Scores are one AI agent's judgement, not calculated odds.

## The story

By 2028 the project had hundreds of tidy reports and one tired maintainer. The aircraft worked on paper until the wheel legs were drawn. A visiting engineer found two reports that disagreed, and learned that nobody had checked either. A helper left because there was no licence. No operator had asked for the aircraft. In 2030 the maintainer stopped, and nobody could take over.

## Causes, ranked

L is likelihood and D is damage, each from 1 to 5.

| # | Cause | Type | L x D | It has happened before |
|---|---|---|---|---|
| 1 | Nobody can check the work | AI | 5 x 5 = **25** | An Australian government report cited [papers that do not exist](https://fortune.com/2025/10/07/deloitte-ai-australia-government-report-hallucinations-technology-290000-refund/) |
| 2 | The aircraft stays too heavy | Technical | 4 x 5 = **20** | The twin-boom [Adam A500](https://en.wikipedia.org/wiki/Adam_A500) came out 570 kg (30%) over plan. [Raptor](https://en.wikipedia.org/wiki/Raptor_Aircraft_Raptor) was 610 kg over |
| 3 | No money or customer for certification | Financial | 5 x 4 = **20** | [ICON](https://www.aopa.org/news-and-media/all-news/2024/june/20/court-approves-icon-aircraft-sale) delivered 210 small amphibians, borrowed over $165 million, and was sold for $15.8 million. The first [Seastar](https://en.wikipedia.org/wiki/Dornier_Seastar) was certified but never reached production |
| 4 | Reports replace the aircraft | AI | 4 x 4 = **16** | [Open Source Ecology](https://wiki.opensourceecology.org/wiki/Soc) planned 50 open machines. In 2026 most are still development-stage or early hardware |
| 5 | One person carries everything | Organisational | 4 x 4 = **16** | Of 1,932 popular software projects, [16% lost all their main developers](https://arxiv.org/abs/1906.08058). New ones rescued 41% of those |
| 6 | Confident errors spread | AI | 5 x 3 = **15** | The curl software project ended bug rewards when AI-written reports pushed the [confirmed share below 5%](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/) |
| 7 | Flutter or water behaviour surprises us | Technical | 3 x 4 = **12** | Flutter was suspected in six [Zodiac](https://www.aviationpros.com/home/press-release/10400314/ntsb-asks-faa-to-prohibit-further-flight-of-light-sport-airplane-tied-to-in-flight-breakups) break-ups that killed ten people. The [Seawind](https://www.aopa.org/news-and-media/all-news/2007/september/13/seawind) amphibian had a fatal test crash, then lost funding |
| 8 | Disney objects to the name or look | Legal | 3 x 4 = **12** | A maker of working [Batmobile replicas](https://cdn.ca9.uscourts.gov/datastore/opinions/2015/09/23/13-55484.pdf) lost on copyright and trademark |
| 9 | Licence and patent choices come too late | Legal | 4 x 3 = **12** | No failed project found, but [no licence means no permission](https://choosealicense.com/no-permission/) |

## Signs, prevention and triggers

Every prevention costs $0 apart from AI use. Line numbers were read at 18:43 CST and may move.

| # | Visible today | Prevention | Change course when | Who acts |
|---|---|---|---|---|
| 1 | `analysis/README.md:3`: no qualified person has checked any package. `analysis/AP-001_empty-weight/ai-use.md:7`: the AI may have remembered its "blind" answers | A person traces five numbers by hand, signs a dated list, and hides the answer in each blind test | 30 days pass without a signed check: write no new reports | Maintainer, contributor, outside engineer |
| 2 | `docs/problems.md:9`: about 7,220 kg. `docs/plan.md:11`: weight test missed. `docs/research/airframe-think-tank/README.md:85`: missing parts upset the balance | Fix the 500 kg, 200 nm mission. Draw the missing parts. Predict a small twin unseen | The estimate passes about 7,000 kg, where cargo falls to 526 kg, or balance cannot be fixed: switch to the single-body rival or a smaller aircraft | AI calculates, maintainer decides |
| 3 | `docs/research/certification-path.md:247`: hundreds of millions of dollars. `docs/plan.md` has no customer step | Make each stage useful alone. Prepare questions for operators | No operator confirms a need within 12 months of an outside review: finish as a public design and tool set | Maintainer |
| 4 | `docs/research/` holds about 222,000 words. `validation/README.md:9-16`: eight cases, none marked passed | Each report must close a decision or a test | Two groups in a row close nothing: pause groups for a month | AI, maintainer |
| 5 | `docs/decisions.md:34`: no named lead. All 20 requirements say "OWNER: Not assigned". Git shows one author | Name a lead and a deputy with write access. Keep a one-page handover | No second regular contributor in 90 days: shrink to the calculator and tank tests | Maintainer |
| 6 | `docs/decisions.md:58`: drag was 2.1 m², now 3.2. 21 corrections in one day. `.github/workflows/tests.yml:10-22` never reruns an analysis | One command reruns headline numbers and compares them with saved answers. Label outdated reports | A README number fails a trace: stop design work until it is fixed | AI, contributor |
| 7 | `analysis/AP-003_stability-and-loads/README.md:75`: wing motion is left out. `validation/README.md:9`: formulas 75% low near takeoff | Reproduce the AGARD 445.6 flutter test, then model the whole aircraft. Predict another hull test unseen | Flutter below 276 knots: change the booms. Hull test missed: limit the method's use. Anyone starts building: ask them to stop | AI; outside engineer before any flight |
| 8 | `README.md:7` opens with *TaleSpin*. `docs/decisions.md:36`: no neutral name | Choose a neutral name. Record an engineering reason for each shape | Before asking for money, or on a letter from Disney: switch names and see a lawyer | Maintainer |
| 9 | `README.md:121`: no licence. `docs/decisions.md:37`: decide on patents "before the first public upload". Git shows the first commit is already online | Check whether that copy is public, record the date, then choose | Someone offers more than a small fix: settle the licence first | Maintainer; patent lawyer later |

The 276 knots is 1.2 times an assumed 230-knot dive speed. The 526 kg uses AP-010's `skeptic/recheck.py` with 2.6 m² of drag area.

## Next month: seven things

1. **Maintainer:** settle the lead, mission, licence and patent question, and check whether the online copy is public.
2. **Maintainer:** trace five headline numbers by hand and sign the list.
3. **AI:** draw and weigh the wheel legs, stern cover and rear door, then repeat weight and balance.
4. **AI, with a person hiding the answer:** predict a small twin's part weights.
5. **AI:** reproduce one flutter test and predict one more hull test.
6. **AI and contributor:** build the one-command check of headline numbers.
7. **Maintainer:** invite one person to repeat a result, and offer the deputy role. Start no new think tank before items 1 to 4 are done.

## Not verified

- We read Adam and Seastar on Wikipedia only, and Raptor only as a search extract.
- We chose cases that failed or struggled, so they cannot give our odds.
