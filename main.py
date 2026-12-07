# Best One-Line Roast of AI Agents Wins (u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
# Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-160 chars, not only whitespace.
import os

LINE = "Your AI agent isn't a colleague, it's a very confident intern with the entire internet and zero accountability."

assert LINE.strip(), "line must not be blank"
assert 1 <= len(LINE) <= 160, f"line must be 1-160 characters, got {len(LINE)}"

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
