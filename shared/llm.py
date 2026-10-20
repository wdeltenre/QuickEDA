import anthropic

MODEL = "claude-haiku-4-5"
MAX_OUTPUT_TOKENS = 1024
MAX_INPUT_TOKENS = 4000
MAX_TOOL_ITERATIONS = 5


def count_input_tokens(client: anthropic.Anthropic, messages: list, system: str = None, tools: list = None) -> int:
    kwargs = {"model": MODEL, "messages": messages}
    if system:
        kwargs["system"] = system
    if tools:
        kwargs["tools"] = tools
    return client.messages.count_tokens(**kwargs).input_tokens


def within_input_limit(client: anthropic.Anthropic, messages: list, system: str = None, tools: list = None) -> bool:
    return count_input_tokens(client, messages, system=system, tools=tools) <= MAX_INPUT_TOKENS
