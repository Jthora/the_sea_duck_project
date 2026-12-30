# AI use

| Part | What AI produced | Who checked it | How |
|---|---|---|---|
| Engine table | An AI agent copied ratings and weights from the EASA certificates, and fuel figures from the sources named in each row | No person yet | Certificates read directly as text. University, encyclopedia and news figures were read as web summaries |
| `inputs/pc12_points.csv` | 52 points read by AI from pictures of the handbook's tables | No person yet | The fit misses no point by more than 1.5%, so a large misreading is unlikely |
| `engine.py`, `trips.py`, `winds.py` | All code | No person yet | Checks 8 and 9 in the README |
| Rule text | Quoted from the eCFR as of 2026-11-02 | No person yet | Read directly. What the rules mean for this aircraft is our reading |
| Resting an engine | Summary of practice and patents | No person yet | Read as web summaries. Patent claims not read |

One AI agent (Claude Opus 5.6) did the work in one session. It contacted nobody.

AI may draft, model and check. It cannot sign or approve.
