"""Show the set-up of a spill report while hiding sentences, table rows and captions that may give a measured result.
    python3 -I hide_results.py report.txt FIRST LAST [strict]
A sentence is hidden when it holds a result word. In strict mode a sentence is shown only when it also holds a set-up word."""
import re, sys
f, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); strict = len(sys.argv) > 4
BAD = re.compile(r"concentration|flammab|LFL|LEL|UFL|vol\s*%|vol-|% ?H2|observ|measured (?!at)|result|visible|cloud|reach|maximum|peak|explo|overpress|radiat|kW|pool|pond|frozen|solid|evaporat|deplet|oxygen|show|found|seen|detonat|deflag|ignited (?:at|after)|damage", re.I)
OK = re.compile(r"wind|temperature of the air|ambient|humid|flow ?rate|outflow|released?|duration|tanker|pressure|orifice|nozzle|pipe|diamet|height|sensor|position|locat|distance|volume|m3|vent|mast|door|opening|room|TCS|nitrogen|concrete|pad|seconds|minutes|kg|table", re.I)
t = "\n".join(re.sub(r"\s+", " ", l).strip() for l in open(f, errors="replace").read().split("\n")[a:b])
t = re.sub(r"(?<![.:!?])\n(?!\n)", " ", t); n = 0
for s in re.split(r"(?<=[.:!?])\s+(?=[A-Z0-9])|\n+", t):
    if not s.strip(): continue
    if BAD.search(s) or (strict and not OK.search(s)): n += 1; print("[..]", end=" ")
    else: print(s)
print(f"\n{n} pieces hidden")
