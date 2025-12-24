from pydantic_ai.models.test import TestModel

from pr_agent.agent import get_agent


def test_get_commit_agent_config() -> None:
    """Test that get_commit_agent returns a correctly configured agent."""
    agent = get_agent("test", "test-prompt")
    assert isinstance(agent.model, TestModel)


def test_get_pr_agent_config() -> None:
    """Test that get_pr_agent returns a correctly configured agent."""
    agent = get_agent("test", "test-prompt")
    assert isinstance(agent.model, TestModel)
