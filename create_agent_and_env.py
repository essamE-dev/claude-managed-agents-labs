"""Create a coding-assistant Managed Agent and an unrestricted cloud environment."""
import anthropic

client = anthropic.Anthropic()  # ANTHROPIC_API_KEY, or an `ant auth login` profile

environment = client.beta.environments.create(
    name="coding-assistant-env",
    config={"type": "cloud", "networking": {"type": "unrestricted"}},
)

agent = client.beta.agents.create(
    name="Coding Assistant",
    model="claude-sonnet-5-5",  # Claude Sonnet 5.5
    system="You are a helpful coding assistant.",
    tools=[{"type": "agent_toolset_20260401"}],
)

print(f"agent id:       {agent.id}")
print(f"environment id: {environment.id}")
