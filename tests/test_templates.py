"""Tests for built-in templates."""

import pytest

from meetux.config import BUILTIN_TEMPLATES
from meetux.generator import load_template, render_template


class TestTemplateIntegrity:
    @pytest.mark.parametrize("name", BUILTIN_TEMPLATES)
    def test_template_exists(self, name):
        content = load_template(name)
        assert len(content) > 0

    @pytest.mark.parametrize("name", BUILTIN_TEMPLATES)
    def test_template_has_date_placeholder(self, name):
        content = load_template(name)
        assert "$date" in content, f"Template {name} is missing $date placeholder"

    @pytest.mark.parametrize("name", BUILTIN_TEMPLATES)
    def test_template_has_time_placeholder(self, name):
        content = load_template(name)
        assert "$time" in content, f"Template {name} is missing $time placeholder"

    @pytest.mark.parametrize("name", BUILTIN_TEMPLATES)
    def test_template_renders_without_errors(self, name):
        result = render_template(name, topic="Test Topic", participants="Alice")
        assert len(result) > 0
        assert "<!-- description:" not in result

    @pytest.mark.parametrize("name", BUILTIN_TEMPLATES)
    def test_template_has_description_comment(self, name):
        content = load_template(name)
        assert "<!-- description:" in content, f"Template {name} is missing description comment"

    @pytest.mark.parametrize("name", BUILTIN_TEMPLATES)
    def test_template_has_title(self, name):
        content = load_template(name)
        lines = [l for l in content.splitlines() if l.strip() and not l.strip().startswith("<!--")]
        assert lines and lines[0].startswith("#"), f"Template {name} should have a title heading"


class TestStandupTemplate:
    def test_has_yesterday_today_blockers(self):
        content = render_template("standup", topic="Daily Standup")
        assert "yesterday" in content.lower()
        assert "today" in content.lower()
        assert "blocker" in content.lower()


class TestOneOnOneTemplate:
    def test_has_feedback_sections(self):
        content = render_template("one-on-one", participants="Alice")
        assert "Feedback" in content
        assert "Action Items" in content


class TestSprintReviewTemplate:
    def test_has_retrospective(self):
        content = render_template("sprint-review", topic="Sprint 12")
        assert "Sprint 12" in content
        assert "Retrospective" in content


class TestBrainstormTemplate:
    def test_has_ideas_table(self):
        content = render_template("brainstorm", topic="New Feature Ideas")
        assert "New Feature Ideas" in content
        assert "Ideas" in content


class TestInterviewTemplate:
    def test_has_scoring(self):
        content = render_template("interview", participants="Bob", topic="Senior Engineer")
        assert "Bob" in content
        assert "Senior Engineer" in content
        assert "Score" in content
        assert "Recommendation" in content
