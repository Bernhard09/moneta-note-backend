from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.note import Note, NoteCreate
from app.services import note as note_service

from uuid import UUID

router = APIRouter(prefix="/notes", tags=["notes"])

# POST: input uses NoteCreate, output uses Note
@router.post("/", response_model=Note) # -> response_model=Note ensure the output has ID & created_at 
async def create_note(note_data: NoteCreate, db: Session = Depends(get_db)):
    return note_service.create_note(db=db, note_data=note_data)

# GET ALL: Output uses list[Note]
@router.get("/", response_model=list[Note])
async def read_notes(skip: int = 0, limit: int = 100, db:Session = Depends(get_db)):
    return note_service.get_notes(db, skip=skip, limit=limit)

# GET ONE BY ID: Output uses Note
@router.get("/{note_id}", response_model=Note)
async def read_note(note_id: UUID, db: Session = Depends(get_db)):
    db_note = note_service.get_note_by_id(db=db, note_id=note_id)
    if not db_note:
        raise HTTPException(status_code=404, detail="Note not found.")
    return db_note

# UPDATE NOTE
@router.put("/{note_id}", response_model=Note)
async def update_note(note_id: UUID, db: Session = Depends(get_db)):
    db_note = note_service.update_note(db=db, note_id=note_id)
    if not db_note:
        raise HTTPException(status_code=404, detail="Note not found.")
    return db_note

# DELTE NOTE
@router.delete("/{note_id}")
async def delete_note(note_id: UUID, db: Session = Depends(get_db)):
    success = note_service.delete_note(db=db, note_id=note_id)
    if not success:
        HTTPException(status_code=404, detail="Note not found")
    return {"message": "Note successfully deleted"}
    