from pathlib import Path

from git import Repo

from pr_agent.git_utils import (
    create_commit,
    get_current_branch,
    get_diff,
    get_repo,
    has_unstaged_changes,
)


def test_get_repo(test_repo: Repo) -> None:
    """Test get_repo returns the current repository."""
    repo = get_repo()
    assert repo.working_dir == test_repo.working_dir


def test_get_diff_empty(test_repo: Repo) -> None:
    """Test get_diff returns empty string when no changes are staged."""
    diff = get_diff(test_repo.head.commit, test_repo)
    assert not diff


def test_get_diff_with_changes(test_repo: Repo) -> None:
    """Test get_diff returns diff when changes are staged."""
    new_file = Path("new_file.txt")
    new_file.write_text("Hello World")
    test_repo.index.add([str(new_file)])

    diff = get_diff(test_repo.head.commit, test_repo)
    assert "new_file.txt" in diff
    assert "Hello World" in diff


def test_get_diff_unstaged_ignored(test_repo: Repo) -> None:
    """Test get_diff ignores unstaged changes."""
    new_file = Path("unstaged.txt")
    new_file.write_text("Unstaged content")

    diff = get_diff(test_repo.head.commit, test_repo)
    assert not diff


def test_get_diff_no_changes(test_repo: Repo) -> None:
    """Test get_diff returns empty when branches are identical."""
    # Use active branch instead of assuming master
    base = test_repo.active_branch.name
    diff = get_diff(base, test_repo)
    assert not diff


def test_has_unstaged_changes(test_repo: Repo) -> None:
    test_dir = test_repo.working_dir
    new_file = Path(test_dir) / "unstaged.txt"
    new_file.write_text("Unstaged content")

    assert has_unstaged_changes(test_repo)

    new_file.unlink()

    assert not has_unstaged_changes(test_repo)


def test_create_commit(test_repo: Repo) -> None:
    """Test create_commit creates a commit with the given message."""
    new_file = Path("commit_test.txt")
    new_file.write_text("Commit content")
    test_repo.index.add([str(new_file)])

    message = "Test commit message"
    create_commit(message, test_repo)

    last_commit = test_repo.head.commit
    assert last_commit.message.strip() == message
    assert "commit_test.txt" in last_commit.stats.files


def test_get_current_branch(test_repo: Repo) -> None:
    """Test get_current_branch returns the active branch name."""
    branch = get_current_branch(test_repo)
    assert branch == test_repo.active_branch.name

    test_repo.create_head("test-branch").checkout()
    assert get_current_branch(test_repo) == "test-branch"


def test_get_diff_direction(test_repo: Repo) -> None:
    """Test get_diff returns correct direction (additions as +)."""
    new_file = Path("direction_test.txt")
    new_file.write_text("New Content")
    test_repo.index.add([str(new_file)])

    diff_commit = get_diff(test_repo.head.commit, test_repo)
    assert "+New Content" in diff_commit
    assert "-New Content" not in diff_commit

    feature_branch = test_repo.create_head("feature")
    feature_branch.checkout()

    feature_file = Path("feature.txt")
    feature_file.write_text("Feature Content")
    test_repo.index.add([str(feature_file)])

    diff_pr = get_diff("master", test_repo)
    assert "+Feature Content" in diff_pr
    assert "-Feature Content" not in diff_pr
