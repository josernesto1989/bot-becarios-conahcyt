import sys
sys.path.insert(0, ".")

from app.database import SessionLocal, init_db
from app.models import Usuario
import bcrypt
from app.config import settings


def create_superuser(username: str, password: str):
    init_db()
    db = SessionLocal()
    try:
        existing = db.query(Usuario).filter(Usuario.username == username).first()
        if existing:
            print(f"El usuario '{username}' ya existe.")
            return

        user = Usuario(
            username=username,
            hashed_password=bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode(),
            activo=True
        )
        db.add(user)
        db.commit()
        print(f"Superusuario '{username}' creado exitosamente.")
    finally:
        db.close()


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Crear superusuario")
    parser.add_argument("--username", default="admin", help="Nombre de usuario")
    parser.add_argument("--password", default="admin123", help="Contraseña")
    args = parser.parse_args()

    create_superuser(args.username, args.password)