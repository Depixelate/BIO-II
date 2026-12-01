"""Phase 1: pick, duplicate and order the template's own slides; swap the template fonts.
usage: python structure_from_template.py <template.pptx> <work_dir> <skill_scripts_dir> <out.pptx>
"""
import sys, os, re, shutil, subprocess, zipfile

TPL, WORK, SK, OUT = sys.argv[1:5]

# Output order: template slide number for each output slide.
ORDER = [1, 4, 17, 10, 18, 9, 8, 13, 26, 10, 16, 6, 11, 6, 4, 17, 9, 9, 9, 13, 9, 28, 6]

FONT_MAP = {"Kalam": "Cambria", "Merriweather": "Calibri", "Montserrat": "Calibri"}

u = os.path.join(WORK, "u")
shutil.rmtree(u, ignore_errors=True)
zipfile.ZipFile(TPL).extractall(u)

# Duplicate a template slide each time it is used again.
used, files = set(), []
for n in ORDER:
    src = f"slide{n}.xml"
    if n not in used:
        used.add(n); files.append(src); continue
    r = subprocess.run([sys.executable, os.path.join(SK, "add_slide.py"), u, src], capture_output=True, text=True)
    m = re.search(r"(slide\d+\.xml)", r.stdout.split("Created", 1)[-1]) if "Created" in r.stdout else None
    if not m:
        sys.exit("add_slide failed: " + r.stdout + r.stderr)
    files.append(m.group(1))
print("slide files in order:", files)

# Rewrite the slide list in that order; clean.py then drops every unused slide.
pres = os.path.join(u, "ppt", "presentation.xml")
rels = open(os.path.join(u, "ppt", "_rels", "presentation.xml.rels"), encoding="utf8").read()
rid_of = {}
for m in re.finditer(r'<Relationship [^>]*Id="(rId\d+)"[^>]*Target="slides/(slide\d+\.xml)"', rels):
    rid_of[m.group(2)] = m.group(1)
for m in re.finditer(r'<Relationship [^>]*Target="slides/(slide\d+\.xml)"[^>]*Id="(rId\d+)"', rels):
    rid_of[m.group(1)] = m.group(2)
x = open(pres, encoding="utf8").read()
lst = re.search(r"<p:sldIdLst>(.*?)</p:sldIdLst>", x, re.S)
ids = {m.group(2): m.group(0) for m in re.finditer(r'<p:sldId id="(\d+)" r:id="(rId\d+)"/>', lst.group(1))}
new = "".join(ids[rid_of[f]] for f in files)
x = x[:lst.start(1)] + new + x[lst.end(1):]
open(pres, "w", encoding="utf8").write(x)
r = subprocess.run([sys.executable, os.path.join(SK, "clean.py"), u], capture_output=True, text=True)
print(r.stdout[-300:], r.stderr[-300:])

# Swap the template's Google fonts for fonts that ship with Office.
n_sw = 0
for root, _, fs in os.walk(u):
    for f in fs:
        if f.endswith(".xml"):
            p = os.path.join(root, f); s = open(p, encoding="utf8").read(); s0 = s
            for a, b in FONT_MAP.items():
                s = s.replace(f'typeface="{a}"', f'typeface="{b}"')
            # the template's bullet glyph only exists in Merriweather; use a plain bullet
            s = s.replace('buChar char="\u2aa2"', 'buChar char="\u2022"')
            if s != s0:
                open(p, "w", encoding="utf8").write(s); n_sw += 1
print("files with fonts swapped:", n_sw)

if os.path.exists(OUT):
    os.remove(OUT)
subprocess.run(["zip", "-q", "-X", "-r", "-D", os.path.abspath(OUT), "."], cwd=u, check=True)
print("wrote", OUT)
