from docx import Document
from docx.shared import Mm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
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
    footer.add_run("Václav Maněna  ·  ")
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    footer._p.append(field)
for name, size, color, bold, before, after in [
    ("Normal", 11, RGBColor.from_string("222222"), False, 0, 5),
    ("Body Text", 11, RGBColor.from_string("222222"), False, 0, 5),
    ("First Paragraph", 11, RGBColor.from_string("222222"), False, 0, 5),
    ("Title", 24, RGBColor.from_string("18232B"), True, 0, 5),
    ("Subtitle", 13, accent, False, 0, 10),
    ("Heading 2", 15, accent, True, 10, 4),
    ("Heading 3", 11, RGBColor.from_string("222222"), True, 5, 2),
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
    style.paragraph_format.line_spacing = 1.05
    if name.startswith("Heading"):
        style.paragraph_format.keep_with_next = True
if "Hyperlink" in doc.styles:
    doc.styles["Hyperlink"].font.color.rgb = accent
for p in doc.paragraphs:
    if p.style.name == "Heading 2" and p.text.strip() == "Dřívější praxe":
        p.paragraph_format.page_break_before = True
doc.save(sys.argv[1])
