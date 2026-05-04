from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Aspirante, Usuario
from app.schemas import AspiranteCreate, AspiranteResponse, MessageResponse
from app.services.auth import get_current_active_user

router = APIRouter()


@router.post("/aspirantes", response_model=AspiranteResponse, status_code=status.HTTP_201_CREATED)
def create_aspirante(
    aspirante: AspiranteCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(Aspirante).filter(Aspirante.email == aspirante.email and Aspirante.passport_id == aspirante.passport_id).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El correo ya está registrado con ese passport_id"
        )

    db_aspirante = Aspirante(
        email=aspirante.email,
        passport_id=aspirante.passport_id
    )
    db.add(db_aspirante)
    db.commit()
    db.refresh(db_aspirante)
    return db_aspirante


@router.get("/aspirantes", response_model=list[AspiranteResponse])
def get_aspirantes(
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    return db.query(Aspirante).all()


@router.get("/aspirantes/{aspirante_id}", response_model=AspiranteResponse)
def get_aspirante(
    aspirante_id: int,
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    aspirante = db.query(Aspirante).filter(Aspirante.id == aspirante_id).first()
    if not aspirante:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Aspirante no encontrado"
        )
    return aspirante


@router.delete("/aspirantes/notificados", response_model=MessageResponse)
def delete_notificados(
    db: Session = Depends(get_db),
    current_user: Usuario = Depends(get_current_active_user)
):
    deleted = db.query(Aspirante).filter(Aspirante.notificado == True).delete()
    db.commit()
    return {"message": f"Se eliminaron {deleted} aspirantes notificados"}