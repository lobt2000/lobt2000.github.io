"""ATS CV tailored for FUIB Middle Frontend Developer (Angular)."""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import Pt, Inches, RGBColor

OUT = Path(__file__).with_name("Bohdan_Kolodii_Middle_Frontend_Angular_FUIB.docx")


def set_run_font(run, size=11, bold=False, color=None):
    run.font.name = "Calibri"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    run.font.size = Pt(size)
    run.bold = bold
    if color:
        run.font.color.rgb = color


def add_horizontal_line(paragraph):
    p = paragraph._p
    pPr = p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "666666")
    pBdr.append(bottom)
    pPr.append(pBdr)


def heading(doc, text, size=12):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(3)
    run = p.add_run(text.upper())
    set_run_font(run, size=size, bold=True, color=RGBColor(0x1A, 0x1A, 0x1A))
    add_horizontal_line(p)


def body(doc, text, size=10.5, space_after=3, bold=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.05
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold)
    return p


def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.05
    if p.runs:
        p.runs[0].text = text
        set_run_font(p.runs[0], size=10)
    else:
        run = p.add_run(text)
        set_run_font(run, size=10)


def skill_line(doc, label, value):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.05
    r1 = p.add_run(label)
    set_run_font(r1, size=10, bold=True)
    r2 = p.add_run(value)
    set_run_font(r2, size=10)


def main():
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.55)
        section.bottom_margin = Inches(0.55)
        section.left_margin = Inches(0.65)
        section.right_margin = Inches(0.65)

    name = doc.add_paragraph()
    name.alignment = WD_ALIGN_PARAGRAPH.CENTER
    name.paragraph_format.space_after = Pt(1)
    set_run_font(name.add_run("Bohdan Kolodii"), size=18, bold=True)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(3)
    set_run_font(
        title.add_run("Middle Frontend Developer (Angular)"),
        size=11.5,
        bold=True,
        color=RGBColor(0x33, 0x33, 0x33),
    )

    contact = doc.add_paragraph()
    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    contact.paragraph_format.space_after = Pt(1)
    set_run_font(
        contact.add_run(
            "Lviv, Ukraine | Open to Remote | bkolodiy20013@gmail.com | +38 097 130 2656"
        ),
        size=9.5,
    )

    links = doc.add_paragraph()
    links.alignment = WD_ALIGN_PARAGRAPH.CENTER
    links.paragraph_format.space_after = Pt(4)
    set_run_font(
        links.add_run(
            "LinkedIn: linkedin.com/in/bohdan-kolodiy-2907011b4 | "
            "GitHub: github.com/lobt2000 | Portfolio: lobt2000.github.io"
        ),
        size=9.5,
    )

    heading(doc, "Professional Summary")
    body(
        doc,
        "Middle Frontend Developer with 5+ years of commercial experience building "
        "large-scale Angular applications in TypeScript. Strong hands-on background with "
        "Angular Material, RxJS / reactive programming, HTML5, CSS3/LESS/SCSS, RESTful JSON "
        "APIs, and WebSockets. Delivers production UI features, troubleshooting and "
        "performance fixes, reusable component architecture, and code reviews in Agile/Scrum "
        "teams with Git and CI/CD. Experience integrating with backend services and "
        "Dockerized delivery; comfortable collaborating with Java/.NET API teams on digital "
        "product interfaces.",
        size=10,
        space_after=4,
    )

    heading(doc, "Skills")
    skill_line(
        doc,
        "Core: ",
        "JavaScript, TypeScript, Angular, Angular Material, RxJS, NgRx, HTML5, CSS3, LESS, SCSS/SASS",
    )
    skill_line(doc, "APIs & Realtime: ", "RESTful JSON APIs, WebSockets, JWT")
    skill_line(
        doc,
        "UI & Architecture: ",
        "Google Material Design concepts, reusable UI components, reactive forms, "
        "performance optimization, code review",
    )
    skill_line(
        doc,
        "Delivery: ",
        "Git, Agile/Scrum, JIRA-style issue tracking, CI/CD (GitHub Actions, Azure DevOps), "
        "Docker, Jasmine, Protractor",
    )
    skill_line(
        doc,
        "Also: ",
        "React, Next.js, Node.js, NestJS, Fastify, PostgreSQL, AWS",
    )

    heading(doc, "Experience")

    body(doc, "Binariks — Lviv, Ukraine | February 2021 – Present", size=10.5, bold=True, space_after=2)

    body(doc, "Middle Frontend Developer | November 2025 – Present", size=10, bold=True, space_after=1)
    for item in [
        "Develop and maintain Angular front-end features for large client products using TypeScript, RxJS, and Angular Material.",
        "Troubleshoot UI issues, review code, and improve architecture/maintainability of front-end modules.",
        "Work in Agile/Scrum delivery with designers, QA, and backend engineers on REST API integrations.",
    ]:
        bullet(doc, item)

    body(doc, "Middle Full-stack Software Engineer | January 2025 – November 2025", size=10, bold=True, space_after=1)
    for item in [
        "Built Angular UIs and integrated RESTful JSON APIs; delivered end-to-end features with Fastify/Node.js where needed.",
        "Solved performance and data-handling issues; contributed React/Next.js modules for reporting/UX.",
        "Participated in code reviews, testing, debugging, and production stability.",
    ]:
        bullet(doc, item)

    body(doc, "Middle Angular Software Engineer | January 2023 – January 2025", size=10, bold=True, space_after=1)
    for item in [
        "Owned Angular feature development on multi-module production apps (Material UI, RxJS, NgRx).",
        "Migrated legacy AngularJS to modern Angular; refactored modules for maintainability and performance.",
        "Wrote unit/integration tests (Jasmine, Protractor); supported CI-oriented delivery with Git.",
    ]:
        bullet(doc, item)

    body(doc, "Junior Angular Software Engineer | August 2021 – January 2023", size=10, bold=True, space_after=1)
    for item in [
        "Implemented Angular UI features and bug fixes on live large-scale client projects.",
        "Used RxJS, Angular Material, and team Git/Agile practices in sprint-based delivery.",
    ]:
        bullet(doc, item)

    body(doc, "Trainee Angular Software Engineer | February 2021 – July 2021", size=10, bold=True, space_after=1)
    for item in [
        "Completed Angular onboarding; contributed UI under senior mentorship within Agile ceremonies.",
    ]:
        bullet(doc, item)

    body(doc, "Botsi (SwyTapp) — Remote | February 2025 – July 2026", size=10.5, bold=True, space_after=2)

    body(doc, "Middle Full-Stack Developer | May 2026 – July 2026", size=10, bold=True, space_after=1)
    for item in [
        "Extended Angular front-end and NestJS REST APIs for monetisation flows (Paywall Builder, pricing, A/B testing).",
        "Integrated JSON APIs and third-party services; worked with analytics/event data for product dashboards.",
    ]:
        bullet(doc, item)

    body(doc, "Senior Frontend Developer | February 2025 – January 2026", size=10, bold=True, space_after=1)
    for item in [
        "Led Angular front-end work on Paywall Builder: architecture of UI flows, troubleshooting, performance optimization.",
        "Reviewed and approved pull requests; collaborated with backend on seamless REST API integration.",
        "Improved load times and UI responsiveness on a production SaaS dashboard.",
    ]:
        bullet(doc, item)

    heading(doc, "Selected Projects (Angular-focused)")

    projects = [
        (
            "Botsi — SaaS Monetization Dashboard | Feb 2025 – Jul 2026",
            "Angular, TypeScript, RxJS, Angular Material, REST APIs, NestJS, PostgreSQL, CI/CD",
            "Large-scale SaaS UI for subscriptions, paywalls, pricing, promotions, analytics, A/B testing, and RBAC. Built configurable UI modules, optimized performance, owned PR reviews.",
        ),
        (
            "Maltzah — CloudCollector (OPS) | Binariks",
            "Angular, RxJS, Angular Material, REST/backend integration, AWS",
            "Complex ops interface for orders, production, payments, roles/permissions, and multi-image configuration; troubleshooting and performance fixes.",
        ),
        (
            "EatStreat — Restaurant Delivery Platform | Binariks",
            "AngularJS → Angular, Ionic, NgRx, REST APIs, Jasmine, Protractor",
            "Large product migration and feature delivery for order processing workflows on tablet clients.",
        ),
        (
            "Medvisit — Healthcare Booking | Binariks",
            "Angular, Angular Material, Bootstrap, REST APIs",
            "Patient-facing flows with reactive forms, validation, auth, visit history, and multilingual UI patterns.",
        ),
        (
            "The Money — Fintech E-Wallet (PDP) | Jun 2024 – Oct 2024",
            "Angular, TypeScript, Node.js, Fastify, PostgreSQL, Docker, WebSockets, JWT",
            "Full-stack fintech UI + APIs for e-wallets, P2P transfers, transaction lifecycle, and realtime chat; Dockerized delivery.",
        ),
    ]
    for title_t, tech, desc in projects:
        body(doc, title_t, size=10, bold=True, space_after=0)
        body(doc, tech, size=9.5, space_after=0)
        body(doc, desc, size=10, space_after=4)

    heading(doc, "Education")
    body(doc, "MSc in Software Engineering — Lviv Polytechnic National University", size=10, space_after=1)
    body(
        doc,
        "BSc in Software Engineering — Lviv Polytechnic National University | Sep 2018 – Jun 2022",
        size=10,
        space_after=1,
    )
    body(doc, "Front-end Developer — LOGOS IT-Academy", size=10, space_after=4)

    heading(doc, "Languages")
    body(
        doc,
        "Ukrainian — Native | English — Upper-Intermediate (B2), written and verbal for distributed Agile teams",
        size=10,
    )

    doc.save(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
