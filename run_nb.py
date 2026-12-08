"""run_nb.py NOTEBOOK PRESET '{"key": value, ...}'  - runs the notebook headless.
Executes every code cell except the pip line and the plotly cell, with RUN and
CFG overrides, exactly as 'Run all' would."""
import json, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt; plt.show = lambda *a, **k: None
nb = json.load(open(sys.argv[1])); preset = sys.argv[2]
over = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
src = []
for c in nb["cells"]:
    if c["cell_type"] != "code": continue
    s = "".join(c["source"]).replace("%pip install -q deepxde", "")
    if "Cell 17" in s: continue
    if "Cell 3 -" in s:
        assert 'RUN = "E2_clamped"' in s and "\ntag = (" in s
        s = s.replace('RUN = "E2_clamped"', "RUN = %r" % preset)
        s = s.replace("\ntag = (", "\nCFG.update(%r)\ntag = (" % over)
    src.append(s)
g = {"__name__": "__main__"}
exec(compile("\n\n".join(src), "notebook", "exec"), g)
print("RUN FINISHED", json.dumps(g["metrics"], default=float))
