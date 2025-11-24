from fastapi import HTTPException, status
from .. import models, schemas
from sqlalchemy.orm import Session

def get_all(db: Session):
    recipie = db.query(models.Recipie).all()
    return recipie

def create(request: schemas.RecipieBase, db: Session):
    new_recipie= models.Recipie(name = request.name, description=request.description,user_id = request.user_id)
    db.add(new_recipie)
    db.commit()
    db.refresh(new_recipie)
    return new_recipie

def destroy(id:int, db: Session):
    result = db.query(models.Recipie).filter(models.Recipie.id == id).delete(synchronize_session = False)
    if result == 0:
        # Raise an exception if no recipe was found to delete
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Recipe with id {id} not found"
        )
    db.commit()
    return 'done'

def update(id:int, request: schemas.RecipieBase, db: Session):
    recipie = db.query(models.Recipie).filter(models.Recipie.id == id)
    if not recipie.first():
        raise HTTPException (status_code = status.HTTP_404_NOT_FOUND, detail = f"recipie with the id {id} is not availble")
    recipie.update(request.dict(), synchronize_session= False)
    db.commit()
    return recipie.first()

def show(id : int, db: Session):
    recipie = db.query(models.Recipie).filter(models.Recipie.id == id).first()
    if not recipie:
        raise HTTPException (status_code = status.HTTP_404_NOT_FOUND, detail = f"recipie with the id {id} is not availble")
    return recipie