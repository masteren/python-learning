# Python 学习 — 用一个真实的项目一步一步学后端

**中文** | [日本語](README.ja.md) | [English](README.en.md)

这里的教材是一个真实的项目：我的就职作品 [AIライブショップ](https://github.com/masteren/ai-live-shop)（AI 主播在直播里卖东西，后端用 Python + FastAPI 写）。我把其中的核心代码挖空成 TODO，从一个能跑的骨架开始，**一步一步把它写回去**，边写边学 Python 和后端开发。

- **8 步、32 个 TODO**，从易到难：路由 → 数据库 → 登录 → 购物车 → 下单 → 实时通信 → AI → 外部 API
- 骨架**原样就能启动**。每做完一个 TODO，就有一部分功能能用了，网页上看得到，pytest 也会多通过几个
- 每一步都有讲义（`docs/`）：中文讲解 + 日语术语 + 发表或面试时可以直接说的日语 + 自测问题
- 目标：学完之后，能用日语把这个项目的每个设计讲清楚（就職作品プレゼン和面试）

## 1. 准备（只做一次）

```bash
cd ~/Projects/python-learning
python3.13 -m venv venv         # 3.12 以上都可以；用 `ls /opt/homebrew/bin/python3*` 看看自己有哪个
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements-dev.txt
cp .env.example .env              # 练习用设置：SQLite、不用 LLM、不用 VOICEVOX
```

> 不需要 MySQL、Docker、API 密钥。数据库是项目里自动生成的一个文件 `live.db`。

## 2. 启动

```bash
uvicorn app.main:app --reload
```

| 打开 | 什么时候能用 |
|---|---|
| http://127.0.0.1:8000/hello | 一开始就能用（骨架自带的例子） |
| http://127.0.0.1:8000/docs | 一开始就能用（自动生成的 API 文档） |
| http://127.0.0.1:8000/ | 做完 (1-b) 之后（直播页面） |

`--reload`：保存文件后服务器会自动重启，所以改完代码直接刷新浏览器就行。

## 3. 怎么做 TODO

代码里的 TODO 长这样：

```python
    # TODO: (2-a) 用 select 查出「正在卖的商品」(is_active 为 True),按 id 排序
    # rows = await db.execute(select(Product).where(Product.is_active.is_(True)).order_by(Product.id))
    # return list(rows.scalars())
    return []  # ← 占位:做完 TODO 后删掉
```

1. 先读讲义对应的那一节（每节末尾有 👉 TODO 编号）
2. 先想一想自己会怎么写，再看下面注释掉的答案
3. 取消注释（VS Code：选中后按 `Cmd + /`），**删掉 `# ← 占位` 那一行**
4. 跑这一步的测试，确认变绿

`# ` 开头的是答案代码；`# # ` 开头的（取消注释后还剩一个 `#`）是原项目里的说明注释，保留就行。

行尾的 `# noqa: F401  (2-b 用到)` 这类注释：答案还没取消注释时，import 进来的东西「没被用到」，编辑器会提示。`noqa` 让 flake8 先别提示这一行，括号里写的是哪个 TODO 会用到它。做完那个 TODO 后，删掉也行，留着也行。

## 4. 学习路线

按 1 → 8 的顺序做。用 VS Code 搜 `TODO: (` 可以看到全部 32 个。

| 步 | 讲义 | 这一步学到的 Python 知识 | 后端知识 |
|---|---|---|---|
| 1 | [启动和路由](docs/第1步_启动和路由.md) | 装饰器、`async def`、dict、三元表达式 | 路由、JSON、API 文档 |
| 2 | [商品 API 和数据库](docs/第2步_商品API和数据库.md) | 类、类型标注、`await` | ORM、SQL、依赖注入、404 |
| 3 | [登录认证](docs/第3步_登录认证.md) | f-string、`try/except`、`secrets`、`hashlib`、元组 | 密码哈希、会话、Cookie、CSRF |
| 4 | [购物车](docs/第4步_购物车.md) | 捕获特定的异常（`IntegrityError`） | 唯一约束、竞态条件 |
| 5 | [下单和防超卖](docs/第5步_下单和防超卖.md) | for 循环、列表推导式、`sum` | 事务、带条件的 UPDATE、回滚 |
| 6 | [WebSocket 直播](docs/第6步_WebSocket直播.md) | `deque`、`set`、`asyncio.gather`、`async with` | WebSocket、广播、限流 |
| 7 | [AI 主播](docs/第7步_AI主播.md) | `asyncio.Queue`、后台任务、正则表达式、`json` | 队列、降级、校验 LLM 的输出 |
| 8 | [LLM 切换](docs/第8步_LLM切换.md) | `Protocol`（接口）、HTTP 请求（httpx） | 调用外部 API、模拟（mock） |

每一步做完后跑这些测试，确认全部通过（答案合わせ）。都要在项目根目录、**激活 venv 之后**（提示符前有 `(venv)`）再跑，否则会报 `command not found: pytest`：

| 步 | TODO | 改的文件 | 做完后跑 |
|---|---|---|---|
| 1 | 1-a〜1-c | main.py | `pytest tests/test_ai_host.py -k meta` |
| 2 | 2-a〜2-c | queries.py, routers/products.py | `pytest tests/test_products.py` |
| 3 | 3-a〜3-f | routers/auth.py | `pytest tests/test_guest.py`（`test_auth.py` 里剩下 3 个限流的测试，要等第6步做完才能通过） |
| 4 | 4-a〜4-c | routers/cart.py | `pytest tests/test_checkout.py -k "capped or add_to_cart or rolls_back or inactive"` |
| 5 | 5-a〜5-d | routers/orders.py | `pytest tests/test_checkout.py` |
| 6 | 6-a〜6-d | ratelimit.py, ws.py, main.py | `pytest tests/test_ratelimit.py tests/test_history.py tests/test_auth.py` |
| 7 | 7-a〜7-g | ai_host.py | `pytest tests/test_ai_host.py` |
| 8 | 8-a〜8-b | llm.py | `pytest`（全部 191 个通过 = 学完） |

全部测试一起跑时失败数的变化（按顺序做的话）：

```
骨架 71 → 第1步 68 → 第2步 63 → 第3步 43 → 第4步 39 → 第5步 35 → 第6步 28 → 第7步 11 → 第8步 0
```

## 5. 没有挖空的部分

管理后台（`routers/admin.py`）、语音合成（`tts.py`）、凑热闹 BOT（`bot.py`）、前端（`app/static/`）、数据库迁移（`migrations/`）都是完整的原版代码。可以当作「读代码」的材料。

## 6. 答案对照

答案就是原项目 [ai-live-shop](https://github.com/masteren/ai-live-shop) 里的同名文件。原项目的学习笔记 `docs/learning/01〜27` 写了每个设计是怎么来的（踩过的坑），讲义里会标出对应的编号。

## 素材

- 3D 模型：没有放进这个仓库。这里使用 pixiv 的 [VRM 示例模型](https://vrm.dev/licenses/1.0/)（`hana.vrm`）
- 语音：[VOICEVOX](https://voicevox.hiroshiba.jp/)（ずんだもん）。练习的设置是 `TTS_PROVIDER=none`（只显示文字）
