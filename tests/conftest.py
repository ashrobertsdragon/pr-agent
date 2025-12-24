import os
from collections.abc import Generator
from pathlib import Path

import pytest
from git import Repo


@pytest.fixture
def test_repo(tmp_path: Path) -> Generator[Repo, None, None]:
    """Create a temporary git repository."""
    repo_dir = tmp_path / "repo"
    repo_dir.mkdir()
    repo = Repo.init(repo_dir)

    repo.config_writer(config_level="repository").set_value(
        "user", "name", "Test User"
    ).release()
    repo.config_writer().set_value(
        "user", "email", "test@example.com"
    ).release()

    readme = repo_dir / "README.md"
    readme.write_text("# Test Repo")
    repo.index.add([str(readme)])
    repo.index.commit("Initial commit")

    cwd = os.getcwd()
    os.chdir(repo_dir)
    yield repo
    os.chdir(cwd)
    repo.close()


@pytest.fixture(autouse=True)
def setup_asyncio_loop() -> Generator[None, None, None]:
    """Ensure an event loop exists for pydantic_ai."""
    import asyncio

    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    yield
    loop.close()
