from enum import Enum

from pydantic import BaseModel


class Command(Enum):
    """Supported commands."""

    COMMIT = "commit"
    PR = "pr"

    def __str__(self) -> str:
        """Return the string representation of the command."""
        return {
            self.COMMIT: "commit message",
            self.PR: "Pull Request description",
        }[self]


class Message(BaseModel):
    """Model for a git commit or Pull Request message."""

    title: str
    body: str

    def __str__(self) -> str:
        """Return the formatted commit message."""
        return f"{self.title}\n\n{self.body}"
