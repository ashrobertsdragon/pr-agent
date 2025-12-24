import pytest
from pydantic import ValidationError

from pr_agent.models import Command
from pr_agent.settings import get_settings


def test_settings_commit_valid() -> None:
    """Test valid settings for commit command."""
    args = ["commit", "--model", "test-model"]
    settings = get_settings(args)
    assert settings.command == Command.COMMIT
    assert settings.model == "test-model"
    assert settings.dry_run is False
    assert settings.repository == "."


def test_settings_pr_valid() -> None:
    """Test valid settings for pr command."""
    args = ["pr", "--model", "test-model", "--base-branch", "feature"]
    settings = get_settings(args)
    assert settings.command == Command.PR
    assert settings.model == "test-model"
    assert settings.base_branch == "feature"


def test_settings_aliases() -> None:
    """Test aliases for CLI arguments.

    -m for model, -e for extra-instructions, -d for dry-run
    """
    args = ["commit", "-m", "foo", "-e", "instruct", "-d"]
    settings = get_settings(args)
    assert settings.model == "foo"
    assert settings.extra_instructions == "instruct"
    assert settings.dry_run is True


def test_settings_validation_errors() -> None:
    """Test validation logic

    base-branch only for PR, dry-run only for commit."""
    with pytest.raises(ValidationError):
        get_settings(["pr", "--model", "t", "--dry-run"])

    with pytest.raises(ValidationError):
        get_settings(["commit", "--model", "t", "--base-branch", "feature"])
