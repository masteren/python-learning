"""第2步 商品 API(TODO 版で追加したテスト)"""
from app.database import SessionLocal
from app.models import Product


async def test_list_returns_active_products_in_id_order(client):
    r = await client.get("/api/products")
    assert r.status_code == 200
    ids = [p["id"] for p in r.json()]
    assert len(ids) == 6 and ids == sorted(ids)


async def test_inactive_product_is_hidden(client):
    async with SessionLocal() as db:
        p = await db.get(Product, 1)
        assert p is not None
        p.is_active = False
        await db.commit()
    ids = [p["id"] for p in (await client.get("/api/products")).json()]
    assert 1 not in ids
    assert (await client.get("/api/products/1")).status_code == 404


async def test_get_one_product_or_404(client):
    r = await client.get("/api/products/2")
    assert r.status_code == 200 and r.json()["id"] == 2
    assert (await client.get("/api/products/9999")).status_code == 404
