import re

USER_MEMORY = {}

def generate_ai_response(messages, user_id=None):
    if user_id is None:
        user_id = "default_user"

    last_user = next(
        (m["content"] for m in reversed(messages) if m["role"] == "user"),
        None
    )

    if not last_user:
        return "No input found"

    text = last_user.lower().strip()

    # 1. register name
    name_match = re.search(r"my name is (.+?)[.!?]?$", text)
    if name_match:
        name = name_match.group(1).strip()

        USER_MEMORY.setdefault(user_id, {})
        USER_MEMORY[user_id]["name"] = name

        return f"Nice to meet you, {name}!"

    # 2. check name
    if "what is my name" in text:
        name = USER_MEMORY.get(user_id, {}).get("name")
        if name:
            return f"Your name is {name}."
        return "I don't know your name yet."

    # 3. fallback
    return f"You said: {last_user}"