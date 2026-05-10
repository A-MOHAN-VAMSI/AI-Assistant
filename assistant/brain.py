import os
import json
import ollama

from memory.memory import load_memory, save_memory

SYSTEM_PROMPT = (
    "You are Nova, a helpful AI assistant. "
    "Be concise and accurate. If the user request is ambiguous, ask a clarifying question. "
    "Do not claim you performed actions you cannot perform. "
    "When responding, prefer short, actionable answers."
)


def _ensure_memory_schema(mem: dict) -> dict:
    if not isinstance(mem, dict):
        mem = {}

    mem.setdefault("history", [])  # list of {role, content}
    mem.setdefault("facts", {})   # arbitrary key->value
    return mem


def ask_ai(prompt: str) -> str:
    mem = _ensure_memory_schema(load_memory() if os.path.exists("memory/data.json") else {})

    # Keep last N turns to control context size
    history = mem.get("history", [])
    max_history_msgs = 12
    trimmed_history = history[-max_history_msgs:]

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.extend(trimmed_history)
    messages.append({"role": "user", "content": prompt})

    response = ollama.chat(
        model="llama3",
        messages=messages,
    )

    content = response["message"]["content"]

    # Update rolling history
    trimmed_history.append({"role": "user", "content": prompt})
    trimmed_history.append({"role": "assistant", "content": content})
    mem["history"] = trimmed_history[-max_history_msgs:]

    save_memory(mem)

    return content

