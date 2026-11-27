import re, random, asyncio
from google import genai
from google.genai import types
from duckduckgo_search import DDGS
from config import GEM_KEYS, RULE
from engines import gather_all

def block_math(q):
    m = re.search(r'(\d+)\s*\+\s*(\d+)', q)
    if not m: return ""
    a, b = m.group(1)[::-1], m.group(2)[::-1]
    carry, steps, total = 0, [], ""
    for i in range(0, max(len(a), len(b)), 3):
        c1, c2 = int(a[i:i+3][::-1] or 0), int(b[i:i+3][::-1] or 0)
        s = c1 + c2 + carry
        carry, rem = divmod(s, 1000)
        total = f"{rem:03d}" + total
        steps.append(f"({c1}+{c2})={s}")
    if carry: total = str(carry) + total
    return f"حساب كتلي مؤكد: {int(total):,} | خطوات: {' ثم '.join(steps)}"
  def detective_search(q, client):
    trail, curr = [], q
    for step in range(1, 4):
        try:
            res = DDGS().text(curr, max_results=2)
            info = " | ".join([r.get("body", "") for r in res])
            if not info: break
            trail.append(f"[خيط {step}]: {info}")
            if step < 3:
                nxt = client.models.generate_content(model="gemini-2.5-flash", contents=f"من النص:\n{info}\nاكتب 3 كلمات بحث لأهم تقنية أو كيان مرتبط به:")
                curr = nxt.text.strip().replace('"', '')
        except Exception: break
    return "\n".join(trail)

async def process_query(q, img_bytes=None, depth="fast"):
    keys = [k for k in GEM_KEYS if k]
    random.shuffle(keys)
    math_res = block_math(q)
    drafts = await gather_all(q) if depth == "deep" else ""
    for key in keys:
        try:
            client = genai.Client(api_key=key)
            web = detective_search(q, client) if depth == "deep" else ""
            prompt = f"السؤال: {q}\n{math_res}\nبحث المحقق:\n{web}\nآراء المحركات:\n{drafts}\nأجب كـ Yogo AI بصرامة علمية ودقة مطلقة."
            contents = [prompt, types.Part.from_bytes(data=img_bytes, mime_type="image/jpeg")] if img_bytes else [prompt]
            cfg = types.GenerateContentConfig(system_instruction=RULE, temperature=0.0, thinking_config=types.ThinkingConfig(thinking_budget=1024 if depth=="deep" else 0))
            res = client.models.generate_content(model="gemini-2.5-flash", contents=contents, config=cfg)
            return res.text
        except Exception: continue
    return drafts or "تعذر الاتصال حالياً، حاول بعد دقيقة."
  
