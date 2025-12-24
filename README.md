# PR Agent

AI-powered CLI tool to generate git commit messages and Pull Request descriptions using specific AI models. Built with [PydanticAI](https://github.com/pydantic/pydantic-ai) and [Pydantic Settings](https://github.com/pydantic/pydantic-settings).

## Features

- **Commit Message Generation**: Generates Conventional Commits based on staged changes.
- **PR Description Generation**: Creates structured PR titles and descriptions based on branch diffs.
- **Model Agnostic**: Supports various LLMs (OpenAI, Anthropic, etc.) via PydanticAI.
- **Configurable**: helper instructions and dry-run modes.

## Installation

Requires Python 3.10+.

```bash
# Clone the repository
git clone https://github.com/ashro/pr-agent.git
cd pr-agent
```

## Configuration

Configuration can be provided via command-line arguments or environment variables (prefixed with `PR_AGENT_`).

### Required Settings

- `--model` / `PR_AGENT_MODEL`: The AI model to use (e.g., `openai:gpt-4o`, `anthropic:claude-3-5-sonnet-latest`).

### provider Keys

Ensure you have the appropriate API keys set in your environment for the chosen model provider (e.g., `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`).

*Note*: THe API keys are passed directly to the PydanticAI client via environment variables and do not use the `PR_AGENT_` prefix.

## Usage

The tool provides two main subcommands: `commit` and `pr`.

### Generate Commit Message

Stage your changes first (`git add ...`), then run:

```bash
# Run with a specific model
uv run pr-agent --model openai:gpt-4o commit

# Dry run (print message only)
uv run pr-agent --model openai:gpt-4o commit --dry-run
```

#### Options

- `--extra-instructions <str>`: Provide additional context or rules to the AI.
- `--dry-run`: Do not execute the commit command.

### Generate PR Description

Compares the current branch against a base branch (default: `main`).

```bash
uv run pr-agent --model openai:gpt-4o pr

# targeted base branch
uv run pr-agent --model openai:gpt-4o pr --base-branch develop
```

#### Options

- `--base-branch <str>`: The branch to compare against (default: `main`).
- `--extra-instructions <str>`: Additional context.

## Prompts

The prompts are stored in the `pr_agent/prompts` directory. You can modify them to suit your needs.

## Development

For convience, several Poe The Poet tasks are provided to run common development tasks.

```bash
# Run linting
uv run poe lint
uv run poe format

# Run type checking
uv run poe typecheck-mypy # requires dependency group typecheck-mypy
# or
uv run poe typecheck-typing # requires dependency group typecheck-ty
# or simply
uv run poe typecheck # works with either type checking dependency group installed

# Run all linting and type checking (requires at least one type checking dependency group installed)
uv run poe lint-all

# Run tests
uv run poe test

# Run tests with coverage
uv run poe test-cov
```
