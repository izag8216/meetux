"""Tests for the CLI module."""

import tempfile
from datetime import date
from pathlib import Path

import pytest

from meetux.cli import main


class TestGenerateCommand:
    def test_generate_to_file(self, tmp_path):
        output = tmp_path / "standup.md"
        result = main(["generate", "standup", "--topic", "Sprint 12", "--output", str(output)])
        assert result == 0
        assert output.exists()
        content = output.read_text(encoding="utf-8")
        assert "Sprint 12" in content

    def test_generate_to_stdout(self, capsys):
        result = main(["generate", "standup", "--topic", "Test", "--stdout"])
        assert result == 0
        captured = capsys.readouterr()
        assert "Test" in captured.out

    def test_generate_with_date(self, tmp_path):
        output = tmp_path / "dated.md"
        result = main(["generate", "standup", "--date", "2026-04-15", "--output", str(output)])
        assert result == 0
        content = output.read_text(encoding="utf-8")
        assert "2026-04-15" in content

    def test_generate_with_participants(self, tmp_path):
        output = tmp_path / "1on1.md"
        result = main(["generate", "1on1", "--with", "Alice", "--output", str(output)])
        assert result == 0
        content = output.read_text(encoding="utf-8")
        assert "Alice" in content

    def test_generate_with_custom_var(self, tmp_path):
        output = tmp_path / "custom.md"
        result = main(["generate", "standup", "--var", "team=Backend", "--output", str(output)])
        assert result == 0

    def test_generate_invalid_var_format(self):
        result = main(["generate", "standup", "--var", "invalid"])
        assert result == 1

    def test_generate_nonexistent_template(self):
        result = main(["generate", "nonexistent", "--stdout"])
        assert result == 1

    def test_generate_alias(self, tmp_path):
        output = tmp_path / "alias.md"
        result = main(["generate", "1on1", "--output", str(output)])
        assert result == 0
        content = output.read_text(encoding="utf-8")
        assert "1-on-1" in content

    def test_generate_short_command(self, tmp_path):
        output = tmp_path / "short.md"
        result = main(["g", "standup", "--output", str(output)])
        assert result == 0


class TestListCommand:
    def test_list_templates(self, capsys):
        result = main(["list"])
        assert result == 0
        captured = capsys.readouterr()
        assert "standup" in captured.out
        assert "one-on-one" in captured.out

    def test_list_json(self, capsys):
        result = main(["list", "--json"])
        assert result == 0
        captured = capsys.readouterr()
        import json
        data = json.loads(captured.out)
        assert isinstance(data, list)
        assert len(data) >= 5

    def test_list_alias(self, capsys):
        result = main(["ls"])
        assert result == 0


class TestShowCommand:
    def test_show_template(self, capsys):
        result = main(["show", "standup", "--topic", "Test"])
        assert result == 0
        captured = capsys.readouterr()
        assert "Test" in captured.out
        assert "<!-- description:" not in captured.out

    def test_show_alias(self, capsys):
        result = main(["s", "brain", "--topic", "Ideas"])
        assert result == 0
        captured = capsys.readouterr()
        assert "Ideas" in captured.out

    def test_show_nonexistent_template(self):
        result = main(["show", "nonexistent"])
        assert result == 1


class TestFilenameCommand:
    def test_filename_generation(self, capsys):
        result = main(["filename", "standup", "--topic", "Sprint 12"])
        assert result == 0
        captured = capsys.readouterr()
        assert "standup" in captured.out.strip()
        assert captured.out.strip().endswith(".md")

    def test_filename_with_date(self, capsys):
        result = main(["filename", "standup", "--date", "2026-04-15"])
        assert result == 0
        captured = capsys.readouterr()
        assert "2026-04-15" in captured.out.strip()

    def test_filename_alias(self, capsys):
        result = main(["fn", "1on1", "--topic", "Alice"])
        assert result == 0
        captured = capsys.readouterr()
        assert "one-on-one" in captured.out.strip()


class TestNoCommand:
    def test_no_args_shows_help(self, capsys):
        result = main([])
        assert result == 0


class TestVersion:
    def test_version_flag(self, capsys):
        with pytest.raises(SystemExit) as exc_info:
            main(["--version"])
        assert exc_info.value.code == 0
