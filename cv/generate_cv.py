"""Generate ATS-friendly single-column DOCX from updated CV (Oct 2026)."""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import Pt, Inches, RGBColor

OUT = Path(__file__).with_name("Bohdan_Kolodii_FrontEnd_FullStack_CV.docx")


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
        set_run_font(p.add_run(text), size=10)


def skill_line(doc, label, value):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.05
    set_run_font(p.add_run(label), size=10, bold=True)
    set_run_font(p.add_run(value), size=10)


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
        title.add_run(
            "Senior Frontend / Full-Stack Engineer · Angular · React · TypeScript · Shopify"
        ),
        size=11,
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
        "Senior Frontend / Full-Stack Engineer with 5+ years of production experience in "
        "TypeScript, Angular, React and Node.js. Currently on WIZDI, turns AI-generated "
        "prototypes into production features, and on CardSnacks ships Shopify merchant Admin "
        "(Polaris), Liquid embeds, webhooks/orders and delivery flows. Ships Expo/React Native "
        "Android apps (AniTube Personal, grocery-cards). Builds LLM tools: Gemini product "
        "matching, multimodal try-on, and structured catalog scrapers. Works AI-native with "
        "Cursor and Claude Code, keeping a per-project LLM wiki as shared context.",
        size=10,
        space_after=4,
    )

    heading(doc, "Skills")
    skill_line(
        doc,
        "AI & LLM: ",
        "Gemini API, prompt engineering, structured JSON output, multimodal image generation, "
        "Cursor, Claude Code, LLM wiki / agent context",
    )
    skill_line(
        doc,
        "Languages: ",
        "TypeScript, JavaScript, HTML5, CSS3, SCSS/SASS/LESS, Python (basic), C# (basic)",
    )
    skill_line(
        doc,
        "Front-End: ",
        "Angular, React, React Native, Expo, Next.js, Remix, Ionic, RxJS, NgRx, Redux/RTK, "
        "Angular Material, MUI, Polaris, Bootstrap",
    )
    skill_line(
        doc,
        "Back-End: ",
        "Node.js, NestJS, Fastify, Express, REST, WebSockets, JWT, Firebase, Medusa, "
        "Shopify (Admin GraphQL, Liquid, webhooks), Stripe",
    )
    skill_line(
        doc,
        "Data: ",
        "PostgreSQL, MongoDB, MySQL, SQL Server, Redis, ClickHouse, Supabase, Prisma, TypeORM",
    )
    skill_line(
        doc,
        "Delivery: ",
        "Git, Docker, GitHub Actions, Azure DevOps, AWS, CI/CD, Jasmine, Protractor",
    )

    heading(doc, "Experience")

    body(doc, "Binariks — Lviv, Ukraine · Remote | February 2021 – Present", size=10.5, bold=True, space_after=2)

    body(doc, "Senior Frontend Developer | Full-time | August 2026 – Present", size=10, bold=True, space_after=1)
    for item in [
        "WIZDI: take AI-generated features (Cursor, Claude) to production — structure, types, error handling, APIs, auth, roles and database.",
        "Bridge AI-generated prototypes into a stable product used by non-technical people.",
        "Shopify / CardSnacks: merchant Admin (Polaris), Liquid embeds, webhooks/orders, delivery flows (email/SMS/QR), dual-env deploys.",
        "Maintain a per-project LLM wiki so AI agents and teammates share the same context.",
    ]:
        bullet(doc, item)

    body(doc, "Middle Frontend Developer | Full-time | November 2025 – July 2026", size=10, bold=True, space_after=1)
    for item in [
        "Co-developed a custom Angular framework that renders interfaces dynamically from API-provided JSON.",
        "Built reusable component libraries and set up CI/CD in Azure DevOps independently.",
        "Implemented features from prototypes AI-first with Cursor; led two support projects with direct client communication.",
        "Wrote detailed tickets for front-end and back-end teams to speed up delivery.",
    ]:
        bullet(doc, item)

    body(doc, "Middle Full-Stack Software Engineer | Contract | January 2025 – November 2025", size=10, bold=True, space_after=1)
    for item in [
        "GHOUSE: React/Next.js/MUI front end for catalogues, interactive customization and real-time cost calculation.",
        "Integrated Medusa commerce workflows and Supabase auth/data with Prisma.",
    ]:
        bullet(doc, item)

    body(doc, "Trainee → Junior → Middle Angular Software Engineer | February 2021 – January 2025", size=10, bold=True, space_after=1)
    for item in [
        "Built and maintained production Angular/React apps across healthcare, delivery and manufacturing.",
        "Migrated AngularJS to Angular (EatStreat); delivered booking flows, admin panels and API integrations.",
        "Wrote Jasmine/Protractor tests and supported live production releases.",
    ]:
        bullet(doc, item)

    body(doc, "Botsi (SwytApp) — Remote | February 2025 – August 2026", size=10.5, bold=True, space_after=2)

    body(doc, "Middle Full-Stack Developer | Contract | March 2026 – August 2026", size=10, bold=True, space_after=1)
    for item in [
        "End-to-end Paywall Builder features across Angular and NestJS: UI, REST APIs, PostgreSQL/TypeORM.",
        "Built products/placements, A/B testing and AI pricing configuration; ClickHouse-backed analytics.",
        "Integrated Stripe, App Store / Google Play billing and analytics/MMP providers.",
    ]:
        bullet(doc, item)

    body(doc, "Senior Frontend Developer | Full-time | February 2025 – January 2026", size=10, bold=True, space_after=1)
    for item in [
        "Extended Paywall Builder for flexible monetization configuration (Angular, TypeScript, RxJS).",
        "Worked with product/backend on conversion, revenue and A/B experiments; fixed UI performance bottlenecks.",
        "Reviewed and approved pull requests against Angular best practices.",
    ]:
        bullet(doc, item)

    heading(doc, "Mobile Projects")
    body(doc, "AniTube Personal — Anime Tracker (Android)", size=10, bold=True, space_after=0)
    body(doc, "Expo · React Native · TypeScript · SQLite · WebView · Notifications", size=9.5, space_after=1)
    body(
        doc,
        "Sideload Expo app for anitube.in.ua: ongoing tracking, NEW badges, local notifications, "
        "WebView watch, history and simple recommendations.",
        size=10,
        space_after=3,
    )
    body(doc, "grocery-cards — Silpo / ATB Loyalty Wallet (Android)", size=10, bold=True, space_after=0)
    body(doc, "Expo · React Native · TypeScript · SQLite · SecureStore · OAuth PKCE · QR/barcode", size=9.5, space_after=1)
    body(
        doc,
        "Checkout wallet with Silpo/ATB loyalty codes at the till, Silpo OAuth card payload, "
        "ATB paste-for-now, and SQLite ready for purchase-history sync.",
        size=10,
        space_after=4,
    )

    heading(doc, "AI Projects")
    body(doc, "ua-pricewatch — Cross-Site Product Matching", size=10, bold=True, space_after=0)
    body(doc, "Gemini API · TypeScript · Prompt engineering · Structured JSON", size=9.5, space_after=1)
    body(
        doc,
        "Paste a product link from a Ukrainian electronics store and find the same product on other stores to compare prices. Uses Gemini to match messy titles across stores.",
        size=10,
        space_after=3,
    )
    body(doc, "club4catalog — Subscription Catalog Scraper", size=10, bold=True, space_after=0)
    body(doc, "Python · Playwright · CDP · CSV export", size=9.5, space_after=1)
    body(
        doc,
        "Scrape and normalize Club 4 Paws subscription-eligible products into structured CSV; CDP Chrome sessions for Cloudflare.",
        size=10,
        space_after=3,
    )
    body(doc, "Virtual Try-On — Multimodal Image Pipeline", size=10, bold=True, space_after=0)
    body(doc, "Multimodal image generation · TypeScript", size=9.5, space_after=1)
    body(
        doc,
        "Upload a photo of yourself and a garment; generates an image of you wearing it. Built full flow: upload, model request, result display.",
        size=10,
        space_after=4,
    )

    heading(doc, "Selected Projects")
    projects = [
        (
            "WIZDI — Interactive Learning Platform | Jul 2026 – Present",
            "Angular, ASP.NET Core, EF Core, .NET, SQL Server, MongoDB, Redis, Node.js, xAPI, LRS, SOA",
            "Interactive learning for teachers/students (Israel): hybrid activities, iframe integrations, roles/permissions. "
            "Currently turn AI-generated prototypes from a vibe-coding client into production features "
            "(structure, types, error handling, APIs, auth, roles, DB) and keep a per-project LLM wiki.",
        ),
        (
            "CardSnacks — Shopify Commerce App | Sep 2026 – Present",
            "Remix, React, Shopify Admin GraphQL, Polaris, Liquid",
            "Merchant Admin, Liquid embeds, webhooks/orders, QR/email/SMS delivery, prod vs staging deploys.",
        ),
        (
            "Botsi — SaaS Monetization | Feb 2025 – Aug 2026",
            "Angular, NestJS, TypeORM, PostgreSQL, ClickHouse, Stripe",
            "Paywall Builder, A/B testing, billing integrations and RBAC.",
        ),
        (
            "GHOUSE — Construction Config / Commerce | Jan 2025 – Nov 2025",
            "React, Next.js, Prisma, Medusa, Supabase",
            "Catalogues, interactive customization and real-time cost calculation; Medusa + Supabase.",
        ),
        (
            "The Money — Fintech | Jun 2024 – Oct 2024",
            "Node.js, Fastify, TypeScript, Angular, PostgreSQL, Docker, JWT",
            "E-wallet and P2P transfers end to end: registration, frozen-funds transfers, chat, schema and Dockerized CI.",
        ),
        (
            "EatStreat — Restaurant Delivery | Binariks",
            "AngularJS → Angular, Ionic, NgRx, AWS",
            "iPad ordering platform; migrated legacy AngularJS features to Angular.",
        ),
    ]
    for title_t, tech, desc in projects:
        body(doc, title_t, size=10, bold=True, space_after=0)
        body(doc, tech, size=9.5, space_after=0)
        body(doc, desc, size=10, space_after=3)

    heading(doc, "Education")
    body(doc, "MSc in Computer Engineering — Lviv Polytechnic National University | Sep 2022 – Dec 2023", size=10, space_after=1)
    body(doc, "BSc in Computer Engineering — Lviv Polytechnic National University | Sep 2018 – Jun 2022", size=10, space_after=4)

    heading(doc, "Languages")
    body(doc, "Ukrainian — Native | English — Upper-Intermediate (B2)", size=10)

    doc.save(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
