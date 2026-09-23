from __future__ import annotations

from pathlib import Path

import yaml
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas


def draw_wrapped(c: canvas.Canvas, text: str, x: float, y: float, max_width: float, font_name: str, font_size: int, leading: int):
    words = text.split()
    line = ""
    lines: list[str] = []
    for word in words:
        test = (line + " " + word).strip()
        if c.stringWidth(test, font_name, font_size) <= max_width:
            line = test
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)

    for ln in lines:
        c.drawString(x, y, ln)
        y -= leading
    return y


def render_variant(name: str, profile: dict, output_path: Path) -> None:
    width, height = A4
    c = canvas.Canvas(str(output_path), pagesize=A4)
    left = 2 * cm
    y = height - 2 * cm
    max_width = width - 4 * cm

    c.setFont("Helvetica-Bold", 16)
    c.drawString(left, y, profile["name"])
    y -= 14
    c.setFont("Helvetica", 10)
    contact = profile["contact"]
    c.drawString(left, y, f"{contact['location']} | {contact['phone']} | {contact['email']}")
    y -= 12
    c.drawString(left, y, f"{contact['portfolio']} | {contact['linkedin']}")
    y -= 20

    variant = profile["variants"][name]
    c.setFont("Helvetica-Bold", 12)
    c.drawString(left, y, variant["headline"])
    y -= 14

    c.setFont("Helvetica", 10)
    y = draw_wrapped(c, profile["base_summary"], left, y, max_width, "Helvetica", 10, 12)
    y -= 8

    c.setFont("Helvetica-Bold", 11)
    c.drawString(left, y, "Key Highlights")
    y -= 12
    c.setFont("Helvetica", 10)
    for bullet in profile["highlights"]:
        y = draw_wrapped(c, f"- {bullet}", left, y, max_width, "Helvetica", 10, 12)

    y -= 6
    c.setFont("Helvetica-Bold", 11)
    c.drawString(left, y, "Role-Specific Strengths")
    y -= 12
    c.setFont("Helvetica", 10)
    for bullet in variant["bullets"]:
        y = draw_wrapped(c, f"- {bullet}", left, y, max_width, "Helvetica", 10, 12)

    c.save()


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    config_path = root / "config" / "profile_summary.yaml"
    output_dir = root / "cv_variants"
    output_dir.mkdir(parents=True, exist_ok=True)

    profile = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    for filename in profile.get("variants", {}):
        render_variant(filename, profile, output_dir / filename)
    print(f"Generated {len(profile.get('variants', {}))} CV variants in {output_dir}")


if __name__ == "__main__":
    main()
