# API Reference

## `meetux.generator`

### `resolve_template_name(name: str) -> str`

Resolve template aliases to canonical names.

- `"1on1"` -> `"one-on-one"`
- `"sprint"` -> `"sprint-review"`
- `"brain"` -> `"brainstorm"`
- `"stand-up"` -> `"standup"`

### `list_templates() -> list[dict]`

Returns available template metadata.

```python
[{"name": "standup", "description": "Daily standup meeting notes"}, ...]
```

### `load_template(template_name: str) -> str`

Load raw template content by name or alias. Raises `FileNotFoundError` if not found.

### `slugify(text: str) -> str`

Convert text to a filesystem-safe slug. Max 60 characters.

### `generate_filename(template_name, topic=None, meeting_date=None) -> str`

Generate a filename following the `{date}_{template}_{slug}.md` convention.

### `render_template(template_name, topic=None, participants=None, meeting_date=None, extra_vars=None) -> str`

Render a template with variables substituted. Description comments are stripped.

### `generate(template_name, topic=None, participants=None, meeting_date=None, output=None, extra_vars=None) -> Path`

Render template and write to file. Returns the output path.

## `meetux.cli`

### `main(argv=None) -> int`

CLI entry point. Returns exit code (0 for success, 1 for error).

### `build_parser() -> argparse.ArgumentParser`

Build the argument parser with all subcommands.

## `meetux.config`

### Constants

| Constant | Type | Description |
|----------|------|-------------|
| `TEMPLATES_DIR` | `Path` | Path to built-in templates directory |
| `BUILTIN_TEMPLATES` | `list[str]` | List of canonical template names |
| `TEMPLATE_ALIASES` | `dict` | Alias-to-canonical mapping |
| `DATE_FORMAT` | `str` | Date format string (`%Y-%m-%d`) |
