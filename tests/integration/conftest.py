import pytest
from pydantic_ai import Agent
from pydantic_ai.models.test import TestModel

from pr_agent.models import Message


@pytest.fixture
def mock_agent_commit() -> Agent[TestModel, Message]:
    """Create a mock agent for commit messages."""
    return Agent(
        model=TestModel(
            custom_output_text='{"title": "Test Commit", "body": "Test Body"}'
        ),
        output_type=Message,
    )


@pytest.fixture
def mock_agent_pr() -> Agent[TestModel, Message]:
    """Create a mock agent for PR descriptions."""
    return Agent(
        model=TestModel(
            custom_output_text='{"title": "Test PR", "body": "Test PR Body"}'
        ),
        output_type=Message,
    )
