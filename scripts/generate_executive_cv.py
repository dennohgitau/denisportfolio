#!/usr/bin/env python3
"""Generate Denis Gitau Executive CV — Head of IT positioning, portfolio-backed."""

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT_DOCX = "/home/bugitau/Projects/denisportfolio/Denis_Gitau_Executive_CV.docx"


def set_narrow_margins(doc):
    for section in doc.sections:
        section.top_margin = Inches(0.5)
        section.bottom_margin = Inches(0.5)
        section.left_margin = Inches(0.6)
        section.right_margin = Inches(0.6)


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


def add_bullets(doc, items, size=9):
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
    r2.font.size = Pt(9)
    r2.italic = True
    p.paragraph_format.space_after = Pt(2)
    add_bullets(doc, bullets)


def add_skill_row(doc, label, value):
    p = doc.add_paragraph()
    r1 = p.add_run(f"{label}: ")
    r1.bold = True
    r1.font.size = Pt(9)
    r2 = p.add_run(value)
    r2.font.size = Pt(9)
    p.paragraph_format.space_after = Pt(1)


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
        "Head of IT  ·  Digital Platforms  ·  Cloud, DevOps & Operational Resilience"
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

    add_heading(doc, "Executive Summary")
    summary = doc.add_paragraph(
        "Head of IT and technology leader with progressive ownership across software engineering, "
        "platform reliability, cybersecurity, and digital transformation in regulated insurance. "
        "Promoted from Lead Development & Innovation to Head of IT after delivering enterprise-grade "
        "digital motor platforms, payment rails, hybrid infrastructure modernisation, and measurable "
        "resilience outcomes. Combines multi-year technology roadmap accountability with hands-on "
        "depth in APIs, CI/CD, containers, AWS, VMware, and FortiGate-led security. Proven at aligning "
        "IT investment to underwriting, distribution, claims, and finance outcomes while governing "
        "secure, commercially enabling delivery. Trajectory: Head of Engineering, CTO, or Senior "
        "Technology Director roles in regulated financial services and high-growth platforms."
    )
    for run in summary.runs:
        run.font.size = Pt(9.5)

    add_heading(doc, "Selected Outcomes")
    add_bullets(
        doc,
        [
            "Promoted to Head of IT (Aug 2026) after shipping regulated digital motor channels, enterprise integrations, and infrastructure hardening.",
            "Sustain 98.3% uptime across hybrid insurance infrastructure with defined RTO/RPO, capacity planning, and FortiGate security controls.",
            "Led Tier III data-centre migration with zero data loss; DR posture targeting ~4-hour RTO and sub–15-minute RPO with tested failover.",
            "Cut ~60% of manual operational load through automation, digital workflows, and IaC-minded change; institutionalised monitoring and runbooks that strengthened MTTR.",
            "Architected idempotent multi-rail payments (M-Pesa STK, bank verification) and async DMVIC issuance protecting government APIs under peak load.",
            "Shipped 10+ projects spanning digital channels, integrations, infrastructure hardening, automation, and platform modernisation.",
            "AWS Solutions Architect Associate · CKA · Docker Certified Associate · PrivacyOps — with live proof at agent.monarchinsurance.co.ke and bima.monarchinsurance.co.ke.",
        ],
    )

    add_heading(doc, "Professional Experience")

    add_role(
        doc,
        "Head of IT",
        "The Monarch Insurance Company, Nairobi",
        "Aug 2026 – Present",
        [
            "Accountable for enterprise technology strategy, digital transformation, platform engineering, cybersecurity, and operational resilience across a regulated insurance estate.",
            "Define and execute multi-year technology roadmaps spanning application modernisation, cloud adoption, data enablement, cybersecurity, and digital distribution capability.",
            "Align IT investment to underwriting, distribution, claims, and finance outcomes while governing secure, reliable, commercially enabling delivery.",
            "Steward digital insurance platforms for motor acquisition and issuance across agents, brokers, and direct customers — controlled release management, high availability, and measurable service outcomes.",
            "Architect and govern full-stack delivery across APIs, payment orchestration, and enterprise integrations — fault tolerance, idempotent processing, auditability, and production-grade financial workflows.",
            "Drive DevOps and platform engineering maturity through CI/CD, containerisation, infrastructure automation, and observability (AWS, Docker, Kubernetes, IaC).",
            "Oversee hybrid infrastructure (VMware ESXi, FortiGate, backups, capacity planning, DR) sustaining 98.3% uptime with defined RTO/RPO posture.",
            "Strengthen cyber risk governance, access management, incident response readiness, and compliance-aligned IT controls; partner with C-level stakeholders and vendors on prioritisation, benefits realisation, and SLA accountability.",
            "Establish delivery standards and cross-functional ways of working that improve predictability and raise engineering quality.",
        ],
    )

    add_role(
        doc,
        "Lead Development & Innovation",
        "The Monarch Insurance Company, Nairobi",
        "Jul 2024 – Aug 2026",
        [
            "Led end-to-end technology execution across digital products, enterprise infrastructure, and security — translating insurance operations into dependable, auditable systems.",
            "Delivered full-stack motor insurance platforms (React, Node/Express, PostgreSQL, Redis/BullMQ) for agent and direct channels with async DMVIC certificate issuance and upstream API protection.",
            "Engineered multi-rail payments: Pesapal v3 M-Pesa STK (callback/polling hardening), Ecobank underwriting verification, GT Bank GAPS for audit-grade history — plus database-level idempotency preventing duplicate issuances.",
            "Built KRA PIN validation microservice and IPRS API gateway for AML/KYC-aligned identity verification during onboarding; integrated Oracle/policy-core systems with digital channels.",
            "Led Tier III colocation migration (zero data loss); engineered DR (vSphere Replication, automated failover/failback, diverse fibre paths, quarterly drills).",
            "Institutionalised FortiGate-centric security, monitoring, runbooks, shell automation, and IaC practices — ~60% reduction in manual operations and material reduction in production incidents.",
            "Optimised VMware utilisation through disciplined capacity planning; mentored engineers and raised delivery standards via code review and documentation.",
        ],
    )

    add_role(
        doc,
        "Full-Stack Developer & Support DevOps Engineer",
        "Freelance / Contract",
        "Dec 2023 – Jul 2024",
        [
            "Delivered production full-stack applications (React, Node.js, Django, Angular) with CI/CD via Jenkins and GitHub Actions.",
            "Deployed containerised workloads on Docker and Kubernetes; leveraged Oracle/PL/SQL and OCI for secure, scalable client hosting.",
            "Maintained documentation and change-control practices across concurrent engagements.",
        ],
    )

    add_role(
        doc,
        "Full-Stack Developer",
        "MFT Fulfillment Centre",
        "Jun 2022 – Dec 2023",
        [
            "Led inventory-system upgrade cutting order fulfilment times by ~25%; improved backup/recovery for business-critical systems.",
            "Shipped ecommerce platforms (Django/Angular/React, PostgreSQL/MongoDB; PayPal/Stripe) with strong authN/authZ and encryption.",
            "Mentored peers through code review and shared release ownership.",
        ],
    )

    add_role(
        doc,
        "Front-End Developer & IT Intern",
        "MFT Fulfillment Centre",
        "Jan 2021 – Jun 2022",
        [
            "Contributed to ~30% page-load improvement, online helpdesk delivery, and cloud data migration improving security and accessibility.",
        ],
    )

    add_role(
        doc,
        "IT Attaché",
        "Kenya Wildlife Service",
        "Jan 2018 – Apr 2018",
        [
            "Implemented wildlife population database improving reporting accuracy; supported network expansion and infrastructure upgrades.",
        ],
    )

    add_heading(doc, "Core Competencies")
    for label, value in [
        (
            "Technology Leadership",
            "Enterprise IT strategy, digital transformation roadmaps, C-level partnership, vendor governance, benefits realisation, SLA accountability",
        ),
        (
            "Platforms & Reliability",
            "AWS, VMware/ESXi, Docker, Kubernetes (CKA), CI/CD (Jenkins, GitLab, GitHub Actions), IaC, observability, HA/DR/BCP, capacity planning",
        ),
        (
            "Software & Integrations",
            "React, Node.js/Express, Python (Django/Flask), PostgreSQL, Redis/BullMQ, REST/SOAP, payment orchestration, Oracle/policy-core integration",
        ),
        (
            "Security & Compliance",
            "FortiGate/network segmentation, access management, incident response readiness, PrivacyOps, AML/KYC controls (IPRS, KRA), auditability",
        ),
        (
            "Data & Intelligence",
            "AWS Glue, Redshift, QuickSight, ETL/analytics paths, automation scripting, AI-assisted operational tooling",
        ),
    ]:
        add_skill_row(doc, label, value)

    add_heading(doc, "Education & Certifications")
    edu = doc.add_paragraph()
    edu.add_run("BSc Computer Technology").bold = True
    edu.add_run(" — Multimedia University of Kenya (2017–2021), Second Class Honours")
    for run in edu.runs:
        run.font.size = Pt(9)

    add_bullets(
        doc,
        [
            "AWS Certified Solutions Architect – Associate",
            "Certified Kubernetes Administrator (CKA)",
            "Docker Certified Associate",
            "DevOps on AWS Specialization (Code/Build/Test, Release/Deploy, Operate/Monitor)",
            "AWS Business Intelligence Engineer Nanodegree — Udacity (2025)",
            "PrivacyOps Certification — Securiti · Azure Fundamentals (AZ-900) · IBM DevOps Professional",
            "ESG Factors certification (2025) · BimaLab Africa Insurtech Summit (2025)",
        ],
        size=9,
    )

    add_heading(doc, "Selected Proof Points")
    proof = doc.add_paragraph(
        "Live production: agent.monarchinsurance.co.ke · bima.monarchinsurance.co.ke · "
        "Portfolio & technical writing: gitauportfolio.vercel.app · "
        "References available on request from senior IT leadership at The Monarch Insurance Company."
    )
    for run in proof.runs:
        run.font.size = Pt(9)

    footer = doc.add_paragraph()
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr = footer.add_run(
        "Denis Gitau Njatha  •  Head of IT  •  Nairobi, Kenya  •  denisgitaustudy@gmail.com  •  +254 746 542 699"
    )
    fr.font.size = Pt(8)
    fr.italic = True

    doc.save(OUT_DOCX)
    print(OUT_DOCX)


if __name__ == "__main__":
    build_cv()
