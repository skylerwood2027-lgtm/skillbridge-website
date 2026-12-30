# /// script
# requires-python = ">=3.11"
# dependencies = ["python-docx==1.2.0"]
# ///
"""Builds the filled-in example resume. Page 1 is a resume for a made-up junior who
has never had a formal job, in the same layout as the 10/10 template. Page 2 shows how
three of the bullets were written. Change it here, then re-run:

    uv run scripts/build-high-school-resume-example.py
"""

import importlib.util
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.shared import Inches, Pt

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("tpl", HERE / "build-high-school-resume-template.py")
t = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t)

OUTPUT = HERE.parent / "public" / "resources" / "skillbridge-high-school-resume-example.docx"
CENTER = WD_ALIGN_PARAGRAPH.CENTER


def bullets(*lines):
    return [(line, False) for line in lines]


def note(doc, text, before=0, bold=False, italic=False, size=t.SIZE):
    p = t.para(doc, before=before, after=2)
    t.run(p, text, bold=bold, italic=italic, size=size)


def build():
    doc = Document()
    s = doc.sections[0]
    s.page_width, s.page_height = Inches(t.PAGE_W), Inches(11)
    s.left_margin = s.right_margin = Inches(t.MARGIN_X)
    s.top_margin = s.bottom_margin = Inches(0.55)
    normal = doc.styles["Normal"]
    normal.font.name, normal.font.size = t.FONT, Pt(t.SIZE)
    normal.element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), t.FONT)

    t.run(t.para(doc, CENTER, after=4), "Maya Torres", size=20)
    t.run(t.para(doc, CENTER, after=2), "Sacramento, CA | 555.010.0142 | maya.torres@example.com")

    t.heading(doc, "EDUCATION")
    t.two_sided(doc, "LINCOLN HIGH SCHOOL", "Sacramento, CA", bold=True)
    t.two_sided(doc, "High School Diploma", "Expected June 2028", italic=True)
    t.labeled(doc, [("GPA: ", True), ("3.6 / 4.0 Unweighted", False)])
    t.labeled(doc, [("Relevant Coursework: ", True), ("AP Statistics, Graphic Design, Spanish 3", False)])

    t.heading(doc, "WORK EXPERIENCE")
    t.entry(doc, "SELF-EMPLOYED", "Sacramento, CA", "Babysitter", "September 2025 – Present", bullets(
        "Watch three kids ages 4 to 9 about six hours a week, including school pickup, dinner and homework",
        "Picked up a second family in January 2026 after the first one recommended me",
    ), before=0)

    t.heading(doc, "PROJECTS")
    t.entry(doc, "SCHOOL LUNCH SURVEY", "Lincoln High School", "AP Statistics Class Project", "October 2026 – November 2026", bullets(
        "Surveyed 112 students about why they skip school lunch and organized the answers in Google Sheets",
        "Found that 6 in 10 students who skip lunch do it because of the line, and showed the charts to our assistant principal",
    ), before=0)
    t.entry(doc, "BIRTHDAY CARD SHOP", "Online", "Personal Project", "March 2026 – July 2026", bullets(
        "Designed 8 birthday cards in Canva and sold 23 of them to family friends and neighbors",
    ))

    t.heading(doc, "EXTRACURRICULARS & LEADERSHIP")
    t.entry(doc, "KEY CLUB", "Lincoln High School", "Member", "September 2025 – Present", bullets(
        "Made the flyers and Instagram posts for our November food drive, which brought in 640 cans",
        "Ran the sign-in table at five volunteer events",
    ), before=0)
    t.entry(doc, "CROSS COUNTRY", "Lincoln High School", "JV Runner", "August 2025 – Present", bullets(
        "Practice five days a week and cut my 5K time from 27:10 to 24:35",
    ))

    t.heading(doc, "SKILLS, CERTIFICATIONS & INTERESTS")
    t.labeled(doc, [("Skills: ", True), ("Google Sheets, Canva, Spanish (Conversational)", False)])
    t.labeled(doc, [("Certifications: ", True), ("Graphic Design Essentials (Canva), Critical Thinking in the AI Era (HP LIFE)", False)])
    t.labeled(doc, [("Interests: ", True), ("Fixing up old bikes, baking my grandma’s conchas", False)])

    t.para(doc).add_run().add_break(WD_BREAK.PAGE)
    t.run(t.para(doc, after=4), "How this resume was written", size=16, bold=True)
    note(doc, "Maya is made up. She’s a junior who has never had a formal job, and she still has plenty to put on her resume. "
              "Don’t copy her numbers. Use your own, and if you don’t know one, leave it out.")

    t.heading(doc, "THREE OF HER BULLETS, BEFORE AND AFTER")
    for before, after, why in [
        ("Helped with the food drive.",
         "Made the flyers and Instagram posts for our November food drive, which brought in 640 cans.",
         "It says which part she did. The cans were the club’s result, so she wrote “our food drive.”"),
        ("Babysat for families.",
         "Watch three kids ages 4 to 9 about six hours a week, including school pickup, dinner and homework.",
         "You can picture the job, and it shows people trust her every week."),
        ("Did a statistics project.",
         "Surveyed 112 students about why they skip school lunch and organized the answers in Google Sheets.",
         "A class project counts. She labeled it as a class project so nobody thinks it was a job."),
    ]:
        p = t.para(doc, before=7)
        t.run(p, "Before: ", bold=True)
        t.run(p, before)
        p = t.para(doc)
        t.run(p, "After: ", bold=True)
        t.run(p, after)
        note(doc, why, italic=True)

    t.heading(doc, "WRITE YOURS")
    for line in (
        "Open the 10/10 template from joinskillbridge.com/resources in Word or Google Docs.",
        "Write down everything you’ve done since 9th grade: classes, clubs, sports, babysitting, helping at home. Pick the best five or six.",
        "For each one, write what you did and how much or how many. Delete any section you can’t fill.",
        "Download it as a PDF and name it First_Last_Resume.pdf.",
    ):
        p = doc.add_paragraph(style="List Number")
        p.paragraph_format.space_after = Pt(2)
        t.run(p, line)

    t.run(t.para(doc, CENTER, before=16), "Example resume by SkillBridge (joinskillbridge.com)", italic=True, size=9.5)

    core = doc.core_properties
    core.title = "SkillBridge High School Resume Example"
    core.subject = "A filled-in example resume for a high school student with no formal job"
    core.author = "SkillBridge"
    core.keywords = "high school resume example, student resume, no experience resume, SkillBridge"
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    build()
