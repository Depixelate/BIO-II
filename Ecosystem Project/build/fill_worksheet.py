import copy, sys
import docx
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import Pt
sys.path.insert(0, sys.argv[3])
from worksheet_answers import ANSWERS, SOURCES

src, out = sys.argv[1], sys.argv[2]
d = docx.Document(src)
body = d.element.body
ph = [p for p in body.iter(qn('w:p'))
      if ''.join(t.text or '' for t in p.iter(qn('w:t'))).strip() == 'Type here.']
assert len(ph) == len(ANSWERS) == 23, (len(ph), len(ANSWERS))

def run(text, bold):
    r = OxmlElement('w:r')
    rpr = OxmlElement('w:rPr')
    f = OxmlElement('w:rFonts')
    for a in ('ascii', 'eastAsia', 'hAnsi', 'cs'):
        f.set(qn('w:' + a), 'Times New Roman')
    rpr.append(f)
    if bold:
        rpr.append(OxmlElement('w:b'))
    for tag in ('w:sz', 'w:szCs'):
        e = OxmlElement(tag); e.set(qn('w:val'), '22'); rpr.append(e)
    r.append(rpr)
    t = OxmlElement('w:t'); t.set(qn('xml:space'), 'preserve'); t.text = text
    r.append(t)
    return r

for p, items in zip(ph, ANSWERS):
    ppr = copy.deepcopy(p.find(qn('w:pPr')))
    for e in ppr.findall(qn('w:outlineLvl')):
        ppr.remove(e)
    prp = ppr.find(qn('w:rPr'))
    if prp is not None:
        for tag in ('w:i', 'w:iCs', 'w:color'):
            for e in prp.findall(qn(tag)):
                prp.remove(e)
    for lead, text in items:
        np_ = OxmlElement('w:p')
        np_.append(copy.deepcopy(ppr))
        if lead:
            np_.append(run(lead, True))
        if text:
            np_.append(run(text, False))
        p.addprevious(np_)
    p.getparent().remove(p)

h = d.add_paragraph()
r = h.add_run('Sources used'); r.bold = True; r.font.size = Pt(12); r.font.name = 'Times New Roman'
for s in SOURCES:
    q = d.add_paragraph()
    q.paragraph_format.left_indent = Pt(36); q.paragraph_format.first_line_indent = Pt(-36)
    rr = q.add_run(s); rr.font.size = Pt(11); rr.font.name = 'Times New Roman'
d.save(out)
left = sum(1 for p in docx.Document(out).element.body.iter(qn('w:p'))
           if 'Type here' in ''.join(t.text or '' for t in p.iter(qn('w:t'))))
print('saved; remaining "Type here":', left)
