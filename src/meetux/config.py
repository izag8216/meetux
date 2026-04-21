"""Configuration constants for meetux."""

from pathlib import Path

TEMPLATES_DIR = Path(__file__).parent / "templates"

BUILTIN_TEMPLATES = [
    "standup",
    "one-on-one",
    "sprint-review",
    "brainstorm",
    "interview",
]

DEFAULT_FILENAME_PATTERN = "{date}_{template}_{slug}"

DATE_FORMAT = "%Y-%m-%d"
TIME_FORMAT = "%H:%M"

TEMPLATE_ALIASES = {
    "1on1": "one-on-one",
    "1-on-1": "one-on-one",
    "sprint": "sprint-review",
    "review": "sprint-review",
    "brain": "brainstorm",
    "stand-up": "standup",
}
