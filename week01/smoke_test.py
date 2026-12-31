import os, httpx
from dotenv import load_dotenv

load_dotenv()
resp = httpx.post(
    f"{os.environ['LLM_BASE_URL']}/chat/completions",
    headers={"Authorization": f"Bearer {os.environ['LLM_API_KEY']}"},
    json={
        "model": os.environ["LLM_MODEL"],
        "messages": [{"role": "user", "content": "用一句话介绍你自己"}],
    },
    timeout=60,
)
print(resp.status_code)
print(resp.json()["choices"][0]["message"]["content"])
print("usage:", resp.json()["usage"])