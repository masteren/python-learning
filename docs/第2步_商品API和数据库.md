# 第2步 商品 API 和数据库

改的文件：`app/queries.py`、`app/routers/products.py`　TODO：(2-a)〜(2-c)

## 2.0 三层：表 → ORM 模型 → Pydantic

| 层 | 文件 | 作用 |
|---|---|---|
| 数据库的表 | `migrations/`（Alembic） | 真正的 `products` 表 |
| ORM 模型 | `models.py` 的 `class Product` | 在 Python 里把一行数据当成一个对象 |
| Pydantic 模型 | `schemas.py` 的 `ProductOut` | 决定 API 返回哪些字段，并检查类型 |

先读一下 `models.py` 的 `Product`（不用改）：

```python
class Product(Base):
    __tablename__ = "products"
    __table_args__ = (CheckConstraint("stock >= 0", ...), ...)   # 库存不能是负数：DB 帮忙把关
    id: Mapped[int] = mapped_column(primary_key=True)
    price: Mapped[int] = mapped_column(Integer)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)   # 是否在售
```

`CheckConstraint` 是「最后一道防线」：就算代码有 bug，想把库存改成负数，DB 也会拒绝（第5步会用到这个思路）。

## 2.1 (2-a) select 查询

SQLAlchemy 2.0 的写法，和 SQL 一一对应：

```python
select(Product)                          # SELECT * FROM products
  .where(Product.is_active.is_(True))    # WHERE is_active = true
  .order_by(Product.id)                  # ORDER BY id
```

- `await db.execute(...)`：真正去 DB 执行（要等，所以用 `await`）
- `rows.scalars()`：每一行取出第一列，也就是 `Product` 对象

为什么单独放在 `queries.py`？因为**商品 API、AI 主播、BOT 三个地方**都要用「在售商品」这个条件。写在一个地方，以后条件改了，只改这里就行（原项目 CLAUDE.md：「同じ処理を2か所に書かない」）。

👉 TODO: (2-a)

## 2.2 (2-b) Depends(get_db)：依赖注入

```python
async def list_products(db: AsyncSession = Depends(get_db)):
```

`Depends(get_db)` 的意思是「调用这个函数之前，先执行 `get_db()`，把结果传给 `db`」。`get_db`（`database.py`）每个请求开一个 DB 会话，请求结束后自动关掉。

好处：函数里不用自己管连接的开和关；测试时还能换成别的 DB。

`response_model=list[ProductOut]`：返回的 ORM 对象会按 `ProductOut` 转成 JSON。`ProductOut` 里的 `from_attributes=True` 就是「可以从对象的属性读取」的意思。

👉 TODO: (2-b)

## 2.3 (2-c) 取 1 件 + 404

- `{product_id}` 是**路径参数**。写了 `product_id: int`，FastAPI 会自动转成整数，传 `abc` 会自动返回 422
- `db.get(Product, id)`：按主键取，找不到返回 `None`
- 已下架（`is_active=False`）也当作「不存在」→ 404。不然别人直接猜 URL 就能看到下架的商品

`raise HTTPException(404, "...")` 会马上结束函数，返回 `{"detail": "..."}`。

👉 TODO: (2-c)

## 2.4 确认

```bash
pytest tests/test_products.py        # 3 passed
curl http://127.0.0.1:8000/api/products/2
```

刷新直播页面，下面的商品卡片出来了。AI 主播没人说话时自动介绍商品的功能也用的是 (2-a)。

## 日语术语

| 中文 | 日语 | 英文 |
|---|---|---|
| 数据库 | データベース | database |
| 表 / 列 / 行 | テーブル / カラム / レコード（行） | table / column / row |
| 主键 | 主キー（しゅキー） | primary key |
| 约束 | 制約（せいやく） | constraint |
| ORM | O/R マッパー | object-relational mapper |
| 依赖注入 | 依存性注入（いぞんせいちゅうにゅう） | dependency injection |
| 路径参数 | パスパラメータ | path parameter |
| 迁移 | マイグレーション | migration |

## 发表或面试用的日语

> DB 操作には SQLAlchemy 2.0 の非同期版を使っています。テーブルの変更は Alembic のマイグレーションで管理しています。

> 在庫がマイナスにならないよう、アプリ側のチェックに加えて、DB にも CHECK 制約を付けています。

> 開発は MySQL、テストは SQLite で、CI では同じテストを両方の DB で実行しています。

## 自测问题

1. `select(Product).where(...)` 对应什么 SQL？
2. 为什么已经下架的商品也返回 404，而不是返回 `is_active: false`？
3. `Depends(get_db)` 帮你省掉了什么？
