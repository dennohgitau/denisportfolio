#!/usr/bin/env python3
"""Generate CIC Insurance Senior Software Engineer tailored CV — honest, portfolio-backed."""

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


def set_narrow_margins(doc):
    for section in doc.sections:
        section.top_margin = Inches(0.55)
        section.bottom_margin = Inches(0.55)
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
    bottom.set(qn("w:color"), "2E5EAA")
    p_bdr.append(bottom)
    p_pr.append(p_bdr)


def add_heading(doc, text, size=11):
    p = doc.add_paragraph()
    run = p.add_run(text.upper())
    run.bold = True
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor(0x2E, 0x5E, 0xAA)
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
        "Senior Software Engineer | Backend APIs, Microservices & Enterprise Integration"
    )
    hr.bold = True
    hr.font.size = Pt(10.5)
    hr.font.color.rgb = RGBColor(0x2E, 0x5E, 0xAA)

    contact = doc.add_paragraph()
    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cr = contact.add_run(
        "+254 746 542 699  •  denisgitaustudy@gmail.com  •  "
        "linkedin.com/in/denis-gitau  •  gitauportfolio.vercel.app  •  Nairobi, Kenya"
    )
    cr.font.size = Pt(9)

    target = doc.add_paragraph()
    target.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tr = target.add_run("Applying for: Senior Software Engineer — CIC Insurance Group")
    tr.italic = True
    tr.font.size = Pt(9)
    tr.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

    add_heading(doc, "Professional Summary")
    summary = doc.add_paragraph(
        "Head of IT and backend-focused engineer with progressive ownership building production APIs, "
        "microservices, and enterprise integrations in regulated insurance and fintech. At Monarch Insurance, "
        "promoted to Head of IT after delivering live motor insurance platforms "
        "(agent.monarchinsurance.co.ke, bima.monarchinsurance.co.ke) using Node.js/Express, PostgreSQL, "
        "and Redis/BullMQ — spanning DMVIC certificate issuance, multi-rail M-Pesa and bank payments, "
        "KRA/IPRS identity verification, and Oracle enterprise data. Hands-on across the full backend mandate: "
        "REST and SOAP integrations, API gateway patterns, event-driven workers, database schema design and "
        "idempotency controls, CI/CD, Docker/Kubernetes, and hybrid cloud plus on-premise VMware operations. "
        "Production stack is Node.js and Python (Flask, Django) — not Java — but the architectural work maps "
        "directly to senior backend roles: service decomposition, transactional integrity, observability, "
        "security hardening, and cross-team delivery. Portfolio: gitauportfolio.vercel.app."
    )
    for run in summary.runs:
        run.font.size = Pt(9.5)

    add_heading(doc, "Key Achievements (Portfolio-Verified)")
    add_bullets(
        doc,
        [
            "Shipped live regulated motor insurance channels for agents and direct customers at Monarch Insurance.",
            "Built async DMVIC issuance with BullMQ workers, tunable concurrency, and upstream API protection under peak retail load.",
            "Engineered idempotent payment rails (Pesapal M-Pesa STK, Ecobank verification, GT Bank GAPS) with database-level controls preventing duplicate policy issuance.",
            "Delivered KRA PIN validation microservice (Flask/REST, containerised) abstracting government SOAP behind a clean API.",
            "Built IPRS API gateway normalising national registry SOAP into consistent JSON (Gunicorn, systemd).",
            "Led Tier III data-centre migration to iColo NBO1 with zero data loss; DR architecture targeting ~4-hour RTO and sub-15-minute RPO.",
            "Built AI Job Agent (Python, PostgreSQL, Playwright, AWS) — automated job discovery, fit scoring, and controlled application workflows with daily quotas and kill-switch safety gates.",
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
            "Govern full-stack delivery across APIs, payment orchestration, and enterprise integrations — fault tolerance, idempotency, auditability, and production-grade financial workflows.",
            "Drive DevOps maturity (CI/CD, containers, IaC, observability) and hybrid infrastructure reliability (VMware, FortiGate, DR) sustaining 98.3% uptime.",
            "Partner with C-level stakeholders on prioritisation, benefits realisation, delivery risk, and service-level accountability.",
        ],
    )

    add_role(
        doc,
        "Lead Development & Innovation",
        "The Monarch Insurance Company, Nairobi",
        "Jul 2024 – Aug 2026",
        [
            "Owned backend design and delivery for motor insurance distribution (TPO/TOR): Node.js/Express APIs, PostgreSQL source of truth, Redis/BullMQ async workers.",
            "Integrated DMVIC government certificate issuance, Oracle policy-core data, and internal underwriting systems via REST and legacy enterprise interfaces.",
            "Implemented multi-rail payments — Pesapal v3 M-Pesa STK (callback/polling hardening), Ecobank premium verification, GT Bank GAPS — with reconcilable, auditable financial workflows.",
            "Designed database-level idempotency so duplicate successful payment confirmations cannot authorise multiple issuances.",
            "Architected KRA PIN microservice (Flask, containerised) and IPRS API gateway for AML/KYC compliance during onboarding.",
            "Improved platform reliability through monitoring, runbooks, IaC-minded automation, and capacity planning; engineered DR with vSphere Replication and tested failover.",
            "Deployed and supported systems across on-premise VMware and cloud; established CI/CD and container practices; mentored engineers and led code reviews.",
        ],
    )

    add_role(
        doc,
        "Full-Stack Developer & Support DevOps Engineer",
        "Freelance / Contract",
        "Dec 2023 – Jul 2024",
        [
            "Delivered production backend APIs (Node.js, Django) with PostgreSQL, MySQL, and Oracle/PL/SQL integrations.",
            "Built CI/CD pipelines (Jenkins, GitHub Actions) and deployed containerised workloads on Docker, Kubernetes, and Oracle Cloud Infrastructure.",
            "Optimised database schemas and query performance for high-traffic application layers.",
        ],
    )

    add_role(
        doc,
        "Full-Stack Developer",
        "MFT Fulfillment Centre",
        "Jun 2022 – Dec 2023",
        [
            "Developed ecommerce platforms (Django, React, Angular) with PostgreSQL/MongoDB and PayPal/Stripe payment integrations.",
            "Led inventory system upgrade improving order fulfilment times by ~25%; implemented auth, encryption, and secure transactional controls.",
            "Participated in code reviews and mentored junior developers on engineering standards.",
        ],
    )

    add_role(
        doc,
        "Front-End Developer & IT Intern",
        "MFT Fulfillment Centre",
        "Jan 2021 – Jun 2022",
        [
            "Contributed to ~30% page-load improvement, cloud data migration, and cross-functional delivery lifecycle.",
        ],
    )

    add_heading(doc, "Technical Skills")
    skills = [
        ("Backend & APIs", "Node.js/Express, Python (Flask, Django/DRF), REST API design, SOAP/legacy integration, API gateways, microservice decomposition"),
        ("Data & Persistence", "PostgreSQL, MySQL, Oracle/PL/SQL, MongoDB, Redis — schema design, transactions, indexing, idempotency, query optimisation"),
        ("Messaging & Async", "Redis, BullMQ queue workers, tunable concurrency, upstream throttling, event-driven issuance pipelines"),
        ("DevOps & Platforms", "Docker, Kubernetes, Jenkins, GitLab CI/CD, GitHub Actions, AWS (EC2, S3, RDS, Lambda, Glue, Redshift), Azure, OCI, VMware/vSphere"),
        ("Security & Reliability", "FortiGate/network segmentation, AML/KYC integration controls, monitoring, logging, runbooks, DR/BCP, incident response"),
        ("Ways of Working", "Agile/Scrum, full SDLC ownership, code review, mentoring, cross-functional collaboration with QA, DevOps, and product teams"),
    ]
    for label, value in skills:
        p = doc.add_paragraph()
        r1 = p.add_run(f"{label}: ")
        r1.bold = True
        r1.font.size = Pt(9.5)
        r2 = p.add_run(value)
        r2.font.size = Pt(9.5)
        p.paragraph_format.space_after = Pt(1)

    add_heading(doc, "Selected Portfolio & References")
    portfolio = doc.add_paragraph(
        "Live production: agent.monarchinsurance.co.ke • bima.monarchinsurance.co.ke • "
        "Portfolio: gitauportfolio.vercel.app • "
        "Technical articles: idempotent payment rails, motor insurance architecture, regulated release practices (blog section on portfolio). • "
        "AI Job Agent: Python orchestration, PostgreSQL, Playwright automation, AWS deployment with observability dashboard."
    )
    for run in portfolio.runs:
        run.font.size = Pt(9.5)

    add_heading(doc, "Education & Certifications")
    edu = doc.add_paragraph()
    edu.add_run("BSc Computer Technology").bold = True
    edu.add_run(" — Multimedia University of Kenya (2017–2021), Second Class Honours")
    for run in edu.runs:
        run.font.size = Pt(9.5)

    certs = [
        "AWS DevOps Specialization — Amazon Web Services",
        "Kubernetes & Cloud-Native Essentials — CNCF / Linux Foundation",
        "AWS Business Intelligence Engineer Nanodegree — Udacity (Nov 2025)",
        "PrivacyOps Certification — Securiti Education",
        "Docker Certified Associate • CKA (Kubernetes Administrator) — listed on portfolio",
    ]
    add_bullets(doc, certs, size=9)

    add_heading(doc, "Why CIC Insurance Group")
    why = doc.add_paragraph(
        "Brings hands-on insurance backend delivery in Kenya's regulated market — the same integration "
        "challenges CIC faces: government registries, payment rails, policy-core systems, compliance controls, "
        "and reliable platforms across cloud and on-premise. Ready to contribute backend engineering depth from day one "
        "and grow into any stack the team standardises on."
    )
    for run in why.runs:
        run.font.size = Pt(9.5)

    out = "/home/bugitau/Projects/denisportfolio/Denis_Gitau_CIC_Senior_Software_Engineer_CV.docx"
    doc.save(out)
    print(out)


if __name__ == "__main__":
    build_cv()
