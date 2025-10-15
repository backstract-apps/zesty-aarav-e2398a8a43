from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
from resources import ResourceManager

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Global resource manager instance
resource_manager = ResourceManager()

def get_resource_manager():
    return resource_manager

@router.get('/gnews')
async def get_gnews(db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.get_gnews(db, resources)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/reddit/news')
async def get_reddit_news(db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.get_reddit_news(db, resources)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/document/upload/image')
async def post_document_upload_image(document: UploadFile, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager)):
    try:
        return await service.post_document_upload_image(db, resources, document)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

