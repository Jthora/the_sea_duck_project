"""AP-017: the round trip at sizes that match the show's proportions. Prints a table; takes a few seconds.

    source tools/setup/activate.sh
    python analysis/AP-017_what-limits-us/show_size.py

Wing area is 0.117 x span squared, from docs/research/sea-duck-dimensions.md. The wide-hull rows add 0.6 m2 of drag at 22.9 m (the concept's 3.2 less the
slim design's 2.6) and leave out its extra weight, so they flatter it. Screening only.
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import limits as L
def show(b,w,better,wide=0.):
    """Wing at the show's proportions (area .117 b^2); cautious weights; power in step with weight."""
    k=w/8618; r=L.X.grow(w,True,False); a={**L.NOW,"empty":r["empty_kg"],"drag":r["drag_m2"]+.009*(.117*b*b-61*k),"span":b,"area":.117*b*b,"kw":r["engine_kw"],"top":w}
    if better: n=.82*a["kw"]; a.update(kw=n,sfc=.9,drag=a["drag"]-.15*k**.5,empty=a["empty"]+25+80*k+2.1*(L.M.engine_kg(n)-L.M.engine_kg(r["engine_kw"])))
    a["drag"]+=wide
    return round(a["empty"]),round(a["area"],1),round(w/a["area"]),round(a["drag"],2),{q:L.load(a,L.RULES[q])["load_kg"] for q in("sensible","easy")}
if __name__ == "__main__":
    for b,w in((22.9,10700),(25.9,12500),(29.3,15000),(29.3,17000)):
        for t in(0,1):
            for wide in (0,.6*(b/22.9)**2): print(b,w,'better' if t else 'today','show-wide hull' if wide else 'slim hull',show(b,w,t,wide))
