# 第8步 LLM 切换（Provider 结构）

改的文件：`app/llm.py`　TODO：(8-a)〜(8-b)

## 8.0 想做到的事：AI 主播不需要知道用的是哪家的 LLM

AI 主播（`ai_host.py`）只依赖这一个约定：

```python
raw = await llm.complete(system, messages)   # 传入提示词和对话 → 返回回答的字符串
```

这个约定写成了 `LLMProvider`（`Protocol`）。只要有 `name`、`complete`、`aclose`，不管是哪家公司的 API 都可以用。

各家 API 的区别**只有「请求的格式」和「回答的取法」**，所以全部关在 `llm.py` 里面。提示词、JSON 解析、降级都在 `ai_host.py` 里。

现在只实现了一个 `OpenAILLM`。以后要换别家（比如 Gemini），只需要**多写一个类，再改一下 `build_llm()`**，`ai_host.py` 一行都不用动。

> 原项目以前也接过 Anthropic（Claude），但实际一直只用 OpenAI，Claude 那条路从来没用真实密钥验证过，所以后来删掉了（原项目 `docs/learning/29-remove-anthropic.md`）。删的时候 `ai_host.py` 一行都没改——这正好证明了 Provider 结构的好处。

> 语音（`tts.py`）也是同样的结构：`VoicevoxTTS` 和 `NullTTS`（不出声）。

## 8.1 (8-a) OpenAI 的请求

OpenAI 的 Chat Completions API 要这样发：

| | 写法 |
|---|---|
| URL | `{base_url}/chat/completions`（POST） |
| 密钥 | `Authorization: Bearer <key>` 头 |
| system 提示词 | 放进 `messages` 的**第一条**（`{"role": "system", ...}`），后面接对话历史 |
| 强制 JSON | `response_format: {"type": "json_object"}`（提示词里也要求了 JSON） |
| 取回答 | `choices[0].message.content` |

- `res.raise_for_status()`：4xx/5xx 时抛异常 → 第7步的 (7-g) 接住 → 规则回答
- `base_url` 可以改：兼容 OpenAI 格式的其他服务，只改 URL 就能用
- `self.http.get()`：HTTP 连接**重复使用**（`http_pool.py`）。每次都新建连接的话，每次都要重新做 TLS 握手，会变慢

👉 TODO: (8-a)

## 8.2 (8-b) 选哪个

```
LLM_PROVIDER=none          → 不用（规则回答）
LLM_PROVIDER=auto / openai → 有 OPENAI_API_KEY 就用 OpenAI，没有就不用
LLM_PROVIDER=其他（比如 anthropic）→ 记一条警告日志，不用 LLM
```

没有密钥就返回 `None` → AI 主播用规则回答。**没有密钥也能运行**，这一点很重要（演示的时候、在别的电脑上 clone 下来的时候都能跑）。

👉 TODO: (8-b)

## 8.3 确认

```bash
pytest          # 全部通过 = 完成！
```

测试不会真的调用 API：`httpx.MockTransport` 截住请求，检查格式对不对，然后返回假的回答。所以不花钱，也不需要密钥。

## 8.4 （可选）用真的 LLM 试试

**会产生费用。** 在 `.env` 里：

```
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-...
```

重启服务器 → 页脚显示的 LLM 名字变了 → 发「イヤホンいくら？」。

`.env` 已经写进 `.gitignore`，不会被上传到 GitHub。**不要把密钥写进代码里。**

## 日语术语

| 中文 | 日语 | 英文 |
|---|---|---|
| 接口 / 约定 | インターフェース | interface |
| 可替换 | 差し替え可能（さしかえかのう） | pluggable |
| 提供者 | プロバイダ | provider |
| 密钥 | API キー | API key |
| 连接池 | コネクションプール | connection pool |
| 模拟 | モック | mock |
| 依赖倒置 | 依存性逆転（いぞんせいぎゃくてん） | dependency inversion |
| 替换实现 | 実装の差し替え（じっそうのさしかえ） | swapping implementations |
| 删掉不用的代码 | デッドコードの削除（さくじょ） | dead code removal |

## 发表或面试用的日语

> LLM は Provider の形にしていて、AI ホストは「プロンプトを渡すと文字列が返る」というインターフェースにだけ依存しています。API ごとの違いはリクエストの形と返答の取り出し方だけなので、そこを1つのファイルに閉じ込めました。

> 以前は Claude にも対応していましたが、実キーで検証していなかったので削除しました。呼び出し側はインターフェースにだけ依存しているので、必要になれば実装クラスを1つ追加するだけで差し替えられます。

> API キーがなくてもルール応答で動くので、デモや別の PC でもすぐに動かせます。テストでは HTTP をモックしているので、費用はかかりません。

## 自测问题

1. `ai_host.py` 为什么不知道自己用的是哪家的 LLM？这样有什么好处？
2. 以后如果要支持 Gemini，需要改哪几个地方？`ai_host.py` 要改吗？
3. `LLM_PROVIDER=anthropic` 现在会发生什么？AI 主播还会回答吗？
4. 测试为什么不需要 API 密钥？

---

## 全部做完之后

1. 能不能不看讲义，用日语把「防超卖」「认证」「不轻信 LLM」「降级」这 4 点各说 1 分钟？（= 原项目 README 的「工夫した点」）
2. 读一下没有挖空的 `routers/admin.py` 和 `tts.py`，看看能不能读懂
3. 原项目的学习笔记 `docs/learning/` 里有每个设计背后的故事
