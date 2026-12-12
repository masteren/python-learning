# Python 学習 — 実際のプロジェクトで一歩ずつバックエンドを学ぶ

[中文](README.md) | **日本語** | [English](README.en.md)

就職作品 [AIライブショップ](https://github.com/masteren/ai-live-shop)（FastAPI）の中心となるコードを **8 ステップ・32 個の TODO** にくり抜き、動く骨組みから一歩ずつ書き戻して Python とバックエンドを学ぶ教材。各ステップに講義資料（`docs/`、中国語。面接で使える日本語付き）がある。

## はじめ方

macOS / Linux：

```bash
python3 -m venv venv && source venv/bin/activate   # Python 3.12 以上
pip install -r requirements-dev.txt
cp .env.example .env        # SQLite。LLM / VOICEVOX / Docker は不要
uvicorn app.main:app --reload
```

Windows（PowerShell）：

```powershell
python -m venv venv                # Python 3.12 以上
venv\Scripts\Activate.ps1          # スクリプトの実行が禁止されたら、一度だけ Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
pip install -r requirements-dev.txt
copy .env.example .env
uvicorn app.main:app --reload
```

コードで `TODO: (` を検索し、講義資料を読む → 自分で書く → コメントの答えと比べる → テストが緑になるのを確認。答えは元プロジェクトの同名ファイル。

## ロードマップ

| ステップ | 講義資料 | Python | バックエンド |
|---|---|---|---|
| 1 | [起動とルーティング](docs/第1步_启动和路由.md) | デコレーター、`async def` | ルーティング、JSON |
| 2 | [商品 API と DB](docs/第2步_商品API和数据库.md) | クラス、型ヒント | ORM、依存性注入 |
| 3 | [ログイン認証](docs/第3步_登录认证.md) | `try/except`、`hashlib` | パスワードハッシュ、Cookie、CSRF |
| 4 | [カート](docs/第4步_购物车.md) | 特定の例外を捕まえる | 一意制約、競合状態 |
| 5 | [注文と売り越し防止](docs/第5步_下单和防超卖.md) | リスト内包表記 | トランザクション、条件付き UPDATE |
| 6 | [WebSocket ライブ](docs/第6步_WebSocket直播.md) | `asyncio.gather` | WebSocket、レート制限 |
| 7 | [AI ホスト](docs/第7步_AI主播.md) | `asyncio.Queue`、正規表現 | キュー、LLM 出力の検証 |
| 8 | [LLM の切り替え](docs/第8步_LLM切换.md) | `Protocol` | 外部 API、モック |

すべて終えると `pytest` の 191 件が合格する。
