#!/usr/bin/env python3
"""Generate Jubilee JLIL-418 Manager – DevOps tailored CV — honest, portfolio-backed."""

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = (
    "/home/bugitau/Projects/denisportfolio/applications/"
    "JLIL-418-Manager-DevOps/Denis_Gitau_JLIL418_Manager_DevOps_CV.docx"
)


def set_narrow_margins(doc):
    for section in doc.sections:
        section.top_margin = Inches(0.5)
        section.bottom_margin = Inches(0.5)
        section.left_margin = Inches(0.65)
        section.right_margin = Inches(0.65)


def add_horizontal_line(paragraph):
    p = paragraph._p
    p_pr = p.get_or_add_pPr()
    p_bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "1B4F72")
    p_bdr.append(bottom)
    p_pr.append(p_bdr)


def add_heading(doc, text, size=11):
    p = doc.add_paragraph()
    run = p.add_run(text.upper())
    run.bold = True
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor(0x1B, 0x4F, 0x72)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(3)
    add_horizontal_line(p)
    return p


def add_bullets(doc, items, size=9.5):
    for item in items:
        p = doc.add_paragraph(item, style="List Bullet")
        for run in p.runs:
            run.font.size = Pt(size)
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.left_indent = Inches(0.15)


def add_role(doc, title, company, dates, bullets):
    p = doc.add_paragraph()
    r1 = p.add_run(title)
    r1.bold = True
    r1.font.size = Pt(10)
    r2 = p.add_run(f"  |  {company}  |  {dates}")
    r2.font.size = Pt(9.5)
    r2.italic = True
    p.paragraph_format.space_after = Pt(2)
    add_bullets(doc, bullets)


def build_cv():
    doc = Document()
    set_narrow_margins(doc)

    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(9.5)

    name = doc.add_paragraph()
    name.alignment = WD_ALIGN_PARAGRAPH.CENTER
    nr = name.add_run("DENIS GITAU NJATHA")
    nr.bold = True
    nr.font.size = Pt(16)
    nr.font.color.rgb = RGBColor(0x1A, 0x1A, 0x2E)

    headline = doc.add_paragraph()
    headline.alignment = WD_ALIGN_PARAGRAPH.CENTER
    hr = headline.add_run(
        "Head of IT / Manager — DevOps, Cloud Platforms & Operational Resilience"
    )
    hr.bold = True
    hr.font.size = Pt(10.5)
    hr.font.color.rgb = RGBColor(0x1B, 0x4F, 0x72)

    contact = doc.add_paragraph()
    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cr = contact.add_run(
        "+254 746 542 699  •  denisgitaustudy@gmail.com  •  "
        "linkedin.com/in/denis-gitau  •  gitauportfolio.vercel.app  •  Nairobi, Kenya"
    )
    cr.font.size = Pt(9)

    target = doc.add_paragraph()
    target.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tr = target.add_run(
        "Applying for: Manager – DevOps (JLIL 418) — Jubilee Life Insurance Limited"
    )
    tr.italic = True
    tr.font.size = Pt(9)
    tr.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

    add_heading(doc, "Professional Summary")
    summary = doc.add_paragraph(
        "Head of IT with progressive ownership delivering software, cloud infrastructure, and DevOps "
        "capability in regulated financial services. Promoted at The Monarch Insurance Company after "
        "leading digital insurance platforms, CI/CD and automation, infrastructure as code, enterprise "
        "security controls, and disaster recovery — with measurable reliability outcomes (Tier III "
        "migration with zero data loss; DR posture targeting ~4-hour RTO and sub–15-minute RPO; "
        "98.3% hybrid infrastructure uptime). Hands-on across Jenkins, GitLab CI/CD, GitHub Actions, "
        "Docker, Kubernetes (CKA), and AWS (Solutions Architect Associate), paired with "
        "insurance-domain engineering (payments, government registries, policy-core integration). "
        "Partner with C-level and engineering stakeholders to improve release frequency, platform "
        "availability, and operational resilience. Based in Nairobi and ready to implement Group "
        "DevOps strategy under Senior Manager – DevOps at Jubilee."
    )
    for run in summary.runs:
        run.font.size = Pt(9.5)

    add_heading(doc, "Selected Outcomes Aligned to Manager – DevOps")
    add_bullets(
        doc,
        [
            "Designed and operated CI/CD and containerised delivery (Jenkins, GitHub Actions, Docker, Kubernetes) for production insurance and client workloads.",
            "Drove IaC-minded automation and auditable change so infrastructure and deployments stay consistent, secure, and repeatable.",
            "Engineered disaster recovery and high availability for core insurance systems (vSphere Replication, tested failover/failback, diverse fibre paths, quarterly DR drills).",
            "Led Tier III data-centre migration to iColo with zero data loss; reduced infrastructure incidents through monitoring, capacity planning, and runbooks.",
            "Embedded security into delivery: FortiGate-centric network controls, secure payment/issuance controls, and privacy-aware practices (PrivacyOps).",
            "Shipped regulated digital motor channels (agent & direct) with async DMVIC issuance, multi-rail payments, and Oracle/policy-core alignment — proving DevOps supports real business platforms.",
            "Mentored engineers and raised engineering standards via code review, documentation, and continuous-improvement culture across product and operations.",
        ],
    )

    add_heading(doc, "Professional Experience")

    add_role(
        doc,
        "Head of IT",
        "The Monarch Insurance Company, Nairobi",
        "Aug 2026 – Present",
        [
            "Accountable for enterprise technology strategy, platform engineering, cybersecurity, and operational resilience across a regulated insurance estate.",
            "Drive DevOps and platform engineering maturity through CI/CD, containerisation, infrastructure automation, and observability (AWS, Docker, Kubernetes, IaC).",
            "Oversee hybrid infrastructure (VMware ESXi, FortiGate, backups, capacity planning, DR) with defined RTO/RPO — sustaining 98.3% uptime.",
            "Institutionalise monitoring, runbooks, and release discipline that reduce production incidents and strengthen MTTR; partner with C-level stakeholders on SLA and delivery risk.",
            "Govern secure delivery standards across APIs, payment orchestration, and enterprise integrations for commercially enabling insurance platforms.",
        ],
    )

    add_role(
        doc,
        "Lead Development & Innovation",
        "The Monarch Insurance Company, Nairobi",
        "Jul 2024 – Aug 2026",
        [
            "Led technology execution across digital products, enterprise infrastructure, and security — translating insurance operations into dependable, automateable systems.",
            "Owned DevOps-oriented delivery for motor insurance platforms: CI/CD-minded releases, container practices, monitoring/runbooks, and environment consistency for React / Node.js / PostgreSQL / Redis-BullMQ stacks.",
            "Strengthened operational resilience: Tier III colocation migration (zero data loss); DR architecture (~4-hour RTO, sub–15-minute RPO), automated failover, and quarterly DR testing.",
            "Administered and hardened platform foundations (VMware/vSphere, FortiGate segmentation/VPN, capacity planning) to improve availability and reduce major infrastructure incidents.",
            "Advanced Infrastructure as Code and automation so changes are repeatable, reviewable, and aligned to audit/compliance expectations in regulated insurance.",
            "Collaborated with engineering, infrastructure, risk, and business stakeholders on payments, DMVIC issuance, and enterprise Oracle/policy-core integrations without sacrificing release quality.",
            "Documented deployment standards, operational procedures, and technical decisions; mentored teams on cloud, containers, and continuous delivery practices.",
        ],
    )

    add_role(
        doc,
        "Full-Stack Developer & Support DevOps Engineer",
        "Freelance / Contract",
        "Dec 2023 – Jul 2024",
        [
            "Built and maintained CI/CD pipelines (Jenkins, GitHub Actions) and deployed containerised workloads on Docker and Kubernetes.",
            "Supported cloud hosting scenarios (including Oracle Cloud Infrastructure at intermediate level) with secure, scalable configuration patterns.",
            "Delivered production applications while owning build, release, and observable deployment hygiene for clients.",
        ],
    )

    add_role(
        doc,
        "Full-Stack Developer",
        "MFT Fulfillment Centre",
        "Jun 2022 – Dec 2023",
        [
            "Delivered ecommerce and inventory platforms (Django, React, Angular) with PostgreSQL/MongoDB; improved fulfilment times by ~25%.",
            "Implemented backup/recovery improvements and production monitoring support for operational stability.",
            "Practised Agile team delivery, code review, and shared ownership of releases.",
        ],
    )

    add_role(
        doc,
        "Front-End Developer & IT Intern",
        "MFT Fulfillment Centre",
        "Jan 2021 – Jun 2022",
        [
            "Supported cloud migration and performance initiatives (~30% page-load improvement); LAN/WAN and foundational infrastructure exposure.",
        ],
    )

    add_heading(doc, "Technical Skills")
    skills = [
        (
            "CI/CD & Automation",
            "Jenkins, GitLab CI/CD, GitHub Actions, AWS-native delivery patterns, release automation, environment consistency",
        ),
        (
            "Cloud & Platforms",
            "AWS (EC2, S3, RDS, Lambda, Glue, Redshift, CloudFormation/VPC patterns), Azure fundamentals, OCI (intermediate), VMware/vSphere",
        ),
        (
            "Containers & Orchestration",
            "Docker (Certified Associate), Kubernetes (CKA), containerised microservices, OpenShift exposure",
        ),
        (
            "IaC, Reliability & Observability",
            "Infrastructure as Code practices, monitoring/logging/alerting, runbooks, capacity planning, HA/DR/BCP, incident reduction",
        ),
        (
            "DevSecOps & Governance",
            "Pipeline-aligned security mindset, FortiGate/network segmentation, vulnerability-aware delivery, audit trails, PrivacyOps",
        ),
        (
            "Leadership & Ways of Working",
            "Cross-functional coordination (Eng, Infra, Security, business), mentoring, Agile/Scrum, documentation & standards, continuous improvement",
        ),
    ]
    for label, value in skills:
        p = doc.add_paragraph()
        r1 = p.add_run(f"{label}: ")
        r1.bold = True
        r1.font.size = Pt(9.5)
        r2 = p.add_run(value)
        r2.font.size = Pt(9.5)
        p.paragraph_format.space_after = Pt(1)

    add_heading(doc, "Education & Certifications")
    edu = doc.add_paragraph()
    edu.add_run("BSc Computer Technology").bold = True
    edu.add_run(
        " — Multimedia University of Kenya (2017–2021), Second Class Honours"
    )
    for run in edu.runs:
        run.font.size = Pt(9.5)

    certs = [
        "AWS Certified Solutions Architect – Associate",
        "Certified Kubernetes Administrator (CKA)",
        "Docker Certified Associate",
        "DevOps on AWS Specialization (Code/Build/Test, Release/Deploy, Operate/Monitor)",
        "IBM DevOps Professional • Azure Fundamentals (AZ-900)",
        "AWS Business Intelligence Engineer Nanodegree — Udacity (2025)",
        "PrivacyOps Certification — Securiti",
    ]
    add_bullets(doc, certs, size=9)

    add_heading(doc, "Why Jubilee Life Insurance (JLIL 418)")
    why = doc.add_paragraph(
        "I already deliver DevOps outcomes inside a Kenya insurance context: automation, "
        "CI/CD, cloud/container platforms, security-aware release practices, and tested "
        "disaster recovery for systems that move real customer and regulatory workflows. "
        "I am ready to implement Jubilee’s Group DevOps strategy — improving pipeline "
        "reliability, platform availability, and secure continuous delivery — in close "
        "partnership with Software Engineering, Infrastructure, Information Security, "
        "and Architecture under the Senior Manager – DevOps."
    )
    for run in why.runs:
        run.font.size = Pt(9.5)

    doc.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build_cv()
