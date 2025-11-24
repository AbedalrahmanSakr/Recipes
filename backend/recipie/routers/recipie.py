from fastapi import APIRouter,Depends, HTTPException,status 
from typing import List
from sqlalchemy.orm import Session
from .. import schemas,database,oauth2,models
from ..repository import recipie

router = APIRouter(
    tags=['recipie'],
    prefix='/recipie'
)
get_db = database.get_db

@router.post('/', status_code= status.HTTP_201_CREATED)
def create_recipie(request:schemas.Recipie, db:Session = Depends(database.get_db), current_user: schemas.User = Depends(oauth2.get_current_user)):
    return recipie.create(request, db)

@router.get('/', response_model= List[schemas.ShowRecipie])
def getall_recipie(db: Session = Depends(get_db), get_current_user: schemas.ShowUser = Depends(oauth2.get_current_user)):
    return recipie.get_all(db)

@router.get('/{id}', status_code=status.HTTP_200_OK, response_model=schemas.ShowRecipie)
def get_recipie(id :int,db: Session = Depends(get_db), current_user: schemas.User = Depends(oauth2.get_current_user)):
    return recipie.show(id,db)

@router.put('/{id}', status_code=status.HTTP_202_ACCEPTED)
def update_recipie(id: int, request: schemas.RecipieBase,db: Session= Depends(get_db), current_user: schemas.User = Depends(oauth2.get_current_user)):
    return recipie.update(id, request, db)

@router.delete('/{id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_recipie(id :int,db: Session= Depends(get_db), current_user: schemas.User = Depends(oauth2.get_current_user)):
    return recipie.destroy(id, db)
