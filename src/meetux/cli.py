"""CLI entry point for meetux."""

import argparse
import sys
from datetime import date, datetime

from . import __version__
from .config import BUILTIN_TEMPLATES
from .generator import generate, generate_filename, list_templates, render_template, resolve_template_name


def parse_date(value: str) -> date:
    """Parse a date string in YYYY-MM-DD format."""
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        raise argparse.ArgumentTypeError(f"Invalid date format: {value}. Use YYYY-MM-DD.")


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser."""
    parser = argparse.ArgumentParser(
        prog="meetux",
        description="Meeting notes template generator -- structured notes in seconds.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    gen_parser = subparsers.add_parser("generate", aliases=["gen", "g"], help="Generate meeting notes from a template")
    gen_parser.add_argument("template", help=f"Template name ({', '.join(BUILTIN_TEMPLATES)}) or alias")
    gen_parser.add_argument("--topic", "-t", help="Meeting topic/title")
    gen_parser.add_argument("--with", dest="participants", help="Participant name(s)")
    gen_parser.add_argument("--date", "-d", type=parse_date, help="Meeting date (YYYY-MM-DD, default: today)")
    gen_parser.add_argument("--output", "-o", help="Output file path")
    gen_parser.add_argument("--stdout", action="store_true", help="Print to stdout instead of file")
    gen_parser.add_argument("--var", action="append", default=[], help="Custom variable (key=value), repeatable")

    list_parser = subparsers.add_parser("list", aliases=["ls"], help="List available templates")
    list_parser.add_argument("--json", action="store_true", dest="json_output", help="Output as JSON")

    show_parser = subparsers.add_parser("show", aliases=["s"], help="Show template content without generating file")
    show_parser.add_argument("template", help="Template name or alias")
    show_parser.add_argument("--topic", "-t", help="Meeting topic (for preview)")
    show_parser.add_argument("--with", dest="participants", help="Participant name(s)")
    show_parser.add_argument("--date", "-d", type=parse_date, help="Meeting date")

    filename_parser = subparsers.add_parser("filename", aliases=["fn"], help="Show generated filename without creating file")
    filename_parser.add_argument("template", help="Template name or alias")
    filename_parser.add_argument("--topic", "-t", help="Meeting topic")
    filename_parser.add_argument("--date", "-d", type=parse_date, help="Meeting date")

    return parser


def cmd_generate(args: argparse.Namespace) -> int:
    """Handle the generate command."""
    extra_vars = {}
    for item in args.var:
        if "=" not in item:
            print(f"Error: --var must be key=value format, got: {item}", file=sys.stderr)
            return 1
        key, value = item.split("=", 1)
        extra_vars[key.strip()] = value.strip()

    if args.stdout:
        content = render_template(
            args.template,
            topic=args.topic,
            participants=args.participants,
            meeting_date=args.date,
            extra_vars=extra_vars or None,
        )
        sys.stdout.write(content)
        return 0

    from pathlib import Path

    output = Path(args.output) if args.output else None
    result = generate(
        args.template,
        topic=args.topic,
        participants=args.participants,
        meeting_date=args.date,
        output=output,
        extra_vars=extra_vars or None,
    )
    print(f"Generated: {result}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    """Handle the list command."""
    templates = list_templates()
    if args.json_output:
        import json
        print(json.dumps(templates, indent=2))
    else:
        print("Available templates:\n")
        for t in templates:
            desc = f" -- {t['description']}" if t["description"] else ""
            print(f"  {t['name']}{desc}")
        print()
        print(f"Aliases: 1on1, 1-on-1, sprint, review, brain, stand-up")
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    """Handle the show command."""
    content = render_template(
        args.template,
        topic=args.topic,
        participants=args.participants,
        meeting_date=args.date,
    )
    sys.stdout.write(content)
    return 0


def cmd_filename(args: argparse.Namespace) -> int:
    """Handle the filename command."""
    canonical = resolve_template_name(args.template)
    filename = generate_filename(canonical, args.topic, args.date)
    print(filename)
    return 0


COMMAND_MAP = {
    "generate": cmd_generate,
    "gen": cmd_generate,
    "g": cmd_generate,
    "list": cmd_list,
    "ls": cmd_list,
    "show": cmd_show,
    "s": cmd_show,
    "filename": cmd_filename,
    "fn": cmd_filename,
}


def main(argv: list[str] | None = None) -> int:
    """Main entry point."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.command:
        parser.print_help()
        return 0

    handler = COMMAND_MAP.get(args.command)
    if handler is None:
        print(f"Unknown command: {args.command}", file=sys.stderr)
        return 1

    try:
        return handler(args)
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
