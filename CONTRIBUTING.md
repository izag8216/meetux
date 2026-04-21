# Contributing to meetux

Thank you for your interest in contributing!

## Development Setup

```bash
git clone https://github.com/izag8216/meetux.git
cd meetux
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Running Tests

```bash
pytest
```

## Adding a New Template

1. Create `src/meetux/templates/{name}.md`
2. Start with `<!-- description: One-line description -->`
3. Use `$variable` placeholders: `$date`, `$time`, `$topic`, `$participants`
4. Add the template name to `BUILTIN_TEMPLATES` in `src/meetux/config.py`
5. Add aliases to `TEMPLATE_ALIASES` if needed
6. Add tests in `tests/test_templates.py`

## Commit Convention

- `feat:` New features or templates
- `fix:` Bug fixes
- `docs:` Documentation changes
- `test:` Test additions or fixes
- `refactor:` Code restructuring

## Pull Request Process

1. Ensure all tests pass (`pytest`)
2. Add tests for any new functionality
3. Update documentation if adding features
4. Keep PRs focused and small

## Code Style

- Python 3.10+ features are welcome
- Follow PEP 8 (enforced by Ruff)
- Line length: 100 characters max
