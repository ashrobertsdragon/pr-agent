from pydantic_ai import Agent

from pr_agent.models import Message


def get_agent(model_name: str, system_prompt: str) -> Agent[None, Message]:
    """Create an agent for generating commit or PR messages.

    Args:
        model_name: The name of the AI model to use.
        system_prompt: The system prompt to use.

    Returns:
        Configured Agent instance.
    """
    return Agent(
        model=model_name,
        output_type=Message,
        system_prompt=system_prompt,
    )
