**English** | [日本語](README.ja.md)

<p align="center"><img src="https://raw.githubusercontent.com/izag8216/meetux/main/assets/banner.svg" alt="meetux" width="820"></p>

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Tests](https://img.shields.io/badge/Tests-90%20passed-brightgreen?style=for-the-badge)](tests/)
[![Coverage](https://img.shields.io/badge/Coverage-95%25-green?style=for-the-badge)](tests/)
[![License](https://img.shields.io/badge/License-MIT-2E8B57?style=for-the-badge)](LICENSE)

**meetux** generates structured meeting note templates from presets -- standup, 1-on-1, sprint review, brainstorm, interview. Auto-fills date, generates consistent filenames, zero config required.

## Features

- **5 Built-in Templates** -- standup, 1-on-1, sprint-review, brainstorm, interview
- **Smart Aliases** -- `1on1`, `sprint`, `brain`, `stand-up` all work
- **Auto-fills Date & Time** -- no manual header formatting
- **Consistent Filenames** -- `{date}_{template}_{slug}.md` convention
- **Custom Variables** -- `--var key=value` for template-specific fields
- **Stdout or File** -- write to file or pipe to other tools
- **Zero Dependencies** -- pure Python standard library only

## Installation

```bash
pip install meetux
```

From source:

```bash
git clone https://github.com/izag8216/meetux.git
cd meetux
pip install -e .
```

## Quick Start

```bash
# Generate a standup note
meetux generate standup --topic "Sprint 12"

# Generate a 1-on-1 with date and participant
meetux generate 1on1 --with "Alice" --date 2026-04-18

# Preview template without creating file
meetux show brainstorm --topic "Feature Ideas"

# List all available templates
meetux list

# Generate filename without creating file
meetux filename standup --topic "Daily"

# Custom variables
meetux generate standup --var team=Backend --var sprint=42
```

## Commands

| Command | Alias | Description |
|---------|-------|-------------|
| `generate <template>` | `gen`, `g` | Generate meeting notes from template |
| `list` | `ls` | List available templates |
| `show <template>` | `s` | Preview template to stdout |
| `filename <template>` | `fn` | Show generated filename |

## Templates

| Template | Alias | Description |
|----------|-------|-------------|
| `standup` | `stand-up` | Daily standup with yesterday/today/blockers |
| `one-on-one` | `1on1`, `1-on-1` | Manager-report 1-on-1 with feedback sections |
| `sprint-review` | `sprint`, `review` | Sprint review with retrospective |
| `brainstorm` | `brain` | Ideation session with scoring matrix |
| `interview` | -- | Job interview with assessment criteria |

## Options

| Option | Short | Description |
|--------|-------|-------------|
| `--topic` | `-t` | Meeting topic/title |
| `--with` | | Participant name(s) |
| `--date` | `-d` | Meeting date (YYYY-MM-DD) |
| `--output` | `-o` | Output file path |
| `--stdout` | | Print to stdout instead of file |
| `--var` | | Custom variable (key=value), repeatable |

## Examples

```bash
# Standup for today
meetux g standup -t "Sprint 12"

# 1-on-1 with specific person and date
meetux g 1on1 --with "Alice" -d 2026-04-18

# Brainstorm to stdout (pipe-friendly)
meetux show brainstorm -t "New Feature" | tee notes.md

# Interview notes
meetux g interview -t "Senior Engineer" --with "Bob"

# Sprint review with custom output
meetux g sprint-review -t "Sprint 12" -o reviews/sprint12.md

# JSON list of templates
meetux list --json
```

## License

MIT License -- see [LICENSE](LICENSE) for details.
