import os
import streamlit as st
import anthropic
import pandas as pd
from shared.llm import MODEL, MAX_OUTPUT_TOKENS, MAX_TOOL_ITERATIONS, within_input_limit
from shared.tools import TOOLS, run_tool

SYSTEM_PROMPT = (
    "You are a data analyst assistant embedded in a CSV exploration app. "
    "The user has already uploaded a dataset, which you can inspect only through the "
    "provided tools -- never guess numbers, always call a tool to check. "
    "Answer concisely, citing the specific figures the tools return."
)


def _get_api_key() -> str:
    sidebar_key = st.session_state.get("assistant_api_key", "")
    return sidebar_key or os.environ.get("ANTHROPIC_API_KEY", "")


def _visible_text(content) -> str:
    if isinstance(content, str):
        return content
    return "\n".join(block["text"] for block in content if block.get("type") == "text")


def _clean_block(block) -> dict:
    if block.type == "text":
        return {"type": "text", "text": block.text}
    if block.type == "tool_use":
        return {"type": "tool_use", "id": block.id, "name": block.name, "input": block.input}
    return block.model_dump()


def _run_loop(client: anthropic.Anthropic, messages: list, df: pd.DataFrame) -> str:
    for _ in range(MAX_TOOL_ITERATIONS):
        if not within_input_limit(client, messages, system=SYSTEM_PROMPT, tools=TOOLS):
            return "This conversation has grown too large for the assistant's input limit. Please start a new question."

        response = client.messages.create(
            model=MODEL,
            max_tokens=MAX_OUTPUT_TOKENS,
            system=SYSTEM_PROMPT,
            tools=TOOLS,
            messages=messages,
        )
        messages.append({"role": "assistant", "content": [_clean_block(b) for b in response.content]})

        if response.stop_reason != "tool_use":
            return _visible_text(messages[-1]["content"]) or "(no response)"

        tool_results = [
            {"type": "tool_result", "tool_use_id": block.id, "content": run_tool(block.name, block.input, df)}
            for block in response.content
            if block.type == "tool_use"
        ]
        messages.append({"role": "user", "content": tool_results})

    return "The assistant used too many tool calls to answer this question. Try asking something more specific."


def render(df: pd.DataFrame):
    st.header("Ask QuickEDA")

    st.text_input(
        "Anthropic API key (optional if ANTHROPIC_API_KEY is set in your environment)",
        type="password",
        key="assistant_api_key",
    )

    api_key = _get_api_key()
    if not api_key:
        st.info("Enter an API key above, or set the ANTHROPIC_API_KEY environment variable, to use the assistant.")
        return

    if "assistant_messages" not in st.session_state:
        st.session_state["assistant_messages"] = []
    messages = st.session_state["assistant_messages"]

    for msg in messages:
        text = _visible_text(msg["content"])
        if text:
            with st.chat_message(msg["role"]):
                st.markdown(text)

    question = st.chat_input('Ask about this dataset (e.g. "how many missing values in column X?")')
    if not question:
        return

    messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    client = anthropic.Anthropic(api_key=api_key)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            final_text = _run_loop(client, messages, df)
        st.markdown(final_text)
