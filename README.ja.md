# Python 学習 — 実際のプロジェクトで一歩ずつバックエンドを学ぶ

[中文](README.md) | **日本語** | [English](README.en.md)

教材は実際のプロジェクト、自分の就職作品 [AIライブショップ](https://github.com/masteren/ai-live-shop)（AI ホストがライブ配信で商品を販売する。バックエンドは Python + FastAPI）です。中心となるコードを TODO にくり抜き、動く骨組みから**一歩ずつ書き戻していく**ことで、Python とバックエンド開発を学びます。

- **8 ステップ・32 個の TODO**。易しい順に：ルーティング → データベース → ログイン → カート → 注文 → リアルタイム通信 → AI → 外部 API
- 骨組みは**そのままで起動できる**。TODO を 1 つ終えるたびに機能が一部使えるようになり、画面で確認でき、pytest の合格数も増える
- 各ステップに講義資料（`docs/`、中国語）：解説 + 日本語の用語 + 発表や面接でそのまま使える日本語 + 確認問題
- 目標：学び終えたら、このプロジェクトの設計を日本語で一つずつ説明できるようになること（就職作品プレゼンと面接）

## 1. 準備（最初の 1 回だけ）

```bash
cd ~/Projects/python-learning
python3.13 -m venv venv         # 3.12 以上なら可。`ls /opt/homebrew/bin/python3*` で手元のバージョンを確認
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements-dev.txt
cp .env.example .env              # 練習用の設定：SQLite、LLM なし、VOICEVOX なし
```

> MySQL・Docker・API キーは不要。データベースはプロジェクト内に自動で作られるファイル `live.db` です。

## 2. 起動

```bash
uvicorn app.main:app --reload
```

| 開く URL | 使えるようになるタイミング |
|---|---|
| http://127.0.0.1:8000/hello | 最初から（骨組みに入っているサンプル） |
| http://127.0.0.1:8000/docs | 最初から（自動生成の API ドキュメント） |
| http://127.0.0.1:8000/ | (1-b) を終えたあと（ライブ画面） |

`--reload`：ファイルを保存するとサーバーが自動で再起動するので、コードを直したらブラウザを再読み込みするだけで確認できます。

## 3. TODO の進め方

コード中の TODO はこのような形です。

```python
    # TODO: (2-a) 用 select 查出「正在卖的商品」(is_active 为 True),按 id 排序
    # rows = await db.execute(select(Product).where(Product.is_active.is_(True)).order_by(Product.id))
    # return list(rows.scalars())
    return []  # ← 占位:做完 TODO 后删掉
```

（コード内のコメントは中国語です）

1. 講義資料の対応する節を読む（各節の最後に 👉 で TODO 番号がある）
2. 自分ならどう書くか考えてから、コメントアウトされた答えを見る
3. コメントを外し（VS Code：選択して `Cmd + /`）、**`# ← 占位` の行を消す**
4. そのステップのテストを実行し、緑になることを確認する

`# ` で始まる行が答えのコード、`# # ` で始まる行（コメントを外しても `#` が 1 つ残る）は元プロジェクトの説明コメントなので、そのまま残します。

行末の `# noqa: F401  (2-b 用到)` のようなコメント：答えのコメントを外す前は、import したものが「未使用」としてエディタに警告されます。`noqa` はこの行の flake8 の警告を止めるもので、括弧内はどの TODO で使うかを示しています。その TODO を終えたら、消しても残しても構いません。

## 4. 学習ロードマップ

1 → 8 の順に進めます。VS Code で `TODO: (` を検索すると 32 個すべてが見られます。

| ステップ | 講義資料 | 学ぶ Python の知識 | バックエンドの知識 |
|---|---|---|---|
| 1 | [起動とルーティング](docs/第1步_启动和路由.md) | デコレーター、`async def`、dict、三項演算子 | ルーティング、JSON、API ドキュメント |
| 2 | [商品 API とデータベース](docs/第2步_商品API和数据库.md) | クラス、型ヒント、`await` | ORM、SQL、依存性注入、404 |
| 3 | [ログイン認証](docs/第3步_登录认证.md) | f-string、`try/except`、`secrets`、`hashlib`、タプル | パスワードハッシュ、セッション、Cookie、CSRF |
| 4 | [カート](docs/第4步_购物车.md) | 特定の例外を捕まえる（`IntegrityError`） | 一意制約、競合状態 |
| 5 | [注文と売り越し防止](docs/第5步_下单和防超卖.md) | for 文、リスト内包表記、`sum` | トランザクション、条件付き UPDATE、ロールバック |
| 6 | [WebSocket ライブ配信](docs/第6步_WebSocket直播.md) | `deque`、`set`、`asyncio.gather`、`async with` | WebSocket、ブロードキャスト、レート制限 |
| 7 | [AI ホスト](docs/第7步_AI主播.md) | `asyncio.Queue`、バックグラウンドタスク、正規表現、`json` | キュー、フォールバック、LLM 出力の検証 |
| 8 | [LLM の切り替え](docs/第8步_LLM切换.md) | `Protocol`（インターフェース）、HTTP リクエスト（httpx） | 外部 API の呼び出し、モック |

各ステップを終えたら次のテストを実行し、すべて通ることを確認します（答え合わせ）。プロジェクトのルートで、**venv を有効にしてから**（プロンプトの前に `(venv)` が付く）実行してください。そうしないと `command not found: pytest` になります。

| ステップ | TODO | 変更するファイル | 終えたら実行 |
|---|---|---|---|
| 1 | 1-a〜1-c | main.py | `pytest tests/test_ai_host.py -k meta` |
| 2 | 2-a〜2-c | queries.py, routers/products.py | `pytest tests/test_products.py` |
| 3 | 3-a〜3-f | routers/auth.py | `pytest tests/test_guest.py`（`test_auth.py` に残るレート制限の 3 件はステップ 6 のあとに通る） |
| 4 | 4-a〜4-c | routers/cart.py | `pytest tests/test_checkout.py -k "capped or add_to_cart or rolls_back or inactive"` |
| 5 | 5-a〜5-d | routers/orders.py | `pytest tests/test_checkout.py` |
| 6 | 6-a〜6-d | ratelimit.py, ws.py, main.py | `pytest tests/test_ratelimit.py tests/test_history.py tests/test_auth.py` |
| 7 | 7-a〜7-g | ai_host.py | `pytest tests/test_ai_host.py` |
| 8 | 8-a〜8-b | llm.py | `pytest`（191 件すべて合格 = 修了） |

全テストを実行したときの失敗数の変化（順番に進めた場合）：

```
骨組み 71 → ステップ1 68 → ステップ2 63 → ステップ3 43 → ステップ4 39 → ステップ5 35 → ステップ6 28 → ステップ7 11 → ステップ8 0
```

## 5. くり抜いていない部分

管理画面（`routers/admin.py`）、音声合成（`tts.py`）、にぎやかし BOT（`bot.py`）、フロントエンド（`app/static/`）、データベースのマイグレーション（`migrations/`）は元のコードのままです。「コードを読む」教材として使えます。

## 6. 答え合わせ

答えは元プロジェクト [ai-live-shop](https://github.com/masteren/ai-live-shop) の同じ名前のファイルです。元プロジェクトの学習ノート `docs/learning/01〜27` に各設計の経緯（ハマったところ）を書いており、講義資料に対応する番号を記しています。

## 素材

- 3D モデル：このリポジトリには含めていません。pixiv の [VRM サンプルモデル](https://vrm.dev/licenses/1.0/)（`hana.vrm`）を使います
- 音声：[VOICEVOX](https://voicevox.hiroshiba.jp/)（ずんだもん）。練習用の設定は `TTS_PROVIDER=none`（文字だけ表示）
