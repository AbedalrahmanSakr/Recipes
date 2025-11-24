from fastapi import FastAPI,APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from .. import database,schemas
from ..repository import user

router = APIRouter(
    tags=['user'],
    prefix='/user'
)
get_db=database.get_db

@router.post('/', status_code=status.HTTP_201_CREATED,response_model=schemas.ShowUser)
def create_user(request:schemas.User,db: Session=Depends(get_db)):
    return user.create(request, db)

@router.get('/{id}', status_code=status.HTTP_200_OK, response_model=schemas.ShowUser)
def get_user(id :int, db:Session= Depends(get_db)):
    return user.get_user(id, db)