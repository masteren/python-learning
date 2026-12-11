"""公開の商品 API(視聴者向け)"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from ..database import get_db
from ..models import Product  # noqa: F401  (2-c 用到)
from ..queries import list_active_products  # noqa: F401  (2-b 用到)
from ..schemas import ProductOut

router = APIRouter(prefix="/api/products", tags=["products"])

# ------------------------
# 第2步 商品 API(docs/第2步_商品API和数据库.md)
# ------------------------


@router.get("", response_model=list[ProductOut])
async def list_products(db: AsyncSession = Depends(get_db)):
    # TODO: (2-b) 调用 (2-a) 写好的 list_active_products,把结果返回
    # return await list_active_products(db)
    return await list_active_products(db)


@router.get("/{product_id}", response_model=ProductOut)
async def get_product(product_id: int, db: AsyncSession = Depends(get_db)):
    # TODO: (2-c) 按主键取 1 件商品;不存在或已下架 → 404
    # product = await db.get(Product, product_id)
    # if not product or not product.is_active:
    #     raise HTTPException(404, "商品が見つかりません")
    # return product
    product = await db.get(Product, product_id)
    if not product or not product.is_active:
        raise HTTPException(404, "no goods")
    return product
