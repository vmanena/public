from docx import Document
from docx.shared import Mm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
import re
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import sys

doc = Document(sys.argv[1])
accent = RGBColor.from_string("007C83")
for section in doc.sections:
    section.page_width = Mm(210)
    section.page_height = Mm(297)
    section.top_margin = section.bottom_margin = Mm(18)
    section.left_margin = section.right_margin = Mm(19)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    footer.add_run("Václav Maněna / ")
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    footer._p.append(field)
for name, size, color, bold, before, after in [
    ("Normal", 11, RGBColor.from_string("222222"), False, 0, 5),
    ("Body Text", 11, RGBColor.from_string("222222"), False, 0, 5),
    ("First Paragraph", 11, RGBColor.from_string("222222"), False, 0, 5),
    ("Title", 28, RGBColor.from_string("000000"), True, 0, 2),
    ("Subtitle", 13, accent, True, 0, 8),
    ("Heading 2", 15, accent, True, 10, 4),
    ("Heading 3", 12, RGBColor.from_string("222222"), True, 5, 2),
    ("Footer", 9, RGBColor.from_string("666666"), False, 0, 0),
]:
    if name not in doc.styles:
        continue
    style = doc.styles[name]
    style.font.name = "Carlito"
    style.font.size = Pt(size)
    style.font.color.rgb = color
    style.font.bold = bold
    style.paragraph_format.space_before = Pt(before)
    style.paragraph_format.space_after = Pt(after)
    style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    style.paragraph_format.line_spacing = 1.15
    if name.startswith("Heading"):
        style.paragraph_format.keep_with_next = True
if "Hyperlink" in doc.styles:
    doc.styles["Hyperlink"].font.color.rgb = accent
def bottom_border(p):
    props = p._p.get_or_add_pPr()
    borders = props.find(qn("w:pBdr"))
    if borders is None:
        borders = OxmlElement("w:pBdr")
        props.append(borders)
    bottom = OxmlElement("w:bottom")
    for key, value in {"val": "single", "sz": "4", "space": "4", "color": "B5D5D7"}.items():
        bottom.set(qn("w:" + key), value)
    borders.append(bottom)

for p in doc.paragraphs:
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    if p.style.name in ("Title", "Subtitle"):
        for run in p.runs:
            run.font.name = "Carlito"
            spacing = run._r.get_or_add_rPr().find(qn("w:spacing"))
            if spacing is not None:
                spacing.getparent().remove(spacing)
    if p.style.name == "Heading 2":
        bottom_border(p)
    if p.text.startswith("Hradec Králové"):
        bottom_border(p)
        p.paragraph_format.space_after = Pt(10)
        for run in p.runs:
            run.font.size = Pt(10.3)
            run.font.color.rgb = RGBColor.from_string("475761")
    if p.style.name == "Heading 3":
        match = re.search(r"\\s+(\\d{4}–(?:\\d{4}|dosud))$", p.text)
        if match:
            name = p.text[:match.start()]
            date = match.group(1)
            p.clear()
            p.paragraph_format.tab_stops.add_tab_stop(Mm(172), WD_TAB_ALIGNMENT.RIGHT)
            p.add_run(name)
            run = p.add_run("\\t" + date)
            run.bold = False
            run.font.size = Pt(10.8)
            run.font.color.rgb = RGBColor.from_string("475761")
    if p.style.name == "Heading 2" and p.text.strip() == "Dřívější praxe":
        p.paragraph_format.page_break_before = True
doc.save(sys.argv[1])
