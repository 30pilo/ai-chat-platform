import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "llama3"

def generate(messages):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "messages": messages,
            "stream": False,
        },
        timeout=60,
    )

    response.raise_for_status()
    return response.json()["message"]["content"]