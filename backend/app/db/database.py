from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Configuración básica para la URL de conexión (usa la del docker-compose)
SQLALCHEMY_DATABASE_URL = "postgresql://user:password@localhost:5432/digikawsay"

# El motor de la base de datos
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# La clase creadora de sesiones locales para instanciar en cada request
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
