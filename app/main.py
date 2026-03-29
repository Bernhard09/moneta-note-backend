from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.db.database import get_db, engine, Base
from app.models import note
from app.routers import note
# create all table registered in Base
# Base.metadata.create_all(bind=engine)

app = FastAPI(title="Moneta Note")

app.include_router(note.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/test-db")
def test_db_endpoint(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "success", "message": "Database terhubung via FastAPI!"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

