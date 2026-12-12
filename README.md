# Python 学习 — 用真实项目一步一步学后端

**中文** | [日本語](README.ja.md) | [English](README.en.md)

把就职作品 [AIライブショップ](https://github.com/masteren/ai-live-shop)（FastAPI）的核心代码挖空成 **8 步、32 个 TODO**，从能跑的骨架开始一步一步写回去，边写边学 Python 和后端。每一步有讲义（`docs/`，含面试用的日语说法）。

## 开始

macOS / Linux：

```bash
python3 -m venv venv && source venv/bin/activate   # Python 3.12 以上
pip install -r requirements-dev.txt
cp .env.example .env        # SQLite，不需要 LLM / VOICEVOX / Docker
uvicorn app.main:app --reload
```

Windows（PowerShell）：

```powershell
python -m venv venv                # Python 3.12 以上
venv\Scripts\Activate.ps1          # 报“禁止运行脚本”时，先执行一次 Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
pip install -r requirements-dev.txt
copy .env.example .env
uvicorn app.main:app --reload
```

在代码里搜 `TODO: (`，读讲义 → 自己写 → 对照注释里的答案 → 跑测试变绿。答案就是原项目里的同名文件。

## 学习路线

| 步 | 讲义 | Python | 后端 |
|---|---|---|---|
| 1 | [启动和路由](docs/第1步_启动和路由.md) | 装饰器、`async def` | 路由、JSON |
| 2 | [商品 API 和数据库](docs/第2步_商品API和数据库.md) | 类、类型标注 | ORM、依赖注入 |
| 3 | [登录认证](docs/第3步_登录认证.md) | `try/except`、`hashlib` | 密码哈希、Cookie、CSRF |
| 4 | [购物车](docs/第4步_购物车.md) | 捕获特定异常 | 唯一约束、竞态条件 |
| 5 | [下单和防超卖](docs/第5步_下单和防超卖.md) | 列表推导式 | 事务、带条件的 UPDATE |
| 6 | [WebSocket 直播](docs/第6步_WebSocket直播.md) | `asyncio.gather` | WebSocket、限流 |
| 7 | [AI 主播](docs/第7步_AI主播.md) | `asyncio.Queue`、正则 | 队列、校验 LLM 输出 |
| 8 | [LLM 切换](docs/第8步_LLM切换.md) | `Protocol` | 外部 API、mock |

全部做完 `pytest` 191 个测试通过。
