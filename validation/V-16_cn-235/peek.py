"""V-16: show only the input lines of a page or PDF, so that the answers stay hidden until the prediction is sealed.

    python3 validation/V-16_cn-235/peek.py FILE [extra words to look for]

A line is shown only if it holds an input word and none of the hidden words. Hidden lines are counted, never printed.
"""
import html, pathlib, re, subprocess, sys
HIDE = re.compile(r"rang|payload.?rang|\bnmi?\b|\bn\.? ?miles|nautical|\bmiles\b|\bmi\b|km\)|\bkm\b|climb|ceiling|ft/min|fpm|m/min|m/s\b|feet per|per minute|take.?off (run|dist|field|roll|perf)|landing (run|dist|field|roll)|runway|field length|stol|endur|hours|ferry|consum|fuel (use|burn|flow)|kg/h|lb/h|per hour|gradient|one.engine|single.engine|engine.out|\boei\b|\baeo\b|patrol|loiter|radius|airfield|distance|service alt", re.I)
SHOW = re.compile(r"weight|mass|span|wing area|\barea\b|propell|diameter|engine|\bkW\b|\bs?e?hp\b|cruis|speed|knot|\bkt|length|fuselage|cabin|height|width|payload|fuel cap|fuel tank|usable fuel|litre|mtow|empty|aspect|flap|stall|CN.?235|serie|model", re.I)


def text(p):
    b = pathlib.Path(p).read_bytes()
    if b[:4] == b"%PDF": return subprocess.run(["pdftotext", "-layout", p, "-"], capture_output=True, text=True).stdout
    t = b.decode("utf8", "ignore"); t = re.sub(r"(?s)<(script|style).*?</\1>", " ", t); t = re.sub(r"</?(td|th|span|b|i|a|sup|sub|strong|em|font)\b[^>]*>", " ", t, flags=re.I); return html.unescape(re.sub(r"<[^>]+>", "\n", t))


if __name__ == "__main__":
    more = re.compile("|".join(sys.argv[2:]), re.I) if len(sys.argv) > 2 else None; hidden = shown = 0
    for line in text(sys.argv[1]).splitlines():
        for s in re.split(r"(?<=[.;])\s+(?=[A-Z])", re.sub(r"\s+", " ", line).strip()):
            if not s: continue
            if HIDE.search(s): hidden += 1
            elif (more or SHOW).search(s): shown += 1; print(s[:260])
    print(f"[{shown} lines shown, {hidden} lines hidden]")
