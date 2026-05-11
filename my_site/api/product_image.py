from fastapi import HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from my_site.database.db import SessionLocal
from my_site.database.models import ProductImage
from my_site.database.schema import ProductImageInputSchema, ProductImageOutSchema
from typing import List


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


product_image_router = APIRouter(prefix='/product-image', tags=['Product Image CRUD'])


@product_image_router.post('/', response_model=ProductImageOutSchema)
async def create_product_image(image: ProductImageInputSchema, db: Session = Depends(get_db)):
    image_db = ProductImage(**image.dict())
    db.add(image_db)
    db.commit()
    db.refresh(image_db)
    return image_db


@product_image_router.get('/', response_model=List[ProductImageOutSchema])
async def list_product_image(db: Session = Depends(get_db)):
    return db.query(ProductImage).all()


@product_image_router.get('/{image_id}', response_model=ProductImageOutSchema)
async def detail_product_image(image_id: int, db: Session = Depends(get_db)):
    image_db = db.query(ProductImage).filter(ProductImage.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=404, detail='Мындай id жок')
    return image_db


@product_image_router.put('/{image_id}', response_model=dict)
async def update_product_image(image_id: int, image: ProductImageInputSchema,
                               db: Session = Depends(get_db)):
    image_db = db.query(ProductImage).filter(ProductImage.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=404, detail='Мындай id жок')

    for key, value in image.dict().items():
        setattr(image_db, key, value)

    db.commit()
    db.refresh(image_db)
    return {'message': 'Сүрөт өзгөрүлдү'}


@product_image_router.delete('/{image_id}')
async def delete_product_image(image_id: int, db: Session = Depends(get_db)):
    image_db = db.query(ProductImage).filter(ProductImage.id == image_id).first()
    if not image_db:
        raise HTTPException(status_code=404, detail='Мындай id жок')
    db.delete(image_db)
    db.commit()
    return {'message': 'Сүрөт өчүрүлдү'}