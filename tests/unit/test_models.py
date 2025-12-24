from pr_agent.models import Message


def test_commit_message_valid() -> None:
    """Test creating a valid CommitMessage."""
    msg = Message(title="feat: add feature", body="Added a new feature")
    assert msg.title == "feat: add feature"
    assert msg.body == "Added a new feature"
    assert str(msg) == "feat: add feature\n\nAdded a new feature"
