import sys
from pathlib import Path

from git import GitError, Repo
from pydantic_ai import Agent, AgentRunError

from pr_agent.agent import get_agent
from pr_agent.git_utils import (
    create_commit,
    get_diff,
    get_repo,
    has_unstaged_changes,
)
from pr_agent.models import Command, Message
from pr_agent.settings import Settings, get_settings


def _read_prompt(prompt_path: Path) -> str:
    """Read a prompt file."""
    return prompt_path.read_text()


def _run_agent(agent: Agent[None, Message], prompt: str) -> str:
    """Run the agent.

    Args:
        agent: The agent to run.
        prompt: The prompt to use.

    Returns:
        The generated output.

    Exits with an error if the agent fails.
    """
    try:
        result = agent.run_sync(prompt)
        return str(result.output)
    except AgentRunError as e:
        print(f"Error during generation: {e}")
        sys.exit(1)


def _get_diff(repo: Repo, settings: Settings) -> str:
    """Get the diff for the command."""
    if has_unstaged_changes(repo):
        print("Unstaged changes found. Use 'git add' to stage changes.")
        sys.exit(1)

    other = (
        repo.head.commit
        if settings.command == Command.COMMIT
        else settings.base_branch
    )

    try:
        diff = get_diff(other, repo)
    except GitError as e:
        print(f"Error getting diff: {e}")
        sys.exit(1)
    if not diff.strip():
        print("No staged changes found.")
        sys.exit(1)

    return diff


def _print_response(response: str, command: Command) -> None:
    print(f"Generated {str(command)}:")
    print("-------------------------")
    print(response)
    print("-------------------------\n")
    print("Copy the title and body above.")


def _handle_commit(settings: Settings, repo: Repo, message: str) -> None:
    """Handle the commit command.

    Args:
        settings: Application settings.
    """
    if settings.dry_run:
        print(
            "Dry run: Commit not created. Usage: --no-dry-run "
            "(or omit flag if default false)"
        )
        return

    create_commit(message, repo)
    print("Committed successfully.")


def run_app(args: list[str] | None = None) -> bool:
    """Run the application.

    Returns:
        bool: True (1) if the application should exit with an error code.
    """
    try:
        settings: Settings = get_settings(args)
    except Exception as e:
        print(f"Configuration error: {e}")
        return True

    repo = get_repo(settings.repository)
    diff = _get_diff(repo, settings)
    print(f"Generating {str(settings.command)} using {settings.model}...")

    match settings.command:
        case Command.COMMIT:
            system_prompt_file = (
                Path(__file__).parent / "prompts" / "commit.txt"
            )
        case Command.PR:
            system_prompt_file = Path(__file__).parent / "prompts" / "pr.txt"
        case _:
            print("No command specified. Usage: pr-agent [commit|pr] ...")
            return True

    system_prompt = _read_prompt(system_prompt_file)
    agent = get_agent(settings.model, system_prompt)

    response = _run_agent(agent, diff)

    _print_response(response, settings.command)

    if settings.command == Command.COMMIT:
        _handle_commit(settings, repo, response)
    return False


def main() -> None:
    """Main entry point for the application."""
    exit_code = run_app()
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
