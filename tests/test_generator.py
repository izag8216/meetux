"""Tests for the generator module."""

import tempfile
from datetime import date
from pathlib import Path

import pytest

from meetux.generator import (
    generate,
    generate_filename,
    list_templates,
    load_template,
    render_template,
    resolve_template_name,
    slugify,
)


class TestResolveTemplateName:
    def test_canonical_names_unchanged(self):
        assert resolve_template_name("standup") == "standup"
        assert resolve_template_name("one-on-one") == "one-on-one"
        assert resolve_template_name("sprint-review") == "sprint-review"
        assert resolve_template_name("brainstorm") == "brainstorm"
        assert resolve_template_name("interview") == "interview"

    def test_aliases_resolved(self):
        assert resolve_template_name("1on1") == "one-on-one"
        assert resolve_template_name("1-on-1") == "one-on-one"
        assert resolve_template_name("sprint") == "sprint-review"
        assert resolve_template_name("review") == "sprint-review"
        assert resolve_template_name("brain") == "brainstorm"
        assert resolve_template_name("stand-up") == "standup"

    def test_case_insensitive(self):
        assert resolve_template_name("Standup") == "standup"
        assert resolve_template_name("STANDUP") == "standup"
        assert resolve_template_name("BrainStorm") == "brainstorm"

    def test_unknown_name_returns_lowered(self):
        assert resolve_template_name("Custom") == "custom"


class TestSlugify:
    def test_simple_text(self):
        assert slugify("Sprint 12 Planning") == "sprint-12-planning"

    def test_special_characters_removed(self):
        assert slugify("Review: Q1/Q2") == "review-q1q2"

    def test_japanese_text(self):
        result = slugify("テスト会議")
        assert isinstance(result, str)
        assert len(result) > 0

    def test_empty_string(self):
        assert slugify("") == ""

    def test_whitespace_only(self):
        assert slugify("   ") == ""

    def test_max_length(self):
        long_text = "a" * 100
        result = slugify(long_text)
        assert len(result) <= 60

    def test_multiple_spaces_collapsed(self):
        assert slugify("hello   world") == "hello-world"

    def test_leading_trailing_hyphens_stripped(self):
        assert slugify("-hello world-") == "hello-world"


class TestListTemplates:
    def test_returns_all_builtin_templates(self):
        templates = list_templates()
        names = [t["name"] for t in templates]
        assert "standup" in names
        assert "one-on-one" in names
        assert "sprint-review" in names
        assert "brainstorm" in names
        assert "interview" in names

    def test_templates_have_names(self):
        templates = list_templates()
        for t in templates:
            assert "name" in t
            assert len(t["name"]) > 0

    def test_templates_have_description_key(self):
        templates = list_templates()
        for t in templates:
            assert "description" in t


class TestLoadTemplate:
    def test_load_standup(self):
        content = load_template("standup")
        assert "Standup" in content
        assert "$date" in content

    def test_load_one_on_one(self):
        content = load_template("one-on-one")
        assert "1-on-1" in content

    def test_load_via_alias(self):
        content = load_template("1on1")
        assert "1-on-1" in content

    def test_load_nonexistent_raises(self):
        with pytest.raises(FileNotFoundError, match="Template not found"):
            load_template("nonexistent")

    def test_all_builtin_templates_load(self):
        from meetux.config import BUILTIN_TEMPLATES
        for name in BUILTIN_TEMPLATES:
            content = load_template(name)
            assert len(content) > 0


class TestRenderTemplate:
    def test_basic_render(self):
        result = render_template("standup")
        assert str(date.today()) in result
        assert "Standup" in result

    def test_with_topic(self):
        result = render_template("standup", topic="Sprint 12")
        assert "Sprint 12" in result

    def test_with_participants(self):
        result = render_template("one-on-one", participants="Alice")
        assert "Alice" in result

    def test_with_custom_date(self):
        d = date(2026, 4, 15)
        result = render_template("standup", meeting_date=d)
        assert "2026-04-15" in result

    def test_description_lines_removed(self):
        result = render_template("standup")
        assert "<!-- description:" not in result

    def test_trailing_whitespace_cleaned(self):
        result = render_template("standup")
        assert result.endswith("\n")
        lines = result.split("\n")
        for line in lines[:-1]:
            assert line == "" or line.strip() != ""

    def test_template_variables_substituted(self):
        result = render_template("standup", topic="Test Topic", participants="Bob")
        today_str = date.today().strftime("%Y-%m-%d")
        assert today_str in result

    def test_extra_vars(self):
        result = render_template("standup", extra_vars={"topic": "Sprint 42"})
        assert "Sprint 42" in result


class TestGenerateFilename:
    def test_basic_filename(self):
        result = generate_filename("standup")
        assert "standup" in result
        assert result.endswith(".md")

    def test_with_topic(self):
        result = generate_filename("standup", topic="Sprint 12")
        assert "sprint-12" in result

    def test_with_date(self):
        d = date(2026, 4, 15)
        result = generate_filename("standup", meeting_date=d)
        assert "2026-04-15" in result

    def test_alias_resolved(self):
        result = generate_filename("1on1")
        assert "one-on-one" in result


class TestGenerate:
    def test_generates_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            output = Path(tmpdir) / "test_meeting.md"
            result = generate("standup", topic="Test", output=output)
            assert result.exists()
            content = result.read_text(encoding="utf-8")
            assert "Test" in content

    def test_auto_filename(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            import os
            original = os.getcwd()
            os.chdir(tmpdir)
            try:
                result = generate("standup", topic="Test")
                assert result.exists()
                assert "standup" in result.name
            finally:
                os.chdir(original)

    def test_file_content_is_valid(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            output = Path(tmpdir) / "output.md"
            generate("brainstorm", topic="Ideation", output=output)
            content = output.read_text(encoding="utf-8")
            assert "Ideation" in content
            assert "<!-- description:" not in content
