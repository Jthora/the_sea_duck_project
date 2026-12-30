# Join the crew

Thank you for looking. You do not need aviation experience for most of the jobs below, and questions are welcome.

**Before you spend time on a large contribution,** note that the project has not chosen a licence yet. Comments, corrections and test reports are easy to accept now. Larger work should wait until that is [settled](docs/decisions.md), so that you know the terms.

## First jobs

| Job | What you need | Finished when |
|---|---|---|
| **Type the 1934 hull table.** Copy Table I of [NACA TN 512](https://ntrs.nasa.gov/citations/19930081307) (page 14 of the PDF) from the image, without looking at [our copy](models/reference/s40/README.md) | A spreadsheet | Your copy is compared with ours and every difference is explained |
| **Test the setup** on Windows or Linux | [Getting started](docs/getting-started.md) | You report each step as working or failing, with the message |
| **Review the loading plan.** Describe how you would load a tonne at a beach, a ramp and a dock | Experience with boats, seaplanes or cargo | Your notes name at least three things the [requirements](requirements/) miss |
| **Write a one-page guide** from one [research report](docs/research/README.md) | Patience | A newcomer can explain the main point after reading it once |
| **Predict a real aircraft's weight.** Add up estimates for its wing, body, tail, gear and engines before looking up the answer | Engineering or strong spreadsheet skills | The prediction, the true value and the miss are all recorded |
| **Add a cargo hold** to the [concept model](models/concept/concept.py) | The `shape` tools | It resizes with the hull, and people and pallets keep their real size |
| **Plot the calculator's results** as weight against cargo | Python | The picture shows the weight limit and the uncertainty |
| **Design a paint scheme** | Any drawing tool | It is original and does not copy the look from the show |

## Sending something in

1. Open an issue to say what you are doing, so that two people do not do the same job.
2. Make your change on a branch and open a pull request.
3. Say what you checked and what you could not check.

A small, clear contribution is easier to accept than a large one.

## Shared habits

**Show where numbers come from.** Give each one a unit and a source, or call it an estimate.

**Report misses.** If a prediction is wrong, keep it and explain the gap. Results are never adjusted to match.

**Bring an idea with a problem.** "This may leak, so let's try a second door and test it with dye" helps more than "this will leak".

**Check rights first.** Record outside drawings, models and data in the [source log](data/README.md) before adding them. A picture found online usually cannot be reused.

**Keep paid standards away from AI tools.** ASTM forbids it. Check the terms for SAE, RTCA and others.

**Say when AI helped.** Name the tool and what a person checked. AI never approves anything that safety depends on.

**Write for a newcomer.** Explain technical words, put the main point first, and leave out history that the reader does not need.

## Safety

Nothing here is approved for building or flying. Please do not make flight parts, carry people or run water and flight tests under the project's name. Tests with models need a written plan, a safe place and the landowner's permission.
