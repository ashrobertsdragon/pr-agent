from git import Commit, Repo


def get_repo(path: str = ".") -> Repo:
    """Get the git repository object.

    Args:
        path: The path to the repository.

    Returns:
        The git repository object.
    """
    return Repo(path, search_parent_directories=True)


def get_current_branch(repo: Repo) -> str:
    """Get the name of the current branch.

    Args:
        repo: The git repository object.

    Returns:
        The name of the current branch.
    """
    return str(repo.active_branch)


def get_diff(other: str | Commit, repo: Repo) -> str:
    """Get the diff between the current and other.

    Args:
        other: The other branch/commit to compare against.
        repo: The git repository object.

    Returns:
        The diff of staged changes.
    """
    diff_index = repo.index.diff(other, create_patch=True, R=True)
    diffs: list[str] = []
    for diff in diff_index:
        if not diff.diff:
            continue
        diff_str = (
            diff.diff
            if isinstance(diff.diff, str)
            else diff.diff.decode("utf-8")
            if isinstance(diff.diff, bytes)
            else ""
        )
        diffs.append(f"--- {diff.a_path}\n+++ {diff.b_path}\n{diff_str}")

    return "\n".join(diffs)


def has_unstaged_changes(repo: Repo) -> bool:
    """Check if there are unstaged changes in the repository.

    Args:
        repo: The git repository object.

    Returns:
        True if there are unstaged changes, False otherwise.
    """
    return repo.is_dirty(index=False, untracked_files=True)


def create_commit(message: str, repo: Repo) -> None:
    """Create a git commit with the given message.

    Args:
        message: The commit message.
        repo: The git repository object.
    """
    repo.index.commit(message)
