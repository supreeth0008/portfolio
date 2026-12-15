#!/usr/bin/env python3
"""Build the three one-page A4 resume PDFs for Supreeth Bhat.

Source of truth for wording: resumes/resumes-v2.md (the approved copy).
This script keeps the copy inline so the PDFs regenerate with one command.

Regenerate:
    python3 -m venv .venv
    .venv/bin/pip install reportlab pypdf fonttools
    .venv/bin/python resumes/build_resumes.py

Fonts are not committed as binaries: the first run downloads the pinned Inter
variable font (SIL OFL, see resumes/fonts/OFL.txt) and instantiates the four
static weights into resumes/fonts/. ReportLab embeds a subset of each weight in
the PDFs, so the output is self-contained and text stays selectable.

Outputs (relative to the repository root):
    resumes/supreeth-bhat-cloud-devops.pdf
    resumes/supreeth-bhat-sre.pdf
    resumes/supreeth-bhat-cloud-support.pdf

Layout: A4, 12 mm margins, single page, embedded Inter (OFL, see fonts/OFL.txt),
selectable text, PDF title "Supreeth Bhat — <role>", author "Supreeth Bhat".
If a version overflows a page the script tightens leading and spacing (never
drops below 9.5 pt body text) until it fits.
"""

from __future__ import annotations

import io
import sys
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.platypus import (
    BaseDocTemplate,
    Flowable,
    Frame,
    PageTemplate,
    Paragraph,
    Spacer,
)
from reportlab.lib.styles import ParagraphStyle

HERE = Path(__file__).resolve().parent
FONT_DIR = HERE / "fonts"

INK = HexColor("#0B0F14")
BODY = HexColor("#1F2937")
MUTED = HexColor("#5B6675")
RULE = HexColor("#9AA4B2")
LABEL = HexColor("#111827")

CONTACT = (
    "+91 8310007630",
    "csbhatt719@gmail.com",
    "github.com/supreeth0008",
    "supreeth0008.github.io/portfolio",
    "supreeth0008.github.io/resume.html",
)

EDUCATION = [
    (
        "S-VYASA University, Bengaluru",
        "MCA, Computer Applications · CGPA 8.94/10 (FY1) · 2025–2027",
    ),
    (
        "Sree Siddaganga College of Arts, Science & Commerce, Tumkur",
        "BSc, Physics & Computer Science · CGPA 8.2/10 · 2022–2025",
    ),
]

EXPERIENCE = [
    {
        "title": "Technical Writing Intern",
        "meta": "Selfhost.dev · Remote · Dec 2026 – Present",
        "bullets": [
            "Write product documentation and guides for a managed database "
            "and app hosting platform (PostgreSQL, MySQL, Redis, ClickHouse, "
            "OpenSearch and Kafka on AWS and Google Cloud, 40+ regions, "
            "59 one-click apps).",
            "First piece: a product-docs review and tutorial for the platform.",
        ],
    },
]

RECOGNITION = [
    "Technical Lead, NEXORA TechSprint 2K26 — national-level sprint, 5 challenges, "
    "₹1,00,000+ prize pool, 80+ teams.",
    "Operations Lead, Tech Heist 2026 — ran a five-round university technical "
    "competition end to end.",
    "268 GitHub contributions in the last 12 months.",
]

RESUMES = [
    {
        "role": "Cloud & DevOps Engineer",
        "file": "supreeth-bhat-cloud-devops.pdf",
        "title_line": "Cloud & DevOps Engineer · MCA 2027 · Bengaluru, India · "
        "Available immediately for a 6-month internship or junior role · open to "
        "relocation across India",
        "profile": "Cloud & DevOps engineer (2027 graduate) who has shipped three "
        "systems to running infrastructure, not just to a repo: an autonomous "
        "incident-response control plane with policy-gated self-healing, a GitOps "
        "delivery platform on AWS with canary releases, and a live competition "
        "portal I ran as technical lead for 80+ teams at 320 concurrent users. "
        "Looking for a first role where delivery pipelines, Kubernetes and "
        "monitoring are the day job.",
        "work": [
            {
                "title": "Nexus — Autonomous Infrastructure Control Plane",
                "meta": "Python, FastAPI, Kubernetes, OpenTofu, OPA · 2026",
                "bullets": [
                    "Built an 8-stage incident loop — detect, diagnose, generate "
                    "the IaC fix, validate in shadow, pass an OPA policy gate, "
                    "apply, then confirm recovery — that never closes an incident "
                    "until the fix is re-observed.",
                    "Shipped 4 tagged releases over 95 commits with CI on every "
                    "push, as an 87 MB distroless image with a Helm chart.",
                    "Audited my own build, found 3 demo-only security defaults "
                    "(fallback API key, 0.0.0.0 bind, unverified webhooks), closed "
                    "them and published the postmortem.",
                    "Exposed MTTR and every policy decision as Prometheus metrics, "
                    "with an HMAC-signed audit chain and 120 req/min rate limiting.",
                ],
            },
            {
                "title": "DevOps Infinity — Cloud-Native Delivery Platform",
                "meta": "AWS, Terraform, Civo K3s, ArgoCD, Argo Rollouts · 2026",
                "bullets": [
                    "Provisioned a two-cloud estate — AWS EC2, ECR, VPC, IAM plus "
                    "Civo K3s — 100% in Terraform.",
                    "Built the gated pipeline: SonarCloud quality gate, Trivy scan, "
                    "ECR publish, ArgoCD reconcile, canary 20% → 50% → 100% with "
                    "automatic rollback.",
                    "Instrumented operations end to end: Prometheus remote-write "
                    "into Grafana, OpenTelemetry into Jaeger, Vault secrets, HPA "
                    "autoscaling and LitmusChaos failure injection.",
                ],
            },
            {
                "title": "NEXORA TechSprint 2K26 — Live Competition Portal",
                "meta": "Flask, Gunicorn, SQLite, AWS free tier · 2026",
                "bullets": [
                    "Ran the portal as technical lead for 80+ teams and 320 "
                    "concurrent participants on a single AWS free-tier host.",
                    "Load-tested 910 timed requests at 50 simultaneous "
                    "link-authenticated teams: 0 failures, all scores correct.",
                    "Hardened it for public use: scrypt + TOTP admin auth, session "
                    "binding, proxy-aware rate limiting, hash-chained audit log.",
                ],
            },
            {
                "title": "Secure Webhook Event Engine",
                "meta": "Node.js, Express, HMAC-SHA256 · 2026",
                "bullets": [
                    "HMAC-SHA256 timing-safe verification with an async worker "
                    "pool, bounded retries (30 s → 5 min → 30 min) and a "
                    "dead-letter queue with one-call re-queue.",
                ],
            },
        ],
        "skills": [
            (
                "Cloud & infrastructure",
                "AWS (EC2, ECR, VPC, S3, IAM, CloudWatch) · Kubernetes · K3s · "
                "Docker · Terraform · OpenTofu · Helm · Linux · Bash",
            ),
            (
                "CI/CD & delivery",
                "GitHub Actions · ArgoCD · Argo Rollouts · GitOps · canary "
                "releases · release management",
            ),
            (
                "Observability",
                "Prometheus · Grafana · OpenTelemetry · Jaeger · LitmusChaos · "
                "load testing · MTTR metrics",
            ),
            (
                "Security",
                "OPA · Vault · Trivy · SonarCloud · RBAC · OIDC · rate limiting · "
                "tamper-evident audit logs",
            ),
            (
                "Languages & data",
                "Python · FastAPI · Flask/Gunicorn · Go · Node.js/Express · "
                "TypeScript · PostgreSQL · SQLite",
            ),
        ],
    },
    {
        "role": "Site Reliability Engineer",
        "file": "supreeth-bhat-sre.pdf",
        "title_line": "Site Reliability Engineer · MCA 2027 · Bengaluru, India · "
        "Available immediately for a 6-month internship or junior role · open to "
        "relocation across India",
        "profile": "Site reliability engineer (2027 graduate) who builds the "
        "failure path before the feature: verified recovery, MTTR instrumentation "
        "and policy-gated self-healing in an incident-response control plane, "
        "canary-gated releases with chaos-validated rollback, and a live portal I "
        "kept up under load for 320 concurrent users. Looking for a first SRE or "
        "platform role where incident response and release safety are the job.",
        "work": [
            {
                "title": "NEXORA TechSprint 2K26 — Live Competition Portal",
                "meta": "Flask, Gunicorn, SQLite, AWS free tier · 2026",
                "bullets": [
                    "Ran the portal as technical lead for 80+ teams and 320 "
                    "concurrent participants on a single AWS free-tier host, with "
                    "separate team, organizer and admin surfaces.",
                    "Load-tested before the event at 50 simultaneous "
                    "link-authenticated teams — 910 timed requests, 0 failures, "
                    "every score correct — then held that envelope on the day.",
                    "Hardened the production path: scrypt + TOTP admin auth, "
                    "session binding, proxy-aware rate limiting, hash-chained "
                    "audit log that fails verification if a row is altered.",
                ],
            },
            {
                "title": "DevOps Infinity — Release Safety, Chaos & Observability Platform",
                "meta": "AWS, Civo K3s, Argo Rollouts, LitmusChaos · 2026",
                "bullets": [
                    "Designed release safety in: canary at 20% → 50% → 100% with "
                    "automatic rollback, HPA autoscaling, and LitmusChaos "
                    "experiments proving each failure mode has a detection path.",
                    "Built the on-call plane: Prometheus remote-write into Grafana, "
                    "OpenTelemetry into Jaeger, Vault-backed secrets, health checks "
                    "on every service.",
                    "Gated every release behind SonarCloud and Trivy, with 100% of "
                    "the estate in Terraform across two clouds.",
                ],
            },
            {
                "title": "Nexus — Autonomous Incident-Response and Self-Healing Control Plane",
                "meta": "Python, FastAPI, Kubernetes, OPA · 2026",
                "bullets": [
                    "Engineered the failure path end to end: anomaly detection, "
                    "root-cause diagnosis with 5 analyzers, generated IaC fix, "
                    "shadow-environment validation, then an OPA policy gate before "
                    "anything is applied.",
                    "Closed incidents only on verified recovery, with MTTR and "
                    "policy decisions published as Prometheus metrics.",
                    "Shipped 4 tagged releases over 95 commits, then ran a "
                    "postmortem on my own build: found 4 stub data paths and 3 "
                    "demo-only security defaults, fixed them, and made the "
                    "end-to-end test fail without a real cluster.",
                ],
            },
            {
                "title": "Secure Webhook Event Engine",
                "meta": "Node.js, Express, HMAC-SHA256 · 2026",
                "bullets": [
                    "HMAC-SHA256 timing-safe verification, async worker pool, "
                    "bounded retries (30 s → 5 min → 30 min) and a dead-letter "
                    "queue with one-call re-queue.",
                ],
            },
        ],
        "skills": [
            (
                "Reliability practices",
                "incident response automation · root-cause analysis · MTTR "
                "instrumentation · canary analysis · automated rollback · chaos "
                "engineering · load testing · capacity planning · SLO/SLI concepts "
                "· HPA autoscaling",
            ),
            (
                "Observability",
                "Prometheus · Grafana · OpenTelemetry · Jaeger · alerting and "
                "dashboards · health checks",
            ),
            (
                "Cloud & infrastructure",
                "AWS (EC2, ECR, VPC, S3, IAM, CloudWatch) · Kubernetes · K3s · "
                "Docker · Terraform · OpenTofu · Helm · GitOps (ArgoCD) · Linux · "
                "Bash",
            ),
            (
                "Security",
                "OPA · Vault · Trivy · RBAC · OIDC · TOTP/scrypt auth · audit "
                "logging · secrets management",
            ),
            (
                "Languages & data",
                "Python · FastAPI · Flask/Gunicorn · Go · Node.js/Express · "
                "TypeScript · PostgreSQL · SQLite",
            ),
        ],
    },
    {
        "role": "Cloud Support & AWS Operations",
        "file": "supreeth-bhat-cloud-support.pdf",
        "title_line": "Cloud Support & Operations Engineer · AWS-focused · MCA "
        "2027 · Bengaluru, India · Available immediately for a 6-month internship "
        "or junior role · open to relocation across India",
        "profile": "AWS-focused engineer (2027 graduate) who has provisioned and "
        "run real cloud environments: a two-cloud estate built entirely in "
        "Terraform, a monitoring and alerting layer of my own, and a live portal "
        "I kept serving 320 concurrent users on a free-tier host with zero failed "
        "requests. Looking for a cloud support, cloud operations or AWS-partner "
        "delivery role where tickets, runbooks and customer environments are the "
        "day job.",
        "work": [
            {
                "title": "AWS estate, provisioned and automated",
                "meta": "AWS, Terraform, GitHub Actions · 2026",
                "bullets": [
                    "Built a full AWS environment in Terraform — EC2, ECR, VPC, "
                    "IAM, S3, security groups — with no hand-clicking, so it could "
                    "be rebuilt or resized on demand.",
                    "Wired the deployment path: GitHub Actions builds the image, "
                    "SonarCloud and Trivy scan it, ECR stores it, and the release "
                    "runs as an automated canary with rollback.",
                    "Kept costs and access sane: right-sized instances, IAM roles "
                    "instead of long-lived keys, Vault for secrets.",
                ],
            },
            {
                "title": "Monitoring, alerting and incident handling",
                "meta": "Prometheus, Grafana, OpenTelemetry, Jaeger · 2026",
                "bullets": [
                    "Built the monitoring layer for a Kubernetes estate: "
                    "Prometheus metrics into Grafana dashboards, OpenTelemetry "
                    "traces into Jaeger, health checks and alerting on every "
                    "service.",
                    "Wrote the incident process by building it: an "
                    "incident-response control plane that detects a failure, "
                    "generates the infrastructure fix, and only applies it after a "
                    "shadow-environment check and an OPA policy gate — with MTTR "
                    "reported as a metric.",
                    "Wrote up the incident where my own system mis-fired and "
                    "published the postmortem, including the fallback API key and "
                    "unverified webhook I had left in.",
                ],
            },
            {
                "title": "Live service under load",
                "meta": "Flask, Gunicorn, Linux, AWS free tier · 2026",
                "bullets": [
                    "Ran the NEXORA TechSprint portal as technical lead for 80+ "
                    "teams and 320 concurrent participants on a single host, "
                    "handling round transitions and live scoring on the day.",
                    "Load-tested before the event at 50 simultaneous "
                    "authenticated teams — 910 timed requests, 0 failures — and "
                    "sized the single-worker configuration to hold it.",
                    "Hardened it for public use: TOTP admin login, session "
                    "binding, rate limiting and a hash-chained audit log.",
                ],
            },
            {
                "title": "Linux and scripting",
                "meta": "Python, Bash, systemd, Node.js · 2026",
                "bullets": [
                    "Run everything on Linux: systemd units, permissions, "
                    "networking and TLS, distroless containers, bash automation.",
                    "Built a webhook delivery service with HMAC verification, "
                    "bounded retries (30 s → 5 min → 30 min) and a dead-letter "
                    "queue with one-call re-queue.",
                ],
            },
        ],
        "skills": [
            (
                "AWS",
                "EC2 · VPC · IAM · S3 · ECR · CloudWatch · security groups · "
                "cost-aware sizing",
            ),
            (
                "Infrastructure & automation",
                "Terraform · OpenTofu · Bash · Linux (systemd, permissions, "
                "networking, TLS) · Docker · Kubernetes basics",
            ),
            (
                "Operations",
                "monitoring and alerting · Prometheus · Grafana · OpenTelemetry · "
                "runbooks · incident response · root-cause analysis · backups and "
                "access control",
            ),
            (
                "CI/CD",
                "GitHub Actions · ArgoCD · canary releases and rollback",
            ),
            (
                "Security",
                "IAM · RBAC · OIDC · Vault · Trivy · OPA · audit logging",
            ),
            (
                "Languages",
                "Python · Bash · Go · Node.js · SQL",
            ),
        ],
    },
]


def register_fonts() -> None:
    pdfmetrics.registerFont(TTFont("Inter", str(FONT_DIR / "Inter-Regular.ttf")))
    pdfmetrics.registerFont(TTFont("Inter-Medium", str(FONT_DIR / "Inter-Medium.ttf")))
    pdfmetrics.registerFont(TTFont("Inter-SemiBold", str(FONT_DIR / "Inter-SemiBold.ttf")))
    pdfmetrics.registerFont(TTFont("Inter-Bold", str(FONT_DIR / "Inter-Bold.ttf")))
    pdfmetrics.registerFontFamily(
        "Inter",
        normal="Inter",
        bold="Inter-Bold",
        italic="Inter",
        boldItalic="Inter-Bold",
    )


# Pinned Inter source (google/fonts @ e1d6480, 2024-06-06), SIL Open Font License.
INTER_URL = (
    "https://raw.githubusercontent.com/google/fonts/"
    "e1d6480102fed30739fead0faee463101f892c8f/ofl/inter/Inter%5Bopsz%2Cwght%5D.ttf"
)
WEIGHTS = {
    400: "Inter-Regular.ttf",
    500: "Inter-Medium.ttf",
    600: "Inter-SemiBold.ttf",
    700: "Inter-Bold.ttf",
}


def ensure_fonts() -> None:
    """Create the static Inter weights in resumes/fonts/ if they are absent."""
    FONT_DIR.mkdir(parents=True, exist_ok=True)
    if all((FONT_DIR / name).exists() for name in WEIGHTS.values()):
        return
    import urllib.request

    from fontTools.ttLib import TTFont as FTFont
    from fontTools.varLib.instancer import instantiateVariableFont

    print(f"Downloading Inter from {INTER_URL}")
    data = urllib.request.urlopen(INTER_URL, timeout=120).read()
    for weight, name in WEIGHTS.items():
        font = FTFont(io.BytesIO(data))
        instantiateVariableFont(
            font, {"wght": weight, "opsz": 14}, inplace=True, updateFontNames=True
        )
        font.save(str(FONT_DIR / name))


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


class ResumeCanvas(pdfcanvas.Canvas):
    def __init__(self, *args, title: str, **kwargs):
        self._resume_title = title
        super().__init__(*args, **kwargs)

    def set_metadata(self) -> None:
        self.setTitle(self._resume_title)
        self.setAuthor("Supreeth Bhat")
        self.setSubject("Resume — " + self._resume_title.split("— ", 1)[-1])
        self.setCreator("resumes/build_resumes.py (ReportLab)")
        self.setKeywords("Supreeth Bhat, resume, cloud, DevOps, SRE, AWS")

    def showPage(self) -> None:
        if not getattr(self, "_meta_done", False):
            self.set_metadata()
            self._meta_done = True
        super().showPage()

    def save(self) -> None:
        if not getattr(self, "_meta_done", False):
            self.set_metadata()
            self._meta_done = True
        super().save()


class Header(Flowable):
    """Name, role, availability line, contact line, and the hairline rule."""

    def __init__(self, role_line: str, gap_scale: float = 1.0):
        super().__init__()
        role, _, detail = role_line.partition(" · ")
        self.role = role
        self.detail = Paragraph(
            esc(detail),
            ParagraphStyle(
                "header-detail",
                fontName="Inter",
                fontSize=8.6,
                leading=10.6,
                textColor=MUTED,
            ),
        )
        self.contact_text = " · ".join(CONTACT)
        self.contact_size = 8.2
        self.gap = gap_scale

    def wrap(self, availWidth, availHeight):
        self.width = availWidth
        while (
            pdfmetrics.stringWidth(
                self.contact_text, "Inter", self.contact_size
            )
            > self.width
            and self.contact_size > 7.0
        ):
            self.contact_size -= 0.1
        _, detail_h = self.detail.wrap(self.width, availHeight)
        self._detail_h = detail_h
        self.height = 57.0 + detail_h * self.gap
        return self.width, self.height

    def draw(self):
        c = self.canv
        c.saveState()
        name_y = self.height - 20
        role_y = self.height - 33
        detail_y = role_y - 3 - self._detail_h * self.gap
        contact_y = detail_y - 9
        rule_y = contact_y - 5

        c.setFillColor(INK)
        c.setFont("Inter-Bold", 20.5)
        c.drawString(0, name_y, "SUPREETH BHAT", charSpace=-0.25)

        c.setFillColor(BODY)
        c.setFont("Inter-SemiBold", 9.8)
        c.drawString(0, role_y, self.role)

        self.detail.drawOn(c, 0, detail_y)

        c.setFillColor(MUTED)
        c.setFont("Inter", self.contact_size)
        c.drawString(0, contact_y, self.contact_text)

        c.setStrokeColor(RULE)
        c.setLineWidth(0.6)
        c.line(0, rule_y, self.width, rule_y)
        c.restoreState()


class SectionLabel(Flowable):
    def __init__(self, text: str, space_before: float, space_after: float):
        super().__init__()
        self.text = text.upper()
        self.space_before = space_before
        self.space_after = space_after

    def wrap(self, availWidth, availHeight):
        self.width = availWidth
        self.height = 8 + self.space_before + self.space_after
        return self.width, self.height

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(LABEL)
        c.setFont("Inter-SemiBold", 7.9)
        c.drawString(0, self.space_after, self.text, charSpace=1.15)
        c.restoreState()


def build(resume: dict, settings: dict) -> bytes:
    body = settings["body"]
    leading = settings["leading"]
    gap = settings["gap"]
    section_before = settings["section_before"]
    section_after = settings["section_after"]

    margin = 12 * mm
    page_w, page_h = A4

    styles = {
        "body": ParagraphStyle(
            "body",
            fontName="Inter",
            fontSize=body,
            leading=leading,
            textColor=BODY,
            spaceBefore=0,
            spaceAfter=0,
            alignment=0,
        ),
        "bullet": ParagraphStyle(
            "bullet",
            fontName="Inter",
            fontSize=body,
            leading=leading,
            textColor=BODY,
            leftIndent=9,
            bulletIndent=0,
            bulletFontName="Inter",
            bulletFontSize=body,
            bulletColor=MUTED,
            spaceBefore=0,
            spaceAfter=settings["bullet_after"],
        ),
        "project": ParagraphStyle(
            "project",
            fontName="Inter",
            fontSize=body,
            leading=leading,
            textColor=INK,
            spaceBefore=settings["project_before"],
            spaceAfter=0.5,
        ),
        "project-meta": ParagraphStyle(
            "project-meta",
            fontName="Inter",
            fontSize=body - 0.9,
            leading=leading - 1.0,
            textColor=MUTED,
            spaceBefore=0,
            spaceAfter=settings["project_after"],
        ),
        "skill": ParagraphStyle(
            "skill",
            fontName="Inter",
            fontSize=body,
            leading=leading,
            textColor=BODY,
            spaceBefore=0,
            spaceAfter=settings["skill_after"],
        ),
        "edu": ParagraphStyle(
            "edu",
            fontName="Inter",
            fontSize=body,
            leading=leading,
            textColor=BODY,
            spaceBefore=0,
            spaceAfter=settings["edu_after"],
        ),
    }

    story: list[Flowable] = []
    story.append(Header(resume["title_line"], gap_scale=gap))

    story.append(SectionLabel("Profile", section_before, section_after))
    story.append(Paragraph(esc(resume["profile"]), styles["body"]))

    story.append(SectionLabel("Experience", section_before, section_after))
    for item in EXPERIENCE:
        story.append(
            Paragraph(f"<b>{esc(item['title'])}</b>", styles["project"])
        )
        story.append(Paragraph(esc(item["meta"]), styles["project-meta"]))
        for b in item["bullets"]:
            story.append(Paragraph(esc(b), styles["bullet"], bulletText="•"))

    story.append(SectionLabel("Selected Work", section_before, section_after))
    for item in resume["work"]:
        story.append(
            Paragraph(f"<b>{esc(item['title'])}</b>", styles["project"])
        )
        story.append(Paragraph(esc(item["meta"]), styles["project-meta"]))
        for b in item["bullets"]:
            story.append(Paragraph(esc(b), styles["bullet"], bulletText="•"))

    story.append(SectionLabel("Recognition", section_before, section_after))
    for b in RECOGNITION:
        story.append(Paragraph(esc(b), styles["bullet"], bulletText="•"))

    story.append(SectionLabel("Education", section_before, section_after))
    for school, detail in EDUCATION:
        story.append(
            Paragraph(
                f"<b>{esc(school)}</b> — {esc(detail)}", styles["edu"]
            )
        )

    story.append(SectionLabel("Skills", section_before, section_after))
    for label, values in resume["skills"]:
        story.append(
            Paragraph(
                f"<b>{esc(label)}:</b> {esc(values)}", styles["skill"]
            )
        )

    buf = io.BytesIO()
    doc = BaseDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=margin,
        rightMargin=margin,
        topMargin=margin,
        bottomMargin=margin,
        title=f"Supreeth Bhat — {resume['role']}",
        author="Supreeth Bhat",
        subject=f"Resume — {resume['role']}",
        creator="resumes/build_resumes.py (ReportLab)",
        keywords="Supreeth Bhat, resume, cloud, DevOps, SRE, AWS",
    )
    frame = Frame(
        margin,
        margin,
        page_w - 2 * margin,
        page_h - 2 * margin,
        id="main",
        leftPadding=0,
        rightPadding=0,
        topPadding=0,
        bottomPadding=0,
    )
    doc.addPageTemplates([PageTemplate(id="page", frames=[frame])])
    title = f"Supreeth Bhat — {resume['role']}"
    doc.build(
        story,
        canvasmaker=lambda *a, **kw: ResumeCanvas(*a, title=title, **kw),
    )
    return buf.getvalue()


SETTINGS = [
    dict(body=10.0, leading=12.1, gap=1.0, section_before=8.0, section_after=3.0,
         project_before=4.0, project_after=1.4, bullet_after=0.6, skill_after=1.8,
         edu_after=1.8),
    dict(body=9.8, leading=11.9, gap=0.97, section_before=7.6, section_after=2.9,
         project_before=3.8, project_after=1.3, bullet_after=0.5, skill_after=1.6,
         edu_after=1.6),
    dict(body=9.7, leading=11.4, gap=0.92, section_before=7.0, section_after=2.6,
         project_before=3.4, project_after=1.2, bullet_after=0.3, skill_after=1.2,
         edu_after=1.2),
    dict(body=9.6, leading=11.1, gap=0.88, section_before=6.2, section_after=2.3,
         project_before=3.0, project_after=1.0, bullet_after=0.2, skill_after=1.0,
         edu_after=1.0),
    dict(body=9.5, leading=10.9, gap=0.85, section_before=5.6, section_after=2.0,
         project_before=2.6, project_after=0.8, bullet_after=0.1, skill_after=0.8,
         edu_after=0.8),
]


def main() -> int:
    from pypdf import PdfReader

    ensure_fonts()
    register_fonts()
    failures = 0
    for resume in RESUMES:
        pdf_bytes = None
        used = None
        for settings in SETTINGS:
            candidate = build(resume, settings)
            pages = len(PdfReader(io.BytesIO(candidate)).pages)
            if pages == 1:
                pdf_bytes, used = candidate, settings
                break
        if pdf_bytes is None:
            print(f"FAIL {resume['file']}: still overflows at the tightest setting")
            failures += 1
            continue
        out = HERE / resume["file"]
        out.write_bytes(pdf_bytes)
        text = PdfReader(io.BytesIO(pdf_bytes)).pages[0].extract_text() or ""
        print(
            f"OK   {out.name}: 1 page, {len(pdf_bytes) // 1024} KB, "
            f"{len(text.split())} words extracted, body {used['body']} pt / "
            f"leading {used['leading']} pt"
        )
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
