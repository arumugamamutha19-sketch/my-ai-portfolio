# 2. AI coding: code written by AI, one bug, the fix

## Code written by AI
`llm.py` in the mini-project (the part that calls the Groq API and checks the AI's answer) was written with Claude. Full file: [../4-ai-mini-project/llm.py](../4-ai-mini-project/llm.py).

## The bug I found
**Symptom:** after clicking "Draft student alert + parent message", the app showed:
```
Groq API error (status 404). Please try again.
```
The tables worked, so the problem was only in the AI call.

**How I found it**
1. The message came from the error handling in `llm.py` (`groq.APIStatusError`, status 404 = "not found").
2. The key was accepted (a wrong key would give 401), so the request reached Groq but something it asked for did not exist.
3. The only thing in the request that could be "not found" was the model name. I checked Groq's deprecation notices: `llama-3.3-70b-versatile`, the model in the AI-written code, was retired on 16 August 2026.

**The original line (AI-written, outdated):**
```python
MODEL = "llama-3.3-70b-versatile"
...
max_tokens=500,
```
**The fix:**
```python
MODEL = "openai/gpt-oss-120b"
...
max_tokens=1500,
```
I also raised `max_tokens` because `openai/gpt-oss-120b` is a reasoning model: it uses part of the token budget for thinking, and 500 could leave too little for the message itself.

**Result after the fix:** the messages were drafted and the "Numbers used" box matched the numbers in the messages. The v1 vs v2 evaluation then ran 40 real model calls without API errors.

## What I learned
- AI-written code can use facts that were true when the AI was trained but are out of date today (here, a model name). Always check external names, versions and limits against the provider's current documentation.
- Good error messages in the app ("Groq API error (status 404)") made the bug fast to locate.
