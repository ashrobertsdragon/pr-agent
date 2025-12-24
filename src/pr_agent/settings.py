from pydantic import AliasChoices, Field, model_validator
from pydantic_settings import (
    BaseSettings,
    CliApp,
    CliPositionalArg,
    SettingsConfigDict,
)

from pr_agent.models import Command


class Settings(BaseSettings):
    """Main application settings."""

    model_config = SettingsConfigDict(
        cli_parse_args=True, cli_implicit_flags=True, env_prefix="PR_AGENT_"
    )

    command: CliPositionalArg[Command] = Field(
        ...,
        description="The command to execute (commit or pr).",
    )

    model: str = Field(
        ...,
        description=(
            "The AI model to use (e.g., openai:gpt-4o, "
            "anthropic:claude-3-5-sonnet-latest)."
        ),
        validation_alias=AliasChoices("m", "model"),
    )

    extra_instructions: str | None = Field(
        None,
        description="Extra instructions for the AI.",
        validation_alias=AliasChoices("e", "extra-instructions"),
    )

    dry_run: bool = Field(
        False,
        description="Print the commit message without committing.",
        validation_alias=AliasChoices("d", "dry-run"),
    )

    repository: str = Field(
        default=".",
        description="The git repository path.",
        validation_alias=AliasChoices("r", "repository"),
    )

    base_branch: str = Field(
        "main",
        description="The base branch to compare against.",
        validation_alias=AliasChoices("b", "base", "base-branch"),
    )

    @model_validator(mode="after")
    def validate_args(self) -> "Settings":
        """Validate arguments."""
        if self.dry_run and self.command == Command.PR:
            raise ValueError(
                "`dry-run` option is not supported for pull requests."
            )
        if self.base_branch != "main" and self.command == Command.COMMIT:
            raise ValueError(
                "`base-branch` option is not supported for commits."
            )
        return self


def get_settings(args: list[str] | None = None) -> Settings:
    """Get application settings."""
    return CliApp.run(Settings, cli_args=args)
