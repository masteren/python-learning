# Learning Python — Backend Step by Step with a Real Project

[中文](README.md) | [日本語](README.ja.md) | **English**

The textbook is a real project: my portfolio app [AI Live Shop](https://github.com/masteren/ai-live-shop) (an AI host sells products in a live stream; the backend is Python + FastAPI). I hollowed out its core code into TODOs and, starting from a skeleton that runs, **write it back step by step** to learn Python and backend development.

- **8 steps, 32 TODOs**, from easy to hard: routing → database → login → cart → orders → real-time communication → AI → external APIs
- The skeleton **runs as is**. Each finished TODO brings part of the app to life, visible in the browser, and more pytest tests pass
- Every step has lecture notes (`docs/`, in Chinese): explanations + Japanese terms + Japanese phrases to use in presentations and interviews + self-check questions
- Goal: by the end, be able to explain every design decision in this project in Japanese (portfolio presentations and job interviews)

## 1. Setup (once)

```bash
cd ~/Projects/python-learning
python3.13 -m venv venv         # 3.12 or later works; check yours with `ls /opt/homebrew/bin/python3*`
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements-dev.txt
cp .env.example .env              # practice settings: SQLite, no LLM, no VOICEVOX
```

> No MySQL, Docker or API keys needed. The database is a file, `live.db`, created automatically in the project.

## 2. Run

```bash
uvicorn app.main:app --reload
```

| Open | Available |
|---|---|
| http://127.0.0.1:8000/hello | From the start (example in the skeleton) |
| http://127.0.0.1:8000/docs | From the start (auto-generated API docs) |
| http://127.0.0.1:8000/ | After (1-b) (the live page) |

`--reload`: the server restarts when you save a file, so just refresh the browser after changing code.

## 3. Working on a TODO

A TODO in the code looks like this:

```python
    # TODO: (2-a) 用 select 查出「正在卖的商品」(is_active 为 True),按 id 排序
    # rows = await db.execute(select(Product).where(Product.is_active.is_(True)).order_by(Product.id))
    # return list(rows.scalars())
    return []  # ← 占位:做完 TODO 后删掉
```

(Comments in the code are in Chinese.)

1. Read the matching section of the lecture notes (each section ends with 👉 and the TODO number)
2. Think about how you'd write it, then look at the commented-out answer
3. Uncomment it (VS Code: select and press `Cmd + /`) and **delete the `# ← 占位` placeholder line**
4. Run that step's tests and make sure they turn green

Lines starting with `# ` are answer code; lines starting with `# # ` (one `#` remains after uncommenting) are explanatory comments from the original project — keep them.

Comments like `# noqa: F401  (2-b 用到)` at the end of a line: until the answer is uncommented, the imported name is "unused" and the editor warns about it. `noqa` silences flake8 for that line, and the parentheses say which TODO uses it. After that TODO, you can remove it or keep it.

## 4. Roadmap

Go in order from 1 to 8. Search for `TODO: (` in VS Code to see all 32.

| Step | Notes | Python you learn | Backend you learn |
|---|---|---|---|
| 1 | [Startup and routing](docs/第1步_启动和路由.md) | Decorators, `async def`, dict, conditional expressions | Routing, JSON, API docs |
| 2 | [Product API and database](docs/第2步_商品API和数据库.md) | Classes, type hints, `await` | ORM, SQL, dependency injection, 404 |
| 3 | [Login and authentication](docs/第3步_登录认证.md) | f-strings, `try/except`, `secrets`, `hashlib`, tuples | Password hashing, sessions, cookies, CSRF |
| 4 | [Cart](docs/第4步_购物车.md) | Catching specific exceptions (`IntegrityError`) | Unique constraints, race conditions |
| 5 | [Orders and preventing overselling](docs/第5步_下单和防超卖.md) | for loops, list comprehensions, `sum` | Transactions, conditional UPDATE, rollback |
| 6 | [WebSocket live stream](docs/第6步_WebSocket直播.md) | `deque`, `set`, `asyncio.gather`, `async with` | WebSocket, broadcasting, rate limiting |
| 7 | [AI host](docs/第7步_AI主播.md) | `asyncio.Queue`, background tasks, regular expressions, `json` | Queues, fallbacks, validating LLM output |
| 8 | [Switching LLMs](docs/第8步_LLM切换.md) | `Protocol` (interfaces), HTTP requests (httpx) | Calling external APIs, mocking |

After each step, run these tests and make sure they all pass. Run them from the project root **with the venv activated** (`(venv)` before the prompt), or you'll get `command not found: pytest`:

| Step | TODOs | Files changed | Run afterwards |
|---|---|---|---|
| 1 | 1-a〜1-c | main.py | `pytest tests/test_ai_host.py -k meta` |
| 2 | 2-a〜2-c | queries.py, routers/products.py | `pytest tests/test_products.py` |
| 3 | 3-a〜3-f | routers/auth.py | `pytest tests/test_guest.py` (the 3 rate-limit tests left in `test_auth.py` pass after step 6) |
| 4 | 4-a〜4-c | routers/cart.py | `pytest tests/test_checkout.py -k "capped or add_to_cart or rolls_back or inactive"` |
| 5 | 5-a〜5-d | routers/orders.py | `pytest tests/test_checkout.py` |
| 6 | 6-a〜6-d | ratelimit.py, ws.py, main.py | `pytest tests/test_ratelimit.py tests/test_history.py tests/test_auth.py` |
| 7 | 7-a〜7-g | ai_host.py | `pytest tests/test_ai_host.py` |
| 8 | 8-a〜8-b | llm.py | `pytest` (all 191 pass = done) |

How the number of failures changes when running the full suite (if you go in order):

```
skeleton 71 → step 1 68 → step 2 63 → step 3 43 → step 4 39 → step 5 35 → step 6 28 → step 7 11 → step 8 0
```

## 5. Parts that are not hollowed out

The admin pages (`routers/admin.py`), speech synthesis (`tts.py`), the crowd bot (`bot.py`), the frontend (`app/static/`) and database migrations (`migrations/`) are the complete original code — good material for reading code.

## 6. Checking answers

The answers are the files with the same names in the original project [ai-live-shop](https://github.com/masteren/ai-live-shop). Its study notes `docs/learning/01〜27` explain how each design came about (including the pitfalls), and the lecture notes reference those numbers.

## Assets

- 3D model: not included in this repository. It uses pixiv's [VRM sample model](https://vrm.dev/licenses/1.0/) (`hana.vrm`)
- Voice: [VOICEVOX](https://voicevox.hiroshiba.jp/) (Zundamon). The practice setting is `TTS_PROVIDER=none` (text only)
