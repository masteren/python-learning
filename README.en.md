# Learning Python — Backend Step by Step with a Real Project

[中文](README.md) | [日本語](README.ja.md) | **English**

The core of my portfolio app [AI Live Shop](https://github.com/masteren/ai-live-shop) (FastAPI) hollowed out into **8 steps and 32 TODOs**. Starting from a skeleton that runs, you write it back step by step to learn Python and backend development. Each step has lecture notes (`docs/`, in Chinese, with Japanese phrases for interviews).

## Getting started

macOS / Linux:

```bash
python3 -m venv venv && source venv/bin/activate   # Python 3.12+
pip install -r requirements-dev.txt
cp .env.example .env        # SQLite; no LLM / VOICEVOX / Docker needed
uvicorn app.main:app --reload
```

Windows (PowerShell):

```powershell
python -m venv venv                # Python 3.12+
venv\Scripts\Activate.ps1          # If scripts are blocked, run once: Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
pip install -r requirements-dev.txt
copy .env.example .env
uvicorn app.main:app --reload
```

Search the code for `TODO: (`, read the notes → write it yourself → compare with the commented answer → run the tests until green. The answers are the same-named files in the original project.

## Roadmap

| Step | Notes | Python | Backend |
|---|---|---|---|
| 1 | [Startup and routing](docs/第1步_启动和路由.md) | Decorators, `async def` | Routing, JSON |
| 2 | [Product API and DB](docs/第2步_商品API和数据库.md) | Classes, type hints | ORM, dependency injection |
| 3 | [Login](docs/第3步_登录认证.md) | `try/except`, `hashlib` | Password hashing, cookies, CSRF |
| 4 | [Cart](docs/第4步_购物车.md) | Catching specific exceptions | Unique constraints, race conditions |
| 5 | [Orders, no overselling](docs/第5步_下单和防超卖.md) | List comprehensions | Transactions, conditional UPDATE |
| 6 | [WebSocket live](docs/第6步_WebSocket直播.md) | `asyncio.gather` | WebSocket, rate limiting |
| 7 | [AI host](docs/第7步_AI主播.md) | `asyncio.Queue`, regex | Queues, validating LLM output |
| 8 | [Switching LLMs](docs/第8步_LLM切换.md) | `Protocol` | External APIs, mocking |

When everything is done, all 191 `pytest` tests pass.
