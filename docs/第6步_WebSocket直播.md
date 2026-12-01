# 第6步 WebSocket 直播

改的文件：`app/ratelimit.py`、`app/ws.py`、`app/main.py`　TODO：(6-a)〜(6-d)

## 6.0 HTTP 和 WebSocket

| | HTTP | WebSocket |
|---|---|---|
| 连接 | 一问一答，答完就结束 | 一直连着 |
| 谁先发 | 只能客户端先发 | **服务器也可以主动发** |
| 用在哪里 | 商品、购物车、下单 | 评论、AI 回答、在线人数、购买通知 |

直播的评论要「别人一发，我这边马上就出来」，所以用 WebSocket。

消息的种类写在 `main.py` 的 `live_ws` 的 docstring 里（history / viewers / comment / host_reply / host_audio / purchase ...），iOS App 也是按这个格式解析的。

## 6.1 (6-a) 限流：滑动窗口

「1 个人 10 秒内最多发 5 条评论」。每个 key（比如 `user:3`）用一个 `deque` 记录最近几次的时间：

```
hit() 的时候
  ① 把超过 window 秒的旧记录从左边扔掉（_prune）
  ② 剩下的已经有 limit 条 → False（拒绝）
  ③ 否则记下现在的时间 → True
```

- `time.monotonic()`：不受系统时间调整影响的时钟（用 `time.time()` 的话，改了电脑时间就会乱）
- `deque.popleft()` 是 O(1)。用 list 的 `pop(0)` 是 O(n)

同一个类也用在登录失败次数限制（第3步）、注册次数限制、管理令牌暴力破解防护上。所以做完这个 TODO，`test_auth.py` 剩下的 3 个也会通过。

> 注意：记录放在**进程的内存**里。所以这个应用的前提是「只用 1 个进程运行」。如果要扩展成多台服务器，需要放进 Redis 之类的共享存储。

👉 TODO: (6-a)

## 6.2 (6-b) 连接：先发历史，再加入

```
accept → 只给这个人发「最近 30 条评论」 → 加入 connections 集合 → 通知所有人新的在线人数
```

为什么**先发历史再加入**？反过来的话，在「加入」和「发历史」之间如果有人发了评论，这条评论可能会收到两次（历史里一次、广播一次），或者顺序乱掉。

`async with self._lock`：修改集合时上锁，防止同时有人连接或断开导致数据错乱。`peak_viewers` 是最高在线人数（管理后台显示）。

👉 TODO: (6-b)

## 6.3 (6-c) 广播：同时发、坏的就去掉

```python
results = await asyncio.gather(*(self._safe_send(ws, data) for ws in conns))
```

- `asyncio.gather`：**同时**发给所有人。如果用 for 一个一个 `await`，一个网络慢的人会拖慢所有人
- `_safe_send` 设了 5 秒超时，失败就返回 False（不抛异常）
- 返回 False 的连接（断线、卡住）从集合里去掉

👉 TODO: (6-c)

## 6.4 (6-d) 收到评论之后

```
确认登录（每条评论都查一次）→ 限流 → 存进 comments 表 → 广播 → 交给 AI 主播
```

- **每条评论都查一次会话**：退出登录或者过期之后，马上就不能评论了
- 没登录也能**看**直播（连接时不检查），只是不能评论
- 出错时用 `ws.send_json` 只回给这个人，不广播
- `host.on_comment`：AI 主播决定要不要回答（第7步）

另外，`_origin_allowed` 检查 Origin 头（不用改，读一下）：WebSocket 不受同源策略限制，浏览器还会自动带 Cookie，所以要防止坏网站连接过来冒充用户（CSWSH）。

👉 TODO: (6-d)

## 6.5 确认

```bash
pytest tests/test_ratelimit.py tests/test_history.py
```

浏览器：**打开两个窗口**（一个用普通窗口，一个用无痕窗口），都登录 → 在一个窗口发评论 → 另一个窗口马上出现。右上角的在线人数是 2。

连续快速发 6 条 → 「コメントの送信が早すぎます」。

> AI 主播还不会回答（第7步）。
>
> 想看「凑热闹的评论」：打开 http://127.0.0.1:8000/admin → 输入管理令牌 `change-me-admin-token`（在 `.env` 里）→ 打开 BOT 开关。BOT（`bot.py`）每隔 4〜9 秒会用固定的句子发一条评论（默认是关着的）。

## 日语术语

| 中文 | 日语 | 英文 |
|---|---|---|
| 双向通信 | 双方向通信（そうほうこうつうしん） | bidirectional communication |
| 广播 | ブロードキャスト / 一斉配信（いっせいはいしん） | broadcast |
| 限流 | レート制限（せいげん） | rate limiting |
| 滑动窗口 | スライディングウィンドウ | sliding window |
| 进程 | プロセス | process |
| 锁 | ロック | lock |
| 超时 | タイムアウト | timeout |
| 同源策略 | 同一オリジンポリシー | same-origin policy |

## 发表或面试用的日语

> ライブのコメントは WebSocket でリアルタイムに配信しています。配信は asyncio.gather で全員に同時に送り、送れない接続はその場で外しています。

> コメントの連投はスライディングウィンドウ方式のレート制限で防いでいます。状態はメモリにあるので、1プロセスで動かす前提です。複数台にするなら Redis に移します。

## 自测问题

1. 直播评论为什么用 WebSocket，不用 HTTP？
2. 连接时为什么「先发历史，再加入集合」？
3. 广播为什么用 `asyncio.gather`，而不用 for 循环一个一个发？
4. 限流的记录放在内存里，有什么限制？
