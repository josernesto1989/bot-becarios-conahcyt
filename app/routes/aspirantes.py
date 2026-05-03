from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Aspirante
from app.schemas import AspiranteCreate, AspiranteResponse, MessageResponse

router = APIRouter()


@router.post("/aspirantes", response_model=AspiranteResponse, status_code=status.HTTP_201_CREATED)
def create_aspirante(aspirante: AspiranteCreate, db: Session = Depends(get_db)):
    existing = db.query(Aspirante).filter(Aspirante.email == aspirante.email).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El correo ya está registrado"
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
def get_aspirantes(db: Session = Depends(get_db)):
    return db.query(Aspirante).all()


@router.get("/aspirantes/{aspirante_id}", response_model=AspiranteResponse)
def get_aspirante(aspirante_id: int, db: Session = Depends(get_db)):
    aspirante = db.query(Aspirante).filter(Aspirante.id == aspirante_id).first()
    if not aspirante:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Aspirante no encontrado"
        )
    return aspirante