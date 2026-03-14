import sys
from pathlib import Path
from unittest.mock import patch

import pytest
from git import Repo

from pr_agent.main import main, run_app


def test_run_app_commit_success(
    test_repo: Repo, capsys: pytest.CaptureFixture
) -> None:
    """Test successful commit generation and execution."""
    new_file = Path("test.txt")
    new_file.write_text("content")
    test_repo.index.add([str(new_file)])

    ret = run_app(["commit", "--model", "test"])
    assert ret == 0

    assert test_repo.head.commit.message
    captured = capsys.readouterr()
    assert "Committed successfully" in captured.out


def test_run_app_commit_dry_run(
    test_repo: Repo, capsys: pytest.CaptureFixture
) -> None:
    """Test commit with --dry-run flag."""
    new_file = Path("test.txt")
    new_file.write_text("content")
    test_repo.index.add([str(new_file)])

    head_sha = test_repo.head.commit.hexsha

    ret = run_app(["commit", "--model", "test", "--dry-run"])
    assert ret == 0
    assert test_repo.head.commit.hexsha == head_sha
    captured = capsys.readouterr()
    assert "Dry run" in captured.out


def test_run_app_pr_success(
    test_repo: Repo, capsys: pytest.CaptureFixture
) -> None:
    """Test successful PR description generation."""
    base_branch = test_repo.active_branch.name
    test_repo.create_head("feature").checkout()
    new_file = Path("feature.txt")
    new_file.write_text("feature")
    test_repo.index.add([str(new_file)])
    test_repo.index.commit("feature commit")

    ret = run_app(["pr", "--model", "test", "--base-branch", base_branch])
    assert ret == 0

    captured = capsys.readouterr()
    assert "Generated Pull Request description" in captured.out


def test_main_entry_point(test_repo: Repo) -> None:
    """Test main() function by patching sys.argv."""
    new_file = Path("test.txt")
    new_file.write_text("content")
    test_repo.index.add([str(new_file)])

    with patch.object(
        sys, "argv", ["pr-agent", "commit", "--model", "test", "--dry-run"]
    ):
        with pytest.raises(SystemExit) as exc:
            main()
        assert exc.value.code == 0
