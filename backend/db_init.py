from app.db.database import engine
from app.db.models import Base, ADAState
from app.db.database import SessionLocal
from sqlalchemy import text

def setup():
    try:
        with engine.connect() as conn:
            conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
            conn.commit()
    except Exception as e:
        print("Error creating vector extension:", e)

    try:
        Base.metadata.create_all(bind=engine)
        print("Tables created")
    except Exception as e:
        print("Error creating tables:", e)

    try:
        db = SessionLocal()
        state = db.query(ADAState).filter(ADAState.id == 1).first()
        if not state:
            state = ADAState(id=1, current_phase='Provocación')
            db.add(state)
            db.commit()
        print("ADAState seeded")
    except Exception as e:
        print("Error seeding ADAState:", e)

if __name__ == "__main__":
    setup()
