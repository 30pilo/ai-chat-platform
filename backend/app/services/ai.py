import re
from app.ai.llm import generate

USER_MEMORY = {}

SYSTEM_PROMPT = {
    "role": "system",
    "content": "You are a helpful AI assistant. Keep answers short and clear."
}

def generate_ai_response(messages, user_id=None):
    if user_id is None:
        user_id = "default_user"

    # memory取得
    memory = USER_MEMORY.get(user_id, {})

    # system + memoryを追加
    formatted_messages = [SYSTEM_PROMPT]

    if memory.get("name"):
        formatted_messages.append({
            "role": "system",
            "content": f"User name is {memory['name']}"
        })

    # add the past conversation
    formatted_messages += messages

    # register name
    last_user = next(
        (m["content"] for m in reversed(messages) if m["role"] == "user"),
        None
    )

    if not last_user:
        return "No input found"

    text = last_user.lower().strip()

    import re
    name_match = re.search(r"(my name is|i am|i'm)\s+(.+)", text)

    if name_match:
        name = name_match.group(2).strip()

        USER_MEMORY.setdefault(user_id, {})
        USER_MEMORY[user_id]["name"] = name

        return f"Nice to meet you, {name}!"

    # call AI
    return generate(formatted_messages)