# Scripts behind the airframe summary

Saved from the planner's working files on 29 December 2026. They are rough and unreviewed. Run them after `source tools/setup/activate.sh`.

| Script | What it works out |
|---|---|
| `ranking.py` | What each change is worth in cargo and range |
| `balance.py`, `balance_1000kg.py`, `balance_parts.py` | Where the balance point goes with the missing rear parts |
| `pool.py` | How the 1:10 model should float |
| `tow.py` | How much drag that model should have |
| `sized.py` | The takeoff weight each promise needs |

The results are in the [airframe summary](../../../docs/research/airframe-think-tank/README.md).
