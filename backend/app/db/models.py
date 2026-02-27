from sqlalchemy import Column, Integer, String, JSON, Boolean, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
from pgvector.sqlalchemy import Vector

Base = declarative_base()

class Aporte(Base):
    __tablename__ = "aportes"

    id = Column(Integer, primary_key=True, index=True)
    user_pseudonym = Column(String, index=True) # Pseudonymized ID
    content_text = Column(String)
    content_audio_url = Column(String, nullable=True)
    privacy_level = Column(String, default='Anónimo') # 'Anónimo', 'Seudónimo', 'Público'
    
    # Metadata Sentipensante
    tags_sentipensantes = Column(JSON, nullable=True) # Icons/Emotions
    auto_evaluacion = Column(String, nullable=True)
    
    # AI Results (Gemini 1.5 Pro Extracted)
    sentiment = Column(String, nullable=True)
    rationality = Column(String, nullable=True)
    vector_embedding = Column(Vector(768), nullable=True) # pgvector for Google Gemini embeddings
    
    # Context (ADA Phase)
    ada_state_id = Column(Integer, ForeignKey("ada_states.id"), nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    deleted_at = Column(DateTime, nullable=True) # For soft-delete/revocation

class ADAState(Base):
    __tablename__ = "ada_states"
    
    id = Column(Integer, primary_key=True, index=True)
    current_phase = Column(String) # 'Provocación', 'Deliberación', 'Espejo', 'Convergencia'
    stimulus_url = Column(String, nullable=True) # Video or Story
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
