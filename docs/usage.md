# Usage Guide

## Basic Workflow

### 1. Generate Meeting Notes

```bash
meetux generate standup --topic "Sprint 12"
```

This creates a file like `2026-04-21_standup_sprint-12.md` in the current directory.

### 2. Preview Before Generating

```bash
meetux show standup --topic "Sprint 12"
```

Prints the rendered template to stdout without creating a file.

### 3. Specify Date and Participants

```bash
meetux generate 1on1 --with "Alice" --date 2026-04-18
```

### 4. Output to Specific File

```bash
meetux generate brainstorm --topic "Ideas" --output my-brainstorm.md
```

### 5. Pipe to Other Tools

```bash
meetux generate standup --topic "Daily" --stdout | vim -
```

## Template Variables

All templates support these variables:

| Variable | Source | Example |
|----------|--------|---------|
| `$date` | `--date` or today | `2026-04-21` |
| `$time` | Current time | `14:30` |
| `$topic` | `--topic` | `Sprint 12` |
| `$participants` | `--with` | `Alice` |
| `$year` | Derived from date | `2026` |
| `$month` | Derived from date | `04` |
| `$day` | Derived from date | `21` |

Custom variables via `--var key=value` are also available.

## Template Details

### Standup

Daily standup format with sections for yesterday's work, today's plan, and blockers.

### One-on-One

Manager-report meeting with check-in, progress, feedback, action items, and career growth sections.

### Sprint Review

Sprint retrospective with completed items table, demo highlights, metrics, and action items for next sprint.

### Brainstorm

Ideation session with problem statement, ideas scoring matrix (feasibility x impact), and top 3 selection.

### Interview

Job interview assessment with question-response scoring, overall assessment matrix, strengths/concerns, and hire recommendation.
