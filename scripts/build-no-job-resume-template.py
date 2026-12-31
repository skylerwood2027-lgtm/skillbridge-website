# /// script
# requires-python = ">=3.11"
# dependencies = ["python-docx==1.2.0"]
# ///
"""Builds the no-job resume template from the "10/10 Resume with no job" Reel
(keyword RESUME on that Reel). Page 1 is the template, page 2 is the example
shown in the video, word for word. Uses the helpers of the 10/10 template.

    uv run scripts/build-no-job-resume-template.py
"""

import importlib.util
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.shared import Inches, Pt

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("base", HERE / "build-high-school-resume-template.py")
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)
OUTPUT = HERE.parent / "public" / "resources" / "skillbridge-no-job-resume-template.docx"
CENTER = WD_ALIGN_PARAGRAPH.CENTER


def item(doc, name, dates, lines, before=4):
    """One thing you did: its name and dates, then what you did."""
    p = b.para(doc, before=before)
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.tab_stops.add_tab_stop(Inches(b.TEXT_W), b.WD_TAB_ALIGNMENT.RIGHT)
    b.run(p, name, bold=True)
    b.run(p, "\t")
    b.run(p, dates, italic=True)
    for i, text in enumerate(lines):
        q = doc.add_paragraph(style="List Bullet")
        f = q.paragraph_format
        f.left_indent, f.first_line_indent = Inches(0.42), Inches(-0.17)
        f.space_before, f.space_after, f.line_spacing = Pt(1 if i == 0 else 0), Pt(0), 1.0
        b.run(q, text)


def school(doc, name, place, line, dates):
    b.two_sided(doc, name, place, bold=True)
    b.two_sided(doc, line, dates, italic=True)


def build():
    doc = Document()
    s = doc.sections[0]
    s.page_width, s.page_height = Inches(b.PAGE_W), Inches(11)
    s.left_margin = s.right_margin = Inches(b.MARGIN_X)
    s.top_margin = s.bottom_margin = Inches(0.55)
    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size = b.FONT, Pt(b.SIZE)
    normal.element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), b.FONT)

    b.run(b.para(doc, CENTER, after=4), "Your Name", size=20)
    b.run(b.para(doc, CENTER, after=2), "City, ST | 123.456.7890 | your.name@example.com")

    b.heading(doc, "EDUCATION")
    school(doc, "HIGH SCHOOL NAME", "City, ST", "High School Diploma, GPA (only if it helps you)", "Expected June 2028")

    b.heading(doc, "EXPERIENCE")
    item(doc, "BABYSITTING, LAWNS, OR ANYTHING YOU DO FOR PEOPLE", "Month Year – Present", [
        "What you did, how many, and how often (Mowed four lawns every Saturday for two summers)",
    ], before=0)
    item(doc, "YOUR CLUB OR TEAM, Your Role", "Month Year – Present", [
        "Something you did there yourself, with a number (Collect dues from 25 members and run two bake sales a year)",
    ])
    item(doc, "HELPING AT A FAMILY BUSINESS, Helper", "Month Year – Month Year", [
        "Write it like it was a job (Packed about 40 takeout orders every Sunday)",
    ])

    b.heading(doc, "PROJECT")
    item(doc, "SOMETHING YOU STARTED", "Month Year", [
        "What you made or sold, and what happened (Baked and sold 60 cookies to neighbors in one weekend)",
        "Don’t have one? Start one this weekend",
    ], before=0)

    b.heading(doc, "SKILLS AND CERTIFICATES")
    b.labeled(doc, [("Skills: ", True), ("Only what somebody could test you on, like Google Sheets or Spanish", False)])
    b.labeled(doc, [("Certificate: ", True), ("One free certificate and who gave it to you", False)])

    b.run(b.para(doc, CENTER, before=16), "Keep it to one page. Leave off your street address and photo. Delete this note and page 2 before you send it.", italic=True, size=9.5)
    last = b.para(doc, CENTER)
    b.run(last, "Resume template by SkillBridge (joinskillbridge.com)", italic=True, size=9.5)
    last.add_run().add_break(WD_BREAK.PAGE)

    b.run(b.para(doc, CENTER, after=4), "Alex Rivera", size=20)
    b.run(b.para(doc, CENTER, after=2), "San Jose, CA | 408.555.0142 | alex.rivera@example.com")
    b.heading(doc, "EDUCATION")
    school(doc, "LAKESIDE HIGH SCHOOL", "San Jose, CA", "High School Diploma, GPA 3.7", "Expected June 2028")
    b.heading(doc, "EXPERIENCE")
    item(doc, "BABYSITTER", "Sept 2025 – Present", ["Watch two kids every Friday and help with homework"], before=0)
    item(doc, "LAWN MOWING", "June 2025 – Aug 2026", ["Mowed four lawns every Saturday for two summers"])
    item(doc, "DEBATE CLUB, Treasurer", "Sept 2025 – Present", ["Collect dues from 25 members and run two bake sales a year"])
    item(doc, "FAMILY RESTAURANT, Helper", "Summer 2026", ["Packed about 40 takeout orders every Sunday"])
    b.heading(doc, "PROJECT")
    item(doc, "COOKIE SALE", "Nov 2026", ["Baked and sold 60 cookies to neighbors in one weekend"], before=0)
    b.heading(doc, "SKILLS AND CERTIFICATES")
    b.labeled(doc, [("Skills: ", True), ("Google Sheets, Spanish (conversational)", False)])
    b.labeled(doc, [("Certificate: ", True), ("Fundamentals of Digital Marketing, Google", False)])
    b.run(b.para(doc, CENTER, before=16), "This is the example from the video. Alex isn’t a real person.", italic=True, size=9.5)

    core = doc.core_properties
    core.title = "SkillBridge Resume Template for Students With No Job"
    core.author = "SkillBridge"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    build()
