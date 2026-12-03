# langchain-mcp-adapters

A study project: a LangChain agent (Claude) that uses tools from a local MCP server.

## Setup

```bash
uv sync
```

Create a `.env` file:

```
ANTHROPIC_API_KEY=your-key-here
```

## Run

```bash
uv run main.py
```

The agent uses the `add` and `multiply` tools from `servers/math_server.py` to answer a math question.

## Example

Question (set in `main.py`):

```
What is 5 + 10 multiplied by 3?
```

Answer:

```
5 + 10 × 3 = 35. Multiplication comes before addition, so 10 × 3 = 30 first, then 5 + 30 = 35.
```

To ask something else, change the `content` text in `main.py`:

```python
result = await agent.ainvoke(
    {"messages": [{"role": "user", "content": "What is 7 multiplied by 6, plus 8?"}]}
)
```

Other questions to try:

- `What is 12 + 30?`
- `Multiply 4 by 25, then add 10.`
