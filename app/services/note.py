from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.note import Note as NoteModel
from app.schemas.note import NoteCreate

from uuid import UUID

def create_note(db: Session, note_data: NoteCreate):
    db_note = NoteModel(**note_data.model_dump())
    
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    
    return db_note

def get_notes(db: Session, skip: int = 0, limit: int = 100):
    
    query = select(NoteModel).offset(skip).limit(limit)
    return db.scalars(query).all()

def get_note_by_id(db: Session, note_id: int) -> NoteModel:
    return db.get(NoteModel, note_id)

def update_note(db: Session, note_id: UUID, note_data: NoteCreate):
    # get a note by id
    db_note = get_note_by_id(db=db, note_id=note_id)
    
    if db_note: 
        # update field
        db_note.title = note_data.title
        db_note.content = note_data.content
        db_note.summary = note_data.summary
        
        db.commit()
        db.refresh(db_note)
    return db_note

def delete_note(db: Session, note_id: UUID):
    db_note = get_note_by_id(db=db, note_id=note_id)
    if db_note:
        db.delete(db_note)
        db.commit()
        return True
    return False
    