# AI Chatbot — IBM Labs 5 + 4

One VS Code project; build the terminal chatbot first (Lab 5), then integrate it into a Flask website (Lab 4).

## macOS setup (Python 3.11)

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Choose `.venv/bin/python` as the Python interpreter in VS Code if needed.

## Files

- `chatbot.py`: BlenderBot terminal chatbot — code this first.
- `chatbot_llm.py`: SmolLM2 chatbot with chat templates — next.
- `app.py`: Flask backend — after the terminal chatbot works.

The important implementations are intentionally left for us to code and test together. The two original PDF labs are in `lab_instructions/`.

## End-of-project interview (60–90 seconds)

**WHAT** did I build? → **WHY** was it needed? → **HOW** does data move through the system? → **TEST** how did I verify it? → **LEARNED** what did I take away?
