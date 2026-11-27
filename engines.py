import os, asyncio, aiohttp
from config import OR, GROQ, GH, MIS, COH, RULE

def u(a, b, c=""): return "https://" + a + "." + b + c

async def call_openai(s, url, key, model, sys_msg, q):
    if not key: return ""
    h = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
    d = {"model": model, "temperature": 0.0, "messages": [{"role": "system", "content": sys_msg}, {"role": "user", "content": q}]}
    try:
        async with s.post(url, json=d, headers=h, timeout=14) as r:
            res = await r.json()
            return res["choices"][0]["message"]["content"]
    except Exception:
        return ""

async def call_cohere(s, q):
    if not COH: return ""
    h = {"Authorization": f"Bearer {COH}", "Content-Type": "application/json"}
    d = {"model": "command-a-03-2025", "temperature": 0.0, "messages": [{"role": "system", "content": RULE}, {"role": "user", "content": q}]}
    try:
        async with s.post(u("api", "cohere.com", "/v2/chat"), json=d, headers=h, timeout=14) as r:
            res = await r.json()
            return res["message"]["content"][0]["text"]
    except Exception:
        return ""

async def gather_all(q):
    lines = [l.split("|") for l in open("models.txt", encoding="utf-8") if "|" in l] if os.path.exists("models.txt") else []
    async with aiohttp.ClientSession() as s:
        tasks = [call_openai(s, u("openrouter", "ai", "/api/v1/chat/completions"), OR, m[1].strip(), RULE + "\n" + m[2].strip(), q) for m in lines if len(m) >= 3]
        tasks += [
            call_openai(s, u("api", "groq.com", "/openai/v1/chat/completions"), GROQ, "llama-3.3-70b-versatile", RULE, q),
            call_openai(s, u("models.inference.ai", "azure.com", "/chat/completions"), GH, "gpt-4o", RULE, q),
            call_openai(s, u("api", "mistral.ai", "/v1/chat/completions"), MIS, "mistral-large-latest", RULE, q),
            call_cohere(s, q)
        ]
        res = await asyncio.gather(*tasks)
    return "\n---\n".join([a for a in res if a])
  
