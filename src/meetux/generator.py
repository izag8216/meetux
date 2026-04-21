"""Core template generation engine."""

import re
from datetime import date, datetime
from pathlib import Path
from string import Template

from .config import BUILTIN_TEMPLATES, DATE_FORMAT, TEMPLATE_ALIASES, TEMPLATES_DIR


def resolve_template_name(name: str) -> str:
    """Resolve template aliases to canonical names."""
    return TEMPLATE_ALIASES.get(name.lower(), name.lower())


def list_templates() -> list[dict]:
    """Return available template metadata."""
    templates = []
    for name in BUILTIN_TEMPLATES:
        path = TEMPLATES_DIR / f"{name}.md"
        description = ""
        if path.exists():
            content = path.read_text(encoding="utf-8")
            for line in content.splitlines():
                if line.startswith("<!-- description:"):
                    description = line.replace("<!-- description:", "").replace("-->", "").strip()
                    break
        templates.append({"name": name, "description": description})
    return templates


def load_template(template_name: str) -> str:
    """Load a built-in template by name. Returns raw template content."""
    canonical = resolve_template_name(template_name)
    path = TEMPLATES_DIR / f"{canonical}.md"
    if not path.exists():
        raise FileNotFoundError(f"Template not found: {template_name}")
    return path.read_text(encoding="utf-8")


def slugify(text: str) -> str:
    """Convert text to a filesystem-safe slug."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-+", "-", text)
    return text.strip("-")[:60]


def generate_filename(template_name: str, topic: str | None = None, meeting_date: date | None = None) -> str:
    """Generate a filename for the meeting notes."""
    canonical = resolve_template_name(template_name)
    d = meeting_date or date.today()
    date_str = d.strftime(DATE_FORMAT)
    slug = slugify(topic) if topic else canonical
    return f"{date_str}_{canonical}_{slug}.md"


def render_template(
    template_name: str,
    topic: str | None = None,
    participants: str | None = None,
    meeting_date: date | None = None,
    extra_vars: dict | None = None,
) -> str:
    """Render a template with the given variables."""
    raw = load_template(template_name)
    d = meeting_date or date.today()
    now = datetime.now()

    variables = {
        "date": d.strftime(DATE_FORMAT),
        "time": now.strftime("%H:%M"),
        "topic": topic or "",
        "participants": participants or "",
        "year": str(d.year),
        "month": f"{d.month:02d}",
        "day": f"{d.day:02d}",
    }
    if extra_vars:
        variables.update(extra_vars)

    safe_vars = {k: v for k, v in variables.items()}
    tmpl = Template(raw)
    result = tmpl.safe_substitute(safe_vars)

    lines = result.splitlines()
    cleaned = []
    for line in lines:
        if line.startswith("<!-- description:") and line.strip().endswith("-->"):
            continue
        cleaned.append(line)

    while cleaned and cleaned[-1].strip() == "":
        cleaned.pop()

    return "\n".join(cleaned) + "\n"


def generate(
    template_name: str,
    topic: str | None = None,
    participants: str | None = None,
    meeting_date: date | None = None,
    output: Path | None = None,
    extra_vars: dict | None = None,
) -> Path:
    """Generate a meeting notes file and return the output path."""
    content = render_template(
        template_name,
        topic=topic,
        participants=participants,
        meeting_date=meeting_date,
        extra_vars=extra_vars,
    )

    canonical = resolve_template_name(template_name)
    filename = generate_filename(canonical, topic, meeting_date)
    output_path = output or Path(filename)
    output_path.write_text(content, encoding="utf-8")
    return output_path
